import muscoli_library as m
import obiettivoSchedaInRelazioneAlModoDiAllenamento_library as ob

Pulley_Machine_1 = {
    "Nome": "Pulley Machine: Stretto",
    "Numero": 1,
    "MuscoliCoinvolti": m.schiena[1],
    "SessoConsigliato": "E",
    "Livello consigliato": "Intermedio",  # "Principiante" o "Intermedio", "Avanzato"
    "TipoDiAllenamento": [ob.incremento_forza, ob.incremento_massa, ob.mantenimento]
}

Pulley_Machine_2 = {
    "Nome": "Pulley Machine: Largo",
    "Numero": 1,
    "MuscoliCoinvolti": m.schiena[1],
    "SessoConsigliato": "E",
    "Livello consigliato": "Avanzato",  
    "TipoDiAllenamento": [ob.incremento_forza, ob.incremento_massa, ob.mantenimento]
}

Vertical_Traction = {
    "Nome": "Vertical Traction",
    "Numero": 2,
    "MuscoliCoinvolti": m.schiena[1],
    "SessoConsigliato": "E",
    "Livello consigliato": "Principiante",  
    "TipoDiAllenamento": [ob.condizioni_generali, ob.definizione, ob.incremento_forza, ob.incremento_massa, ob.mantenimento, ob.recupero_da_infortunio]
}

Lat_Machine_1 = {
    "Nome": "Lat Machine: Avanti",
    "Numero": 3,
    "MuscoliCoinvolti": m.schiena[1],
    "SessoConsigliato": "E",
    "Livello consigliato": "Intermedio",  
    "TipoDiAllenamento": [ob.condizioni_generali, ob.incremento_forza, ob.incremento_massa, ob.mantenimento, ob.recupero_da_infortunio]
}

Lat_Machine_2 = { # allenamento raro
    "Nome": "Lat Machine: Inversa",
    "Numero": 3,
    "MuscoliCoinvolti": m.schiena[1],
    "SessoConsigliato": "M",
    "Livello consigliato": "Avanzato",  
    "TipoDiAllenamento": [ob.incremento_forza, ob.incremento_massa, ob.mantenimento]
}

Pectoral = {
    "Nome": "Pectoral",
    "Numero": 4,
    "MuscoliCoinvolti": m.petto[1],
    "SessoConsigliato": "E",
    "Livello consigliato": "Intermedio",  
    "TipoDiAllenamento": [ob.condizioni_generali, ob.definizione, ob.incremento_forza, ob.incremento_massa, ob.mantenimento]
}

Shoulder_1 = {
    "Nome": "Shoulder: Largo",
    "Numero": 5,
    "MuscoliCoinvolti": m.spalle[2],
    "SessoConsigliato": "E",
    "Livello consigliato": "Intermedio",  
    "TipoDiAllenamento": [ob.condizioni_generali, ob.definizione, ob.incremento_forza, ob.incremento_massa, ob.mantenimento]
}

Shoulder_2 = {
    "Nome": "Shoulder: Stretto",
    "Numero": 5,
    "MuscoliCoinvolti": m.spalle[2],
    "SessoConsigliato": "E",
    "Livello consigliato": "Principiante",  
    "TipoDiAllenamento": [ob.condizioni_generali, ob.definizione, ob.incremento_forza, ob.incremento_massa, ob.mantenimento]
}

Delts_Machine = {
    "Nome": "Delts Machine",
    "Numero": 6,
    "MuscoliCoinvolti": m.spalle[1],
    "SessoConsigliato": "E",
    "Livello consigliato": "Principiante",  
    "TipoDiAllenamento": [ob.condizioni_generali, ob.definizione, ob.incremento_forza, ob.incremento_massa, ob.mantenimento]
}

Reverse_Fly = {
    "Nome": "Reverse Fly",
    "Numero": 7,
    "MuscoliCoinvolti": m.spalle[4][1][2],
    "SessoConsigliato": "E",
    "Livello consigliato": "Intermedio",  
    "TipoDiAllenamento":  [ob.condizioni_generali, ob.mantenimento, ob.recupero_da_infortunio]
}


Adduttor_Machine = {
    "Nome": "Adduttor Machine",
    "Numero": 8,
    "MuscoliCoinvolti": m.gambe[6],
    "SessoConsigliato": "F",
    "Livello consigliato": "Principiante",  
    "TipoDiAllenamento":  [ob.condizioni_generali, ob.definizione, ob.mantenimento]
}


Abductor_Machine = {
    "Nome": "Abductor Machine",
    "Numero": 9,
    "MuscoliCoinvolti": m.gambe[5],
    "SessoConsigliato": "E",
    "Livello consigliato": "Principiante",  
    "TipoDiAllenamento":  [ob.condizioni_generali, ob.definizione, ob.mantenimento]
}


Leg_Curl_Seduto = {
    "Nome": "Leg Curl Seduto",
    "Numero": 10,
    "MuscoliCoinvolti": m.gambe[2],
    "SessoConsigliato": "E",
    "Livello consigliato": "Principiante",  
    "TipoDiAllenamento": [ob.condizioni_generali, ob.definizione, ob.mantenimento, ob.recupero_da_infortunio]
}

