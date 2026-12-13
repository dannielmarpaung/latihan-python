keranjangbuah1 = {"jeruk", "anggur", "apel", "durian", "pisang"}
keranjangbuah2 = {"belimbin", "durian", "strawberry", "bluberry"}
keranjangbuah3 = {"semangka", "anggur", "strawberry", "bluberry"}

#irisan keranjangbuah1 dan keranjangbuah2
parcel = keranjangbuah1.intersection(keranjangbuah2)
print("isi parcel:", parcel)

#selisih simetris parcel dan keranjang buah3
createselai = parcel.symmetric_difference(keranjangbuah3)
print("isi createselai:", createselai)

#jumlah elemen createselai
jumlah = 0 
for buah in createselai:
    jumlah = jumlah + 1
print("jumlah buah:", jumlah)

#nama buah terpanjang 
terpanjang = ""
for buah in createselai:
    if len(buah) > len(terpanjang):
        terpanjang = buah
print("nama buah terpanjang:", terpanjang)
