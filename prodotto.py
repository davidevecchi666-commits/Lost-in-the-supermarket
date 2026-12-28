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

    def stampa_distinta (self):
        for i in range (len(self.distinta)):
            print(self.distinta[i])
        
distinta_base = {
    "pane": [
        {
            "marca": None,
            "modello": "Barillini",
            "dimensioni": "100 g",
            "prezzo": 1.20,
            "posizione": "Corsia 1 - Scaffale A",
            "foto": "immagini/pane_barillini.jpg"
        },
        {
            "marca": None,
            "modello": "Carciofini",
            "dimensioni": "160 g",
            "prezzo": 1.60,
            "posizione": "Corsia 1 - Scaffale A",
            "foto": "immagini/pane_carciofini.jpg"
        }
    ],
    "yoghurt": [
        {
            "marca": "Muller",
            "modello": "Bianco Intero",
            "dimensioni": "500 g",
            "prezzo": 2.40,
            "posizione": "Corsia 1 - Banco frigo",
            "foto": "immagini/yoghurt_muller_biancointero_500.jpg"
        },
         {
            "marca": "Fage",
            "modello": "Greco",
            "dimensioni": "500 g",
            "prezzo": 2.80,
            "posizione": "Corsia 1 - Banco frigo",
            "foto": "immagini/yoghurt_fage_greco_500.jpg"
        }
    ],
    "latte": [
            {
                "marca": "Granarolo",
                "modello": "Senza lattosio",
                "dimensioni": "1000 ml",
                "prezzo": 1.80,
                "posizione": "Corsia 1 - Banco frigo",
                "foto": "immagini/latte_granarolo_senzalattosio_1000.jpg"
            },
             {
                "marca": "Granarolo",
                "modello": "Intero",
                "dimensioni": "1000 ml",
                "prezzo": 1.40,
                "posizione": "Corsia 1 - Banco frigo",
                "foto": "immagini/latte_granarolo_intero_1000.jpg"
            }
        ],
    "uova": [
            {
                "marca": "Coop",
                "modello": "Allevate a terra",
                "dimensioni": "6 pz",
                "prezzo": 2.10,
                "posizione": "Corsia 1 - Retro_testata",
                "foto": "immagini/uova_coop_allevateaterra_6.jpg"
            }
        ]
}





        