Leg_Extension = {
    "Nome": "Leg Extension",
    "Numero": 11,
    "MuscoliCoinvolti": m.gambe[1],
    "SessoConsigliato": "E",
    "Livello consigliato": "Principiante",  
    "TipoDiAllenamento": [ob.condizioni_generali, ob.incremento_forza, ob.incremento_massa, ob.definizione, ob.mantenimento, ob.recupero_da_infortunio]
}

Combinata_1 = {
    "Nome": "Combinata: Addom. Sospesi",
    "Numero": 12,
    "MuscoliCoinvolti": m.core[1],
    "SessoConsigliato": "E",
    "Livello consigliato": "Avanzato",
    "TipoDiAllenamento": [ob.incremento_forza, ob.incremento_massa, ob.definizione, ob.mantenimento]
}

Combinata_2 = {
    "Nome": "Combinata: Parallele",
    "Numero": 12,
    "MuscoliCoinvolti": m.braccia[3],
    "SessoConsigliato": "M",
    "Livello consigliato": "Avanzato",  
    "TipoDiAllenamento": [ob.incremento_forza, ob.incremento_massa, ob.mantenimento]
}

Combinata_3 = {
    "Nome": "Combinata: Trazioni",
    "Numero": 12,
    "MuscoliCoinvolti": m.schiena[1],
    "SessoConsigliato": "M",
    "Livello consigliato": "Avanzato",  
    "TipoDiAllenamento": [ob.incremento_forza, ob.incremento_massa, ob.mantenimento]
}

Leg_Curl_Prono = {
    "Nome": "Leg Curl Prono",
    "Numero": 13,
    "MuscoliCoinvolti": m.gambe[2],
    "SessoConsigliato": "E",
    "Livello consigliato": "Intermedio",  
    "TipoDiAllenamento": [ob.incremento_forza, ob.incremento_massa, ob.definizione, ob.mantenimento]
}

GHD_Bench = {
    "Nome": "GHD Bench",
    "Numero": 14,
    "MuscoliCoinvolti": m.schiena[3],
    "SessoConsigliato": "E",
    "Livello consigliato": "Avanzato",  
    "TipoDiAllenamento": [ob.incremento_forza, ob.incremento_massa, ob.definizione, ob.mantenimento]
}

Calf_Machine = {
    "Nome": "Calf Machine",
    "Numero": 15,
    "MuscoliCoinvolti": m.gambe[3],
    "SessoConsigliato": "M",
    "Livello consigliato": "Intermedio",  
    "TipoDiAllenamento": [ob.incremento_forza, ob.incremento_massa, ob.definizione, ob.mantenimento]
}

IperExtension_1 = {
    "Nome": "IperExtension: Lombari",
    "Numero": 16,
    "MuscoliCoinvolti": m.schiena[3],
    "SessoConsigliato": "E",
    "Livello consigliato": "Principiante",  
    "TipoDiAllenamento": [ob.condizioni_generali, ob.incremento_forza, ob.incremento_massa, ob.definizione, ob.mantenimento, ob.recupero_da_infortunio]
}

IperExtension_2 = {
    "Nome": "IperExtension: Obliqui",
    "Numero": 16,
    "MuscoliCoinvolti": m.core[3],
    "SessoConsigliato": "E",
    "Livello consigliato": "Principiante",  
    "TipoDiAllenamento": [ob.condizioni_generali, ob.incremento_forza, ob.incremento_massa, ob.definizione, ob.mantenimento]
}

Abdominal = {
    "Nome": "Abdominal",
    "Numero": 17,
    "MuscoliCoinvolti": m.core[2],
    "SessoConsigliato": "E",
    "Livello consigliato": "Principiante",  
    "TipoDiAllenamento": [ob.condizioni_generali, ob.incremento_forza, ob.incremento_massa, ob.definizione, ob.mantenimento, ob.recupero_da_infortunio]
}

Panca_Crunch_1 = {
    "Nome": "Panca Crunch: Normale",
    "Numero": 18,
    "MuscoliCoinvolti": m.core[2],
    "SessoConsigliato": "E",
    "Livello consigliato": "Principiante",  
    "TipoDiAllenamento": [ob.condizioni_generali, ob.incremento_forza, ob.incremento_massa, ob.definizione, ob.mantenimento]
}

Panca_Crunc_2 = {
    "Nome": "Panca Crunch: Inversa",
    "Numero": 18,
    "MuscoliCoinvolti": m.core[1],
    "SessoConsigliato": "E",
    "Livello consigliato": "Avanzato",
    "TipoDiAllenamento": [ob.condizioni_generali, ob.incremento_forza, ob.incremento_massa, ob.definizione, ob.mantenimento]
}

