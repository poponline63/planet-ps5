![Planet PS5 logo](gui/res/planet-logo.png)

# Planet PS5

Planet PS5 (formerly chiaki-planet) is a reskinned fork of chiaki-ng by streetpea, AGPL-3.0, with credit to upstream chiaki/chiaki-ng authors.

- Upstream: [chiaki-ng](https://github.com/streetpea/chiaki-ng) by streetpea and contributors, based on [Chiaki](https://git.sr.ht/~thestr4ng3r/chiaki) by Florian Markl and contributors.
- License: GNU AGPL-3.0, same as upstream (see [COPYING](COPYING) and [LICENSES](LICENSES)). Full source for every build is in this repository: https://github.com/poponline63/planet-ps5
- What is different: a black and white monospace theme (Cascadia Mono, Consolas fallback), an ASCII planet icon and logo, a lightly animated ASCII planet on the console screen, and smoother defaults for 1080p/60fps on Windows laptops (D3D11VA hardware decode, 18000 kbps auto bitrate for local 1080p). Saved settings always win over these defaults.
- v1.1 adds two upstream chiaki-ng changes not yet merged there: a Jitter Buffer setting (Settings > Audio/Wifi, default 16 ms, raise it on jittery Wi-Fi; upstream PR #936) and keeping Windows awake while you play with only a controller (upstream PR #940).
- v1.2 ports upstream PR #937 (fixes for packet loss at high bitrate, Takion/FFmpeg stalls and Windows Vulkan swapchain freezes; decoding moves to a worker thread) and adds a stats overlay. The video reorder queue now starts at 1024 entries; the Jitter Buffer setting still sets how long to wait for late packets.
- Stats overlay: a small black panel in the top left of the stream showing FPS (decoded), bitrate, packet loss and latency (round trip measured at connect). Turn it on with Settings > Audio/Wifi > "Stats overlay (F3)", press F3 in the stream window, or use the "Stats" button in the stream menu (Ctrl+O). It is off by default and the choice is saved.
- v1.3 renames the app to Planet PS5 (window title, in-app name, About page and Windows file details). The exe is still `chiaki.exe`.
- Settings and pairing are shared with chiaki-ng (same `HKCU\Software\Chiaki` location), so registered consoles carry over.
- Recommended laptop Wi-Fi settings: [docs/PLANET-RECOMMENDED-SETTINGS.md](docs/PLANET-RECOMMENDED-SETTINGS.md)
- Build: GitHub Actions workflow `.github/workflows/build-planet-windows.yml` produces a portable Windows x64 zip named `planet-ps5-v<version>-win_x64-portable.zip`.

The rest of this README is the upstream chiaki-ng README.

---


![chiaki-ng Logo](gui/res/chiaking-logo.svg)

# [chiaki-ng](https://chiaki-ng.github.io/chiaki-ng/)

An open source PlayStation remote play project serving as the next-generation of Chiaki with improvements and ongoing support now that the original Chiaki project is in maintenance mode only. [Click here to see the accompanying site for documentation, updates and more](https://chiaki-ng.github.io/chiaki-ng/).

## Discord
[chiaki-ng community Discord](https://discord.gg/tAMbRuwXDH)

## Official downloads
Only download chiaki-ng from these sources:

- [GitHub Releases](https://github.com/chiaki-ng/chiaki-ng/releases)
- [Flathub](https://flathub.org/apps/io.github.streetpea.Chiaki4deck)
- winget: `winget install --id=StreetPea.chiaki-ng -e`
- Homebrew: `brew install --cask streetpea/streetpea/chiaki-ng`

Other websites offering chiaki-ng downloads, such as chiaki-ng.com, are not run by this project, and we can't vouch for the files they serve.

## Disclaimer
This project is not endorsed or certified by Sony Interactive Entertainment LLC.

Chiaki is a Free and Open Source Software Client for PlayStation 4 and PlayStation 5 Remote Play
for Linux, FreeBSD, OpenBSD, Android, macOS, Windows, Nintendo Switch and potentially even more platforms.
