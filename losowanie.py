import random
import time

ekipa = ["Damian", "Daniel", "Natalia", "Marzena", "Ala", "Janek", "Maciej",
         "Paweł", "Weronika", "Marek", "Bartek", "Bartek2", "Oliwia"]


def losuj(pajace):
    while True:
        kopia = pajace[:]
        random.shuffle(kopia)
        ok = True
        for i in range(len(pajace)):
            if pajace[i] == kopia[i]:
                ok = False
                break
        if ok:
            break

    pary = list(zip(pajace, kopia))
    random.shuffle(pary)  
    return pary



dl = max(len(x) for x in ekipa)

def kreci_sie(tekst, wynik, z_kogo):
    ile = random.randint(14, 18)
    czas = 0.03
    for i in range(ile):
        if i == ile - 1:
            imie = wynik
        else:
            imie = random.choice(z_kogo)
        print("\r" + tekst + imie.ljust(dl), end="", flush=True)
        time.sleep(czas)
        czas = czas * 1.12
    time.sleep(0.3)


pary = losuj(ekipa)
kto_zostal = ekipa[:]
komu_zostal = ekipa[:]

for kto, komu in pary:
    kreci_sie("", kto, kto_zostal)
    kto_zostal.remove(kto)

    do_wyboru = []
    for x in komu_zostal:
        if x != kto:
            do_wyboru.append(x)
    if len(do_wyboru) == 0:
        do_wyboru = [komu]

    kreci_sie(kto.ljust(dl) + "  ->  ", komu, do_wyboru)
    komu_zostal.remove(komu)
    print()
    time.sleep(0.4)
