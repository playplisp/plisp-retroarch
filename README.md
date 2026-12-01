# p'lisp for RetroArch

p'lisp is a small Clojure that runs games on a pocket calculator. This core runs p'lisp apps and games in
RetroArch, so a game made in the workbench at https://playplisp.com plays on your handheld.

**This repo holds test builds only.** They are early: the games play and make sound, but nothing saves yet.
The source lives with the rest of p'lisp and goes public with the first real release.

## Download

Get the zip for your device (test build 0.0.1, 2026-12-01):

| Zip | For |
|---|---|
| [plisp-libretro-linux-x86_64-tb19.zip](https://github.com/playplisp/plisp-retroarch/raw/main/builds/plisp-libretro-linux-x86_64-tb19.zip) | Steam Deck (the Flatpak RetroArch) and Linux PCs |
| [plisp-libretro-linux-aarch64-tb19.zip](https://github.com/playplisp/plisp-retroarch/raw/main/builds/plisp-libretro-linux-aarch64-tb19.zip) | 64-bit Linux handhelds: muOS, Knulli, ROCKNIX, ArkOS |

Both need glibc 2.28 or newer. Builds for Mac, Windows, Android and 32-bit handhelds come later.

## Install

1. Copy `plisp_libretro.so` into RetroArch's `cores` folder.
2. Copy `plisp_libretro.info` into RetroArch's `info` folder. The core works without it, with a plainer name.
3. Copy `slipstream.plapp` anywhere on your SD card, for example `roms/plisp/`.

On a Steam Deck, the Steam version of RetroArch only takes cores from Steam, so use the Flatpak version from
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
