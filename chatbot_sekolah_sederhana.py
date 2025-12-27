kata_kunci = {"jadwal", "nilai", "guru"}


def chatbot_response(pesan):
    pesan_siswa = pesan.lower()


    for kata in kata_kunci:
        if kata in pesan_siswa:
            if kata == "jadwal":
                return "Jadwal hari ini: TJKN, Basis Data, dan Matematika."
            elif kata == "nilai":
                return "Nilai terakhir kamu: TJKN = 89, Basis Data = 85, dan Matematika = 86."
            elif kata == "guru":
                return "Guru yang mengajar hari ini: Pak Irfan, Bu Hari, dan Bu Murti."
            
    return "Kata kunci tidak dikenali."
            
            
while True:
    pesan = input("Kamu: ").strip()
    if pesan.lower() == "selesai":
        print("Bot:Terimakasih, sampai jumpa!")
        break

    respon = chatbot_response(pesan)
    print("Bot: ", respon)
