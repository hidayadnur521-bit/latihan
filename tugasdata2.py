hari_pertama = {"keju", "tepung", "garam", "gula", "coklat"}
hari_kedua = {"garam", "gula", "coklat", "kecap" }
hari_kedua.add("keju")
barang_sama = hari_pertama.intersection(hari_pertama)
print("barang yang sama:", barang_sama)
hanya_hari_pertama = hari_kedua.difference(hari_kedua)
print("hanya di hari pertama:", hanya_hari_pertama)
hari_pertama.remove("garam")
hanya_hari_kedua = hari_kedua.difference(hari_pertama)
print("hanya_hari_kedua:", hanya_hari_kedua)
barang_tidak_sama = (hari_pertama.symmetric_difference(hari_kedua))
print("barang_tidak_sama:", barang_tidak_sama)
print("pembelian_hari_pertama:", hari_pertama)
print("pembelian_hari_kedua:", hari_kedua)