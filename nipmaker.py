class bcolors:
    HEADER = '\033[95m'
    OKBLUE = '\033[94m'
    OKCYAN = '\033[96m'
    GREEN = '\033[32m'
    OKGREEN = '\033[92m'
    WARNING = '\033[93m'
    FAIL = '\033[91m'
    ENDC = '\033[0m'
    BOLD = '\033[1m'
    UNDERLINE = '\033[4m'

def nipmaker():
    minbyear = int(input('\n  Min birth year?: '))
    maxbyear = int(input('  Max birth year?: '))
    minbmonth = int(input('  Min birth month?: '))
    maxbmonth = int(input('  Max birth month?: '))
    mineyear = int(input('  Min employed year?: '))
    maxeyear = int(input('  Max employed year?: '))
    minemonth = int(input('  Min employed month?: '))
    maxemonth = int(input('  Max employed month?: '))
    minday = 1
    maxday = 31
    maxunique = int(input('Max unique number?(1-999): '))
    gender = input('Target gender? \n1. Male\n2. Female\n3. Unknown \n Input: ')
    if gender == 1: gender=[1]
    if gender == 2: gender=[2]
    if gender == 3: gender=[1,2]

    byear = []
    eyear = []
    bmonth = []
    emonth = []
    if minbyear == maxbyear: byear = [minbyear]
    elif minbyear != maxbyear: byear = [minbyear,maxbyear]

    if mineyear == maxeyear: eyear = [mineyear]
    elif mineyear != maxeyear: eyear = [mineyear, maxeyear]

    if minbmonth == maxbmonth: bmonth = [minbmonth]
    elif minbmonth != maxbmonth: bmonth = [minbmonth, maxbmonth]

    if minemonth == maxemonth: emonth = [minemonth]
    elif minemonth != maxemonth: emonth = [minemonth, maxemonth]

    filename = input('File name?: ')
    wordlist = open(f"{filename}.txt",'w')

    def run(): 
        for g in range(1, maxunique):
            if int(g)<10: g="00"+str(g)
            elif int(g)<100: g="0"+str(g)
            for f in gender:
                for e in emonth:
                    if int(e)<10:e="0"+str(e)
                    for d in eyear:
                        for c in range(minday,maxday):
                            if int(c)<10:c="0"+str(c)
                            for b in bmonth:
                                if int(b)<10:b="0"+str(b)
                                for a in byear:
                                    
                                    result=(str(a)+str(b)+str(c)+str(d)+str(e)+str(f)+str(g))
                                    wordlist.write(f"{result}\n")
                                    print(bcolors.OKGREEN + result)
        wordlist.close
    run()



print(bcolors.OKBLUE + r"""

                                                                                                             
NNNNNNNN        NNNNNNNNIIIIIIIIIIPPPPPPPPPPPPPPPPP   MMMMMMMM               MMMMMMMM               AAA               KKKKKKKKK    KKKKKKKEEEEEEEEEEEEEEEEEEEEEERRRRRRRRRRRRRRRRR   
N:::::::N       N::::::NI::::::::IP::::::::::::::::P  M:::::::M             M:::::::M              A:::A              K:::::::K    K:::::KE::::::::::::::::::::ER::::::::::yo::::::R  
N::::::::N      N::::::NI::::::::IP::::::PPPPPP:::::P M::::::::M           M::::::::M             A:::::A             K:::::::K    K:::::KE::::::::::::::::::::ER::::::RRRRRR:::::R 
N:::::::::N     N::::::NII::::::IIPP:::::P     P:::::PM:::::::::M         M:::::::::M            A:::::::A            K:::::::K   K::::::KEE::::::EEEEEEEEE::::ERR:::::R     R:::::R
N::::::::::N    N::::::N  I::::I    P::::P     P:::::PM::::::::::M       M::::::::::M           A:::::::::A           KK::::::K  K:::::KKK  E:::::E       EEEEEE  R::::R     R:::::R
N:::::::::::N   N::::::N  I::::I    P::::P     P:::::PM:::::::::::M     M:::::::::::M          A:::::A:::::A            K:::::K K:::::K     E:::::E               R::::R     R:::::R
N:::::::N::::N  N::::::N  I::::I    P::::PPPPPP:::::P M:::::::M::::M   M::::M:::::::M         A:::::A A:::::A           K::::::K:::::K      E::::::EEEEEEEEEE     R::::RRRRRR:::::R 
N::::::N N::::N N::::::N  I::::I    P:::::::::::::PP  M::::::M M::::M M::::M M::::::M        A:::::A   A:::::A          K:::::::::::K       E:::::::::::::::E     R:::::::::::::RR  
N::::::N  N::::N:::::::N  I::::I    P::::PPPPPPPPP    M::::::M  M::::M::::M  M::::::M       A:::::A     A:::::A         K:::::::::::K       E:::::::::::::::E     R::::RRRRRR:::::R 
N::::::N   N:::::::::::N  I::::I    P::::P            M::::::M   M:::::::M   M::::::M      A:::::AAAAAAAAA:::::A        K::::::K:::::K      E::::::EEEEEEEEEE     R::::R     R:::::R
N::::::N    N::::::::::N  I::::I    P::::P            M::::::M    M:::::M    M::::::M     A:::::::::::::::::::::A       K:::::K K:::::K     E:::::E               R::::R     R:::::R
N::::::N     N:::::::::N  I::::I    P::::P            M::::::M     MMMMM     M::::::M    A:::::AAAAAAAAAAAAA:::::A    KK::::::K  K:::::KKK  E:::::E       EEEEEE  R::::R     R:::::R
N::::::N      N::::::::NII::::::IIPP::::::PP          M::::::M               M::::::M   A:::::A             A:::::A   K:::::::K   K::::::KEE::::::EEEEEEEE:::::ERR:::::R     R:::::R
N::::::N       N:::::::NI::::::::IP::::::::P          M::::::M               M::::::M  A:::::A               A:::::A  K:::::::K    K:::::KE::::::::::::::::::::ER::::::R     R:::::R
N::::::N        N::::::NI::::::::IP::::::::P          M::::::M               M::::::M A:::::A                 A:::::A K:::::::K    K:::::KE::::::::::::::::::::ER::::::R     R:::::R
NNNNNNNN         NNNNNNNIIIIIIIIIIPPPPPPPPPP          MMMMMMMM               MMMMMMMMAAAAAAA                   AAAAAAAKKKKKKKKK    KKKKKKKEEEEEEEEEEEEEEEEEEEEEERRRRRRRR     RRRRRRR
      """ + bcolors.BOLD + bcolors.FAIL)