Panca_T_Bar = {
    "Nome": "Panca T Bar",
    "Numero": 19,
    "MuscoliCoinvolti": m.schiena[1],
    "SessoConsigliato": "M",
    "Livello consigliato": "Intermedio",  
    "TipoDiAllenamento": [ob.incremento_forza, ob.incremento_massa, ob.mantenimento]

}

Cavi_Doppi_1 = {
    "Nome": "Cavi Doppi: Petto",
    "Numero": 20,
    "MuscoliCoinvolti": m.petto[1],
    "SessoConsigliato": "M",
    "Livello consigliato": "Intermedio",  
    "TipoDiAllenamento": [ob.incremento_forza, ob.incremento_massa, ob.definizione, ob.mantenimento]
}

Cavi_Doppi_2 = {
    "Nome": "Cavi Doppi: Croci dal Basso",
    "Numero": 20,
    "MuscoliCoinvolti": m.petto[2], #petto alto
    "SessoConsigliato": "M",
    "Livello consigliato": "Avanzato",  
    "TipoDiAllenamento": [ob.incremento_forza, ob.incremento_massa, ob.definizione, ob.mantenimento]
}

Cavi_Doppi_3 = {
    "Nome": "Cavi Doppi: Deltoidi",
    "Numero": 20,
    "MuscoliCoinvolti": m.spalle[2], #deltoidi
    "SessoConsigliato": "M",
    "Livello consigliato": "Avanzato",  
    "TipoDiAllenamento": [ob.incremento_forza, ob.incremento_massa, ob.definizione, ob.mantenimento]

}

Cavi_Doppi_4 = {
    "Nome": "Deltoidi Posteriori",
    "Numero": 20,
    "MuscoliCoinvolti": m.spalle[3], #deltoidi posteriori
    "SessoConsigliato": "M",
    "Livello consigliato": "Avanzato",  
    "TipoDiAllenamento": [ob.incremento_forza, ob.incremento_massa, ob.definizione, ob.mantenimento]

}

Cavi_Doppi_5 = {
    "Nome": "Bicipiti",
    "Numero": 20,
    "MuscoliCoinvolti": m.braccia[2],
    "SessoConsigliato": "M",
    "Livello consigliato": "Avanzato",  
    "TipoDiAllenamento": [ob.incremento_forza, ob.incremento_massa, ob.definizione, ob.mantenimento]

}

Panca_Piana = {
    "Nome": "Panca Piana",
    "Numero": 21,
    "MuscoliCoinvolti": m.petto[1],
    "SessoConsigliato": "M",
    "Livello consigliato": "Intermedio",  
    "TipoDiAllenamento": [ob.incremento_forza, ob.incremento_massa, ob.definizione, ob.mantenimento]

}

Abduttor_Non_Seduto = {
    "Nome": "Abduttor Non Seduto",
    "Numero": 22,
    "MuscoliCoinvolti": m.gambe[4],
    "SessoConsigliato": "E",
    "Livello consigliato": "Intermedio",  
    "TipoDiAllenamento": [ob.incremento_forza, ob.incremento_massa, ob.definizione, ob.mantenimento]

}

Hip_Thrust = {
    "Nome": "Hip Thrust",
    "Numero": 23,
    "MuscoliCoinvolti": m.gambe[4],
    "SessoConsigliato": "E",
    "Livello consigliato": "intermedio",  
    "TipoDiAllenamento": [ob.incremento_forza, ob.incremento_massa, ob.definizione, ob.mantenimento]
}

Panca_Scot = {
    "Nome": "Panca Scot",
    "Numero": 24,
    "MuscoliCoinvolti": m.braccia[2],
    "SessoConsigliato": "M",
    "Livello consigliato": "Intermedio",  
    "TipoDiAllenamento": [ob.incremento_forza, ob.incremento_massa, ob.definizione, ob.mantenimento]

}

Panca_Multifunzione_1 = {
    "Nome": "Panca MF: Croci su Panca 0°",
    "Numero": 25,
    "MuscoliCoinvolti": m.petto[1],
    "SessoConsigliato": "E",
    "Livello consigliato": "Principiante",  
    "TipoDiAllenamento": [ob.condizioni_generali ,ob.incremento_forza, ob.incremento_massa, ob.definizione, ob.mantenimento]
}

Panca_Multifunzione_2 = {
    "Nome": "Panca MF: Alzate Laterali 75°",
    "Numero": 25,
    "MuscoliCoinvolti": m.spalle[2],
    "SessoConsigliato": "E",
    "Livello consigliato": "Intermedio",  
    "TipoDiAllenamento": [ob.condizioni_generali ,ob.incremento_forza, ob.incremento_massa, ob.definizione, ob.mantenimento]
}

Panca_Multifunzione_3 = {
    "Nome": "Panca MF: Lento Avanti con Manubri 75°",
    "Numero": 25,
    "MuscoliCoinvolti": m.spalle[2],
    "SessoConsigliato": "E",
    "Livello consigliato": "Intermedio",  
    "TipoDiAllenamento": [ob.incremento_forza, ob.incremento_massa, ob.definizione, ob.mantenimento]
}

