# chiaki-planet: recommended settings for a laptop on Wi-Fi

These are suggestions, not forced. chiaki-planet only changes defaults that apply when no setting has been saved yet. Anything you already set in chiaki-ng (stored under `HKCU\Software\Chiaki`) keeps its value.

## What chiaki-planet uses by default

| Setting | chiaki-planet default | Upstream default |
|---|---|---|
| PS5 resolution (local) | 1080p | 1080p |
| PS5 resolution (remote / PSN) | 1080p | 720p |
| PS4 resolution | 720p (1080p needs a PS4 Pro) | 720p |
| Frame rate | 60 fps | 60 fps |
| Bitrate, local 1080p, left on auto (0) | 18000 kbps | 15000 kbps |
| Bitrate, remote, left on auto (0) | upstream preset (15000 kbps at 1080p) | same |
| Hardware decoder (Windows) | d3d11va | auto (tries Vulkan first) |
| Codec | PS5: H.265, PS4: H.264 | same |
| Jitter Buffer (Settings > Audio/Wifi) | 16 ms | 16 ms (fixed, no setting) |

If D3D11VA is not available on the machine, the app falls back to the upstream automatic choice.

## Network

1. Use 5 GHz or 6 GHz Wi-Fi, not 2.4 GHz. Stay in the same room as the router if you can.
2. Connect the PlayStation to the router with Ethernet. This removes half of the wireless hops.
3. Turn off Wi-Fi power saving: Windows Settings > Network > Wi-Fi > your adapter > Advanced, set "Power Saving Mode" (or "MIMO Power Save") to off / maximum performance. Plug the laptop in while streaming.
4. Close large downloads, cloud sync and video calls while playing.

## In the app (Settings > Video)

| Situation | Resolution | FPS | Bitrate |
|---|---|---|---|
| Good 5 GHz signal, same room | 1080p | 60 | 18000 to 25000 |
| Average Wi-Fi, one wall away | 1080p | 60 | 12000 to 15000 |
| Weak Wi-Fi or stutter | 720p | 60 | 8000 to 10000 |
| Remote over the internet (PSN) | 720p or 1080p | 60 | 6000 to 10000 |

- Keep the codec on H.265 for PS5: same quality at a lower bitrate.
- Keep the hardware decoder on d3d11va (or auto). Use "none" only to troubleshoot.
- If you see a "Wi-Fi dropped packets" warning often, lower the bitrate one step before lowering resolution.
- On jittery Wi-Fi (artifacts or dropped frames with a decent signal), raise Settings > Audio/Wifi > Jitter Buffer to 33 or 50 ms. It only adds delay when a packet is late. Keep it as low as works.
- Leave the placebo preset on Default or Fast on a low-power laptop GPU; High Quality costs more GPU time per frame.

## Troubleshooting stutter

1. Lower bitrate by about 3000 kbps and test again.
2. Raise the Jitter Buffer to 33 ms, then 50 ms.
3. Switch from 1080p to 720p.
4. Try the Fast placebo preset.
5. Check that the laptop is plugged in and on the "Best performance" power mode.

## Stats overlay

Use the stats overlay to check a change instead of guessing. It is off by default.

- Turn it on or off: press F3 in the stream window, click "Stats" in the stream menu (Ctrl+O, or the controller menu shortcut), or tick Settings > Audio/Wifi > "Stats overlay (F3)". The choice is saved.
- FPS: frames decoded per second. It should sit near the frame rate you picked (60).
- BITRATE: the bitrate measured from the stream, in Mbps.
- LOSS: average packet loss over the last 2 seconds. Above 1 to 2 % on Wi-Fi, lower the bitrate one step or raise the Jitter Buffer.
- LATENCY: round-trip time to the console, measured once when the session connects. Local Wi-Fi is usually under 10 ms.

The older "Show Stream Stats During Gameplay" setting (upstream panel on the right, with queue depth and dropped frames) still works and can be on at the same time.
