undangan =set()
webinarA =set()
webinarB =set()

#input data undangan
data_undangan = input('masukan nama peserta undangan(untuk memisahkan pakek koma) : ')
undangan.update(map(str.strip, data_undangan.split(',')))

#yan ikut webinar a
data_A = input('masukan nama peserta webinar A : ')
webinarA.update(map(str.strip, data_A.split(',')))

#yang ikut webinar b
data_B = input('masukan nama peserta webinar B  ')
webinarB.update(map(str.strip, data_B.split(',')))


semua_peserta = webinarA | webinarB #union
keduanya_hadir = webinarA & webinarB #mengambil nama yang sama 
hanya_salah_satu = webinarA ^ webinarB #beda setangkup
tidak_hadir = undangan - semua_peserta

print('\n===hasil peserta yang ikut webinar===')
print('semua peserta kedua webinar:', (semua_peserta))
print('peserta yang hadir di kedua webinar:', (keduanya_hadir))
print('peserta yang hanya hadir di webinar disalah satu webinar: ', (hanya_salah_satu))
print('undangan yang tidak hadir webinar:', (tidak_hadir))