Panca_Multifunzione_4 = {
    "Nome": "Panca MF: Alzate Posteriori 30°",
    "Numero": 25,
    "MuscoliCoinvolti": m.spalle[3],
    "SessoConsigliato": "E",
    "Livello consigliato": "Intermedio",
    "TipoDiAllenamento": [ob.incremento_forza, ob.incremento_massa, ob.definizione, ob.mantenimento, ob.recupero_da_infortunio]
}

Panca_Multifunzione_5 = {
    "Nome": "Panca MF: Pullover 0°",
    "Numero": 25,
    "MuscoliCoinvolti": m.petto[2],
    "SessoConsigliato": "E",
    "Livello consigliato": "Intermedio",  
    "TipoDiAllenamento": [ob.incremento_forza, ob.incremento_massa, ob.definizione, ob.mantenimento]
}

Panca_Multifunzione_6 = {
    "Nome": "Panca MF: Rematore 1 Manubrio 0°",
    "Numero": 25,
    "MuscoliCoinvolti": m.schiena[1],
    "SessoConsigliato": "E",
    "Livello consigliato": "Intermedio",
    "TipoDiAllenamento": [ob.incremento_forza, ob.incremento_massa, ob.definizione, ob.mantenimento]
}

Panca_Multifunzione_7 = {
    "Nome": "Panca MF: French Press 15°",
    "Numero": 25,
    "MuscoliCoinvolti": m.braccia[3],
    "SessoConsigliato": "E",
    "Livello consigliato": "Principiante",
    "TipoDiAllenamento": [ob.condizioni_generali ,ob.incremento_forza, ob.incremento_massa, ob.definizione, ob.mantenimento]
}

Panca_Multifunzione_8 = {
    "Nome": "Panca MF: Curl Manubri 75°",
    "Numero": 25,
    "MuscoliCoinvolti": m.braccia[2], #bicipiti
    "SessoConsigliato": "E",
    "Livello consigliato": "Principiante",
    "TipoDiAllenamento": [ob.condizioni_generali, ob.incremento_forza, ob.incremento_massa, ob.definizione, ob.mantenimento, ob.recupero_da_infortunio]
}

Panca_Multifunzione_9 = {
    "Nome": "Panca MF: Distensioni 30°",
    "Numero": 25,
    "MuscoliCoinvolti": m.petto[2], #pettorale
    "SessoConsigliato": "E",
    "Livello consigliato": "Principiante",
    "TipoDiAllenamento": [ob.condizioni_generali, ob.incremento_forza, ob.incremento_massa, ob.definizione, ob.mantenimento, ob.recupero_da_infortunio]
}

Hack_Squat = {
    "Nome": "Hack Squat",
    "Numero": 26,
    "MuscoliCoinvolti": m.gambe[0],
    "SessoConsigliato": "E",
    "Livello consigliato": "Intermedio",  
    "TipoDiAllenamento": [ob.condizioni_generali, ob.incremento_forza, ob.incremento_massa, ob.definizione, ob.mantenimento, ob.recupero_da_infortunio]
}

Pressa_Obliqua = {
    "Nome": "Pressa Obliqua",
    "Numero": 27,
    "MuscoliCoinvolti": m.gambe[0],
    "SessoConsigliato": "E",
    "Livello consigliato": "Intermedio",  
    "TipoDiAllenamento": [ob.incremento_forza, ob.incremento_massa, ob.definizione, ob.mantenimento]
}

Panca_Inclinata = {
    "Nome": "Panca Inclinata",
    "Numero": 28,
    "MuscoliCoinvolti": m.petto[2],
    "SessoConsigliato": "M",
    "Livello consigliato": "Intermedio",  
    "TipoDiAllenamento": [ob.incremento_forza, ob.incremento_massa, ob.definizione, ob.mantenimento]
}

Deadlift = {
    "Nome": "Deadlift",
    "Numero": 29,
    "MuscoliCoinvolti": m.gambe[0],
    "SessoConsigliato": "E",
    "Livello consigliato": "Avanzato",  
    "TipoDiAllenamento": [ob.incremento_forza, ob.incremento_massa, ob.definizione, ob.mantenimento]
}

Pressa_1 = {
    "Nome": "Pressa",
    "Numero": 30,
    "MuscoliCoinvolti": m.gambe[0],
    "SessoConsigliato": "E",
    "Livello consigliato": "Principiante",  
    "TipoDiAllenamento": [ob.condizioni_generali, ob.incremento_forza, ob.incremento_massa, ob.definizione, ob.mantenimento, ob.recupero_da_infortunio]
}

Pressa_2 = {
    "Nome": "Pressa: Gemelli",
    "Numero": 30,
    "MuscoliCoinvolti": m.gambe[3],
    "SessoConsigliato": "E",
    "Livello consigliato": "Principiante",  
    "TipoDiAllenamento": [ob.condizioni_generali, ob.incremento_forza, ob.incremento_massa, ob.definizione, ob.mantenimento, ob.recupero_da_infortunio]
}

