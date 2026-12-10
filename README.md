# Cross Tantei Monogatari · English translation

Play the two-disc Japanese PlayStation detective adventure in English. The translation covers the seven chapters, including dialogue, investigation menus, character profiles and text-entry deductions. Selected maps and clues have English lettering or captions. The opening and ending credits are presented in English, and the original Japanese voice recordings accompany the translated text.

## Screenshots

<p>
  <a href="https://raw.githubusercontent.com/SullenSpud/cross-tantei-monogatari-english/main/images/screenshots/1.png"><img src="https://raw.githubusercontent.com/SullenSpud/cross-tantei-monogatari-english/main/images/screenshots/previews/1.jpg" width="48%" alt="Ken asks when Mirei's photo shoot will finish."></a>
  <a href="https://raw.githubusercontent.com/SullenSpud/cross-tantei-monogatari-english/main/images/screenshots/2.png"><img src="https://raw.githubusercontent.com/SullenSpud/cross-tantei-monogatari-english/main/images/screenshots/previews/2.jpg" width="48%" alt="Tomoko holds up her shopping bags for Ken."></a>
</p>

<details>
<summary>View 10 more screenshots</summary>

<p>
  <a href="https://raw.githubusercontent.com/SullenSpud/cross-tantei-monogatari-english/main/images/screenshots/3.png"><img src="https://raw.githubusercontent.com/SullenSpud/cross-tantei-monogatari-english/main/images/screenshots/previews/3.jpg" width="48%" alt="Ken reacts to a young man on a wooded path."></a>
  <a href="https://raw.githubusercontent.com/SullenSpud/cross-tantei-monogatari-english/main/images/screenshots/4_a.png"><img src="https://raw.githubusercontent.com/SullenSpud/cross-tantei-monogatari-english/main/images/screenshots/previews/4_a.jpg" width="48%" alt="A student explains the school rules at the gate."></a>
</p>

<p>
  <a href="https://raw.githubusercontent.com/SullenSpud/cross-tantei-monogatari-english/main/images/screenshots/4_b.png"><img src="https://raw.githubusercontent.com/SullenSpud/cross-tantei-monogatari-english/main/images/screenshots/previews/4_b.jpg" width="48%" alt="Tomoko asks her sister to skip the coffee."></a>
  <a href="https://raw.githubusercontent.com/SullenSpud/cross-tantei-monogatari-english/main/images/screenshots/5.png"><img src="https://raw.githubusercontent.com/SullenSpud/cross-tantei-monogatari-english/main/images/screenshots/previews/5.jpg" width="48%" alt="An English letter selector lets the player enter the culprit's name."></a>
</p>

<p>
  <a href="https://raw.githubusercontent.com/SullenSpud/cross-tantei-monogatari-english/main/images/screenshots/6.png"><img src="https://raw.githubusercontent.com/SullenSpud/cross-tantei-monogatari-english/main/images/screenshots/previews/6.jpg" width="48%" alt="Two women discuss the guests they usually get."></a>
  <a href="https://raw.githubusercontent.com/SullenSpud/cross-tantei-monogatari-english/main/images/screenshots/7.png"><img src="https://raw.githubusercontent.com/SullenSpud/cross-tantei-monogatari-english/main/images/screenshots/previews/7.jpg" width="48%" alt="Two men by the water discuss a reporter's pursuit of a scoop."></a>
</p>

<p>
  <a href="https://raw.githubusercontent.com/SullenSpud/cross-tantei-monogatari-english/main/images/screenshots/8.png"><img src="https://raw.githubusercontent.com/SullenSpud/cross-tantei-monogatari-english/main/images/screenshots/previews/8.jpg" width="48%" alt="Miki asks what a detective's job is."></a>
  <a href="https://raw.githubusercontent.com/SullenSpud/cross-tantei-monogatari-english/main/images/screenshots/9.png"><img src="https://raw.githubusercontent.com/SullenSpud/cross-tantei-monogatari-english/main/images/screenshots/previews/9.jpg" width="48%" alt="Ken reacts to a driver's license photo."></a>
</p>

<p>
  <a href="https://raw.githubusercontent.com/SullenSpud/cross-tantei-monogatari-english/main/images/screenshots/10.png"><img src="https://raw.githubusercontent.com/SullenSpud/cross-tantei-monogatari-english/main/images/screenshots/previews/10.jpg" width="48%" alt="A man in a red cap demands to hear what Ken just said."></a>
  <a href="https://raw.githubusercontent.com/SullenSpud/cross-tantei-monogatari-english/main/images/screenshots/11.png"><img src="https://raw.githubusercontent.com/SullenSpud/cross-tantei-monogatari-english/main/images/screenshots/previews/11.jpg" width="48%" alt="Ken grimaces at the taste of a vending-machine drink."></a>
</p>

</details>

## What you need

Download the **English patch ZIP** attached to this project's GitHub release and extract it to an empty folder. GitHub's automatic source-code download contains the repository files. The two `.xdelta` files are in the attached patch ZIP.

Use your own dumps of the original Japanese PlayStation two-disc edition. Each disc has one BIN and one CUE, with a single `MODE2/2352` data track starting at `INDEX 01 00:00:00`. The patch input is the raw BIN. A CHD must first be exported to a matching raw BIN/CUE. The separate *Zenpen* and *Kouhen* releases and the Saturn edition use different images.

