# Online Python - IDE, Editor, Compiler, Interpreter

def func_baru(n):
    angka = n
    hasil = 0 
    angkas = list(str(angka))
    if len(set(angkas)) == 1:
        return
    
    while angka != 6174:
       if angka < 1000:
           angka_str = ["0"] + list(str(angka))
       else:
           angka_str = list(str(angka))
       urut_besar = sorted(angka_str,reverse=True)
       urut_kecil = sorted(angka_str)
       
       angka_besar = int("".join(urut_besar))
       angka_kecil = int("".join(urut_kecil))
       
       angka = angka_besar - angka_kecil
       
       
       
       print(urut_besar)
       print(urut_kecil)
       print(angka_besar)
       print(angka_kecil)
       print(angka)
    
func_baru(1000)
