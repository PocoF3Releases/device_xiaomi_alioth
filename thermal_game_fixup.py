# SPDX-License-Identifier: Apache-2.0
"""Let the sustained gaming profile run faster while the phone is cool.

mi_thermald regulates "ss" rules on its own: above a trigger it lowers the limit
by about one frequency step a second, below it raises it again, and the target
is only the lowest speed it may reach. Stock "mgame" caps both fast clusters at
1.8 GHz from 15 C, so even a cold phone never runs faster.

Move that cap from 15 C to 46 C. The limit then falls towards 1.8 GHz only while
the phone is warm and never below stock. The 48 C step and all other rules stay.

Holding 46 C without the 1.8 GHz floor, as the POCO F8 Ultra does, was slower
and uneven on Alioth.

The profiles stay AES-128-CBC encrypted: the daemon removes every limit when it
cannot decrypt a profile.
"""
import hashlib
import re
import subprocess
from pathlib import Path

KEY = b'thermalopenssl.h'.hex()

# device: (trigger C, clear C, target)
SUSTAINED = {
    'cpu4': ((46, 48), (44, 45), (1766400, 710400)),
    'cpu7': ((46, 48), (44, 45), (1862400, 844800)),
}
PROFILES = {
    'vendor/etc/thermal-mgame.conf': (
        SUSTAINED,
        '5da7e58f0e07ec16fbf9f86f41430f1c8e13f734494247fa02ceab1e90b1ec1f',
        'bb0d1e61b1bcecf17c4ffb2fc898dff503dc1e2359d33644551caa6786d629c0',
    ),
    'vendor/etc/thermal-india-mgame.conf': (
        SUSTAINED,
        '1c025e1ce29583800626c6a40934358f8157705f42046243a4359acae2c45f97',
        '3bc0104650dafab7100ad23a6b88b45cee29e75e2946c9a02f77372d155ac4a3',
    ),
}


def _openssl(data, *mode):
    return subprocess.run(
        ['openssl', 'enc', *mode, '-aes-128-cbc', '-K', KEY, '-iv', KEY],
        input=data, stdout=subprocess.PIPE, check=True).stdout


def _apply(text, rules):
    seen = set()
    sections = re.split(r'(?m)^(?=\[)', text)
    for index, section in enumerate(sections):
        device = re.search(r'(?m)^device\s+(\S+)$', section)
        if not device or device[1] not in rules or re.search(r'(?m)^reverse', section):
            continue
        seen.add(device[1])
        trigger, clear, target = rules[device[1]]
        for name, values in (('trig', [t * 1000 for t in trigger]),
                             ('clr', [c * 1000 for c in clear]),
                             ('target', target)):
            section, count = re.subn(rf'(?m)^{name}\s.*$',
                                     '\t\t'.join([name, *map(str, values)]), section)
            if count != 1:
                raise ValueError(f'Unexpected {name} in {section}')
        sections[index] = section
    if seen != set(rules):
        raise ValueError(f'Missing thermal rules: {set(rules) - seen}')
    return ''.join(sections)


def fixup_thermal_game(ctx, file, file_path, *args, **kwargs):
    path = Path(file_path)
    data = path.read_bytes()
    rules, stock, expected = PROFILES[file.dst]
    digest = hashlib.sha256(data).hexdigest()
    if digest == expected:
        return
    if digest != stock:
        raise ValueError(f'Unsupported thermal profile {file.dst}: {digest}')
    result = _openssl(_apply(_openssl(data, '-d').decode(), rules).encode(), '-e')
    if hashlib.sha256(result).hexdigest() != expected:
        raise ValueError(f'Unexpected result for {file.dst}')
    path.write_bytes(result)
