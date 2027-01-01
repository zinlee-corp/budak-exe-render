# JisooExe Render

Repo render video IT vertikal 60 detik (1080×1920) di **GitHub
Actions** — gratis untuk repo publik, tanpa Remotion/Blender, cukup
Python + Pillow + ffmpeg.

Gaya resmi (default): **motion-graphic diorama teknis 2.5D** —
background grid blueprint gelap, laptop di atas lempengan berwarna,
chip progres tahap di atas, aksen warna per adegan, objek
panel/kubus/folder/server/HP yang slide/pop-in, label teknis
monospace, caption karaoke pill hitam (kata aktif putih, berikutnya
abu), watermark tengah transparan 30%. Gaya lama panel gelap tetap
bisa dipilih dengan `"gaya": "panel"`.

Fork repo ini, tulis satu file JSON + audio narasi per adegan, push,
lalu unduh MP4 dari artifact Actions. Selesai.

## Cara fork & pakai

1. **Fork** repo ini ke akun GitHub kamu (tombol *Fork* di kanan atas).
   Di fork kamu, buka tab **Actions** dan aktifkan workflow bila diminta
   ("I understand my workflows, go ahead and enable them").
2. **Siapkan audio narasi per adegan di luar Actions** (lihat batasan di
   bawah): satu file MP3 per adegan, taruh di `assets/<nama-job>/`,
   misalnya `assets/video-010/adegan-01.mp3`.
3. **Tulis job** `jobs/<nama-job>.json` (format di bawah; contoh nyata
   ada di `jobs/contoh.json`).
4. **Push** ke branch `main`. Workflow `Render JisooExe` jalan otomatis
   untuk job yang berubah. Atau jalankan manual: tab **Actions** →
   *Render JisooExe* → *Run workflow* → isi nama job (kosong = semua).
5. **Unduh hasil**: buka run yang sukses → bagian *Artifacts* →
   `jisooexe-render-<sha>` berisi MP4 di folder `out/`. Artifact
   disimpan **14 hari**.

Render sukses = run Actions hijau **dan** artifact MP4 ada + lolos
ffprobe 1080×1920 (workflow sudah memverifikasi ini; run hijau tanpa
artifact bukan sukses).

## Format job JSON

```json
{
  "judul": "Password Lu Mungkin Sudah Bocor",
  "hook": "Password lu bocor?",
  "gaya": "diorama",
  "watermark": "@JisooExe",
  "musik": true,
  "tahap": [
    {"nama": "PASSWORD", "aksen": "hijau"},
    {"nama": "OTP", "aksen": "kuning"},
    {"nama": "BACKUP", "aksen": "biru"}
  ],
  "adegan": [
    {
      "narasi": "Kalimat persis yang dibacakan di adegan ini.",
      "caption": "Teks caption di layar (boleh lebih pendek dari narasi)",
      "audio": "assets/video-010/adegan-01.mp3",
      "tahap": 0,
      "label": "PASSWORD",
      "visual": {"judul": "cek", "baris": ["email@contoh.id", "3 kebocoran (contoh)"]},
      "objek": [
        {"tipe": "kubus", "label": "****"},
        {"tipe": "panel", "label": "12+ KARAKTER"}
      ]
    }
  ]
}
```

| Field | Wajib | Keterangan |
|---|---|---|
| `judul` | ya | Judul video (untuk log; tidak tampil di layar) |
| `hook` | tidak | Teks besar di adegan pertama (±3 detik), ≤6 kata |
| `gaya` | tidak | `diorama` (default, gaya resmi) \| `panel` (gaya lama) |
| `tahap` | tidak | Chip progres: daftar nama atau `{nama, aksen}`. Default diturunkan dari adegan |
| `watermark` | tidak | Teks tengah frame opacity 30%. Default `@JisooExe`; `""` untuk mematikan |
| `musik` | tidak | Musik synth rendah di bawah narasi. Default `true` |
| `contoh` | tidak | `true` hanya untuk job tes tanpa audio |
| `adegan[].narasi` | ya | Kalimat yang dibacakan; caption default dari sini |
| `adegan[].caption` | tidak | Caption layar bila beda dari narasi |
| `adegan[].audio` | ya* | Path MP3 relatif root repo. *Wajib untuk job nyata |
| `adegan[].durasi_detik` | tidak | Hanya untuk adegan contoh tanpa audio |
| `adegan[].tahap` | tidak | Indeks chip progres (0-based) atau nama tahap. Default: urutan adegan |
| `adegan[].aksen` | tidak | Warna aksen adegan: nama (`hijau`/`kuning`/`biru`/`ungu`/`oranye`/`pink`/`merah`) atau hex `#rrggbb`. Default: aksen tahap |
| `adegan[].label` | tidak | Label teknis monospace di atas laptop. Default: nama tahap |
| `adegan[].objek` | tidak | Maks. 4 objek `{tipe, label, baris}`; tipe `panel` \| `kubus` \| `folder` \| `server` \| `hp` \| `daftar` \| `terminal` \| `kartu`. Default diturunkan dari `visual` |
| `adegan[].visual.judul` | tidak | Judul/label layar laptop |
| `adegan[].visual.baris` | tidak | Baris teks di layar laptop, muncul bertahap (maks. 4 tampil) |

Durasi tiap adegan **diukur dari file audionya** (ffprobe), visual dan
caption mengikuti audio — bukan sebaliknya. Caption karaoke tampil per
chunk ±6 kata; kata aktif putih terang, kata berikutnya abu, timing
proporsional panjang kata dalam durasi adegan. Objek masuk
slide/pop-in bertahap dan naik-turun ringan (bobbing).

