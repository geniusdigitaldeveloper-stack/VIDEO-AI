---
name: video-screen-tutorial-style
description: Gaya edit tetap untuk video RAKAMAN SKRIN dan TUTORIAL rakaman skrin (screen recording laptop/desktop, demo sistem, hasil Claude Code, tutorial app). Transkripsi dulu, ring kursor + zoom ikut mouse, kesan klik merah + bulatan, hook klik butang utama sebagai pembuka, callout step ikut mouse di bawah frame, potong jeda/ayat ulang, 2x bahagian bosan, latar cerah beranimasi, video raw ~70% di tengah tanpa teks di atasnya, logo bucu kiri atas + outro logo gaya iOS. Guna bila user minta edit screen recording / tutorial.
---

# Gaya edit rakaman skrin & tutorial

Gaya tetap user untuk semua video rakaman skrin. Gabung dengan `video-subtitle-style` (WAJIB) dan `video-sound-and-captions`. Tool: **Hyperframes** (komposisi HTML + GSAP), ffmpeg (potong/grade), Python (transkripsi, jejak kursor, audio). Templat & skrip: `templates/video/screen-tutorial/`.

## Peraturan utama (keutamaan user)
- **Video raw dalam frame JANGAN diedit**: tiada zoom, tiada crop, tiada colour grade/filter, tiada kilat atau teks di atasnya. **Letak sahaja**, kekal saiz/nisbah asal. Yang dibenarkan di atas video hanya ring kursor dan kesan klik merah. (Potong jeda/ayat ulang dan 2x bahagian bosan pada garis masa masih dibuat.)
- **Saiz kanvas ikut platform yang user minta**. Bila user sebut TikTok/Reels/Shorts, guna **1080x1920 (9:16)**, bukan 1920x1080. Jika tak disebut, tanya.

## Susun atur kanvas TikTok 1080x1920 (9:16)
- Frame video lebar ~840 px (cth. potret 1034x1554 -> 840x1262), x=120, atas y=170, bucu bulat 20 px, bezel putih.
- Logo bucu kiri atas (~104 px, pusat ~86,92).
- Callout step y ~1458, subtitle y ~1540-1670 (fon 50 px, maks lebar 940), hook pembuka y ~1462 (ExtraBold 70 px, boleh 2 baris).
- Bawah 250 px kosong (UI TikTok); elak teks di lajur kanan x>980 antara y 900-1600.
- Templat: `templates/video/screen-tutorial/hyperframes-9x16/`.

## Susun atur kanvas YouTube 1920x1080 (16:9)
- **Video raw kekal saiz/nisbah asal** (jangan crop, jangan stretch). Skala supaya tinggi frame ~72% kanvas (cth. potret 1034x1554 -> 519x780).
- Frame **di tengah dan sedikit ke atas** (atas ~40 px), **jangan rapat** dengan tepi atas. Bucu bulat 20 px, bezel putih 6 px, bayang lembut.
- **Tiada teks / infografik / grafik di atas atau dalam video.** Pengecualian sahaja: ring kursor dan kesan klik (ia menanda mouse).
- **Semua teks di bawah frame**: baris callout step (y ~842) kemudian zon subtitle (y ~912-1032). Subtitle **tidak menindih** video.
- **Logo** (satu logo kecuali user beri lebih): **bucu kiri atas sahaja** (~116 px, pusat ~104,100). Tak tindih frame.

## Latar belakang
- **Cerah**: gradien putih -> biru muda (`#fbfdff` -> `#e4efff`), grid halus bergerak perlahan, blob kabur biru/cyan hanyut, piksel kecil naik (motif teknologi), kad UI kaca samar tanpa teks, gelombang biru lembut di bawah. Ikut tema video (warna logo/brand).
- Semua animasi deterministik (GSAP timeline, PRNG sendiri; tiada `Math.random`).

## Pergerakan mouse
1. **Jejak kursor** dari piksel (`pipeline/track.py`): kesan warna kursor (contoh kursor hijau-lime Windows, HSV 31-44); isi jurang <=1.5 s.
2. **Tiada bulatan biru ikut kursor** (user tak mahu). Kursor asal dalam rakaman sudah cukup.
3. *(Hanya jika user benarkan edit video raw)* **Zoom sikit ke kawasan kursor** sekitar setiap klik/menu penting: naik 0.9 s sebelum klik ke 1.5x, tahan 0.8 s, turun 0.6 s. Zoom titik-tetap pada kursor (translate = f*(1-z)), clamp supaya tiada tepi kosong. Tween pada **wrapper**, bukan pada `<video>`.
4. **Setiap KLIK butang**: **riak air merah** - cakera merah lembut berkembang + titik merah `#FF2D2D` pop + **4 gelang merah `#FF3B3B` berperingkat** (selang 0.13 s, 0.75-1.1 s, border menipis, glow) seperti riak air + bunyi klik halus. Kesan klik dari `pipeline/clicks.py` (kursor pegun + perubahan skrin setempat, buang skrol guna phase-correlation), **sahkan secara visual** (tile sebelum/selepas) sebelum guna.

