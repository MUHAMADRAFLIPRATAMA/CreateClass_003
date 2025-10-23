class persegiPanjang :
    def __init__(self, p, l):
        self.p = p
        self.l = l
        def luasPersegiPanjang(self) :
            return self.p * self. l
        
        def kelilingPersegiPangajang(self) :
            return 2 * (self.p + self.l)
        
        def __str__(self):
            return f"Persegi panjang dibuan dengan panjang = {self.p} dan lebar = {self.l}"
        try :
            panjang = int(input("isikan Panjang :"))
            lebar = int(input("Isikan Lebar :"))

            pp = persegiPanjang(panjang, lebar)

            luas = pp.luasPersegiPanjang()
            print(f"Luas Persegi Panjang = (Luas)")

            keliling = pp.kelilingPersegiPanjang()
            print(f"keliling persegi panjang = {keliling}")


        except ValueError :
            print("Input harus berupa angka")