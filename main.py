def podziel_na_kawalki(tekst):
    wynik = []
    i = 0

    while i < len(tekst):
        znak =  tekst[i]

        # bez spacji
        if znak == " ":
            i += 1

        # liczba ujemna albo odejmowanie
        elif znak == "-":
            # znak po minusie
            j = i + 1
            while j < len(tekst) and tekst[j] == " ":
                j += 1

            poprzedni = wynik[-1] if wynik else None
            czy_ujemna = (len(wynik) == 0 or poprzedni in ["(", "+", "-", "*", "/"]) and j < len(tekst) and (tekst[j].isdigit() or tekst[j] == ".")

            if czy_ujemna:
                liczba = "-"
                i = j # wracamy na cyfre albo kropke
                while i < len(tekst) and (tekst[i].isdigit() or tekst[i] == "."):
                    liczba = liczba + tekst[i]
                    i += 1

                if "." in liczba:
                    wynik.append(float(liczba))
                else:
                    wynik.append(int(liczba))
            else:
                # zwyczajne odejmowanie
                wynik.append("-")
                i += 1

        # zwykłe znaki
        elif znak in "+*/()":
            wynik.append(znak)
            i += 1
        # liczby dodatnie
        elif znak.isdigit() or znak == ".":
            liczba = ""
            while i < len(tekst) and (tekst[i].isdigit() or tekst[i] == "."):
                liczba = liczba + tekst[i]
                i += 1

            if "." in liczba:
                wynik.append(float(liczba))
            else:
                wynik.append(int(liczba))
        # cokolwiek innego to błąd
        else:
            print("Użyto złego znaku: ", znak)
            return None

    return wynik

def na_onp(tokens):
    wyjscie = []
    stos = []

    # priorytety działań
    priorytet = {
        "+": 1,
        "-": 1,
        "*": 2,
        "/": 2,
    }

    if kawalki is None:
        return

    for token in tokens:
        # liczba idzie od razu na wyjscie
        if isinstance(token, (int, float)):
            wyjscie.append(token)
        # nawias idze na stos
        elif token == "(":
            stos.append(token)
        # ciekawe kto to przeczyta
        elif token == ")":
            while stos and stos[-1] != "(":
                wyjscie.append(stos.pop())
            # jeśli nie było otwierającego nawiasu to jeset błąd w nawaisach
            if not stos:
                print("Za dużo nawiasów zamykających!!!")
                return None

            stos.pop() # usuwa nawias (

        # operator działania
        elif token in priorytet:
            while (stos and stos[-1] != "(" and stos[-1] in priorytet and priorytet[stos[-1]] >= priorytet[token]):
                wyjscie.append(stos.pop())

            stos.append(token)
        # usuwamy stos
    while stos:
        if stos[-1] == "(":
            print("Za dużo nawiasów otwierających!!!")
            return None
        wyjscie.append(stos.pop())

    return wyjscie

def oblicz_onp(onp):
    stos = []

    if kawalki is None:
        return

    for element in onp:
        # jesli to liczba to idzie na stos
        if isinstance(element, (int, float)):
            stos.append(element)
        # jeśli to operator to ściągamy dwie liczby i obliczamy
        elif element in "+-*/":
            if len(stos) < 2:
                print("Niepoprawne wyrażenie")
                return None

            b = stos.pop() # prawa liczba
            a = stos.pop() # lewa liczba

            if element == "+":
                wynik = a + b
            elif element == "-":
                wynik = a - b
            elif element == "*":
                wynik = a * b
            elif element == "/":
                if b == 0:
                    print("Dzielenie przez zero jest nielegalne")
                    return None
                wynik = a / b
            # wynik wraca na stos jako nowa liczba
            stos.append(wynik)

    if len(stos) != 1:
        print("Niepoprawne wyrażenie matematyczne!!1")
        return None
    return stos[0]



kawalki = podziel_na_kawalki(input("Podaj co chcesz policzyć: "))
onp = na_onp(kawalki)
wynik = oblicz_onp(onp)
print(f"Tokeny: {kawalki}")
print(f"Onp: {onp}")
print(f"Wynik: {wynik}")
