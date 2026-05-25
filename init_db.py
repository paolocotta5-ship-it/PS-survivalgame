import sqlite3

# Connessione al database (crea il file se non esiste)
conn = sqlite3.connect('database.db')
cursor = conn.cursor()

# Creazione della tabella con più di 5 campi significativi
cursor.execute('''
CREATE TABLE IF NOT EXISTS videogiochi (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    titolo TEXT NOT NULL,
    piattaforma TEXT NOT NULL,
    anno_uscita INTEGER NOT NULL,
    sviluppatore TEXT NOT NULL,
    voto INTEGER NOT NULL,
    descrizione TEXT NOT NULL
)
''')

# Lista dei 10 record pronti
giochi = [
    ("Subnautica", "PS4 / PS5", 2018, "Unknown Worlds", 9, "Sopravvivenza sottomarina su un pianeta alieno oceanico e misterioso."),
    ("The Forest", "PS4", 2018, "Endnight Games", 8, "Sopravvivi a un incidente aereo in una foresta popolata da mutanti cannibali."),
    ("No Man's Sky", "PS4 / PS5", 2016, "Hello Games", 9, "Esplorazione, costruzione e sopravvivenza in un intero universo procedurale."),
    ("Ark: Survival Evolved", "PS4", 2017, "Studio Wildcard", 7, "Sopravvivenza hardcore su un'isola misteriosa popolata da dinosauri."),
    ("Green Hell", "PS4 / PS5", 2021, "Creepy Jar", 8, "Simulatore di sopravvivenza iper-realistico nella foresta Amazzonica."),
    ("Stranded Deep", "PS4", 2020, "Beam Team Games", 6, "Nei panni di un naufrago nel Pacifico tra isole deserte e squali feroci."),
    ("DayZ", "PS4", 2019, "Bohemia Interactive", 7, "Sopravvivenza multiplayer spietata in un mondo post-apocalittico con zombie."),
    ("Conan Exiles", "PS4", 2018, "Funcom", 8, "Sopravvivenza, build e combattimenti nel brutale mondo fantasy di Conan."),
    ("Rust", "PS4", 2021, "Facepunch Studios", 7, "Gioco interamente multiplayer basato su raid, PvP e gestione risorse."),
    ("Subnautica: Below Zero", "PS4 / PS5", 2021, "Unknown Worlds", 8, "Sequel di Subnautica, ambientato in una regione polare e congelata.")
]

# Inserimento bulk dei dati
cursor.executemany('''
INSERT INTO videogiochi (titolo, piattaforma, anno_uscita, sviluppatore, voto, descrizione)
VALUES (?, ?, ?, ?, ?, ?)
''', giochi)

conn.commit()
conn.close()
print("Database creato e popolato con successo!")