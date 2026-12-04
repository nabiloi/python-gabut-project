def func_baru(angka_min, angka_max):
    rekor_langkah=0
    rekor_angka=0
    juara_n_langkah = 0
    juara_n_angka = 0
    for n in range(angka_min, angka_max+1):
       angka = n
       lis_angka=[]
       while angka >1:
          lis_angka.append(angka)
          if angka%2==0:
             angka = int(angka/2)
          elif angka%2 == 1:
             angka = angka*3 + 1
       lis_angka.append(1)
       if len(lis_angka) -1 > rekor_langkah:
           rekor_langkah = len(lis_angka)-1
           juara_n_langkah = n
       if max(lis_angka) > rekor_angka:
           rekor_angka = max(lis_angka)
           juara_n_angka = n
    
    print(rekor_angka)
    print(rekor_langkah)
    print(juara_n_angka)
    print(juara_n_langkah)
func_baru()
