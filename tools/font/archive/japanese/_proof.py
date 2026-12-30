"""Shared command-line handling for historical Japanese proof sheets."""

import argparse
import hashlib
from pathlib import Path
import subprocess
import tempfile

TOOLS_DIR = Path(__file__).resolve().parents[2]
ROOT = TOOLS_DIR.parents[1]
TTF = "assets/fonts/quanfangwei-supplement/QuanFangweiSupplementScript-Regular.ttf"

# The rejected PR snapshot and the accepted release both identify as 1.024.
# Pin the full commit and TTF SHA-256, including for locally supplied copies.
FONTS = {
    "1.008": (
        "1c76e60c450ef2fbf72ee5ddee98012e322e0fb6",
        "61eb1acb9c721ba75e87f22e787ee68fc6e296060108229c90793352976235ba",
    ),
    "1.011": (
        "867a8e3bc9de15e13dc585f92cc1889da07d8043",
        "26da3bb66d961f29277492308f3bced5d9c39bc81ddda29303624eaae6be2a2d",
    ),
    "1.013": (
        "2d929fae6fec887f110ffdd5ecbbe2feada82676",
        "80f06807181c32b32b0e99c99f03f3f2d7ea6c90efff1115cce4da6b09983e49",
    ),
    "1.014": (
        "364f28c8ccab908878a335c11b55e5914dad1101",
        "ee00dcb5d3d749577c24794877970a57f9b1c91313c631cab4792e14d5db23cc",
    ),
    "1.015": (
        "448f43befc8bf89878a94495c3bbbf433dfd06f1",
        "8c4671d6b5684e233b1a1688de353c3ad073a859200b112c02f674ef3c08ecb8",
    ),
    "1.016": (
        "5efd83cc16f2d6e938c4ec3300f273179a378801",
        "221a86e2c73e580820e3d454d3fd7d11b35a4bbbfa4f9de89b117f9713811e49",
    ),
    "1.017": (
        "69ca00a8cff32adfb08688d50366460b7f7d1f04",
        "0098cca14490f90b30c9af21c8bc1d666e5cf7099957c10ee3d0e42c2eb6d6a3",
    ),
    "1.018": (
        "a30dd5723010fd8d6d7701d15d0a394b87dda74f",
        "232b5eb2b5107f365395bd446f4c7b559067b09f0b9a21101511a152547f902b",
    ),
    "1.020": (
        "8d772033ac4bb00a743eb8c2c44f3148d46ee527",
        "c0536793af5a2abe1acc9d8700a90eab0cf8b35e0d996ce84cadfdee597ae07a",
    ),
    "1.021": (
        "0fd8caa29822ccd879306875df197861837f2f75",
        "6457f7525c6c94efe30bbf90a4b1c794c69dbbfcd3d815cdc9195241c126abe9",
    ),
    "1.022": (
        "ded500e49afbdf68ed5b6c3ef4a1a3285e87912d",
        "9c4f575c97489e42a165d9d9bff4ab358f025f3fb569b9061191f86c56092bf0",
    ),
    "1.023": (
        "cd460983518c3af1da920e6250ef67e198f23eb4",
        "c4dd0ff64478fb7bb719d6ca38766545359e11b12dd0bcc8b95967244255898b",
    ),
    "1.024-pr": (
        "a2a57059a4c1d9b9d8cbd15c5b6fe5003e58e1f8",
        "704e018a8a70ef0dab6f77ad371351fbce880bb2d83ebb89d7ba8cff26a7db42",
    ),
    "1.024": (
        "d89ee8b2b5f4c858e5dade853972194892037f93",
        "c32cea769cd285be642b3358a54049ef7f11449de06e3773d3ade4d5cf9548b6",
    ),
}


def font_path(version, supplied, scratch):
    commit, digest = FONTS[version]
    if supplied is None:
        try:
            raw = subprocess.check_output(
                ["git", "show", f"{commit}:{TTF}"], cwd=ROOT, stderr=subprocess.PIPE
            )
        except subprocess.CalledProcessError as error:
            raise SystemExit(
                f"Cannot read {version} ({commit}) from Git. Fetch the full history "
                f"or supply the matching TTF.\n{error.stderr.decode(errors='replace')}"
            ) from error
    else:
        if not supplied.is_file():
            raise SystemExit(f"Missing local TTF for {version}: {supplied}")
        raw = supplied.read_bytes()
    if hashlib.sha256(raw).hexdigest() != digest:
        raise SystemExit(f"Wrong TTF for {version} ({commit}). Expected SHA-256 {digest}")
    path = scratch / f"{version}.ttf"
    path.write_bytes(raw)
    return path


def run(render, *, after, before=None, filename=None):
    """Keep historical font inputs temporary and proof outputs outside the archive."""
    parser = argparse.ArgumentParser(description=f"Historical proof for {after}")
    if before:
        parser.add_argument("--before-font", "--baseline-font", type=Path,
                            help=f"local copy of {before} instead of Git")
    parser.add_argument("--after-font", type=Path, help=f"local copy of {after} instead of Git")
    location = parser.add_mutually_exclusive_group()
    location.add_argument("--output-dir", type=Path, help="default: a new temporary directory")
    if filename:
        location.add_argument("--output", type=Path, help="explicit output image path")
    args = parser.parse_args()

    with tempfile.TemporaryDirectory(prefix="qfw-inputs-") as workspace:
        scratch = Path(workspace)
        if before:
            args.before_font = font_path(before, args.before_font, scratch)
            print(f"Before {before} ({FONTS[before][0]})")
        args.after_font = font_path(after, args.after_font, scratch)
        print(f"Rendering {after} ({FONTS[after][0]})")
        if filename and args.output:
            args.output_dir = args.output.parent
        else:
            if args.output_dir is None:
                args.output_dir = Path(tempfile.mkdtemp(prefix="qfw-proofs-"))
            if filename:
                args.output = args.output_dir / filename
        args.output_dir.mkdir(parents=True, exist_ok=True)
        result = render(args)
        print(f"Output: {args.output if filename else args.output_dir}")
        return result
