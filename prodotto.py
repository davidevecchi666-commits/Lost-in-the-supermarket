import os
import sys
import webbrowser

class Menu:
    def __init__(self, scelta=None):
        self.scelta=scelta

    def menu_stampa(self, intestazione, lista_opzioni):
        print(intestazione,"\n")
        for cont in range(0,len(lista_opzioni)):
            print(cont+1,".",lista_opzioni[cont])
        print("\n")

    def menu_scelta(self, lista_opzioni, richiesta):
        s="0"
        while (not s.isdigit()) or (not (int(s)) in range(1,len(lista_opzioni)+1)):
            sys.stdout.write("\033[F\033[K")
            sys.stdout.flush()
            s=input(richiesta)
        return int(s)

class Carrello:
    def __init__(self, prodotto, quantita, posizione):
        self.prodotto = prodotto
        self.quantita = quantita
        self.posizione = posizione
      
    def costo (self):
        return self.prodotto["prezzo"]*self.quantita

    def quanti (self):
        return self.quantita

    def nomeprodotto (self):
        return self.prodotto["nome"]

    def aggiungi (self, pezzi_aggiuntivi):
        self.quantita += pezzi_aggiuntivi

    def sottrai (self, pezzi_sottratti):
        self.quantita -= pezzi_sottratti

    def compara (self, prodotto):
        return self.prodotto == prodotto

    def __str__(self):
        marca = self.prodotto["marca"] or ""
        nome = f"{marca} {self.prodotto['modello']}".strip()
        
        # Allineo prima il testo a 28 caratteri per non sballare la tabella
        nome_allineato = f"{nome:<28}"
        
        url = self.prodotto.get("foto")
        if url:
            # Trasformo il testo in un collegamento ipertestuale cliccabile (OSC 8)
            nome_output = f"\033]8;;{url}\033\\{nome_allineato}\033]8;;\033\\"
        else:
            nome_output = nome_allineato

        return f"{nome_output} | {self.quantita:^5} | €{self.costo():>6.2f} | {self.prodotto['posizione']}"
    
class Distinta:
    def __init__ (self):
        self.distinta = []

    def calcolo_spesa (self):
        somma=0
        for i in range(len(self.distinta)):
            somma += self.distinta[i].costo()
        return somma

    def aggiungi_prodotto (self, prodotto, quantita):
        cont = 0
        trovato = False
        while ((cont < len(self.distinta)) and (trovato == False)):
            if self.distinta[cont].compara(prodotto) == True: trovato = True
            else: cont += 1
        if trovato == True: self.distinta[cont].aggiungi(quantita)
        else: self.distinta.append(Carrello(prodotto,quantita,len(self.distinta)))

    def cancella_prodotto (self, prodotto, quantita):
        cont = 0
        trovato = False
        while ((cont < len(self.distinta) and (trovato == False))):
            if self.distinta[cont].compara(prodotto) == True:
                trovato = True
            else: cont += 1
        if trovato == True: 
            self.distinta[cont].sottrai(quantita)
            if self.distinta[cont].quanti() <= 0: self.distinta.pop(cont)

    def stampa_distinta(self):
        print(f"{'PRODOTTO':<28} | {'Q.TÀ':^5} | {'PREZZO':>7} | POSIZIONE")
        print("-" * 70)
        for item in self.distinta:
            print(item)
            print("-" * 70)
        print(f"{'TOTALE':<28} | {'':^5} | €{self.calcolo_spesa():>6.2f} |")

def menu_scelta(d):
    scelta=Menu()
    elenco=[]
    for item in d:
        elenco.append(item)
    s=scelta.menu_stampa("SCEGLI LA CATEGORIA MERCEOLOGICA:",elenco)
    s=scelta.menu_scelta(elenco,"Inserisci la categoria merceologica scelta:")
    return sotto_menu_scelta(d[elenco[s-1]])
    