Omnia_1 = {
    "Nome": "Omnia: Trazioni Sbarra",
    "Numero": 31,
    "MuscoliCoinvolti": m.schiena[1], #dorsali
    "SessoConsigliato": "E",
    "Livello consigliato": "Avanzato",  
    "TipoDiAllenamento": [ob.incremento_forza, ob.incremento_massa, ob.mantenimento]
}

Omnia_2 = {
    "Nome": "Omnia: Rematore Maniglie",
    "Numero": 31,
    "MuscoliCoinvolti": m.schiena[1], #dorsali
    "SessoConsigliato": "E",
    "Livello consigliato": "Avanzato",  
    "TipoDiAllenamento": [ob.incremento_forza, ob.incremento_massa, ob.mantenimento]
}

Omnia_3 = {
    "Nome": "Omnia: Spinte Maniglie",
    "Numero": 31,
    "MuscoliCoinvolti": m.petto[1], #pettorale
    "SessoConsigliato": "E",
    "Livello consigliato": "Avanzato",  
    "TipoDiAllenamento": [ob.incremento_forza, ob.incremento_massa, ob.mantenimento]
}

Omnia_4 = {
    "Nome": "Omnia: Squat",
    "Numero": 31,
    "MuscoliCoinvolti": m.gambe[0], #arti inferiori
    "SessoConsigliato": "E",
    "Livello consigliato": "Avanzato",  
    "TipoDiAllenamento": [ob.incremento_forza, ob.incremento_massa, ob.definizione, ob.mantenimento]
}

Omnia_5 = {
    "Nome": "Omnia: Obliqui elastico",
    "Numero": 31,
    "MuscoliCoinvolti": m.core[3], #obliqui
    "SessoConsigliato": "E",
    "Livello consigliato": "Principiante",  
    "TipoDiAllenamento": [ob.condizioni_generali, ob.incremento_forza, ob.incremento_massa, ob.definizione, ob.mantenimento, ob.recupero_da_infortunio]
}

Runner = {
    "Nome": "Runner",
    "Numero": 32,
    "MuscoliCoinvolti": m.altro[0],
    "SessoConsigliato": "E",
    "Livello consigliato": "Principiante",  
    "TipoDiAllenamento": [ob.condizioni_generali, ob.incremento_forza, ob.incremento_massa, ob.definizione, ob.mantenimento, ob.cardiocircolatorio, ob.recupero_da_infortunio]
}

Bike = {
    "Nome": "Bike",
    "Numero": 33,
    "MuscoliCoinvolti": m.altro[0],
    "SessoConsigliato": "E",
    "Livello consigliato": "Principiante",  
    "TipoDiAllenamento": [ob.condizioni_generali, ob.incremento_forza, ob.incremento_massa, ob.definizione, ob.mantenimento, ob.cardiocircolatorio, ob.recupero_da_infortunio]
}

Cavi_Singoli_1 = {
    "Nome": "Cavi Singoli: Push down",
    "Numero": 34,
    "MuscoliCoinvolti": m.braccia[3], # tricipite
    "SessoConsigliato": "E",
    "Livello consigliato": "Principiante",  
    "TipoDiAllenamento": [ob.condizioni_generali, ob.incremento_forza, ob.incremento_massa, ob.definizione, ob.mantenimento, ob.recupero_da_infortunio]
}

Cavi_Singoli_2 = {
    "Nome": "Cavi Singoli: Cavi Bassi",
    "Numero": 34,
    "MuscoliCoinvolti": m.braccia[2], # bicipiti
    "SessoConsigliato": "E",
    "Livello consigliato": "Pincipiante",  
    "TipoDiAllenamento": [ob.condizioni_generali, ob.definizione, ob.incremento_forza, ob.incremento_massa, ob.mantenimento, ob.recupero_da_infortunio]
}

Cavi_Singoli_3 = {
    "Nome": "Cavi singoli: Rematore Maniglia",
    "Numero": 34,
    "MuscoliCoinvolti": m.schiena[1], # dorsale
    "SessoConsigliato": "M",
    "Livello consigliato": "Intermedio",  
    "TipoDiAllenamento": [ob.definizione, ob.incremento_forza, ob.incremento_massa, ob.mantenimento]
}

Cavi_Singoli_4 = {
    "Nome": "Cavi Singoli: Estensioni con Cavigliera",
    "Numero": 34,
    "MuscoliCoinvolti": m.gambe[4], # glutei
    "SessoConsigliato": "F",
    "Livello consigliato": "Intermedio",  
    "TipoDiAllenamento": [ob.condizioni_generali, ob.definizione, ob.incremento_forza, ob.incremento_massa, ob.mantenimento, ob.recupero_da_infortunio]
}

Biceps = {
    "Nome": "Biceps",
    "Numero": 35,
    "MuscoliCoinvolti": m.braccia[2],
    "SessoConsigliato": "E",
    "Livello consigliato": "Intermedio",  
    "TipoDiAllenamento": [ob.condizioni_generali, ob.definizione, ob.incremento_forza, ob.incremento_massa, ob.mantenimento]
}

