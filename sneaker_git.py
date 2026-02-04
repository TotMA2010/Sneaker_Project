from pprint import pprint


def kivalasztas(cipok):
    print('Add meg hogy milyen szempont szerint szortírozza a program a cipőket')
    print('1 - title')
    print('2 - color')
    print('3 - fullprice')
    print('4 - currentprice')
    print('5 - publishdate')
    valasztas = int(input('Válaszd ki a lehetőségek közül!  '))
    if valasztas == 5:
        pprint(sorted(cipok, key=date))
    elif valasztas == 4:
        pprint(sorted(cipok, key=currentprice))
    elif valasztas == 3:
        pprint(sorted(cipok, key=fullprice))
    elif valasztas == 1:
        pprint(sorted(cipok, key=lambda cipo: cipo['title'].strip('"')))
    elif valasztas == 2:
        pprint(sorted(cipok, key=lambda cipo: cipo['color'].strip('/')))
    else:
        print('Értelmezhetetlen szortírozási mód.')


def date(cipo):
    cipo_d = cipo['publish_date'].split('T')
    cipo_d = cipo_d[0].split('-')
    cipo_d = float(cipo_d[0]) + (float(cipo_d[1]) / 100) + (float(cipo_d[2]) / 10000)
    return cipo_d


def currentprice(cipo):
    return float(cipo['current_price'])


def fullprice(cipo):
    return float(cipo['full_price'])


def adatok_kulontarolasa(cipok):
    titels = []
    for adat in cipok:
        titel = adat['title']
        titels.append(titel)


def main():
    with open('Nike_shoes_2023-04-16.csv', 'r', encoding='utf-8') as forrasfajl:
        cipok = []
        for sor in forrasfajl:
            adatok = sor.strip().split(',')
            adat = {'title' : adatok[1],
                    'color' : adatok[4],
                    'full_price' : adatok[5],
                    'current_price' : adatok[6],
                    'publish_date' : adatok[9]}
            cipok.append(adat)
        cipok.remove(cipok[0])
        kivalasztas(cipok)


main()