| Japanese disc | Product number | BIN bytes | SHA-256 |
| --- | --- | ---: | --- |
| Disc 1 | SLPM-86280 | 450,064,608 | `ff4ed88e3f26c6170f415ef4fb1564422120f1f2340a5a70215a35b8e80ebd33` |
| Disc 2 | SLPM-86281 | 600,632,592 | `3e1a5b81be968ac88153d5e5f844ee5a52e134dfe364847d61daf33ef5bb163c` |

The PlayStation Redump DAT also lists SLPM-86280-0 and SLPM-86281-1 with the same respective track sizes and hashes. Identify your copies by their bytes. [Redump DAT entries](https://github.com/libretro/libretro-database/blob/master/metadat/redump/Sony%20-%20PlayStation.dat#L12855-L12877)

## Apply both patches

1. Put a **copy** of each clean Japanese BIN in the extracted folder. Keep your original dumps elsewhere. The names used in the commands below are also listed in `SHA256SUMS.txt`.
2. Check each copy's SHA-256 against the table. On Windows, open PowerShell in that folder and run `Get-FileHash -Algorithm SHA256 *.bin`. On macOS use `shasum -a 256 *.bin`. On Linux use `sha256sum *.bin`. Stop if a value differs.
3. Open your XDelta patching application in **Apply/Decode** mode. Choose the patch, the original BIN as the source, and a **new output file** in the extracted folder. Repeat for the second disc. Use these output names exactly, including the extension.

| Patch file | Source copy | New output file |
| --- | --- | --- |
| `Disc1-English.xdelta` | `Cross Tantei Monogatari (Japan) (Disc 1).bin` | `Disc1-English.bin` |
| `Disc2-English.xdelta` | `Cross Tantei Monogatari (Japan) (Disc 2).bin` | `Disc2-English.bin` |

If you use the command line, install XDelta3 and make the `xdelta3` command available. Run these commands in the extracted folder. [XDelta3 downloads](https://github.com/jmacd/xdelta/releases)

```text
xdelta3 -d -s "Cross Tantei Monogatari (Japan) (Disc 1).bin" Disc1-English.xdelta Disc1-English.bin
xdelta3 -d -s "Cross Tantei Monogatari (Japan) (Disc 2).bin" Disc2-English.xdelta Disc2-English.bin
```

4. Hash the two new BINs with the same command as in step 2. Compare the values for `Disc1-English.bin` and `Disc2-English.bin` with [SHA256SUMS.txt](SHA256SUMS.txt). If the patcher reports a checksum error, check the source hash and disc number before trying again. Every version of this translation takes the clean Japanese BIN as its input.
5. Keep these five files together for play. The playlist opens the CUE sheets in disc order, and each CUE points to its matching English BIN.

```text
Cross-Tantei-English.m3u
Disc1-English.cue
Disc1-English.bin
Disc2-English.cue
Disc2-English.bin
```

## Play in DuckStation

In desktop DuckStation, choose **System → Start File** and open `Cross-Tantei-English.m3u`. Play from Disc 1. When the game asks for the next disc, keep the session running, choose **System → Change Disc**, then select Disc 2 in the playlist. Some versions show the disc entries under **From Playlist**. If only a file browser is available, choose `Disc2-English.cue`. Return to the game and confirm its prompt if needed. Use the same M3U the next time you start the game. [DuckStation](https://github.com/stenzek/duckstation)

## Game controls

Use the D-pad to move the cursor, **Circle** to confirm, and **Cross (×)** to cancel. Press **L2** to reread earlier dialogue, **Triangle** to view character profiles, or **Square** to open the floor plan.

[![English translation of manual page 4, showing the PlayStation controller and its button functions.](images/controls-en.png)](images/controls-en.png)

[Open the controls page at full size](images/controls-en.png). You can also open `images/controls-en.png` directly from the extracted ZIP.

## Chapter 1 fax puzzle hints

The Chapter 1 fax deductions are unique in how much they rely on knowledge of Japanese landmarks, place names, and wordplay, so the translation keeps the original clues to preserve the detectives’ line of reasoning. If that background is unfamiliar, open the offline [Chapter 1 Fax Hint Guide](cross-tantei-fax-hints.html) in your browser and reveal one hint at a time until you have enough to make the deduction yourself.

## Report a problem

Open an issue in this project's GitHub **Issues** tab. Include the translation version, disc, chapter or route, emulator and version, and the steps from the last in-game save. Describe what you expected and what appeared. For patching errors, include the input SHA-256, patch filename and exact error message. Mark story spoilers and crop personal details from screenshots. Game images and BIOS files should stay off the issue tracker.

See [known issues](KNOWN-ISSUES.md), [credits](CREDITS.md) and the [changelog](CHANGELOG.md).

Enjoyed playing *Cross Tantei Monogatari* in English? [Buy SullenSpud a coffee ☕](https://ko-fi.com/sullenspud)

## Unofficial fan translation

This is an independent fan translation, unaffiliated with WorkJam, Sony or the game's rights holders. The original game, characters, recordings and artwork belong to their respective owners. The distributed patches require separately obtained original discs.