Chest_Press_1 = {
    "Nome": "Chest Press: Largo",
    "Numero": 36,
    "MuscoliCoinvolti": m.petto[1],
    "SessoConsigliato": "E",
    "Livello consigliato": "Principiante",  
    "TipoDiAllenamento": [ob.condizioni_generali, ob.definizione, ob.incremento_forza, ob.incremento_massa, ob.mantenimento]
}

Chest_Press_2 = {
    "Nome": "Chest Press: Stretto",
    "Numero": 36,
    "MuscoliCoinvolti": m.petto[1],
    "SessoConsigliato": "E",
    "Livello consigliato": "Principiante",
    "TipoDiAllenamento": [ob.condizioni_generali, ob.definizione, ob.incremento_forza, ob.incremento_massa, ob.mantenimento, ob.recupero_da_infortunio]
}

Low_Row = {
    "Nome": "Low Row",
    "Numero": 37,
    "MuscoliCoinvolti": m.schiena[1],
    "SessoConsigliato": "E",
    "Livello consigliato": "Principiante",  
    "TipoDiAllenamento": [ob.condizioni_generali, ob.definizione, ob.incremento_forza, ob.incremento_massa, ob.mantenimento, ob.recupero_da_infortunio]
}

MultiPower_1 = {
    "Nome": "Multipower: Arti Inferiori",
    "Numero": 38,
    "MuscoliCoinvolti": m.gambe[0], #arti inferiori
    "SessoConsigliato": "E",
    "Livello consigliato": "Intermedio",  
    "TipoDiAllenamento": [ob.definizione, ob.incremento_forza, ob.incremento_massa, ob.mantenimento]
}

MultiPower_2 = {
    "Nome": "Multipower: Pettorale",
    "Numero": 38,
    "MuscoliCoinvolti": m.petto[2], #pettorale
    "SessoConsigliato": "E",
    "Livello consigliato": "Intermedio",  
    "TipoDiAllenamento": [ob.definizione, ob.incremento_forza, ob.incremento_massa, ob.mantenimento]
}

MultiPower_3 = {
    "Nome": "Multipower: Spalle",
    "Numero": 38,
    "MuscoliCoinvolti": m.spalle[2], #spalle
    "SessoConsigliato": "E",
    "Livello consigliato": "Intermedio",  
    "TipoDiAllenamento": [ob.definizione, ob.incremento_forza, ob.incremento_massa, ob.mantenimento]
}

Rack_1 = {
    "Nome": "Rack: Squat",
    "Numero": 39,
    "MuscoliCoinvolti": m.gambe[0], #arti inferiori
    "SessoConsigliato": "E",
    "Livello consigliato": "Avanzato",  
    "TipoDiAllenamento": [ob.definizione, ob.incremento_forza, ob.incremento_massa, ob.mantenimento]
}

Rack_2 = {
    "Nome": "Rack: Stacco",
    "Numero": 39,
    "MuscoliCoinvolti": m.gambe[0], #arti inferiori
    "SessoConsigliato": "E",
    "Livello consigliato": "Avanzato",  
    "TipoDiAllenamento": [ob.definizione, ob.incremento_forza, ob.incremento_massa, ob.mantenimento]
}

Skill_Row = {
    "Nome": "Skill Row",
    "Numero": 40,
    "MuscoliCoinvolti": m.altro[0],
    "SessoConsigliato": "E",
    "Livello consigliato": "Principiante",  
    "TipoDiAllenamento": [ob.cardiocircolatorio]
}

Skill_Up = {
    "Nome": "Skill Up",
    "Numero": 41,
    "MuscoliCoinvolti": m.altro[0],
    "SessoConsigliato": "E",
    "Livello consigliato": "Principiante",  
    "TipoDiAllenamento": [ob.cardiocircolatorio]
}

Skill_Mill = {
    "Nome": "Skill Mill",
    "Numero": 42,
    "MuscoliCoinvolti": m.altro[0],
    "SessoConsigliato": "E",
    "Livello consigliato": "Principiante",  
    "TipoDiAllenamento": [ob.cardiocircolatorio, ob.recupero_da_infortunio]
}

Scala = {
    "Nome": "Scala",
    "Numero": 43,
    "MuscoliCoinvolti": m.altro[0],
    "SessoConsigliato": "E",
    "Livello consigliato": "Principiante",  
    "TipoDiAllenamento": [ob.cardiocircolatorio]
}

Bike_Orizzontale = {
    "Nome": "Bike Orizzontale",
    "Numero": 44,
    "MuscoliCoinvolti": m.altro[0],
    "SessoConsigliato": "E",
    "Livello consigliato": "Principiante",  
    "TipoDiAllenamento": [ob.cardiocircolatorio, ob.recupero_da_infortunio]
}

Top = {
    "Nome": "Top",
    "Numero": 45,
    "MuscoliCoinvolti": m.altro[0],
    "SessoConsigliato": "E",
    "Livello consigliato": "Principiante",  
    "TipoDiAllenamento": [ob.cardiocircolatorio, ob.recupero_da_infortunio]
}

