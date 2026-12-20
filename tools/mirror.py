"""Sign the Gitee copy locally or verify both feeds and stage a mirror."""
import argparse
import base64
import hashlib
import json
import re
import shutil
from pathlib import Path

from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PrivateKey, Ed25519PublicKey

KEY = '-pQRMZHJJoJb2DpxxZgjeYfXpKNpfxxVUD0IpzGqUA4'
PREVIOUS_KEYS = ('MiNDFmf_yrAH0h5Gy8982695-v2BIMb3OrUl3slW3ww',)
SOURCE = 'https://raw.githubusercontent.com/FLYZM2020/koirose-plugins/main/packages/'
DEST = 'https://gitee.com/FLYZM/koi-rose-plugins/raw/master/packages/'


def decode(text):
    return base64.urlsafe_b64decode(text.strip() + '==')


def read_signed(folder, allow_previous=False):
    data = (folder / 'index.json').read_bytes()
    sig = decode((folder / 'index.json.sig').read_text())
    feed = json.loads(data)
    allowed = (KEY, *PREVIOUS_KEYS) if allow_previous else (KEY,)
    pub_text = feed.get('publicKey')
    for candidate in allowed:
        if pub_text == 'ed25519:' + candidate:
            Ed25519PublicKey.from_public_bytes(decode(candidate)).verify(sig, data)
            return feed
    raise ValueError('Unrecognized feed key')


parser = argparse.ArgumentParser()
parser.add_argument('--sign', type=Path, help='Local signing key, never stored in Git')
parser.add_argument('--stage', type=Path, help='Checked out Gitee master')
args = parser.parse_args()
public = Ed25519PublicKey.from_public_bytes(decode(KEY))
feed = read_signed(Path('.'))
packages = {}
for plugin in feed['extensions']:
    for release in plugin['versions']:
        name = release['url'].removeprefix(SOURCE)
        if not re.fullmatch(r'[a-zA-Z0-9_.-]+\.rosex', name):
            raise ValueError('Unexpected package URL')
        package = Path('packages') / name
        data = package.read_bytes()
        if len(data) != release['size'] or hashlib.sha256(data).hexdigest() != release['sha256']:
            raise ValueError('Invalid package: ' + name)
        release['url'] = DEST + name
        packages[name] = package

mirror = Path('.gitee')
if args.sign:
    private = Ed25519PrivateKey.from_private_bytes(decode(args.sign.read_text()))
    data = (json.dumps(feed, ensure_ascii=False, indent=2) + '\n').encode()
    signature = private.sign(data)
    public.verify(signature, data)
    mirror.mkdir(exist_ok=True)
    (mirror / 'index.json').write_bytes(data)
    (mirror / 'index.json.sig').write_bytes(base64.urlsafe_b64encode(signature).rstrip(b'=') + b'\n')
if read_signed(mirror) != feed:
    raise ValueError('Re-sign the Gitee feed before publishing')
if args.stage:
    dst = args.stage.resolve()
    if not (dst / '.git').is_dir() or dst == Path.cwd():
        raise ValueError('Expected a separate checkout')
    previous = read_signed(dst, allow_previous=True)
    if previous['updatedAt'] > feed['updatedAt']:
        raise ValueError('Refusing to roll back a newer feed')
    for path in [dst / 'packages', dst / 'index.json', dst / 'index.json.sig', dst / 'README.md',
                 dst / 'README.en.md', dst / '.gitattributes', *[dst / p for p in packages.values()]]:
        if path.is_symlink():
            raise ValueError('Unexpected symbolic link: ' + str(path))
    (dst / 'packages').mkdir(exist_ok=True)
    for package in packages.values():
        target = dst / package
        if target.exists() and target.read_bytes() != package.read_bytes():
            raise ValueError('Version already published with different bytes: ' + str(target))
        shutil.copyfile(package, target)
    for name in ('index.json', 'index.json.sig'):
        shutil.copyfile(mirror / name, dst / name)
    for name in ('README.md', 'README.en.md', '.gitattributes'):
        shutil.copyfile(name, dst / name)
print('Verified both signed feeds and', len(packages), 'packages')