Job lama tanpa field baru tetap jalan: chip, aksen, label, dan objek
diturunkan otomatis dari `visual` tiap adegan.

Patokan naskah: ±130 kata narasi ≈ 60 detik pada kecepatan TTS umum
(ukur kecepatan voice kamu sendiri; jangan menebak durasi).

## Batasan (penting)

- **TTS dibuat di luar Actions.** Renderer ini tidak memanggil layanan
  suara apa pun. Buat MP3 per adegan dengan alatmu sendiri (TTS lokal,
  layanan berbayar, rekaman sendiri), lalu commit MP3-nya sebagai aset.
  Satu adegan = satu file, supaya kalimat yang salah ucap bisa dibuat
  ulang sendiri tanpa mengulang semua.
- **Tidak ada secret di repo.** Jangan commit API key, token, password,
  atau file `.env`. Workflow hanya butuh `permissions: contents: read`
  dan tidak membaca secret apa pun. Repo publik = semua file terlihat
  publik, termasuk naskah dan audio yang kamu commit.
- **Data contoh saja di layar.** Email, IP, key, nama, dan angka yang
  tampil harus karangan berlabel contoh — jangan data asli siapa pun.
- Output: MP4 1080×1920, 30fps, H.264 yuv420p, AAC 48 kHz, loudness
  dinormalisasi ±−14 LUFS (true peak ≤ −1,5 dBTP). Musiknya synth
  bawaan renderer, bukan track berlisensi.

## Struktur folder

```
.
├── .github/workflows/render.yml   # workflow Actions (push jobs/** + manual)
├── renderer/render.py             # renderer Python+Pillow+ffmpeg
├── jobs/
│   └── contoh.json                # job tes gaya diorama 3 tahap 15 detik, tanpa audio
├── assets/                        # MP3 narasi per adegan: assets/<job>/adegan-XX.mp3
├── skills/                        # 15 skill untuk agent AI (daftar di bawah)
└── out/                           # hasil render lokal (tidak di-commit)
```

## Render lokal (tanpa GitHub)

Butuh Python 3.10+, Pillow, ffmpeg, font DejaVu:

```bash
pip install pillow
# Debian/Ubuntu: sudo apt install ffmpeg fonts-dejavu-core
python3 renderer/render.py jobs/contoh.json
# hasil: out/contoh.mp4
ffprobe out/contoh.mp4
```

## Skill untuk agent

Folder `skills/` berisi 15 playbook untuk agent AI. Salin folder skill
yang kamu butuhkan ke tempat skill agent kamu, atau tunjuk agent
membaca file `SKILL.md`-nya sebelum bekerja. Semua versi di repo ini
sudah digenerikkan (tanpa akun/nama pribadi) — sesuaikan aturan mainnya
dengan channel dan persetujuanmu sendiri.

| Skill | Kegunaan singkat |
|---|---|
| `github_actions_narrated_video` | Playbook utama repo ini: naskah → voice terukur → JSON job → push → verifikasi artifact → QA |
| `faceless_youtube_playbook` | Strategi channel Shorts narasi: satu pertanyaan per video, hook/rehook, evaluasi retention/CTR, guard konten berulang |
| `remotion_narrated_shorts` | Template Remotion per-scene JSON sebagai alternatif renderer (bukan skill resmi Remotion) |
| `ai-antigravity-clipping-skill` | Potong video panjang jadi Shorts vertikal: mode range persis atau scoring momen, caption per kata, QA crop |
| `short_video_edit_qa` | Checklist QA edit video pendek: frame pembuka rapat, field brief persis, kontras caption, transkrip file final |
| `saved_voice_identity_check` | Identifikasi voice yang sudah disimpan/dikunci sebelum minta setup TTS eksternal |
| `generated_image_detail_check` | Cek detail gambar hasil generate/edit terhadap daftar koreksi, crop region, jangan klaim beres tanpa inspeksi |
| `muse-video` | Pra-produksi video AI: konsep, naskah, storyboard, art direction, prompt siap model (tanpa render/generate) |
| `social_publishing_session_preflight` | Preflight posting terjadwal: brief live, sesi login, egress, kuota submit, verifikasi perangkat, audit duplikat |
| `social_performance_baseline_audit` | Audit performa akun reach kecil: baseline terkontaminasi, denominator rate, geografi audiens |
| `agent_bounty_quota_submissions` | Sweep bounty agent: verifikasi scope limit/kuota, ranking hadiah-deadline, self-test, secret hygiene bundle |
| `blender-diorama-3d` | Jalur upgrade 3D asli di Blender untuk diorama Shorts: fase bergate + bukti render + pengukuran (adaptasi prinsip blender-game-skills, MIT) |
| `animation-motion-principles` | Prinsip motion graphic explainer: beat sync narasi, easing/anticipation, caption karaoke, QA dua gate (tulisan sendiri) |
| `animation-tools-evaluation` | Evaluasi 16 alat animasi (stickman skill, Motion Canvas, Zdog, Konva, GSAP, Remotion, HyperFrames): lisensi, verdict untuk pipeline diorama, jalur upgrade |
| `trading_competition_bot_reliability` | Bot kompetisi trading yang tahan VM/proxy restart: pacing target, cap risiko, rekonsiliasi API |

Catatan: `ai-antigravity-clipping-skill` dan `muse-video` menyebut
file pendukung (`scripts/`, `references/`) dari paket aslinya yang
tidak ikut disertakan di repo ini — `SKILL.md`-nya tetap berguna
sebagai metode, tapi perintah script-nya butuh paket lengkapnya.

## Lisensi

MIT — lihat `LICENSE`. Konten video yang kamu buat dengan repo ini
milik kamu; pastikan naskah, suara, dan asetmu sendiri berhak kamu pakai.
