"""Build and independently verify two-disc, original-to-English XDelta3 releases."""
import argparse
import filecmp
import hashlib
import json
import os
from pathlib import Path
import re
import shlex
import shutil
import subprocess
import tempfile
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo

ROOT = Path(__file__).resolve().parents[1]
MANUAL = "images/controls-en.png"
DOCS = ("README.md", "CREDITS.md", "CHANGELOG.md", "KNOWN-ISSUES.md", "cross-tantei-fax-hints.html", MANUAL)
PLAYLIST = "Cross-Tantei-English.m3u"
CHECKSUMS = "SHA256SUMS.txt"
# Original Japanese PlayStation tracks, independent of release version.
ORIGINALS = (
    ("SLPM-86280", 450064608, "aa0ff96886d0d8ecf264534b9b8ec3a8a9488cc0",
     "ff4ed88e3f26c6170f415ef4fb1564422120f1f2340a5a70215a35b8e80ebd33"),
    ("SLPM-86281", 600632592, "e936ba62f22da3c895f70477c39f51f2cbd59bb4",
     "3e1a5b81be968ac88153d5e5f844ee5a52e134dfe364847d61daf33ef5bb163c"),
)
LAYOUT = ["TRACK 01 MODE2/2352", "INDEX 01 00:00:00"]
DECODE_HEADER = b"\xd6\xc3\xc4\x00\x00"  # VCDIFF v0, no extensions or filenames.


def require(condition, message):
    if not condition:
        raise ValueError(message)


def digest(path, algorithm="sha256"):
    with path.open("rb") as stream:
        return hashlib.file_digest(stream, algorithm).hexdigest()


def source_name(number):
    return f"Cross Tantei Monogatari (Japan) (Disc {number}).bin"


def english(number, extension):
    return f"Disc{number}-English.{extension}"


def track(cue):
    lines = [line.strip() for line in cue.read_text(encoding="utf-8-sig").splitlines()
             if line.strip()]
    match = re.fullmatch(r'FILE "([^"/\\:]+\.bin)" BINARY', lines[0], re.I) if lines else None
    require(match and lines[1:] == LAYOUT, f"Unsupported track layout in {cue.name}")
    return cue.with_name(match.group(1))


def executable(name):
    path = shutil.which(str(name))
    require(path, f"Cannot find {name}")
    return str(Path(path).resolve())


def run(tool, args, cwd=None, capture=False):
    env = os.environ.copy()
    env.pop("XDELTA", None)
    return subprocess.run([tool, *args], cwd=cwd, env=env, check=True,
                          capture_output=capture, text=True)


def version(tool):
    result = run(tool, ["-V"], capture=True)
    found = re.search(r"Xdelta version ([\d.]+)", result.stdout + result.stderr, re.I)
    require(found, "Cannot identify XDelta3 version")
    return found.group(1)


def inspect_inputs(args):
    sources = [track(p) for p in args.originals]
    targets = [track(p) for p in args.targets]
    for n, (source, target, identity, expected) in enumerate(
            zip(sources, targets, ORIGINALS, args.hashes, strict=True), 1):
        _, size, sha1, sha256 = identity
        require(source.stat().st_size == size and digest(source) == sha256
                and digest(source, "sha1") == sha1, f"Disc {n} Japanese source mismatch")
        require(target.stat().st_size % 2352 == 0 and digest(target) == expected,
                f"Disc {n} approved target mismatch")
    return sources, targets


def cue_text(number):
    return f'FILE "{english(number, "bin")}" BINARY\n  {LAYOUT[0]}\n    {LAYOUT[1]}\n'


def checksum_text(folder, targets):
    lines = []
    for n in (1, 2):
        patch = english(n, "xdelta")
        lines.extend([f"{ORIGINALS[n-1][3]}  {source_name(n)}",
                      f"{targets[n-1]}  {english(n, 'bin')}",
                      f"{digest(folder / patch)}  {patch}"])
    return "\n".join(lines) + "\n"