print('                                                                  !!FOR EDUCATIONAL AND AUTHORIZED PURPOSES ONLY!!' + bcolors.WARNING)
print('                                                                      By MuhammadZulkarnainBurhan' + bcolors.OKCYAN)
while True:
    print(bcolors.OKCYAN + '  1. About \n  2. Nipmaker \n  3. Abort')
    usrInput = input('YOU: ')
    if usrInput == '3':
        break

    if usrInput == '1':
        print('\n \n')
        print( 'LANGUAGE: \n  1. English \n  2. Indonesia')
        usrInput = input('YOU: ')
        if usrInput == '1':
            print(bcolors.OKBLUE + f""" As we know, an employee identification number (NIP) consists of 18 digits. These digits are not random but follow a specific sequence: 
                    the first 8 digits represent the date of birth;
                    the next 6 digits indicate the year and month the employee was appointed as a probationary civil servant (CPNS);
                    the following 1 digit denotes the employee's gender;
                    and the final 3 digits serve as a sequence number to prevent duplicate identification numbers.
                    YYYYMMDD YYYYMM G SSS
                    Example: 199910112015031002
            From that alone allow us to know their birthday, the day they was appointed as a probationary civil servant, and their gender,
            if from their NIP we can know all that, that mean it works the other way around, knowing their birthday and gender allow us to guess their NIP,
            even better if you know the year and month they became CPNS.
            """ + bcolors.WARNING + '\n         GUIDE \n' + bcolors.OKBLUE + f"""
            Nah, this tool works by making a worldlist based on your inputs, example:
            Min Birth Years: 2000,
            Max Birth Years: 2000,
            Min Birth Months: 5,
            Max Birth Months: 5,
            if you know the employee birthday, then make the min and max have the same value, else,
            Min Birth Years: 2000,
            Max Birth Years: 2003,
            Min Birth Months: 5,
            Max Birth Months: 12,
            if you dont know, you can input 2 different values, the first or min is where the tool will start counting,
            if it reaches the max, it will be done or move to next parameter,
            like, the tool start at year 2000 month 5, it will increase by 1 until it reaches the max month,
            which is 12, if it reaches 12, it will start from 5 again, but at different year, year 2001, month 5.

            """ + bcolors.OKCYAN)
        if usrInput == '2':
            print(bcolors.OKBLUE + f"""Seperti yang kita tahu, nomor induk pegawai terdiri dari 18 digit angka, angkanya bukan acak, tapi berurut,
                    8 digit pertama itu tanggal lahir
                    6 digit berikutnya itu tahun dan bulan pegawai tersebut diangkat jadi cpns
                    1 digit berikutnya itu jenis kelamin pegawai
                    dan 3 digit terakhir adalah nomor urut untuk mencegah nip duplikat.
                    Contoh: 199910112015031002
            Dari data tersebut saja, kita bisa mengetahui tanggal lahir, tanggal pengangkatan sebagai calon pegawai negeri sipil (CPNS), serta jenis kelamin yang bersangkutan.
            Jika melalui NIP kita bisa mengetahui semua informasi tersebut, maka berlaku pula sebaliknya, 
            dengan mengetahui tanggal lahir dan jenis kelamin seseorang, kita dapat memperkirakan NIP-nya.
            Akan lebih akurat lagi jika Anda mengetahui tahun dan bulan saat orang tersebut diangkat menjadi CPNS.""" 
            + bcolors.WARNING + '\n\n   CARA MENGGUNAKAN \n' + bcolors.OKBLUE + f"""
            Jadi, alat ini bekerja dengan membuat daftar (wordlist) berdasarkan input yang Anda berikan. Contohnya:
            Min Birth Years: 2000,
            Max Birth Years: 2000,
            Min Birth Months: 5,
            Max Birth Months: 5,
            Jika Anda mengetahui tanggal lahir karyawan tersebut, atur nilai minimum dan maksimum agar sama. Jika tidak, Anda bisa menggunakan rentang, misalnya:
            Min Birth Years: 2000,
            Max Birth Years: 2003,
            Min Birth Months: 5,
            Max Birth Months: 12,
            Jika Anda tidak mengetahui tanggal pastinya, Anda dapat memasukkan dua nilai yang berbeda. Nilai pertama (minimum) adalah titik awal alat ini mulai melakukan penghitungan.
            Setelah mencapai nilai maksimum, proses akan selesai atau berlanjut ke parameter berikutnya.
            Sebagai contoh, alat ini akan mulai dari tahun 2000 bulan 5, lalu menambah angkanya satu per satu hingga mencapai bulan maksimum, yaitu 12.
            Begitu mencapai bulan 12, alat ini akan kembali ke bulan 5, namun pada tahun berikutnya, yaitu tahun 2001 bulan 5.
            """ + bcolors.OKCYAN)
    if usrInput == '2':
        nipmaker()

