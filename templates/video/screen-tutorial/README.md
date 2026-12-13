# Templat edit rakaman skrin / tutorial

Skill: `.claude/skills/video-screen-tutorial-style`. Contoh pertama: video MedSoc Permata Camar (Claude Code bina sistem + API key).

## pipeline/ (jalankan dari folder kerja, video di `dl/raw.mp4`)
| Skrip | Fungsi | Perlu ubah per video |
|---|---|---|
| `transcribe.py` | faster-whisper word timestamps -> `transcript.json` | `initial_prompt` istilah |
| `track.py` | jejak kursor (warna) + beza bingkai -> `track.json` | julat HSV warna kursor |
| `clicks.py` | calon klik (bukan skrol) -> `clicks.json` | - (sahkan visual!) |
| `islands.py` | pulau suara dari tenaga audio -> `islands.json` | - |
| `build_edl.py` | potong jeda / buang ulang / 2x -> `edl.json` | `REMOVE`, `CLICKS`, `HOOK` |
| `cut2.py` | potong + grade + concat -> `proj/assets/edited.mp4` | - |
| `cut_raw.py` | potong + concat **tanpa grade** (video raw tak diusik, lalai) | - |
| `prep.py` | subtitle, kursor, zoom, klik, step -> `proj/data.js` | `FIX`, `EN`, `HY/HR`, `CL`, `STEPS` |
| `audio.py` | muzik tenang (duck) + SFX -> `proj/assets/bed.wav` | - |

Keperluan: `pip install faster-whisper opencv-python-headless numpy`, ffmpeg, Node >= 22.

## hyperframes-9x16/ (TikTok 1080x1920, lalai bila user sebut TikTok)
Video raw diletak sahaja (tiada zoom/grade), lebar 840 px di tengah; logo bucu kiri atas; callout, hook dan subtitle di bawah frame; bawah 250 px kosong untuk UI TikTok.

## hyperframes/ (YouTube 1920x1080)
`index.html` komposisi 1920x1080: latar cerah beranimasi, frame video ~72% tengah-atas, ring kursor, klik merah, callout step ikut mouse, subtitle (Poppins SemiBold `#38BDF8`, Inggeris italic, HOOK kuning butter `#FFE08A` / merah cerah `#FF4D4D`), hook pembuka, logo bucu kiri atas + outro iOS.

```bash
npx hyperframes check
npx hyperframes snapshot --at 1,15,64
npx hyperframes render -q draft -f 30 -o preview.mp4                                     # preview
npx hyperframes render -q delivery -f 120 --video-frame-format png -o final.mp4          # akhir (selepas user setuju)
```
