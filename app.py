import os
import shutil
import sqlite3
from flask import Flask, render_template, request, redirect, url_for

base_dir = os.path.dirname(os.path.abspath(__file__))
app = Flask(__name__, static_folder='static', template_folder='templates')


def get_database_path():
    db_path = os.environ.get('DATABASE_PATH')
    if not db_path:
        db_path = os.path.join(base_dir, 'database.db')

    if os.environ.get('VERCEL'):
        tmp_db = os.path.join('/tmp', 'database.db')
        if not os.path.exists(tmp_db):
            source_db = os.path.join(base_dir, 'database.db')
            if os.path.exists(source_db):
                shutil.copy(source_db, tmp_db)
            else:
                open(tmp_db, 'a').close()
        db_path = tmp_db

    return db_path


# Funzione di supporto per connettersi al database
def get_db_connection():
    conn = sqlite3.connect(get_database_path())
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
    giochi = conn.execute('SELECT * FROM videogiochi').fetchall()
    conn.close()
    return render_template('catalogo.html', giochi=giochi)


# Rotta Form: Ricezione e salvataggio dei dati
@app.route('/nuovo-gioco', methods=('GET', 'POST'))
def nuovo_gioco():
    if request.method == 'POST':
        titolo = request.form['titolo']
        piattaforma = request.form['piattaforma']
        anno_uscita = request.form['anno_uscita']
        sviluppatore = request.form['sviluppatore']
        voto = request.form['voto']
        descrizione = request.form['descrizione']

        conn = get_db_connection()
        conn.execute('''
            INSERT INTO videogiochi (titolo, piattaforma, anno_uscita, sviluppatore, voto, descrizione)
            VALUES (?, ?, ?, ?, ?, ?)
        ''', (titolo, piattaforma, anno_uscita, sviluppatore, voto, descrizione))
        conn.commit()
        conn.close()

        return redirect(url_for('catalogo'))

    return render_template('nuovo.html')


if __name__ == '__main__':
    app.run(host='0.0.0.0', port=int(os.environ.get('PORT', 5000)))