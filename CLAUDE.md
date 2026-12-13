# Project guidance

This repo carries the shared Pekaya skill set in `.claude/skills/` (index: `.claude/skills/INDEX.md`):
18 prompt skills (research, summary, ideas, strategy, marketing, content, social, YouTube script, email,
code, debug, website, presentation, learning plan, automation, personas, competitors, custom workflow)
plus video skills (`video-2d-infographic-style`, `video-storyboard`, `shot-list`, `short-form-video-script`, `voiceover-script`, `video-thumbnail-title`, `video-content-calendar`) with templates in `.claude/templates/video/`.
Extra BM video skills: `video-script-bm`, `video-hook-library`, `video-remotion-builder`, `video-sound-and-captions`, with Remotion components in `templates/video/remotion/`.

Video tools have **no default**: auto-pick per task between **Higgsfield MCP** (`.mcp.json`, guide `docs/higgsfield-mcp.md`; AI images, video, voice, upscale, ads), **Hyperframes**, **Remotion** and Canva/Figma, combining them as needed. Use `video-auto-pipeline`; always confirm Higgsfield credit cost before generating.

- Use the matching skill whenever the user's request fits; adapt it to context rather than copying it rigidly.
- Reply in the user's language (Bahasa Melayu / English).
- When creating a NEW repo, run `.claude/scripts/sync-skills.sh <new-repo-path>` to copy these skills into it.

Also included: 52 marketing skills from marketingskills (start with `product-marketing`; upstream `marketing-plan` is `marketing-plan-corey`) and `free-llm-apis`. Sources: `.claude/skills/SOURCES.md`.

Also included: Anthropic cloud skills (`docs`, `docx`, `pdf`, `pptx`, `xlsx`, `google-workspace`, `import-memory`, `morning`, `setup-writing-style`, `skill-creator`, `session-start-hook`).

## New repos (important)
Every NEW repo must get these skills: run `.claude/scripts/sync-skills.sh <new-repo-path>` right after creating/cloning it (it only adds missing skills, never overwrites) and commit the result. For an existing repo with a different skill set, run it again to top up.

## Gaya subtitle tetap (semua video)
Setiap video yang ada suara user bercakap (Hyperframes, Remotion, infografik, ffmpeg, apa-apa): subtitle ucapan = **Poppins SemiBold (600)**, warna **biru air cerah `#38BDF8`**, **perkataan Inggeris (contoh *actually*) dalam italic**, dan **teks Bahasa Arab dalam font Traditional Arabic (regular, tanpa bold/italic, warna sama `#38BDF8`)**. **Teks HOOK dalam subtitle** hanya **kuning butter `#FFE08A`** atau **merah cerah `#FF4D4D`**, digunakan di tempat sesuai (kuning = frasa kunci/manfaat, merah = penting/amaran; maks satu frasa hook sebaris). **Huruf pertama awal ayat & selepas titik dibesarkan** (dan kata nama khas). Ini hanya untuk subtitle ucapan, bukan font infografik. Butiran: skill `video-subtitle-style`, komponen `templates/video/remotion/Subtitle.tsx`.

## Gaya edit rakaman skrin / tutorial
Video screen recording & tutorial: ikut skill `video-screen-tutorial-style` (transkripsi dulu, zoom ikut mouse hanya jika dibenarkan (tiada bulatan biru ikut kursor), kesan riak air merah setiap klik, callout step ikut mouse di bawah frame, hook klik butang utama sebagai pembuka, potong jeda/ayat ulang, 2x bahagian bosan, latar cerah beranimasi, video raw ~70% di tengah tanpa teks di atasnya, logo bucu kiri atas + outro logo gaya iOS dengan link website penuh di bawah logo). Pipeline & templat Hyperframes: `templates/video/screen-tutorial/`.