def members():
    names = [*DOCS, PLAYLIST, CHECKSUMS]
    for n in (1, 2):
        names.extend([english(n, "xdelta"), english(n, "cue")])
    return sorted(names)


def doc_bytes(name):
    if name == MANUAL:
        return (ROOT / name).read_bytes()
    return (ROOT / name).read_text(encoding="utf-8").encode("utf-8")


def inspect_member(path):
    data = path.read_bytes()
    if path.suffix == ".xdelta":
        require(data.startswith(DECODE_HEADER), f"Unexpected patch header in {path.name}")
    elif path.suffix == ".png":
        require(data.startswith(b"\x89PNG\r\n\x1a\n"), f"Invalid PNG header in {path.name}")
    else:
        data.decode("utf-8")
    lowered = data.lower()
    for marker in (b":\\users\\", b":/users/", b"/home/", b"/users/", b"onedrive\\",
                   b"\\documents\\codex\\", b"/documents/codex/"):
        require(marker not in lowered, f"Local path or private marker in {path.name}")


def build(args, folder, archive, sources, targets):
    for name in DOCS:
        (folder / name).parent.mkdir(parents=True, exist_ok=True)
        (folder / name).write_bytes(doc_bytes(name))
    for n, (source, target) in enumerate(zip(sources, targets), 1):
        patch = folder / english(n, "xdelta")
        run(args.encoder, ["-e", "-a", "-A", "-S", "none", "-D", "-s", source, target, patch])
        (folder / english(n, "cue")).write_bytes(cue_text(n).encode("ascii"))
    (folder / PLAYLIST).write_bytes(b"Disc1-English.cue\nDisc2-English.cue\n")
    (folder / CHECKSUMS).write_bytes(checksum_text(folder, args.hashes).encode("ascii"))
    with ZipFile(archive, "x") as output:
        for name in members():
            inspect_member(folder / name)
            info = ZipInfo(name, (2000, 1, 1, 0, 0, 0))
            info.create_system = 3
            info.external_attr = 0o100644 << 16
            output.writestr(info, (folder / name).read_bytes(), compress_type=ZIP_DEFLATED,
                            compresslevel=9)