Ellittica = {
    "Nome": "Ellittica",
    "Numero": 46,
    "MuscoliCoinvolti": m.altro[0],
    "SessoConsigliato": "E",
    "Livello consigliato": "Principiante",  
    "TipoDiAllenamento": [ob.cardiocircolatorio, ob.recupero_da_infortunio]
}

Vario = {
    "Nome": "Vario",
    "Numero": 47,
    "MuscoliCoinvolti": m.altro[0],
    "SessoConsigliato": "E",
    "Livello consigliato": "Avanzato",
    "TipoDiAllenamento": [ob.cardiocircolatorio]
}

Stazione_Cavi_1 = {
    "Nome": "Stazione Cavi: Extrarotazioni",
    "Numero": 51,
    "MuscoliCoinvolti": m.spalle[5], # riabilitazione spalla
    "SessoConsigliato": "E",
    "Livello consigliato": "Principiante",  
    "TipoDiAllenamento": [ob.recupero_da_infortunio]
}

Stazione_Cavi_2 = {
    "Nome": "Stazione Cavi: Intrarotazioni",
    "Numero": 51,
    "MuscoliCoinvolti": m.spalle[5], # riabilitazione spalla
    "SessoConsigliato": "E",
    "Livello consigliato": "Principiante",  
    "TipoDiAllenamento": [ob.recupero_da_infortunio]
}

Stazione_Cavi_3 = {
    "Nome": "Stazione Cavi: Adduzione Frontale",
    "Numero": 51,
    "MuscoliCoinvolti": m.spalle[5], # riabilitazione spalla
    "SessoConsigliato": "E",
    "Livello consigliato": "Principiante",  
    "TipoDiAllenamento": [ob.recupero_da_infortunio]
}

Stazione_Cavi_4 = {
    "Nome": "Stazione Cavi: Adduzione Laterale",
    "Numero": 51,
    "MuscoliCoinvolti": m.spalle[5], # riabilitazione spalla
    "SessoConsigliato": "E",
    "Livello consigliato": "Principiante",  
    "TipoDiAllenamento": [ob.recupero_da_infortunio]
}

Stazione_Cavi_5 = {
    "Nome": "Stazione Cavi: Push Down",
    "Numero": 51,
    "MuscoliCoinvolti": m.braccia[3], # tricipite
    "SessoConsigliato": "E",
    "Livello consigliato": "Principiante",  
    "TipoDiAllenamento": [ob.condizioni_generali, ob.definizione, ob.incremento_forza, ob.incremento_massa, ob.mantenimento, ob.recupero_da_infortunio]
}

Stazione_Cavi_6 = {
    "Nome": "Stazione Cavi: Cavi Bassi",
    "Numero": 51,
    "MuscoliCoinvolti": m.braccia[2], # bicipiti
    "SessoConsigliato": "E",
    "Livello consigliato": "Principiante",  
    "TipoDiAllenamento": [ob.condizioni_generali, ob.definizione, ob.incremento_forza, ob.incremento_massa, ob.mantenimento, ob.recupero_da_infortunio]
}

Stazione_Cavi_7 = {
    "Nome": "Stazione Cavi: Estensioni con Cavigliera",
    "Numero": 51,
    "MuscoliCoinvolti": m.gambe[4], # glutei
    "SessoConsigliato": "F",
    "Livello consigliato": "Intermedio",  
    "TipoDiAllenamento": [ob.condizioni_generali, ob.definizione, ob.incremento_forza, ob.incremento_massa, ob.mantenimento,ob.recupero_da_infortunio]
}

Materassino_1 = {
    "Nome": "Mat: Crunch",
    "Numero": "M",
    "MuscoliCoinvolti": m.core[2], #addom
    "SessoConsigliato": "E",
    "Livello consigliato": "Principiante",  
    "TipoDiAllenamento": [ob.condizioni_generali, ob.definizione, ob.incremento_forza, ob.incremento_massa, ob.mantenimento, ob.recupero_da_infortunio, ob.cardiocircolatorio]
}

Materassino_2 = {
    "Nome": "Mat: Crunch inverso",
    "Numero": "M",
    "MuscoliCoinvolti": m.core[1], #addom
    "SessoConsigliato": "E",
    "Livello consigliato": "Principiante",  
    "TipoDiAllenamento": [ob.condizioni_generali, ob.definizione, ob.incremento_forza, ob.incremento_massa, ob.mantenimento, ob.recupero_da_infortunio, ob.cardiocircolatorio]
}

Materassino_3 = {
    "Nome": "Mat: Obliqui",
    "Numero": "M",
    "MuscoliCoinvolti": m.core[3], #obliqui
    "SessoConsigliato": "E",
    "Livello consigliato": "Principiante",  
    "TipoDiAllenamento": [ob.condizioni_generali, ob.definizione, ob.incremento_forza, ob.incremento_massa, ob.mantenimento, ob.recupero_da_infortunio, ob.cardiocircolatorio]
}

