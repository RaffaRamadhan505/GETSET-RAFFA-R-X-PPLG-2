from sistem_kasir import Produk, Keranjang

p1 = Produk("Kopi Kenangan", 25000, 10)
p2 = Produk("Susu UHT", 18000, 5)
p3 = Produk("mie ayam geprek", 250000, 2)

# pakai setter lewat constructor
keranjang_saya = Keranjang(member=True)

# atau bisa juga set setelah dibuat
# keranjang_saya.member = True

# cek pakai getter
print("Status member:", keranjang_saya.member)

keranjang_saya.tambah_produk(p1, 2)
keranjang_saya.tambah_produk(p2, 8)
keranjang_saya.tambah_produk(p3, 1)

keranjang_saya.cetak_struk()
keranjang_saya.bayar(300000)