def verify(args, archive, folder, sources, targets):
    with ZipFile(archive) as package:
        require(sorted(package.namelist()) == members(), "ZIP inventory mismatch")
        require(not package.comment and all(not (i.comment or i.extra) for i in package.infolist()),
                "Unexpected ZIP metadata")
        require(package.testzip() is None, "ZIP CRC failure")
        package.extractall(folder)
    payload = {}
    for name in members():
        path = folder / name
        inspect_member(path)
        payload[name] = {"bytes": path.stat().st_size, "sha256": digest(path)}
    for name in DOCS:
        require((folder / name).read_bytes() == doc_bytes(name), f"Unexpected {name}")
    require((folder / CHECKSUMS).read_text() == checksum_text(folder, args.hashes),
            "Published checksum list mismatch")
    cues = (folder / PLAYLIST).read_text().splitlines()
    require(cues == [english(n, "cue") for n in (1, 2)], "Playlist order or path mismatch")
    commands = [shlex.split(line) for line in (folder / "README.md").read_text(
        encoding="utf-8").splitlines() if line.startswith("xdelta3 -d ")]
    require(len(commands) == 2, "README must give one decode command per disc")
    decoders = {tool: version(tool) for tool in dict.fromkeys([args.encoder, *args.decoder])}
    results = []
    for n, (source, target, command, cue) in enumerate(zip(sources, targets, commands, cues), 1):
        expected = ["xdelta3", "-d", "-s", source_name(n), english(n, "xdelta"), english(n, "bin")]
        require(command == expected, f"Disc {n} instructions mismatch")
        clean = folder / source_name(n)
        shutil.copyfile(source, clean)
        require(digest(clean) == ORIGINALS[n-1][3], f"Disc {n} source copy mismatch")
        decoded = track(folder / cue)
        require(decoded.name == command[-1], f"Disc {n} CUE path mismatch")
        for tool in decoders:
            run(tool, command[1:], cwd=folder)
            actual = digest(decoded)
            require(actual == args.hashes[n-1] and filecmp.cmp(decoded, target, shallow=False),
                    f"Disc {n} reconstructed bytes differ")
            decoded.unlink()
        results.append({"disc": n, "serial": ORIGINALS[n-1][0], "original_bytes": clean.stat().st_size,
                        "original_sha1": ORIGINALS[n-1][2], "original_sha256": digest(clean),
                        "patched_bytes": target.stat().st_size, "approved_sha256": args.hashes[n-1],
                        "decoded_sha256": actual, "byte_comparison": "identical",
                        "track": LAYOUT, "cue": cue, "bin": decoded.name})
        clean.unlink()
    return {"release": args.release, "result": "PASS", "zip": archive.name,
            "zip_bytes": archive.stat().st_size, "zip_sha256": digest(archive),
            "decoders_tested": list(decoders.values()), "playlist": cues, "discs": results,
            "verified": ["exact ZIP inventory and CRC", "extracted documentation and checksum list",
                         "README decode commands on separate clean source copies",
                         "M3U order and relative CUE/BIN paths", "full byte comparison and SHA-256"],
            "members": payload}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--release", required=True, help="Version, for example 1.0")
    parser.add_argument("--originals", nargs=2, required=True, type=Path, metavar=("D1_CUE", "D2_CUE"))
    parser.add_argument("--targets", nargs=2, required=True, type=Path, metavar=("D1_CUE", "D2_CUE"))
    parser.add_argument("--xdelta", default="xdelta3", help="XDelta3 3.2.2 encoder/decoder")
    parser.add_argument("--decoder", action="append", default=[], help="Additional decoder executable")
    action = parser.add_mutually_exclusive_group(required=True)
    action.add_argument("--output", type=Path, help="New release directory, created only on success")
    action.add_argument("--verify", type=Path, help="Verify an existing ZIP and print its JSON report")
    args = parser.parse_args()
    require(re.fullmatch(r"\d+\.\d+(?:\.\d+)?", args.release), "Invalid release version")
    manifest = json.loads((ROOT / "releases" / f"v{args.release}.json").read_text())
    args.hashes = manifest["target_sha256"]
    require(manifest["version"] == args.release and len(args.hashes) == 2 and
            all(re.fullmatch("[0-9a-f]{64}", h) for h in args.hashes), "Invalid target manifest")
    args.encoder = executable(args.xdelta)
    args.decoder = [executable(name) for name in args.decoder]
    sources, targets = inspect_inputs(args)
    basename = f"Cross-Tantei-Monogatari-English-v{args.release}"
    if args.verify:
        with tempfile.TemporaryDirectory() as scratch:
            report = verify(args, args.verify, Path(scratch), sources, targets)
            print(json.dumps(report, indent=2))
        return
    dest = args.output.resolve()
    require(not dest.exists(), "Output already exists. Choose a fresh release directory.")
    dest.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(dir=dest.parent) as scratch:
        tmp = Path(scratch)
        payload, deliver = tmp / "payload", tmp / "delivery"
        payload.mkdir()
        deliver.mkdir()
        archive = deliver / (basename + ".zip")
        build(args, payload, archive, sources, targets)
        report = verify(args, archive, tmp / "extracted", sources, targets)
        report["encoder"] = version(args.encoder)
        (deliver / (basename + "-verification.json")).write_text(
            json.dumps(report, indent=2) + "\n", encoding="utf-8")
        shutil.copyfile(payload / CHECKSUMS, deliver / CHECKSUMS)
        deliver.rename(dest)
    print(f"Verified {basename}.zip  SHA-256 {report['zip_sha256']}")


if __name__ == "__main__":
    main()