Materassino_4 = {
    "Nome": "Mat: crunch + crunch inverso",
    "Numero": "M",
    "MuscoliCoinvolti": m.core[6], #addom
    "SessoConsigliato": "E",
    "Livello consigliato": "Principiante",  
    "TipoDiAllenamento": [ob.condizioni_generali, ob.definizione, ob.incremento_forza, ob.incremento_massa, ob.mantenimento, ob.recupero_da_infortunio, ob.cardiocircolatorio]
}

Materassino_5 = {
    "Nome": "Mat: Plank",
    "Numero": "M",
    "MuscoliCoinvolti": m.core[6], #addom
    "SessoConsigliato": "E",
    "Livello consigliato": "Principiante",  
    "TipoDiAllenamento": [ob.condizioni_generali, ob.definizione, ob.incremento_forza, ob.incremento_massa, ob.mantenimento, ob.recupero_da_infortunio, ob.cardiocircolatorio]
}

Materassino_6 = {
    "Nome": "Mat: Side Plank",
    "Numero": "M",
    "MuscoliCoinvolti": m.core[3], #addom obliqui
    "SessoConsigliato": "E",
    "Livello consigliato": "Avanzato",  
    "TipoDiAllenamento": [ob.condizioni_generali, ob.definizione, ob.incremento_forza, ob.incremento_massa, ob.mantenimento]
}

Materassino_7 = {
    "Nome": "Mat: Ponte a Terra",
    "Numero": "M",
    "MuscoliCoinvolti": m.gambe[4], #glutei
    "SessoConsigliato": "E",
    "Livello consigliato": "Principiante",  
    "TipoDiAllenamento": [ob.condizioni_generali, ob.definizione, ob.incremento_forza, ob.incremento_massa, ob.mantenimento, ob.recupero_da_infortunio]
}

Materassino_8 = {
    "Nome": "Mat: Ponte Ring",
    "Numero": "M",
    "MuscoliCoinvolti": m.gambe[6], # interno coscia
    "SessoConsigliato": "F",
    "Livello consigliato": "Principiante",  
    "TipoDiAllenamento": [ob.condizioni_generali, ob.definizione, ob.incremento_forza, ob.incremento_massa, ob.mantenimento]
}

Materassino_9 = {
    "Nome": "Mat: Ponte con Cubo",
    "Numero": "M",
    "MuscoliCoinvolti": m.gambe[2], # bicipite femorali
    "SessoConsigliato": "F",
    "Livello consigliato": "Intermedio",  
    "TipoDiAllenamento": [ob.condizioni_generali, ob.definizione, ob.incremento_forza, ob.incremento_massa, ob.mantenimento]
}

Materassino_10 = {
    "Nome": "Mat: SuperMan",
    "Numero": "M",
    "MuscoliCoinvolti": m.core[4], #erettori spinali
    "SessoConsigliato": "E",
    "Livello consigliato": "Principiante",
    "TipoDiAllenamento": [ob.condizioni_generali, ob.recupero_da_infortunio]
}

In_Piedi_1 = {
    "Nome": "Affondi Dinamici",
    "Numero": "//",
    "MuscoliCoinvolti": m.gambe[0], # arti inferiori
    "SessoConsigliato": "E",
    "Livello consigliato": "Intermedio",  
    "TipoDiAllenamento": [ob.definizione, ob.incremento_forza, ob.incremento_massa, ob.mantenimento],
}

In_Piedi_2 = {
    "Nome": "Affondi Posteriori",
    "Numero": "//",
    "MuscoliCoinvolti": m.gambe[4], #arti inferiori
    "SessoConsigliato": "F",
    "Livello consigliato": "Intermedio",  
    "TipoDiAllenamento": [ob.definizione, ob.incremento_forza, ob.incremento_massa, ob.mantenimento]
}

In_Piedi_3 = {
    "Nome": "Stacco Bilancere/Manubri",
    "Numero": "//",
    "MuscoliCoinvolti": m.gambe[0], # arti inferiori
    "SessoConsigliato": "E",
    "Livello consigliato": "Avanzato",  
    "TipoDiAllenamento": [ob.definizione, ob.incremento_forza, ob.incremento_massa, ob.mantenimento]
}

In_Piedi_4 = {
    "Nome": "Stacco Gambe Tese",
    "Numero": "//",
    "MuscoliCoinvolti": m.braccia[2], #bicipite femorale + gluteo (non inserire)
    "SessoConsigliato": "F",
    "Livello consigliato": "Avanzato",  
    "TipoDiAllenamento": [ob.definizione, ob.incremento_forza, ob.incremento_massa, ob.mantenimento]
}

In_Piedi_5 = {
    "Nome": "Tavoletta Proprecettiva",
    "Numero": "//",
    "MuscoliCoinvolti": m.altro[2], #controllo muscoli
    "SessoConsigliato": "E",
    "Livello consigliato": "Intermedio",
    "TipoDiAllenamento": [ob.recupero_da_infortunio]
}