---
name: animation-motion-principles
description: Original motion-design principles for animated explainer Shorts - beat planning synced to narration, style rotation between beats, word-level caption sync, two-gate visual QA (storyboard + motion contact sheet), and -14 LUFS audio. Written from general practice for this repo; not a copy of any external suite.
---

# Prinsip Animasi Motion Graphic untuk Shorts

Catatan sumber: skill ini ditulis sendiri dari praktik umum motion
design. Repo eksternal yang pernah dievaluasi untuk topik ini,
omnieditxstudio-IT/antigravity-animation-skill, memakai lisensi
terbatas yang melarang modifikasi, adaptasi, dan redistribusi —
jadi tidak ada teks, script, atau asetnya yang disalin ke repo ini.
Bila ingin memakai suite itu apa adanya untuk keperluan pribadi/
internal, ambil langsung dari repo sumbernya dan patuhi lisensinya.

## Perencanaan beat

- Pecah narasi jadi beat 2–4 detik; satu beat = satu ide visual.
  Elemen visual berubah tiap beat, tidak ada frame diam >4 detik.
- Tulis rencana beat sebelum render: teks narasi, kata pemicu
  (cue word), gaya visual, objek masuk/keluar, aksen warna.
- Rotasi gaya antar-beat (mis. diorama → panel data → diagram →
  perbandingan split) supaya tidak monoton, tapi satu bahasa visual
  payung (palet, tipografi, grid) tetap konsisten per video.
- Hook 0–3 detik: objek jangkar + janji masalah sudah terlihat;
  jangan mulai dari logo/intro kosong.

## Gerakan yang tidak robotik

- Easing selalu: masuk cepat melambat (ease-out), keluar ease-in;
  gerakan linear konstan terasa mekanis.
- Anticipation kecil sebelum aksi besar (mundur/squash tipis),
  overshoot ringan saat pop-in, lalu settle.
- Idle motion halus (bobbing ±beberapa px, glow bernafas) supaya
  frame tidak mati saat narasi berjalan — tapi jangan sampai
  mengalihkan dari caption.
- Kamera virtual: pan/zoom halus antar-beat mengikuti fokus,
  bukan lompat potong kecuali untuk penekanan.
- Transisi diselaraskan ke kata pemicu narasi (2 frame sebelum
  kata diucapkan terasa pas), bukan ke grid detik bulat.

## Caption dan audio

- Caption burned-in sepertiga bawah, 3–6 kata per potongan,
  karaoke: kata aktif terang, berikutnya redup. Zona paling bawah
  bebas untuk UI platform.
- Timing kata dari transkrip audio final (mis. Whisper), bukan
  tebakan dari teks naskah.
- Musik/SFX di bawah narasi, master −14 LUFS, true peak < −1 dBTP.
  SFX taktil pendek untuk pop-in/transisi, jangan menutupi kata.

## QA dua gate

1. **Gate storyboard:** contact sheet satu frame per beat — cek
   komposisi, label terbaca, tidak ada tabrakan caption/objek,
   aksen tahap benar.
2. **Gate motion:** contact sheet rapat detik pembuka
   (0/0,5/1/2/3/5 dtk) + cek freeze/black frame dengan ffmpeg,
   transkrip file final untuk kata salah ucap.
- Render sukses = MP4 ada + ffprobe sesuai + kedua gate dibaca
  visual. Angka (durasi, LUFS, resolusi) dilaporkan apa adanya.
