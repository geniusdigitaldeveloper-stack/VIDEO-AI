---
name: video-subtitle-style
description: WAJIB untuk SEMUA video yang user edit/cipta (Hyperframes, Remotion, infografik, ffmpeg, apa-apa). Tetapan tetap gaya subtitle (teks yang user cakap): Poppins SemiBold, biru air cerah, perkataan Inggeris italic, teks Arab Traditional Arabic (tak bold, tak italic), teks HOOK kuning butter / merah cerah, huruf besar awal ayat.
---

# Gaya subtitle tetap (jangan tukar kecuali user minta)

Terpakai pada **subtitle/kapsyen ucapan user sahaja**. Font infografik, tajuk dan grafik lain **bukan** bawah skill ini; ia ada gaya sendiri.

| Perkara | Tetapan |
|---|---|
| Font | **Poppins SemiBold** (weight 600). Bukan Bold (700). |
| Warna teks | **Biru air cerah** `#38BDF8` (sky/water blue) |
| Perkataan Inggeris | **Italic** (Poppins SemiBold Italic), contoh *actually*, *literally*, *basically*, *so* |
| Perkataan Melayu | Poppins SemiBold biasa (tegak) |
| **Perkataan/ayat Arab** | **Traditional Arabic** (regular, **bukan bold, bukan italic**), warna sama `#38BDF8` |

| **Teks HOOK dalam subtitle** | **Kuning butter `#FFE08A`** atau **merah cerah `#FF4D4D`** sahaja (lihat bawah) |
| Huruf besar | Huruf pertama **awal ayat** dan **selepas titik** dibesarkan; kata nama khas (Claude Code, Google Drive, Facebook, Gemini...) sentiasa huruf besar di awal |

## Teks HOOK dalam subtitle (tambahan gaya user)
- Warna HOOK hanya dua: **kuning butter `#FFE08A`** dan **merah cerah `#FF4D4D`**. Jangan guna warna lain untuk hook.
- **Guna di tempat yang sesuai sahaja**, bukan setiap baris:
  - **Kuning butter** = frasa kunci / manfaat / nama tool utama (cth. *Claude Code*, *auto-generate*, *siap-siap*, *Google Drive*).
  - **Merah cerah** = perkara penting / amaran / tindakan wajib (cth. *API key*, *error*, *jangan*, *wajib*).
  - Maksimum **satu frasa hook setiap baris** subtitle; selebihnya kekal biru air `#38BDF8`.
- **Hook pembuka** (2-3 s pertama) juga duduk **dalam zon subtitle** (bawah frame video): ayat hook besar Poppins ExtraBold (800) kuning butter, perkataan penekanan merah cerah, outline gelap `#0B1020`; boleh tambah pil merah cerah kecil di bawahnya untuk sub-hook.
- Perkataan Inggeris dalam hook masih italic; Arab masih Traditional Arabic.
- ASS (BGR): kuning butter `&H008AE0FF`, merah cerah `&H004D4DFF` - guna `{\c&H008AE0FF&}frasa{\c&H00F8BD38&}`.
- Remotion: `Word.hook = "yellow" | "red"` dalam `templates/video/remotion/Subtitle.tsx`, warna dari `subtitle.hookYellow` / `subtitle.hookRed` dalam `theme.ts`.

## Kedudukan (video landskap / rakaman skrin)
- Subtitle dan semua teks **di bawah frame video**, **tidak menindih** video raw. Kecilkan video raw sedikit (~70-75% tinggi kanvas), letak di tengah & sedikit ke atas, biar ruang subtitle di bawahnya. Lihat skill `video-screen-tutorial-style`.

## Peraturan
1. Berlaku untuk setiap jenis video: Remotion, Hyperframes, ffmpeg/ASS, infografik dengan suara, apa sahaja, selagi ada teks ucapan user.
2. User bercakap campur BM + Inggeris. Semasa menjana subtitle, **tandakan setiap perkataan Inggeris** (termasuk perkataan pinjaman yang user sebut dalam Inggeris seperti *actually*) dan jadikan italic. Jangan italic-kan perkataan Melayu, nama jenama atau nama khas.
3. Kebolehbacaan: tambah outline gelap nipis (`#0B1020`, 4-6 px) atau bayang lembut supaya biru cerah jelas di atas video; kekal dalam safe zone (elak 220 px bawah, 150 px atas untuk UI TikTok).
4. **Bahasa Arab**: mana-mana perkataan/ayat Arab (doa, ayat, istilah) guna font **Traditional Arabic**, weight biasa (400), **tanpa bold dan tanpa italic**, warna biru air `#38BDF8` yang sama. Tulis dengan huruf Arab sebenar (jangan rumi) dan kekalkan harakat jika ada. Arah RTL.
5. **Huruf besar**: setiap awal ayat dan selepas titik (`.`/`?`/`!`) huruf pertama dibesarkan; kata nama khas dibesarkan di mana-mana.
6. 2-4 perkataan satu baris; susunan lain ikut `video-sound-and-captions`.
7. Font: guna Poppins (Google Fonts). Remotion: `@remotion/google-fonts/Poppins` dengan weight `600`, style `normal` dan `italic`. ffmpeg/ASS: pasang/letak fail Poppins-SemiBold dan Poppins-SemiBoldItalic, `Bold=0`.

## Remotion
Guna komponen `templates/video/remotion/Subtitle.tsx` dan pemalar `subtitle` dalam `theme.ts`. Format perkataan:
```json
[{"text":"saya","start":0.0,"end":0.3},{"text":"actually","start":0.3,"end":0.8,"en":true}]
```
`en: true` = italic Inggeris. Teks Arab dikesan automatik (julat Unicode Arab) atau tanda `"ar":true`; ia guna Traditional Arabic, tegak, weight biasa.

**Nota font Arab:** Traditional Arabic ialah font Microsoft (Windows/Office), bukan Google Font, jadi ia tiada pada mesin render Linux/cloud. Untuk render tepat, render pada mesin yang ada font itu (Windows/Office) atau pasang fail Traditional Arabic pada mesin render (sistem fon). Kalau tiada, Subtitle.tsx jatuh ke **Amiri** (Google Font, rupa naskh tradisional yang hampir sama) dan aku mesti bagitahu user fallback digunakan. Atau dalam teks biasa: `saya *actually* suka`.

## ASS (ffmpeg)
`Style: Sub,Poppins SemiBold,64,&H00F8BD38,&H00F8BD38,&H00201B0B,&H64000000,0,0,0,0,100,100,0,0,1,5,1,2,60,60,260,1`
Perkataan Inggeris: bungkus dengan `{\i1}actually{\i0}`.
Arab: `Style: Arab,Traditional Arabic,72,&H00F8BD38,&H00F8BD38,&H00201B0B,&H64000000,0,0,0,0,100,100,0,0,1,5,1,2,60,60,260,1` (Bold=0, Italic=0). (Warna ASS ialah BGR: `#38BDF8` = `&H00F8BD38`.)
