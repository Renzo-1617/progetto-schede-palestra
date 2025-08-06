# motore_scheda_allenamento.py

import random
from collections import defaultdict
from datetime import date

# --- Costanti ---
GIORNI_PER_TIPO = {
    "Split 2 Giorni": 2,
    "Split 3 Giorni": 3,
    "Full Body": 3,
    "Costante": 3,
    "Piramidale": 3,
    "Circuito": 3,
    "HIIT": 3,
    "German Volume Training": 4,
    "Heavy Duty": 5,
    "Giornaliero": 1
}

MINUTI_PER_ALTRO = {
    "cardio": 20,
    "defaticamento": 10
}

# Esempio gruppi muscolari principali
GRUPPI_MUSCOLARI = ["Bicipiti", "Tricipiti", "Spalle", "Petto", "Gambe", "Schiena", "Addominali", "Cardio", "Pressa"]
ALTRO_MUSCOLI = ["Cardio", "Defaticamento"]

CONSTRAINT_MUSCOLI = {
    "maschile": {
        "Bicipiti": 2,
        "Tricipiti": 2,
        "Spalle": 2,
        "Petto": 2,
        "Gambe": 2,
        "Schiena": 1,
        "Addominali": 1,
        "Pressa": 1,
        "Cardio": 1
    },
    "femminile": {
        "Schiena": 2,  # fasci medio-bassi
        "Gambe": 3,    # no quadricipiti isolati
        "Postura": 2,
        "Addominali": 1,
        "Pressa": 1,
        "Cardio": 1
    }
}

# --- Funzioni ---

def filtra_attrezzi(attrezzi, obiettivo, livello, genere):
    filtrati = []
    for a in attrezzi:
        if obiettivo == "Recupero da infortunio":
            if "riabilitativo" in a.get("TipoDiAllenamento", []) or a.get("Livello") == "Principiante":
                filtrati.append(a)
        else:
            if a.get("Livello") in [livello, "Principiante"]:
                filtrati.append(a)
    return filtrati

def format_esercizio(a):
    nome = a['Nome']
    muscolo = a['MuscoliCoinvolti'][0] if isinstance(a['MuscoliCoinvolti'], list) else a['MuscoliCoinvolti']

    if muscolo in ALTRO_MUSCOLI:
        minuti = MINUTI_PER_ALTRO.get(muscolo.lower(), 10)
        return {
            "Nome": nome,
            "Serie": f"{minuti} min",
            "Ripetizioni": "",
            "Recupero": ""
        }
    else:
        return {
            "Nome": nome,
            "Serie": "3",
            "Ripetizioni": "15",
            "Recupero": "60 sec"
        }

def raggruppa_per_muscolo(attrezzi):
    muscoli_dict = defaultdict(list)
    for a in attrezzi:
        for m in a.get("MuscoliCoinvolti", []):
            muscoli_dict[m].append(a)
    return muscoli_dict

def seleziona_esercizi(muscoli_dict, genere):
    output = defaultdict(list)
    constraint = CONSTRAINT_MUSCOLI[genere]
    for muscolo, count in constraint.items():
        if muscolo in muscoli_dict:
            scelte = random.sample(muscoli_dict[muscolo], min(count, len(muscoli_dict[muscolo])))
            output[muscolo].extend(scelte)
    return output

def distribuisci_su_giorni(esercizi_per_muscolo, tipo_scheda):
    giorni = GIORNI_PER_TIPO[tipo_scheda]
    giorni_list = [[] for _ in range(giorni)]

    if tipo_scheda == "Heavy Duty":
        tutti = sum(esercizi_per_muscolo.values(), [])
        esercizi_giorno = random.sample(tutti, min(len(tutti), 8))
        for giorno in giorni_list:
            giorno.extend(esercizi_giorno + ["", ""])
    elif tipo_scheda == "Giornaliero":
        tutti = sum(esercizi_per_muscolo.values(), [])
        giorni_list[0].extend(tutti + ["", ""])
    else:
        muscoli = list(esercizi_per_muscolo.keys())
        idx = 0
        for muscolo in muscoli:
            for esercizio in esercizi_per_muscolo[muscolo]:
                giorni_list[idx % giorni].append(esercizio)
                idx += 1
        for giorno in giorni_list:
            giorno.append("Addominali")
            giorno.append("Pressa")
            giorno.append("")

    return giorni_list

def genera_scheda(sesso, obiettivo, tipo_scheda, livello, attrezzi):
    genere = "maschile" if sesso.lower() == "maschio" else "femminile"
    pool_attrezzi = filtra_attrezzi(attrezzi, obiettivo, livello, genere)
    muscoli_dict = raggruppa_per_muscolo(pool_attrezzi)
    esercizi_per_muscolo = seleziona_esercizi(muscoli_dict, genere)
    giorni = distribuisci_su_giorni(esercizi_per_muscolo, tipo_scheda)

    scheda_finale = []
    for idx, giorno in enumerate(giorni):
        scheda_finale.append({"Giorno": idx + 1, "Esercizi": [format_esercizio(a) if isinstance(a, dict) else a for a in giorno]})

    return scheda_finale
