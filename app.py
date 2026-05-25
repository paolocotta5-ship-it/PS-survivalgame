import sqlite3
from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

# Funzione di supporto per connettersi al database
def get_db_connection():
    conn = sqlite3.connect('database.db')
    conn.row_factory = sqlite3.Row  # Permette di accedere ai campi per nome come un dizionario
    return conn

# Rotta principale: Home page
@app.route('/')
def index():
    return render_template('index.html')

# Rotta Catalogo: Lettura dati da database
@app.route('/catalogo')
def catalogo():
    conn = get_db_connection()
    # Query SQL per prelevare tutti i record
    giochi = conn.execute('SELECT * FROM videogiochi').fetchall()
    conn.close()
    return render_template('catalogo.html', giochi=giochi)

# Rotta Form: Ricezione e salvataggio dei dati
@app.route('/nuovo-gioco', methods=('GET', 'POST'))
def nuovo_gioco():
    if request.method == 'POST':
        # Recupero dei dati inviati dal form HTML
        titolo = request.form['titolo']
        piattaforma = request.form['piattaforma']
        anno_uscita = request.form['anno_uscita']
        sviluppatore = request.form['sviluppatore']
        voto = request.form['voto']
        descrizione = request.form['descrizione']

        # Connessione e scrittura nel database SQL
        conn = get_db_connection()
        conn.execute('''
            INSERT INTO videogiochi (titolo, piattaforma, anno_uscita, sviluppatore, voto, descrizione)
            VALUES (?, ?, ?, ?, ?, ?)
        ''', (titolo, piattaforma, anno_uscita, sviluppatore, voto, descrizione))
        conn.commit()
        conn.close()
        
        # Dopo il salvataggio, reindirizza l'utente al catalogo aggiornato
        return redirect(url_for('catalogo'))

    # Se la richiesta è GET, mostra semplicemente la pagina con il form
    return render_template('nuovo.html')

if __name__ == '__main__':
    app.run(debug=True)