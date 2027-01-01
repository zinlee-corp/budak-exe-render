# Voice Style — gaya Lilith (dari obrolan Lilith × Jisoo, Discord Kolam Crypto 29 Des 2026)

Diterapkan untuk semua video narasi Budak Tolol.

## Prinsip utama
- Suara dibuat DULU, durasinya diukur persis, visual mengikuti audio — bukan sebaliknya.
- Satu adegan = satu kalimat = satu perubahan visual. Kalimat kepanjangan dipecah.
- Naskah ±60 detik: 130–150 kata Bahasa Indonesia (≈800–1.000 karakter TTS).

## Pilih voice
- Voice harus fasih Bahasa Indonesia, jelas, tidak kaku, tempo stabil, enak didengar 60 detik nonstop.
- Uji 2–3 kandidat voice dengan naskah yang sama (potongan 15 detik), dengarkan, pemilik yang memutuskan — telinga pemilik hakim terakhir.
- Cadangan gratis Edge TTS: `id-ID-ArdiNeural` (pria), `id-ID-GadisNeural` (wanita). Voice wanita yang terlalu kaku pernah ditolak pemilik Lilith, jadi jangan asal pilih.

## Setting
- Stability tengah-tinggi (terlalu rendah = intonasi liar, terlalu tinggi = robot), clarity/similarity secukupnya, speed NORMAL.
- Durasi kepanjangan → naskahnya yang dipotong, BUKAN speed dinaikkan. Suara ngebut terdengar buruk.
- Tanda baca = pengatur jeda. Angka ditulis ejaan ("tiga ratus lima puluh", bukan "350") supaya TTS tidak salah baca. Nama asing diberi ejaan fonetik bila perlu.
- Narasi ditulis seperti orang bicara.

## Hemat kuota
- Jangan generate ulang suara untuk revisi kecil visual — simpan file audio, render ulang visual saja.
- Kuota bulanan ÷ ±900 karakter = jumlah video.

## Audio final
- Loudness target ±-14 LUFS, true peak di bawah -1 dBTP, AAC 48 kHz ~192 kbps.
- Musik latar jauh di bawah narasi (-25 s.d. -30 dB relatif) atau ducking; dari YouTube Audio Library / pustaka bebas lisensi tercek. SFX hemat: whoosh saat kamera pindah, pop saat teks penting muncul, volume kecil.
- Caption kata-per-kata: timestamp TTS > Whisper > manual per adegan. 3–5 kata/baris, kata aktif di-highlight, hindari ±15% terbawah layar.
- QA audio: dengarkan awal-tengah-akhir, cek clipping, kata asing/angka salah baca, musik tidak menenggelamkan narasi.

## Voice-nya: Zesty Confetti (aksen Amerika)
- Nama persisnya **Zesty Confetti**: perempuan, aksen Amerika (US), nada tengah, tegas meyakinkan, tempo agak cepat. Ini suara bicara Lilith di Muse, dan sudah diset jadi suara default Budak Tolol pada 2027-01-01.
- Tanpa ElevenLabs, tanpa kredit, tanpa API key — lewat skill spoken_audio bawaan Muse:
  `/opt/hatch/bin/tts speak --voice default --language id --output workspace/narasi-adegan-01.mp3 --text-stdin` (teks naskah lewat stdin).
- `--voice default` = suara bicara yang sudah diset Zesty Confetti. `--language id` untuk naskah Indonesia, `en` untuk Inggris.
- Speed 100 normal (rentang 1–200); Shorts biasanya 100–110 biar energik, jangan sampai terdengar dikejar-kejar. Silvana memakai tempo 118.
- Generate PER ADEGAN (1 file = 1 adegan), nama file unik, jangan timpa file lama. Adegan salah ucap cukup generate ulang adegan itu.
- Karena aksen Amerika, Bahasa Indonesia-nya beraksen dan kadang tidak sempurna — dengarkan tiap adegan sebelum render, QA wajib.
- Audio hasil generate jadi asset repo, lalu render di GitHub Actions.
