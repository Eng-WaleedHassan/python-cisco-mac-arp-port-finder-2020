#!/usr/bin/env python3
# Resolves IP -> MAC via Core ARP then locates exact access switch port
import re
def normalize_cisco_mac(mac: str) -> str:
    clean = re.sub(r'[^0-9a-fA-F]', '', mac).lower()
    return f'{clean[0:4]}.{clean[4:8]}.{clean[8:12]}'