## Hook pembuka
- Cari momen **klik butang utama** (buka app / butang open / hasil muncul). Jadikan **pembuka** (2.5-3 s), bukan di tengah: **SFX impact lembut + whoosh**, kesan klik merah, gegar kecil pada frame. (Zoom sinematik & kilat pada video hanya jika user benarkan edit video raw.)
- **Teks hook besar pop-in** dalam zon subtitle: Poppins ExtraBold **kuning butter `#FFE08A`**, kata penekanan **merah cerah `#FF4D4D`**, outline `#0B1020`; pil merah kecil untuk sub-hook. Huruf besar awal ayat & kata nama khas.
- Senyapkan suara sebelum ayat hook bermula (elak potong separuh perkataan).

## Callout step
- Pil putih kaca di **bawah frame**: bulatan nombor gradien biru-cyan + "STEP" + label pendek (<=4 patah). Caret menunjuk ke atas ke frame.
- **Kedudukan X ikut mouse** (koordinat skrin kursor selepas zoom), clamp +-120 px dari tepi frame; gerak licin setiap 0.3 s. Muncul `back.out` + bunyi pop halus, hilang sebelum step seterusnya.

## Suntingan
- **Transkripsi dulu** (faster-whisper `medium`, `language="ms"`, word timestamps, initial_prompt dengan istilah) supaya grafik tepat masa. Betulkan istilah (cloud->Claude, jemina->Gemini, IPI->API, nama khas).
- Pulau suara dari tenaga audio (gabung jurang <0.45 s, pad 0.10/0.16 s).
- **Buang** jeda janggal (>0.5 s, tinggal 0.3 s), loading lama dan **ayat ulang** (senaraikan julat REMOVE selepas baca transkrip).
- Jurang tanpa suara tetapi ada aksi mouse/klik -> **2x** (`setpts` + `atempo`). Momen penting (klik utama, hasil keluar) kekal 1x.
- Potong segmen satu-satu (`pipeline/cut2.py`, elak OOM), concat, loudnorm suara -16 LUFS.

## Rupa (raw/natural)
- Lalai: **tiada grade** (video raw kekal). Jika user minta baiki lighting: grade neutral sahaja `eq=contrast=1.05:saturation=1.06:gamma=0.98`, unsharp ringan. **Tiada over-filter, tiada gradient garang** pada video; mesti nampak "real screen".
- "4K": video raw biasanya dipaparkan **lebih kecil** daripada resolusi asal, jadi ia kekal tajam; render akhir dari sumber penuh dengan `--video-frame-format png` (+ `--chroma-subsampling 444` untuk master). AI upscale (Higgsfield `upscale_*`) hanya jika sumber memang kabur/pecah, dan sahkan kos kredit dulu.
- Render akhir 1920x1080 pada fps diminta (cth. `-f 120`); grafik GSAP licin pada 120 fps, footage kekal fps asal.

## Audio
- Muzik instrumental tenang (pad + e-piano arpeggio ~84 bpm), **di-duck ~10 dB** bawah suara, sekitar -30 LUFS; fade in/out. Ganti dengan muzik berlesen/Higgsfield jika user mahu.
- SFX: klik (setiap klik), whoosh halus (zoom), impact (hook), pop (callout, logo), chime (outro). Pra-campur ke `bed.wav` ikut garis masa output.

## Logo
- Pop-up individu setiap **100 s** (dan masuk awal ~0.35 s): scale 0->1 `back.out`, glow ring, kilauan kaca; idle terapung perlahan.
- Jika lebih dari satu logo: setiap logo animasi sendiri (jangan group).
- **Outro** (~5.6 s): frame video mengecil & kabur keluar, logo meluncur ke tengah (`expo.inOut`), spring besar gaya iOS (`elastic.out(1,.6)`), kilauan kaca, bernafas perlahan, pudar ke putih.
- **Bawah logo di outro: link website ditulis PENUH** (cth. `https://geniusdigital.space`), Poppins Bold ~46 px navy, muncul naik + nyah-kabur selepas logo mendarat.

## Aliran kerja
1. Muat turun video (Drive: `drive.usercontent.google.com/download?id=...&confirm=t`), `ffprobe` saiz/fps.
2. `transcribe.py` -> `track.py` -> `clicks.py` (+ sahkan tile) -> `islands.py` -> `build_edl.py` (isi CLICKS, REMOVE, HOOK) -> `cut2.py` -> `prep.py` (isi FIX istilah, STEPS, highlight HOOK) -> `audio.py`.
3. Salin `hyperframes/` ke projek, letak `assets/edited.mp4`, `assets/bed.wav`, `assets/logo1.png`, `assets/fonts/` (Poppins 500/600/600i/700/800), `data.js`.
4. `npx hyperframes check`, `snapshot --at ...` momen hook/klik/step/outro.
5. **Preview dulu** (`render -q draft -f 30`), tunjuk user. Render akhir hanya selepas user setuju (cth. `render -q delivery -f 60 --video-frame-format png`).
