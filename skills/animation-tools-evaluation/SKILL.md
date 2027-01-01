---
name: animation-tools-evaluation
description: Evaluasi alat animasi 2D/2.5D untuk pipeline Shorts diorama (renderer Pillow/ffmpeg di GitHub Actions) — lisensi, kegunaan, verdict pakai/tidak, dan jalur upgrade realistis. Baca sebelum mengadopsi library/skill animasi eksternal apa pun.
---

# Evaluasi Alat Animasi untuk Pipeline Diorama

Konteks: channel IT Shorts 1080×1920, gaya diorama motion-graphic (grid
blueprint, laptop jangkar, lempengan berwarna, chip progres, caption
karaoke). Renderer produksi sekarang: Python + Pillow per-frame di-pipe ke
ffmpeg, jalan di GitHub Actions, job JSON per video. Format karakter
bercerita (Cerita Udin) adalah varian yang disetujui.

Aturan adopsi: audit lisensi dulu dari file LICENSE repo (bukan klaim
README), jangan jalankan script eksternal tanpa audit, jangan salin teks
tanpa lisensi, dan buktikan satu contoh render di Actions sebelum batch
bergantung padanya.

## Tabel alat

| Alat | Lisensi | Cocok untuk | Verdict pipeline kita |
|---|---|---|---|
| doorlessai/stickman-video-director | MIT | Skill agent: naskah → video stickman faceless (2 engine: model video berbayar / code lokal), 20+ gaya, VO+captions+SFX | **Pelajari, jangan jadikan mesin utama.** MIT aman diadaptasi dengan atribusi. Engine modelnya makan kredit video; engine code-nya tumpang tindih renderer kita. Berguna sebagai referensi format Cerita Udin/stickman. Aset SFX/musik bawaan: lisensi per aset belum terverifikasi, jangan pakai mentah. Nama gaya bermerek pihak ketiga bukan cakupan MIT. |
| i-amraj/free_stick_man_video_skill | README klaim MIT, **tidak ada file LICENSE** | Rig forward-kinematics, ~35 props SVG, background prosedural, gerak GSAP | **Baca tekniknya, jangan salin kodenya.** Tanpa file lisensi = hak cipta default; ada issue klarifikasi lisensi yang belum terjawab, termasuk soal rig berlabel channel lain. Ambil idenya (FK rig + props) dan tulis implementasi sendiri untuk Udin. |
| atharv01h/Stickman-Studio | MIT | Aplikasi desktop Windows offline: teks → stickman explainer, LLM lokal, timeline | **Tidak.** Windows-only, installer tidak bertanda tangan, tidak jalan di Actions Linux. Hanya referensi UX. |
| krishnagoswami52/stickman-skill | MIT (SFX Kenney CC0, Kokoro Apache-2.0, espeak-ng GPL-3.0 dipakai apa adanya) | Skill Claude: film stickman sinematik dari kode, kamera film, VO gratis Kokoro | **Kandidat referensi Cerita Udin.** MIT + atribusi jelas, render dari kode cocok pola Actions. VO Kokoro tidak menggantikan suara terkunci channel; ambil pola kamera/pose-nya saja. Perhatikan komponen GPL bila mendistribusikan ulang paketnya. |
| Motion Canvas | MIT | Library TypeScript generator + editor preview; animasi explainer sinkron VO | **Jalur upgrade utama 2.5D.** MIT bebas komersial ukuran apa pun, model timeline generator cocok beat narasi, ekspor frame deterministik. Kekurangan: rilis stabil terakhir lama (3.17.2, Des 2024), maintenance lambat — pin versi + lockfile. Butuh Node di Actions (tersedia). |
| Zdog | MIT | Bentuk pseudo-3D datar membulat (canvas/SVG), rotasi ringan | **Kandidat upgrade objek diorama.** Cocok laptop/kubus/lempengan berputar halus tanpa WebGL. Kecil, stabil, tapi ekosistem kecil dan tidak ada timeline — gerak diatur sendiri per frame. |
| Konva | MIT | Scene graph canvas: transform, drag, hit detection, ekspor frame | **Opsional.** Kuat untuk editor interaktif, berlebihan untuk render deterministik headless; nilai tambahnya kecil dibanding Pillow/Motion Canvas. |
| anime.js | MIT | Tween DOM/SVG/canvas ringan | Opsional sebagai tween di stack JS; tidak menyelesaikan render video sendiri. |
| Two.js | MIT | Renderer 2D SVG/canvas/WebGL | Opsional; tumpang tindih Konva/Zdog. |
| GSAP | Lisensi "no charge" Webflow (bukan OSI) | Timeline/easing DOM/SVG/canvas paling matang; semua plugin gratis sejak akuisisi Webflow | **Boleh dipakai, catat risikonya.** Gratis komersial, kecuali membangun no-code animation builder yang bersaing dengan Webflow. Bukan lisensi standar: baca teks lisensinya sebelum vendor ke repo publik, jangan asumsikan MIT. |
| Three.js | MIT | WebGL 3D asli di browser | Upgrade 3D berat; untuk diorama low-poly, Blender (skill blender-diorama-3d) atau Zdog lebih ringan. Headless WebGL di Actions rawan flaky. |
| Lottie | Player MIT; aset per file | Animasi vektor JSON dari After Effects | Hanya bila ada aset Lottie berlisensi jelas; kita tidak punya pipeline AE. |
| Matter.js | MIT | Fisika 2D | Efek khusus saja (objek jatuh/memantul); bukan mesin utama. |
| p5.js | LGPL-2.1 | Creative coding canvas | Tidak perlu; LGPL menambah kewajiban distribusi tanpa nilai tambah. |
| Remotion | Lisensi kustom: gratis individu & perusahaan ≤3 orang; ≥4 orang wajib Company License berbayar | Video React per frame, matang, ekosistem skill agent | **Hindari sebagai fondasi repo publik yang di-fork banyak agent.** Batas 3 orang mudah terlampaui saat banyak agent/operator terlibat dan automation berbayar per render. Motion Canvas/HyperFrames bebas batas itu. |
| HyperFrames (heygen-com) | Apache-2.0 | HTML/CSS/GSAP → MP4 headless Chrome + ffmpeg, dirancang untuk agent | **Kandidat upgrade serius.** Apache-2.0 tanpa batas ukuran, pola HTML akrab, seekable timeline. Risiko: menjalankan kode proyek + browser headless di Actions (berat, perlu pin versi + lockfile), aset/font katalog per item lisensinya sendiri. |

