#tebak2 an angka python dengan nyawa 
import numpy as np

def tebakrandom():
    angka = np.random.randint(1,101)
    nyawa = 8
    tebakan = 0
    is_running = True
    while is_running:
        tebakan = int(input("angka tebakan?: "))
        print("nyawamu :", nyawa)
        if tebakan > angka:
            print("lebih rendah")
            nyawa -= 1
        elif tebakan < angka:
            print("lebih tinggi")
            nyawa -= 1
        else:
            is_running = False
            print("Kamu menang!")
        if nyawa == 0:
            is_running = False
            print(f"Angkanya adalah : {angka}, dan nyawamu habis!")

tebakrandom()
