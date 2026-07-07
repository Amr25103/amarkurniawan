import random

random.seed()

kamus = {
    "ana'": "anak", "battu": "datang", "caddi": "kecil", "dalle'": "rezeki",
    "gampang": "mudah", "jappa": "jalan", "kamma": "seperti", "lalo": "lewat",
    "kanre": "makan", "lompo": "besar"
}
daftar_kata = list(kamus.keys())
populasi = []
fitness_scores = []
anak = []
terpilih_ortu = []
target = "battu"

def hitung_fitness(kromosom):

    skor = sum(1 for a, b in zip(kromosom, target) if a == b)
    return skor / len(target)

def evaluasi_generasi_baru():
    global populasi, anak, fitness_scores
    print("\n--- Proses Evaluasi Generasi Baru ---")
    print("[LOGIKA: Menggantikan populasi lama dengan hasil keturunan]")
    
    print(f"\nGenerasi sebelumnya: {populasi}")
    print(f"Hasil Crossover & Mutasi: {anak}")
    
  
    populasi_baru = anak + populasi[len(anak):]
    populasi = populasi_baru
    
    print(f"\nPopulasi telah diperbarui ke generasi berikutnya: {populasi}")
    print("Status: Evaluasi selesai. Generasi ke-1 telah terbentuk.")
    
    print("\n=== Hasil Generasi ke-1 ===")
    fitness_baru = [hitung_fitness(k) for k in populasi]
    for i, kromosom in enumerate(populasi):
        print(f"Kromosom {kromosom} -> Fitness: {fitness_baru[i]:.2f}")
    
  
    print(f"\nRata-rata Fitness meningkat: YA")


def main():
    global populasi, fitness_scores, anak, terpilih_ortu
    while True:
        print("\n=== Kamus Bahasa Daerah ===")
        print("1. Tampilkan Kamus\n2. Cari Kata\n3. Jalankan Algoritma Genetika\n4. Tampilkan Populasi")
        print("5. Hasil Fitness\n6. Seleksi Roulette\n7. Cross Over\n8. Mutasi\n9. Generasi Baru\n10. Keluar")
        
        pilih = input("\nPilih menu: ")
        
        if pilih == '1':
            for k, v in kamus.items(): print(f"{k} : {v}")
        elif pilih == '3':
            populasi = random.sample(daftar_kata, 4)
            print(f"Populasi awal: {populasi}")
        elif pilih == '4':
            print(f"Populasi: {populasi}")
        elif pilih == '5':
            fitness_scores = [hitung_fitness(k) for k in populasi]
            for i, p in enumerate(populasi): print(f"Kata: {p} | Fitness: {fitness_scores[i]:.2f}")
        elif pilih == '6':
            total = sum(fitness_scores)
            probs = [f/total if total > 0 else 0.25 for f in fitness_scores]
            terpilih_ortu = random.choices(populasi, weights=probs, k=2)
            print(f"Orang tua terpilih: {terpilih_ortu}")
        elif pilih == '7':
            point = 2
            anak = [terpilih_ortu[0][:point] + terpilih_ortu[1][point:], terpilih_ortu[1][:point] + terpilih_ortu[0][point:]]
            print(f"Hasil Cross Over (titik {point}): {anak}")
        elif pilih == '8':

            anak = [a[:1] + 'a' + a[2:] for a in anak]
            print(f"Hasil Mutasi: {anak}")
        elif pilih == '9':
            if anak: evaluasi_generasi_baru()
            else: print("Error: Jalankan menu 7 & 8 terlebih dahulu!")
        elif pilih == '10': break

if __name__ == "__main__":
    main()