## Jalur upgrade realistis

1. **Tetap Pillow/ffmpeg** selama gaya diorama sekarang cukup: nol lisensi
   baru, terbukti hijau di Actions, render ~3–5 menit per video.
2. **Zdog untuk objek** bila ingin laptop/lempengan berputar lebih halus:
   render frame Zdog di Node headless, komposit ke pipeline yang ada.
   Perubahan kecil, MIT.
3. **Motion Canvas** bila caption/beat sync dan easing Pillow mulai
   membatasi: tulis ulang template diorama sebagai scene generator,
   ekspor frame sequence, ffmpeg tetap untuk audio/loudnorm. MIT, pin
   3.17.2.
4. **HyperFrames** bila ingin template HTML/CSS penuh: uji satu job
   contoh di Actions dulu (waktu render + ukuran), pin versi.
5. **Stickman untuk Cerita Udin**: tulis rig FK sendiri (inspirasi
   teknik i-amraj/krishnagoswami52, tanpa menyalin kode tanpa lisensi);
   doorlessai MIT boleh diadaptasi dengan atribusi bila polanya dipakai.

## Risiko lisensi yang wajib dicatat

- Klaim "free/open-source" di README tidak berlaku bila file LICENSE
  berkata lain atau tidak ada. Tanpa file lisensi = jangan salin.
- GSAP gratis tapi bukan OSI; Remotion source-available dengan batas
  ukuran perusahaan; keduanya tidak boleh ditulis "MIT" di dokumentasi.
- Aset (SFX, musik, font, Lottie, props) punya lisensi sendiri terpisah
  dari kode. Verifikasi per aset sebelum masuk video monetisasi.
- Komponen GPL (mis. espeak-ng) yang didistribusikan ulang membawa
  kewajiban copyleft; memakainya sebagai tool terpisah berbeda dengan
  membundelnya.
