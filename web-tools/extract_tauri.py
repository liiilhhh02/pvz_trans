#!/usr/bin/env python3
"""Extract the Brotli-compressed frontend from a Tauri v2 Windows executable.

Tauri v2 embeds each frontend file as an individual raw Brotli stream and keeps a
static table of (path_ptr, path_len, data_ptr, data_len) entries. This module
finds those entries in the PE image, resolves the virtual addresses to file
offsets, and decompresses the assets.

Requires: pip install brotli
"""

from __future__ import annotations

import os
import re
import struct

import brotli

PE_IMAGE_BASE = 0x140000000
VA_UPPER_BOUND = 0x160000000
MAX_PATH_LEN = 1000
MAX_ASSET_SIZE = 500 * 1024 * 1024

# Any absolute asset path with a known extension. The table entry's path_len is
# authoritative; this only has to find the path strings so their VAs can match.
PATH_PATTERN = re.compile(
    rb'/[A-Za-z0-9_][A-Za-z0-9_./@%\- ]{0,200}\.(?:html|js|css|json|ico|png|webp|svg|txt|wasm)'
)


def parse_pe_sections(data: bytes) -> list[tuple[str, int, int, int]]:
    e_lfanew = struct.unpack_from("<I", data, 0x3C)[0]
    coff = e_lfanew + 4
    num_sections = struct.unpack_from("<H", data, coff + 2)[0]
    opt_size = struct.unpack_from("<H", data, coff + 16)[0]
    table = coff + 20 + opt_size
    sections = []
    for i in range(num_sections):
        entry = table + i * 40
        name = data[entry:entry + 8].rstrip(b"\x00").decode("ascii", errors="replace")
        vaddr = struct.unpack_from("<I", data, entry + 12)[0]
        raw_size = struct.unpack_from("<I", data, entry + 16)[0]
        raw_off = struct.unpack_from("<I", data, entry + 20)[0]
        sections.append((name, vaddr, raw_size, raw_off))
    return sections


def make_va_to_offset(sections):
    def va_to_offset(va: int) -> int | None:
        rva = va - PE_IMAGE_BASE
        for _, vaddr, raw_size, raw_off in sections:
            if vaddr <= rva < vaddr + raw_size:
                return rva - vaddr + raw_off
        return None

    return va_to_offset


def find_assets(data: bytes) -> dict[str, tuple[int, int]]:
    sections = parse_pe_sections(data)
    va_to_offset = make_va_to_offset(sections)

    path_strings: dict[int, int] = {}
    for match in PATH_PATTERN.finditer(data):
        raw_off = match.start()
        for _, vaddr, raw_size, sect_raw_off in sections:
            if sect_raw_off <= raw_off < sect_raw_off + raw_size:
                path_strings[PE_IMAGE_BASE + raw_off - sect_raw_off + vaddr] = raw_off
                break

    assets: dict[str, tuple[int, int]] = {}
    for path_va, path_raw_off in path_strings.items():
        needle = struct.pack("<Q", path_va)
        pos = 0
        while True:
            pos = data.find(needle, pos)
            if pos == -1:
                break
            if pos + 32 > len(data):
                break
            path_ptr, path_len, data_ptr, data_len = struct.unpack_from("<QQQQ", data, pos)
            pos += 1
            if path_ptr != path_va:
                continue
            if not (0 < path_len < MAX_PATH_LEN):
                continue
            if not (PE_IMAGE_BASE <= data_ptr <= VA_UPPER_BOUND):
                continue
            if not (0 < data_len < MAX_ASSET_SIZE):
                continue
            data_off = va_to_offset(data_ptr)
            if data_off is None or data_off + data_len > len(data):
                continue
            try:
                path = data[path_raw_off:path_raw_off + path_len].decode("utf-8")
            except UnicodeDecodeError:
                continue
            assets.setdefault(path, (data_off, data_len))
    return assets


def extract(exe_path: str, out_dir: str) -> int:
    with open(exe_path, "rb") as fh:
        data = fh.read()
    assets = find_assets(data)
    if not assets:
        raise SystemExit(f"no Tauri assets found in {exe_path}")

    for path, (raw_off, length) in sorted(assets.items()):
        payload = brotli.decompress(data[raw_off:raw_off + length])
        target = os.path.join(out_dir, path.lstrip("/").replace("/", os.sep))
        os.makedirs(os.path.dirname(target) or ".", exist_ok=True)
        with open(target, "wb") as fh:
            fh.write(payload)
    return len(assets)
