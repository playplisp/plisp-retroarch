# p'lisp for RetroArch

p'lisp is a small Clojure that runs games on a pocket calculator. This core runs p'lisp apps and games in
RetroArch, so a game made in the workbench at https://playplisp.com plays on your handheld.

**This repo holds test builds only.** They are early: the games play and make sound, but nothing saves yet.
The source lives with the rest of p'lisp and goes public with the first real release.

To hear about new builds and the pocket calculator, [get updates by email](https://playplisp.com/hardware).

## Download

Get the zip for your device (test build 0.0.2, 2026-12-01):

| Zip | For |
|---|---|
| [plisp-libretro-macos-tb19.zip](https://github.com/playplisp/plisp-retroarch/raw/main/builds/plisp-libretro-macos-tb19.zip) | Mac with macOS 11 or newer, Apple silicon and Intel |
| [plisp-libretro-windows-x86_64-tb19.zip](https://github.com/playplisp/plisp-retroarch/raw/main/builds/plisp-libretro-windows-x86_64-tb19.zip) | Windows 10 or 11, 64-bit |
| [plisp-libretro-linux-x86_64-tb19.zip](https://github.com/playplisp/plisp-retroarch/raw/main/builds/plisp-libretro-linux-x86_64-tb19.zip) | Steam Deck (the Flatpak RetroArch) and Linux PCs |
| [plisp-libretro-linux-aarch64-tb19.zip](https://github.com/playplisp/plisp-retroarch/raw/main/builds/plisp-libretro-linux-aarch64-tb19.zip) | 64-bit Linux handhelds: muOS, Knulli, ROCKNIX, ArkOS |

The Linux builds need glibc 2.28 or newer. Builds for Android and 32-bit handhelds come later.

## Install

Each zip holds the core, `plisp_libretro.info`, the game `slipstream.plapp` and a README.

1. Copy the core (`plisp_libretro.dylib`, `.dll` or `.so`) into RetroArch's `cores` folder. RetroArch shows
   where that is under Settings, Directory.
2. Copy `plisp_libretro.info` into RetroArch's `info` folder. The core works without it, with a plainer name.
3. Copy `slipstream.plapp` anywhere you like, for example `roms/plisp/` on an SD card.

**On a Mac,** macOS quarantines downloaded files and RetroArch then can't load the core. Clear the flag once
in Terminal:

```
xattr -d com.apple.quarantine ~/Library/Application\ Support/RetroArch/cores/plisp_libretro.dylib
```

**On Windows,** SmartScreen or an antivirus may warn about the file, because test builds are not signed yet.

**On a Steam Deck,** the Steam version of RetroArch only takes cores from Steam, so use the Flatpak version from
Discover for now.

## Play

- **A game:** Load Content, pick `slipstream.plapp`, then pick the p'lisp core.
- **The whole calculator:** Load Core, pick p'lisp, then Start Core. The menu has the built-in games, the
  Calculator and the REPL.

| Button | Calculator key |
|---|---|
| D-pad | 8, 2, 4, 6 |
| A | = |
| B | Wheel click |
| L, R | Turn the wheel |
| L2, R2 | Turn the left wheel |
| Y, X | SPC, DEL |
| Start | C (back) |
| Select | SHIFT |

Turn on Settings, Video, Scaling, Integer Scale for sharp pixels.

## Tell us what broke

Reply to the Mastodon post, or write to hello@playplisp.com, with your device, its system, and what you
saw. A photo of the screen helps.

## Licence

MIT OR Apache-2.0.

## Support p'lisp

If p'lisp is useful to you, you can support it on Ko-fi: https://ko-fi.com/playplisp
