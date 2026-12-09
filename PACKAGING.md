# Packaging and publishing

## Build a release locally

Use Python 3.11 or newer and XDelta3 3.2.2. Allow about 2 GB of temporary space in addition to the four input images. The script reads each BIN through its CUE, checks the two fixed Japanese source identities and checks both English images against the version manifest. It runs offline.

1. Obtain the two approved target SHA-256 values from the release decision. For a new version, copy `releases/v1.0.json` to the new version name, update its version and enter the two approved hashes in disc order. Keep the original Japanese source identities in the packager for every version.
2. Update the README, credits, known issues and changelog where needed. Draft `releases/vVERSION.md`. Keep the patch and playback filenames stable.
3. From the public repository, run the following command on one line. Substitute the paths to the four CUEs on your machine. Each CUE must name its adjacent single-track BIN. Choose a new output directory **outside the repository**. Give `--xdelta` the path to XDelta3 if it is outside your PATH. Add `--decoder` with a second XDelta3 executable to test it as well.

```text
python tools/package_release.py --release 1.0 --originals "Japanese/Disc 1/original.cue" "Japanese/Disc 2/original.cue" --targets "English/Disc 1/approved.cue" "English/Disc 2/approved.cue" --output "../release-v1.0"
```

The encoder omits the embedded filename header, secondary compression and whole-file armor to support older XDelta3 decoders. Standard window checksums remain enabled. The output directory appears after verification succeeds. It contains the release ZIP, a JSON verification report and a copy of the checksum list. Copy `SHA256SUMS.txt` from that directory to the repository root for the corresponding tag.

To recheck an existing archive, replace `--output` and its directory with `--verify` and the ZIP path. Keep the same release, input CUEs and any extra decoder option. The command extracts the archive to a new temporary directory, hashes the clean sources, runs the two decode commands from the enclosed README, compares every output byte to the approved target and prints a fresh JSON report.

## Publish after approval

1. Review the release notes, player documentation and verification report. Check the staged file list with `git diff --cached --name-only`. Keep game images, patcher binaries, artwork sources, saves and private project files outside the public repository. Keep the generated patch ZIP in **Release assets**.
2. Configure your chosen public Git identity and GitHub-provided private/noreply email before committing. Create the first commit in this dedicated repository, or commit the updated release files there for a later version. Create and push the version tag (for example `v1.0`) with the release commit when authorized.
3. On GitHub, create a release from that tag. Paste the matching text from `releases/v1.0.md`, attach the generated ZIP and its `-verification.json` report, and check the filenames and digest. Save as a draft for review, then publish when approved.
