from datetime import datetime, date
import random
import attrezzi_library as att
import muscoli_library as m

# Definizioni protocolli serie/ripetizioni/recupero
PROTOCOLLI = {
    "Full Body": {"serie": 3, "ripetizioni": 12, "recupero": "60"},
    "HIIT": {"serie": 4, "ripetizioni": 15, "recupero": "30"},
    "Piramidale": {"serie": 4, "ripetizioni": [12, 10, 8, 6], "recupero": "90"},
    "Costante": {"serie": 3, "ripetizioni": 10, "recupero": "60"},
    "Esaurimento": {"serie": 3, "ripetizioni": 20, "recupero": "90"},
    "Circuito": {"serie": 2, "ripetizioni": 15, "recupero": "45"},
    "Superset": {"serie": 3, "ripetizioni": 12, "recupero": "30"},
    "German Volume Training": {"serie": 10, "ripetizioni": 10, "recupero": "60"},
    "Heavy Duty": {"serie": 1, "ripetizioni": 6, "recupero": "120"},
}

# Numero di giorni per tipo scheda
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
    "Giornaliero": 1,
}

# Vincoli muscoli per sesso (eccetto Addominali e Pressa)
CONSTRAINT_MUSCOLI = {
    'maschile': {
        'Bicipiti': 2,
        'Tricipiti': 2,
        'Spalle': 2,
        'Petto': 2,
        'Gambe': 2,
        'Cardio': 1  # facoltativo, include se presente
    },
    'femminile': {
        'Schiena': 2,
        'Gambe': 2,
        'Cardio': 1
    }
}

MINUTI_ALTRO = 10


def calcola_eta(data_str):
    nascita = datetime.strptime(data_str, "%d-%m-%Y").date()
    oggi = date.today()
    return oggi.year - nascita.year - ((oggi.month, oggi.day) < (nascita.month, nascita.day))


def determina_livello(eta):
    return 'Principiante' if eta >= 50 else 'Intermedio'


def filtra_attrezzi(sesso, livello):
    return [a for a in att.__dict__.values()
            if isinstance(a, dict)
            and a.get('SessoConsigliato') in [sesso, 'E']
            and a.get('Livello consigliato') in ['Principiante', livello]]


def format_esercizio(a, protocollo):
    muscoli = a['MuscoliCoinvolti']
    if isinstance(muscoli, list) and muscoli and muscoli[0] in m.altro:
        serie = f"{MINUTI_ALTRO} min"
        rip = ''
        rec = ''
    else:
        serie = protocollo['serie']
        rip = protocollo['ripetizioni']
        rec = protocollo['recupero']
    return {
        'Nome': a['Nome'],
        'Numero': a['Numero'],
        'Muscoli': muscoli,
        'Serie': serie,
        'Ripetizioni': rip,
        'Recupero': rec
    }


def scegli_per_muscolo(attrezzi, muscolo, count, protocollo):
    pool = [a for a in attrezzi if isinstance(a.get('MuscoliCoinvolti'), list) and muscolo in a['MuscoliCoinvolti']]
    picks = random.sample(pool, min(count, len(pool))) if pool else []
    return [format_esercizio(a, protocollo) for a in picks]


def genera_scheda(nome, data_nascita, sesso, obiettivo, tipo_scheda, peso=None):
    """
    Genera un piano settimanale con:
    - Ogni giorno 2 muscoli target (4-6 esercizi)
    - + Pressa + Addominali
    """
    eta = calcola_eta(data_nascita)
    livello = determina_livello(eta)
    protocollo = PROTOCOLLI.get(tipo_scheda, PROTOCOLLI['Costante'])
    num_giorni = GIORNI_PER_TIPO.get(tipo_scheda, 3)


    # Filtra attrezzi utili
    pool_attrezzi = filtra_attrezzi(sesso, livello)

    # Lista muscoli target
    constraint = CONSTRAINT_MUSCOLI['maschile' if sesso=='M' else 'femminile']
    muscoli = list(constraint.keys())
    # Ciclo muscoli a coppie per giorno
    piano = []
    idx = 0
    for g in range(num_giorni):
        # due muscoli per giorno (ciclo)
        m1 = muscoli[idx % len(muscoli)]
        m2 = muscoli[(idx+1) % len(muscoli)]
        idx += 2
        esercizi_giorno = []
        # seleziona per ogni muscolo
        esercizi_giorno += scegli_per_muscolo(pool_attrezzi, m1, constraint[m1], protocollo)
        esercizi_giorno += scegli_per_muscolo(pool_attrezzi, m2, constraint[m2], protocollo)
        # totale fra 4 e 6
        # se sotto 4, aggiungi altri dal pool neutro
        if len(esercizi_giorno) < 4:
            extra = [a for a in pool_attrezzi if a not in esercizi_giorno]
            random.shuffle(extra)
            needed = 4 - len(esercizi_giorno)
            esercizi_giorno += [format_esercizio(a, protocollo) for a in extra[:needed]]
        # se oltre 6, taglia
        esercizi_giorno = esercizi_giorno[:6]
        # aggiungi Pressa e Addominali
        esercizi_giorno.append({'Nome': 'Addominali', 'Numero': 999, 'Muscoli': ['Addominali'], 'Serie': 3, 'Ripetizioni': 15, 'Recupero': '30'})
        esercizi_giorno.append({'Nome': 'Pressa', 'Numero': 30, 'Muscoli': ['Gambe'], 'Serie': 3, 'Ripetizioni': 12, 'Recupero': '60'})
        piano.append(esercizi_giorno)

    return piano

# Test rapido
if __name__ == '__main__':
    piano = genera_scheda('Mario', '01-01-1990', 'M', 'incremento_massa', 'Full Body')
    for i, g in enumerate(piano,1):
        print(f"Giorno {i}:")
        for e in g:
            print(e)
        print()
