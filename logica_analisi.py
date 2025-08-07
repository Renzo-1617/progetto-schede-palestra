import attrezzi_library as attrezzi
import muscoli_library as muscoli
import obiettivoSchedaInRelazioneAlModoDiAllenamento_library as ob
import random

def filtra_esercizi(pool, obiettivo, tipo_scheda, sesso, livello):
    livello_compatibile_set = livelli_compatibili(livello)

    # Ottieni dinamicamente la lista associata all'obiettivo
    lista_obiettivo = getattr(ob, obiettivo.replace(" ", "_").lower(), [])
    if not lista_obiettivo:
        print(f"[ATTENZIONE] Nessuna lista_obiettivo trovata per '{obiettivo}'")

    for nome_attr in dir(attrezzi):
        attrezzo = getattr(attrezzi, nome_attr)

        if isinstance(attrezzo, dict):
            # Recupera i valori necessari, gestendo assenze
            sesso_cons = attrezzo.get("SessoConsigliato", "E")
            livello_cons = attrezzo.get("LivelloConsigliato", "").lower()

            # Controlli di compatibilità
            sesso_compatibile = sesso_cons == sesso or sesso_cons == "E"
            livello_compatibile = livello_cons in livello_compatibile_set

            # Appiattisci TipoDiAllenamento (se è lista di liste)
            tipo_di_allenamento_raw = attrezzo.get("TipoDiAllenamento", [])
            tipi_attrezzo = [
                item for sublist in tipo_di_allenamento_raw if isinstance(sublist, list)
                for item in sublist
            ] if any(isinstance(el, list) for el in tipo_di_allenamento_raw) else tipo_di_allenamento_raw

            # Verifica se uno dei tipi obiettivo è presente
            if any(tipo in tipi_attrezzo for tipo in lista_obiettivo):
                if sesso_compatibile and livello_compatibile:
                    pool.append(attrezzo)

    return pool

#def raggruppa_per_muscoli(esercizi):
#    gruppi = {
#        "petto": [],
#        "schiena": [],
#        "gambe": [],
#        "spalle": [],
#        "bicipiti": [],
#        "tricipiti": [],
#        "core": [],
#        "pressa": [],  # identificabile magari con nome o muscoli
#        "altro": [],
#    }

#    for es in esercizi:
#        muscoli = es.get("MuscoliCoinvolti", "").lower()
#
#        if any(m in muscoli for m in ["petto"]):
#            gruppi["petto"].append(es)
#        elif any(m in muscoli for m in ["dorsale", "trapezio", "lombari"]):
#            gruppi["schiena"].append(es)
#        elif any(m in muscoli for m in ["glutei", "femorali", "adduttori", "abduttori", "gemelli"]):
#            gruppi["gambe"].append(es)
#        elif any(m in muscoli for m in ["deltoidi", "spalle"]):
#            gruppi["spalle"].append(es)
#        elif "bicipiti" in muscoli:
#            gruppi["bicipiti"].append(es)
#        elif "tricipiti" in muscoli:
#            gruppi["tricipiti"].append(es)
#        elif "addominali" in muscoli or "core" in muscoli:
#            gruppi["core"].append(es)
#        elif "pressa" in es.get("Nome", "").lower():
#            gruppi["pressa"].append(es)
#        else:
#            gruppi["altro"].append(es)
#    return gruppi

#def seleziona_esercizi(gruppi, schema="split 3 giorni"):
#    selezionati = []
#
#    # Split 3 giorni base: 2 esercizi per ogni gruppo
#    muscoli_da_includere = ["petto", "schiena", "gambe", "spalle", "bicipiti", "tricipiti"]
#
#    for muscolo in muscoli_da_includere:
#        es_muscolo = gruppi.get(muscolo, [])
#        selezionati += random.sample(es_muscolo, min(2, len(es_muscolo)))
#
#    # Aggiungi almeno 1 addominali e 1 pressa se presenti
#    if gruppi.get("core"):
#        selezionati.append(random.choice(gruppi["core"]))
#    if gruppi.get("pressa"):
#        selezionati.append(random.choice(gruppi["pressa"]))
#
#    return selezionati

def livelli_compatibili(livello_utente):
    livelli = {
        "principiante": ["principiante"],
        "intermedio": ["principiante", "intermedio"],
        "avanzato": ["principiante", "intermedio", "avanzato"]
    }
    return livelli.get(livello_utente.lower(), [])


#def pool_universale(sesso, livello, tipo scheda, obiettivo)

def genera_riabilitativa(sesso, livello, pool):
    # Iterate over all attributes in attrezzi
    for nome_attr in dir(attrezzi):
        # Ignore special/private attributes (those starting with "__")
        if nome_attr.startswith("__"):
            continue

        attrezzo = getattr(attrezzi, nome_attr)

        # Check if the attribute is a dictionary
        if isinstance(attrezzo, dict):
            if ob.recupero_da_infortunio in attrezzo.get("TipoDiAllenamento", []):
                sesso_compatibile = (attrezzo["SessoConsigliato"] == sesso or attrezzo["SessoConsigliato"] == "E")
                livello_compatibile = attrezzo["Livello consigliato"].lower() in livello

                if sesso_compatibile and livello_compatibile:
                    pool.append(attrezzo)  # Append valid equipment to the pool
    return pool



def genera_mobilita(sesso, livello, pool):
    # Placeholder for mobility-related filtering, can add more logic
    return pool


def genera_recupero(sesso, tipo_scheda, livello, pool):
    livello = livelli_compatibili(livello)
    
    if tipo_scheda == "Riabilitativa":
        pool = genera_riabilitativa(sesso, livello, pool)
    elif tipo_scheda == "Mobilità":
        pool = genera_mobilita(sesso, livello, pool)
    
    return pool  # Ensure we return the updated pool

def genera_scheda(sesso, obiettivo, tipo_scheda, livello):
    pool = []
    tutti_esercizi = [
        v for v in globals().values()
        if isinstance(v, dict) and "Nome" in v
    ]
    
    if obiettivo == "recupero da infortunio":
        pool = genera_recupero(sesso, tipo_scheda, livello, tutti_esercizi)
    else:
        pool = filtra_esercizi(pool, obiettivo, tipo_scheda, sesso, livello)
#        pool =
    
    scheda = []

    for i, items in enumerate(pool):
        print("[FUNZIONA]")

    return pool

if __name__ == "__main__":
    a = genera_scheda("F", "condizioni generali", "split 3 giorni", "Intermedio")
    
    print("Attrezzi selezionati:")
    for at in a:
        print(f"- {at['Nome']} (Livello: {at['LivelloConsigliato']}, Sesso consigliato: {at['SessoConsigliato']})")