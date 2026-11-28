undangan =set()
webinarA =set()
webinarB =set()

data_undangan = input('masukan nama peserta undangan (pisahkan dengan koma): ')
undangan.update(map(str.strip, data_undangan.split(',')))

data_A = input('masukan nama peserta webinar A (pisahkan dengan koma): ')
webinarA.update(map(str.strip, data_A.split(',')))

data_B = input('masukan nama peserta webinar B (pisahkan dengan koma): ')
webinarB.update(map(str.strip, data_B.split(',')))

semua_peserta = webinarA | webinarB
keduanya_hadir = webinarA & webinarB 
hanya_salah_satu = webinarA ^ webinarB
tidak_hadir = undangan - semua_peserta

print('\n===hasil peserta yang ikut webinar===')
print('semua peserta kedua webinar:', (semua_peserta))
print('peserta yang hadir di kedua webinar:', (keduanya_hadir))
print('peserta yang hanya hadir di webinar disalah satu webinar: ', (hanya_salah_satu))
print('undangan yang tidak hadir webinar:', (tidak_hadir))