---
name: blender-diorama-3d
description: Build a real-3D technical diorama in Blender for vertical IT Shorts (low-poly laptop anchor on colored slabs, blueprint grid floor, progress chips, per-stage accent, camera pan/zoom between stages), using gated phases with rendered evidence instead of eyeballing. Use when the 2.5D Pillow diorama in this repo is not enough and a true 3D render (lighting, shadows, camera rotation) is wanted, or when turning a reference image into a diorama prop. Adapted from majidmanzarpour/blender-game-skills (MIT).
license: MIT
---

# Blender Diorama 3D untuk Shorts

Skill ini adaptasi konteks dari **blender-image-to-3d**
(https://github.com/majidmanzarpour/blender-game-skills,
Copyright (c) 2026 Majid Manzarpour, lisensi MIT — teks lisensi
lengkap ada di repo sumber; atribusi ini wajib dipertahankan).
Yang diambil adalah *prinsip metodenya* (fase bergate, bukti render,
pengukuran), bukan script-nya: script upstream tidak disertakan di
repo ini. Untuk pipeline game-asset penuh (rig, LOD, GLB/FBX),
pakai repo sumbernya langsung.

Konteks kita: diorama teknis 1080×1920 untuk Shorts IT — laptop
low-poly sebagai jangkar di atas tumpukan lempengan berwarna, lantai
grid blueprint gelap, chip progres tahap di atas, aksen warna per
tahap, objek pendukung (kubus, panel, server, folder, gerbang)
masuk slide/pop-in, kamera virtual pan/zoom antar-tahap, caption
karaoke di sepertiga bawah. Renderer default repo ini menggambar
gaya yang sama secara 2.5D (Pillow); Blender adalah jalur upgrade
bila butuh cahaya/shadow/rotasi kamera asli.

## Prinsip inti (dari upstream)

1. **Fase bergate, bukti render.** Setiap fase selesai dengan render
   dari kamera yang sama dengan referensi/target, dibandingkan
   berdampingan — bukan "kelihatannya sudah oke" dari viewport.
2. **Ukur, jangan kira-kira.** Proporsi yang salah di awal membuat
   detail di atasnya sia-sia. Tulis selisih sebagai angka
   ("laptop 12% terlalu lebar"), perbaiki konstanta, render ulang.
3. **Konstanta terukur.** Setiap angka di script build adalah nilai
   terukur dengan komentar sumbernya, atau ditandai `# inferred`.
4. **Yang tidak terlihat = inferred.** Sisi/bagian yang tidak
   ditunjukkan referensi dicatat sebagai tebakan di brief dan
   laporan akhir, tidak disajikan sebagai fakta.
5. **Build sebagai kode yang bisa diulang.** Modelling ditulis
   sebagai script bpy per fase; menjalankan ulang fase mana pun aman
   (hapus yang dimiliki fase itu, bangun lagi, simpan master).

## Fase untuk diorama Shorts

| Fase | Isi | Bukti gate |
|---|---|---|
| 0. Brief | Referensi gaya, daftar tahap + aksen warna, objek jangkar, objek per tahap, skala relatif, yang inferred | Brief tertulis; pertanyaan hanya untuk yang tidak bisa dijawab referensi |
| 1. Kalibrasi | File master: satuan, lantai grid, kamera vertikal 9:16 tetap, zona aman caption (sepertiga bawah) dan chip progres (atas) | Satu frame kosong dengan grid + zona aman terbaca |
| 2. Blockout | Massa utama: laptop, lempengan tahap, objek pendukung sebagai balok polos | Render clay/siluet dari kamera final; proporsi dalam toleransi brief |
| 3. Forms | Detail sekunder: layar + isi layar per tahap, label teknis, panel/kartu | Render tiga-perempat; label terbaca di ukuran Shorts |
| 4. Material | Warna aksen per tahap, glow tipis, material layar; tahap aktif menyala, lain redup | Turntable material / frame per tahap; aksen terbaca juga dalam greyscale |
| 5. Animasi | Slide/pop-in objek, bobbing ringan, pan/zoom kamera antar-tahap, chip progres menyala bergantian | Contact sheet per detik; tidak ada objek menabrak zona caption |
| 6. Render + QA | Render 1080×1920 30fps, gabung narasi + caption karaoke + watermark, loudnorm −14 LUFS | ffprobe lolos, frame pembuka rapat (0/0,5/1/2/3/5 dtk) dibaca visual, transkrip file final |

Catatan fase upstream yang sengaja dibuang untuk konteks ini:
topologi game/LOD, UV baking portable, rig deformasi, ekspor
GLB/FBX + roundtrip — tidak perlu untuk render video. Bila suatu
hari diorama mau diekspor jadi aset game, kembali ke skill upstream.

## Aturan praktis

- Blender headless: jalankan script lewat mode background Blender;
  resolve binary sekali di awal. Di mesin tanpa GPU, render review
  pakai engine yang jalan di CPU dan terima waktu render lebih lama
  — ukur dulu dengan satu frame sebelum render penuh 60 detik.
- Satu kamera final untuk semua gate; jangan ganti sudut untuk
  menyembunyikan proporsi yang salah.
- Objek pendukung masuk dari samping/belakang jangkar, jangan
  menutup layar laptop atau label tahap aktif.
- Caption dan chip progres boleh tetap di lapisan 2D (ffmpeg/Pillow)
  di atas render 3D — lebih murah diubah daripada render ulang.
- Render sukses = file MP4 ada + ffprobe 1080×1920 + frame dibaca
  visual. Klaim tanpa bukti itu bukan sukses.
- Jangan salin aset/naskah video referensi; adopsi bahasa visual
  dan sistemnya dengan identitas sendiri.
