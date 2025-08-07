import obiettivoSchedaInRelazioneAlModoDiAllenamento_library as ob
import attrezzi_library as att
import logica_refactor as LOG_SBAGLIATA
import logica as NOOOOOOO
import logica_analisi as logica

from ttkwidgets.autocomplete import AutocompleteCombobox
import re
import tkinter as tk
from tkinter import ttk
from tkinter import filedialog, messagebox
from reportlab.pdfgen import canvas
from datetime import datetime, date
from reportlab.lib.utils import ImageReader
from reportlab.lib.pagesizes import A4
page_width, page_height = A4


class SchedaAllenamentoApp:

    def aggiorna_titoli_scheda(self, event=None):
        obiettivo = self.obiettivo_combobox.get().strip().lower()
        titoli = TIPI_SCHEDA_PER_OBIETTIVO.get(obiettivo, TIPI_SCHEDA_PER_OBIETTIVO[" "])
        self.titolo_combobox['values'] = titoli
        if titoli:
            self.titolo_combobox.set(titoli[0])

    def genera_scheda(self):
        nome = self.nome_entry.get().strip()
        sesso = self.sesso_combobox.get().strip()
        obiettivo = self.obiettivo_combobox.get().strip()
        tipo_scheda = self.titolo_combobox.get().strip()
        livello = self.livello_var.get().strip()

        if not all([nome, sesso, obiettivo, tipo_scheda, livello]):
            messagebox.showerror("Errore", "Compila tutti i campi richiesti prima di generare la scheda.")
            return

        try:
            scheda = logica.genera_scheda(
                sesso=sesso,
                obiettivo=obiettivo,
                tipo_scheda=tipo_scheda,
                livello=livello
            )
        except Exception as e:
            messagebox.showerror("Errore", f"Errore nella generazione della scheda: {e}")
            return
        
        # Pulisce le righe esistenti
        for row in self.entries:
            for e in row:
                e.delete(0, tk.END)

        print("[PULITO]")

        # Inserisce i dati generati nella GUI
        for i, esercizio in enumerate(scheda):
            if i >= len(self.entries):
                break
            row = self.entries[i]
            i+=1
            print(f"[ATTESA] Inserendo esercizio {i}: {esercizio}")
            if len(row) >= 6:
                row[0].insert(0, esercizio.get("Nome", ""))
                row[1].insert(0, esercizio.get("Numero", ""))
                row[2].insert(0, esercizio.get("MuscoliCoinvolti", ""))
                row[3].insert(0, esercizio.get("Serie", ""))
                row[4].insert(0, esercizio.get("Ripetizioni", ""))
                row[5].insert(0, esercizio.get("Recupero", ""))
            else:
                print(f"[ATTENZIONE] Riga {i} ha solo {len(row)} colonne!")


    def __init__(self, root):
        self.root = root
        self.root.title("Scheda Allenamento")
        self.entries = []

        def on_attrezzo_selected(event, row_index):
            selected_name = event.widget.get()
            info = ATTREZZI_MAP.get(selected_name, {})
            numero = info.get("Numero", "")
            muscolo = info.get("MuscoliCoinvolti", "")
            self.entries[row_index][1].delete(0, tk.END)
            self.entries[row_index][1].insert(0, numero)
            self.entries[row_index][2].delete(0, tk.END)
            self.entries[row_index][2].insert(0, muscolo)

        # === Header info ===
        tk.Label(root, text="Nome Atleta").grid(row=0, column=0, sticky='w')
        self.nome_entry = tk.Entry(root, width=25)
        self.nome_entry.grid(row=0, column=1, padx=10, pady=5)

        #Data di Oggi
        tk.Label(root, text="Data").grid(row=2, column=2, sticky='w')
        self.data_entry = tk.Entry(root, width=10)
        self.data_entry.grid(row=2, column=3, padx=10, pady=5)
        self.data_entry.insert(0, str(date.today().strftime("%d-%m-%Y")))

        #Tiotlo Scheda (tipo di scheda e modo di allenamento) - Dipende da Obiettivo (più avanti)
        tk.Label(root, text="Titolo Scheda").grid(row=1, column=0, sticky='w')
        self.titolo_combobox = ttk.Combobox(root, width=20, state="readonly")
        self.titolo_combobox.grid(row=1, column=1, columnspan=1, padx=10, pady=5, sticky='w')

        #Obiettivo
        tk.Label(root, text="Obiettivo").grid(row=2, column=0, sticky='w')
        self.obiettivo_combobox = ttk.Combobox(root, values=[" ","condizioni generali", "definizione", "cardiocircolatorio", "incremento forza", "incremento massa", "recupero da infortunio", "personalizzata"])
        self.obiettivo_combobox.grid(row=2, column=1, padx=10, pady=5)
        self.obiettivo_combobox.set(" ") # valore di default
        self.obiettivo_combobox.bind("<<ComboboxSelected>>", self.aggiorna_titoli_scheda)
        self.aggiorna_titoli_scheda()  # inizializza

        #Sesso
        tk.Label(root, text="Sesso").grid(row=1, column=2, sticky='w')
        self.sesso_combobox = ttk.Combobox(root, values=[" ", "M", "F"], width=5, state="readonly")
        self.sesso_combobox.grid(row=1, column=3, padx=10, pady=5)
        self.sesso_combobox.set(" ")  # valore di default

        #Cognome
        tk.Label(root, text="Cognome Atleta").grid(row=0, column=2, sticky='w')
        self.cognome_entry = tk.Entry(root, width=20)
        self.cognome_entry.grid(row=0, column=3, padx=10, pady=5)


        # === Livello di difficoltà ===
        #tk.Label(root, text="Livello di Difficoltà").grid(row=4, column=0, sticky='w', pady=5)

        # Variabile per il livello di difficoltà
        self.livello_var = tk.StringVar(value="Principiante")  # Imposta 'Principiante' come default

        # Radiobutton per il livello di difficoltà
        r1 = tk.Radiobutton(root, text="Principiante", variable=self.livello_var, value="Principiante")
        r1.grid(row=0, column=4, sticky='w')
        r2 = tk.Radiobutton(root, text="Intermedio", variable=self.livello_var, value="Intermedio")
        r2.grid(row=1, column=4, sticky='w')
        r3 = tk.Radiobutton(root, text="Avanzato", variable=self.livello_var, value="Avanzato")
        r3.grid(row=2, column=4, sticky='w')


        # === Tabella Esercizi ===
        header = ["Macchinario", "Numero", "Muscoli", "Serie", "Ripetizioni", "Recupero"]
        for col, text in enumerate(header):
            tk.Label(root, text=text, font=("Helvetica", 10, "bold")).grid(row=4, column=col, padx=5, pady=2)

        self.entries = []
        macchinario_widgets = []

        def make_callback(row_idx):
            def callback(event=None):
                selected_name = macchinario_widgets[row_idx].get().strip()
                info = ATTREZZI_MAP.get(selected_name, {})
                numero = info.get("Numero", "")
                muscolo = info.get("MuscoliCoinvolti", "")
                self.entries[row_idx][1].delete(0, tk.END)
                self.entries[row_idx][1].insert(0, numero)
                self.entries[row_idx][2].delete(0, tk.END)
                self.entries[row_idx][2].insert(0, muscolo)
            return callback


        NUM_RIGHE = 20  # puoi aumentarlo se vuoi più righe

        for row in range(NUM_RIGHE):
            row_entries = []
            for col in range(6):
                if col == 0:
                    e = AutocompleteCombobox(root, completevalues=ATTREZZI, width=25)
                    e.bind("<<ComboboxSelected>>", make_callback(row))
                    e.bind("<FocusOut>", make_callback(row))
                    e.bind("<Return>", make_callback(row))
                    macchinario_widgets.append(e)
                elif col == 1:
                    e = tk.Entry(root, width=9)
                else:
                    e = tk.Entry(root, width=18)
                e.grid(row=row + 5, column=col, padx=5, pady=2)
                row_entries.append(e)
            self.entries.append(row_entries)

    
        # === Bottoni ===
        save_btn = tk.Button(root, text="Salva in PDF", command=self.salva_pdf)
        save_btn.grid(row=15, column=0, columnspan=2, pady=20)

        genera_btn = tk.Button(root, text="Genera Scheda", command=self.genera_scheda)
        genera_btn.grid(row=15, column=2, columnspan=2, pady=20)


    def salva_pdf(self):
        nome_atleta = self.nome_entry.get().strip()
        cognome_atleta = self.cognome_entry.get().strip()
        data = self.data_entry.get().strip()
        titolo = self.titolo_combobox.get().strip()

         # === Validazione dati ===
        if not nome_atleta:
            messagebox.showerror("Errore", "Il campo 'Nome Atleta' è obbligatorio.")
            return

        try:
            datetime.strptime(data, "%d-%m-%Y")
        except ValueError:
            messagebox.showerror("Errore", "Data non valida. Usa il formato DD-MM-YYYY.")
            return
        
        file_path = filedialog.asksaveasfilename(defaultextension=".pdf", filetypes=[("PDF files", "*.pdf")])
        if not file_path:
            return

        c = canvas.Canvas(file_path)

        # === Inserimento immagine ===
        try:
            logo_path = "assets/img/logo.png"
            logo = ImageReader(logo_path)
            img_width = 260
            img_height = 100
            x = 40  # margine da sinistra
            y = page_height - img_height - 40  # margine dall’alto
            c.drawImage(logo, x-5, y, width=img_width, height=img_height, mask='auto')
        except Exception as e:
            print(f"[ATTENZIONE] Errore caricamento logo: {e}")

        # === testata ===
        y = page_height - 150
        c.setFont("Helvetica", 18)
        c.drawString(50, y, f"Nome: {nome_atleta}")
        c.drawString(300, y, f"Data: {data}")
        y -= 30

        c.setFont("Helvetica-Bold", 18)
        c.drawString(50, y, f"Scheda: {titolo}")
        y -= 30

        # === Tabella esercizi ===
        headers = ["n.", "Macchinario", "Muscoli", "Serie", "Recup."]
        x_positions = [50, 80, 255, 365, 455]
        c.setFont("Helvetica-Bold", 13)
        for x, h in zip(x_positions, headers):
            c.drawString(x, y, h)
        y -= 20
        c.setFont("Helvetica", 13)

        for row_entries in self.entries:
            if all(e.get().strip() == "" for e in row_entries):
                continue

            macchinario = row_entries[0].get()
            numero = row_entries[1].get()
            muscolo = row_entries[2].get()
            serie = row_entries[3].get()
            ripetizioni = row_entries[4].get()
            recupero = row_entries[5].get()
            
            # Costruisci le colonne secondo il nuovo ordine
            serie_ripetizioni = f"{serie} x {ripetizioni}" if serie and ripetizioni else f"{serie} min" or f"{ripetizioni} min"

            valori = [
                numero,
                macchinario,
                muscolo,
                serie_ripetizioni,
                recupero
            ]
            
            for x, val in zip(x_positions, valori):
                if not(val == numero):
                    c.setFillColorRGB(0, 0, 0)
                    c.drawString(x, y, val)
                else:
                    c.setFillColorRGB(1, 0, 0)
                    c.drawString(x, y, val)

            y -= 18  # spazio tra righe
            if y < 50:
                c.showPage()
                y = page_height - 50
        c.save()


# === Avvio app ===
if __name__ == "__main__":
    ATTREZZI = [a["Nome"] for a in att.__dict__.values() if isinstance(a, dict) and "Nome" in a]
    ATTREZZI_MAP = {
        a["Nome"]: {
            "Numero": a["Numero"],
            "MuscoliCoinvolti": a["MuscoliCoinvolti"]
        }
        for a in att.__dict__.values()
        if isinstance(a, dict) and "Nome" in a and "Numero" in a and "MuscoliCoinvolti" in a
    }
    TIPI_SCHEDA_PER_OBIETTIVO = {
        k.replace("_", " "): v
        for k, v in ob.__dict__.items()
        if isinstance(v, list)
    }
    TIPI_SCHEDA_PER_OBIETTIVO[" "] = TIPI_SCHEDA_PER_OBIETTIVO.get("personalizzata", [""])

    root = tk.Tk()

    app = SchedaAllenamentoApp(root)
    root.mainloop()