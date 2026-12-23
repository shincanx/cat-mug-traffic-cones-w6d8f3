"""Area Closed, Nothing to See.

Entry gambar persegi untuk bounty make.fun
u-bryanphan-the-cat-clearly-did-not-knock-over-that-d5833c8d
("The Cat Clearly Did Not Knock Over That Mug").

Konsepnya bukan kucing yang kabur atau bersembunyi, melainkan
kucing yang mengambil alih TKP. Mug kopi sudah roboh, kopinya
tumpah mengkilap di meja dapur, dan alih-alih mengaku, si kucing
oranye duduk tegak di belakang tiga traffic cone mini berwarna
oranye yang mengelilingi tumpahan itu seperti petugas jalan yang
menutup satu lajur. Pesannya jelas tanpa satu kata pun teks:
area ditutup, silakan lewat, tidak ada yang perlu dilihat di sini.

Kenapa cone, bukan properti lain? Karena cone mengubah adegan
dari sekadar "kucing di samping mug roboh" menjadi prosedur
resmi yang absurd. Tiga cone kecil membentuk busur cordon yang
membaca sebagai batas kejadian, dan warna oranye cone berima
dengan bulu kucingnya, seolah seragam dinasnya memang sudah
matching sejak lahir. Humornya datang dari keseriusan prosedural
itu berhadapan dengan ekspresi kucing yang sama sekali tidak
merasa bersalah.

Komposisi perseginya disusun supaya joke terbaca dalam sekejap.
Kucing menempati tengah-atas frame sebagai subjek utama, mata
lebarnya menatap lurus ke kamera, satu paw terangkat santai
seperti gestur "berhenti, putar balik". Di sepertiga bawah,
mug yang tergeletak miring dan tumpahan kopi gelapnya menjadi
bukti kejadian, diapit cone di kiri, tengah, dan kanan sehingga
mata penonton bergerak dari wajah polos ke bukti lalu kembali
ke wajah polos itu. Cahaya pagi hangat dari jendela dapur
menjaga suasananya family-friendly: ini kenakalan rumah tangga,
bukan kekacauan.

Secara teknis program ini sengaja sangat sederhana dan hanya
memakai pustaka standar. Gambar final disimpan sebagai berkas
entry.png di root repo, di samping main.py ini, bukan ditanam
sebagai base64 di dalam kode. Saat grader menjalankan program,
main.py membaca byte PNG dari berkas di foldernya sendiri
(relatif terhadap __file__, jadi tidak tergantung direktori
kerja) lalu menulis byte yang sama persis ke entry.png di
dalam folder keluaran yang ditunjuk variabel lingkungan
MAKEFUN_OUTPUT_DIR. Tidak ada konversi, tidak ada resize,
tidak ada dependensi gambar pihak ketiga: apa yang tersimpan
di repo adalah persis apa yang dinilai juri, 1024x1024 piksel
dan jauh di bawah batas 1 MiB scorer.

Alur baca-tulisnya satu baris inti di fungsi main() di bawah.
Path sumber dibangun inline dari __file__ dan path tujuan
dibangun inline dari MAKEFUN_OUTPUT_DIR, supaya jelas bahwa
satu-satunya penulisan program ini adalah entry.png keluaran.

Detail kecil yang menjaga joke tetap bersih: tidak ada teks,
tanda, atau tulisan apa pun di dalam gambar. Cone-nya polos,
mug-nya tanpa slogan, dan paw yang terangkat sudah cukup
berbicara. Penonton tidak perlu membaca apa-apa; cukup melihat
wajah itu, lalu tumpahannya, lalu wajah itu lagi.
"""

import os
from pathlib import Path


def main() -> None:
    # Baca PNG final dari folder repo ini sendiri, lalu tulis
    # byte yang identik ke entry.png di folder keluaran grader.
    (Path(os.environ["MAKEFUN_OUTPUT_DIR"]) / "entry.png").write_bytes(
        (Path(__file__).parent / "entry.png").read_bytes()
    )


if __name__ == "__main__":
    main()