def sotto_menu_scelta(elenco_prodotti):
    scelta=Menu()
    q=0
    elenco_p=[]
    for i in range(0,len(elenco_prodotti)):
        p=[]
        p.append(elenco_prodotti[i]["marca"])
        p.append(elenco_prodotti[i]["modello"])
        p.append(elenco_prodotti[i]["dimensioni"])
        elenco_p.append(p)
    s=scelta.menu_stampa("SCEGLI IL PRODOTTO:",elenco_p)
    s=scelta.menu_scelta(elenco_p,"Inserisci il prodotto scelto:")
    while q<=0:
        q=int(input("Inserisci la quantità:"))
    return (elenco_prodotti[s-1],q)
        
distinta_base = {
    "Pane": [
        {
            "marca": None,
            "modello": "Barillini",
            "dimensioni": "100 g",
            "prezzo": 1.20,
            "posizione": "Corsia 1 - Scaffale A",
            "foto": "https://res.cloudinary.com/wtuoenxz/image/upload/v1798500451/prodotti/zbyihmg83ejvzoo2lrzl.jpg"
        },
        {
            "marca": None,
            "modello": "Carciofini",
            "dimensioni": "160 g",
            "prezzo": 1.60,
            "posizione": "Corsia 1 - Scaffale A",
            "foto": "https://res.cloudinary.com/wtuoenxz/image/upload/v1798500451/prodotti/zbyihmg83ejvzoo2lrzl.jpg"
        }
    ],
    "Yoghurt": [
        {
            "marca": "Muller",
            "modello": "Bianco Intero",
            "dimensioni": "500 g",
            "prezzo": 2.40,
            "posizione": "Corsia 1 - Banco frigo",
            "foto": "https://res.cloudinary.com/wtuoenxz/image/upload/v1798500451/prodotti/zbyihmg83ejvzoo2lrzl.jpg"
        },
         {
            "marca": "Fage",
            "modello": "Greco",
            "dimensioni": "500 g",
            "prezzo": 2.80,
            "posizione": "Corsia 1 - Banco frigo",
            "foto": "https://res.cloudinary.com/wtuoenxz/image/upload/v1798500451/prodotti/zbyihmg83ejvzoo2lrzl.jpg"
        }
    ],
    "Latte": [
            {
                "marca": "Granarolo",
                "modello": "Senza lattosio",
                "dimensioni": "1000 ml",
                "prezzo": 1.80,
                "posizione": "Corsia 1 - Banco frigo",
                "foto": "https://res.cloudinary.com/wtuoenxz/image/upload/v1798500451/prodotti/zbyihmg83ejvzoo2lrzl.jpg"
            },
             {
                "marca": "Granarolo",
                "modello": "Intero",
                "dimensioni": "1000 ml",
                "prezzo": 1.40,
                "posizione": "Corsia 1 - Banco frigo",
                "foto": "https://res.cloudinary.com/wtuoenxz/image/upload/v1798500451/prodotti/zbyihmg83ejvzoo2lrzl.jpg"
            }
        ],
    "Uova": [
            {
                "marca": "Coop",
                "modello": "Allevate a terra",
                "dimensioni": "6 pz",
                "prezzo": 2.10,
                "posizione": "Corsia 1 - Retro_testata",
                "foto": "https://res.cloudinary.com/wtuoenxz/image/upload/v1798500451/prodotti/zbyihmg83ejvzoo2lrzl.jpg"
            }
        ]
}

d1 = Distinta()
scelta = Menu()
azione = ""

while azione != "Terminare il programma":
    if d1.distinta == []:
        opzioni = ["Aggiungere un prodotto alla lista", "Stampare la lista", "Terminare il programma"]
    else:
        opzioni = ["Aggiungere un prodotto alla lista", "Rimuovere un prodotto dalla lista", "Stampare la lista", "Terminare il programma"]
        
    scelta.menu_stampa("SCEGLI COSA FARE:", opzioni)
    s = scelta.menu_scelta(opzioni, "Scelta: ")
    azione = opzioni[s - 1]
    
    if azione == "Aggiungere un prodotto alla lista":
        prodotto, q = menu_scelta(distinta_base)
        d1.aggiungi_prodotto(prodotto, q)
    elif azione == "Rimuovere un prodotto dalla lista":
        prodotto, q = menu_scelta(distinta_base)
        d1.cancella_prodotto(prodotto, q)
    elif azione == "Stampare la lista":
        d1.stampa_distinta()





        



        
