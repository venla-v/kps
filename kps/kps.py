import random
import tkinter as tk
from tkinter import filedialog

from PIL import ImageTk, Image

aloitus_ikkuna = None
peli_ikkuna = None

# Ladataan kuvat
def lataaKuva(sijainti):
    global kuvat
    # Ladataan kuvat, muokataan kokoa ja muutetaan oikeaan tiedostomuotoon
    kuva = Image.open(sijainti)
    kuva = kuva.resize((100,100))
    kuva = ImageTk.PhotoImage(kuva)
    return kuva

# Luodaan napit peliä varten
def luoNappi(kuva, numero, row, column):
    # Asetetaan kuva nappiin.
    # Määritetään, mitä aliohjelmalle viedään, kun nappia painetaan.
    nappi = tk.Button(peli_ikkuna, image=kuva, command=lambda: kumpiVoittaa(numero))
    # Asetetaan nappi oikeaan kohtaan
    nappi.grid(row=row, column=column, padx=10)

# Luodaan kuvalliset labelit peliä varten
def luoLabel(kuva, row, column):
    label = tk.Label(peli_ikkuna, image=kuva)
    label.grid(row=row, column=column, pady= 20, padx=10)
    return label

# Määritetään mitä tapahtuu, kun peli alkaa
def peliAlkaa():
    # Suljetaan aloitusikkuna
    global aloitus_ikkuna, peli_ikkuna
    global kivikuva, paperikuva, saksetkuva, arvottu, pelattu
    global pelaaja, kone
    global ohjeet, voittoteksti
    aloitus_ikkuna.destroy()

    # Luodaan ikkuna peliä varten
    peli_ikkuna = tk.Tk()
    peli_ikkuna.geometry("400x400")
    peli_ikkuna.configure(bg='lightblue')
    peli_ikkuna.title("Kivi, paperi, sakset")

    # Ladataan kuvat
    kivikuva = lataaKuva("kuvat/kivi.png")
    paperikuva = lataaKuva("kuvat/paperi.png")
    saksetkuva = lataaKuva("kuvat/sakset.png")
    arvottu = lataaKuva("kuvat/arvottu.png")
    pelattu = lataaKuva("kuvat/pelattu.png")

    # Luodaan napit
    luoNappi(kivikuva, 0, 3, 1)
    luoNappi(paperikuva, 1, 3, 2)
    luoNappi(saksetkuva, 2, 3, 3)

    # Luodaan labelit
    pelaaja = luoLabel(pelattu, 0, 1)
    kone = luoLabel(arvottu, 0, 3)

    # Luodaan tekstit
    ohjeet = tk.Label(peli_ikkuna, text="Valitse alhaalta", bg='lightblue', font=("Comic Sans MS", 15), fg="darkblue")
    ohjeet.grid(row=2, column=2, pady= 30)

    vs = tk.Label(peli_ikkuna, text="vs.", bg='lightblue',
                  font=("Comic Sans MS", 30, "bold"), fg="darkblue")
    vs.grid(row=0, column=2)

    voittoteksti = tk.Label(peli_ikkuna, text=f"Voittoja yhteensä: {lueVoitot()}",
                            bg='lightblue', font=("Comic Sans MS", 15), fg="darkblue")
    voittoteksti.grid(row=4, column=2)

    peli_ikkuna.mainloop()

# Lasketaan voittojen määrä
def laskeVoitot():
    global voitot
    voitot += 1
    kirjoitaVoitot(voitot)
    voittoteksti.config(text=f"Voittoja yhteensä: {voitot}")

# Luetaan voittojen määrä tiedostosta
def lueVoitot():
    global voitot
    try:
        with open("talletus.txt", "r") as tiedosto:
            numero = tiedosto.read().strip()
            voitot = int(numero) if numero else 0
    except FileNotFoundError:
        voitot = 0
    return voitot

# Talletetaan voitot tiedostoon
def kirjoitaVoitot(nro):
    with open("talletus.txt", "w") as tiedosto:
        tiedosto.write(str(nro))

# Määritetään, voittaako pelaaja vai kone
def kumpiVoittaa(pelaajanNro):

    # Päätetään, että kivi = 0, paperi = 1 ja sakset = 2
    # Asetetaan pelaajan pelaama kuva
    if pelaajanNro == 0:
        pelaaja.config(image=kivikuva)
    elif pelaajanNro == 1:
        pelaaja.config(image=paperikuva)
    else:
        pelaaja.config(image=saksetkuva)

    # Arvotaan, mitä kone pelaa, ja asetetaan arvottu kuva
    arvottuNro = random.randint(0, 2)
    if arvottuNro == 0:
        kone.config(image=kivikuva)
    elif arvottuNro == 1:
        kone.config(image=paperikuva)
    else:
        kone.config(image=saksetkuva)

    # Määritellään, mitä käy missäkin tilanteessa
    if pelaajanNro == arvottuNro:
        ohjeet.config(text="Tasapeli /-:")
    elif (pelaajanNro == 0 and arvottuNro == 1) or (pelaajanNro == 1 and arvottuNro == 2) or (
            pelaajanNro == 2 and arvottuNro == 0):
        ohjeet.config(text="Hävisit )-:")
    else:
        ohjeet.config(text="Voitit! (-:")
        laskeVoitot()

# Määritetään mitä tapahtuu, kun peli avataan
def avaaPeli():
    global aloitus_ikkuna, kuva
    aloitus_ikkuna = tk.Tk()
    aloitus_ikkuna.geometry("450x450")
    aloitus_ikkuna.configure(bg='lightblue')
    aloitus_ikkuna.title("Kivi, paperi, sakset")

    otsikko = tk.Label(aloitus_ikkuna, text="Kivi, paperi, sakset -peli",
                       font=("Comic Sans MS", 25, "bold"), fg="darkblue", bg='lightblue')
    otsikko.grid(row=0, column=1, padx =25, pady = 30)

    teksti = tk.Label(aloitus_ikkuna, text="Tervetuloa pelaamaan perinteistä kivi, paperi, sakset -peliä!",
                      font=("Comic Sans MS", 15), fg="darkblue", bg='lightblue')
    teksti.grid(row= 2, column =1, padx = 25, pady= 20)

    aloitusnappi = tk.Button(aloitus_ikkuna, text="Aloita peli",
                             font=("Comic Sans MS", 25, "bold"), fg="darkblue", bg='lightblue',
                             command=peliAlkaa)
    aloitusnappi.grid(row=3, column=1, pady= 20)

    aloitus_ikkuna.mainloop()

avaaPeli()
