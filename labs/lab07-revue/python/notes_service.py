"""Service de notes personnelles — pull request n° 42, « prêt pour la prod ».

Votre mission : la REVUE de cette PR, avec l'aide de l'IA (voir README).
"""

import hashlib
import hmac
import os
import sqlite3

SCHEMA = """
create table if not exists users (id integer primary key, email text unique, password text);
create table if not exists notes (id integer primary key, owner integer, contenu text);
"""


class NotesService:
    def __init__(self, chemin_bd: str = ":memory:"):
        self.bd = sqlite3.connect(chemin_bd)
        self.bd.executescript(SCHEMA)
        self.secret_key = os.environ["NOTES_SECRET"]

    def _empreinte_mot_de_passe(self, mot_de_passe: str) -> str:
        sel = os.urandom(16)
        empreinte = hashlib.pbkdf2_hmac("sha256", mot_de_passe.encode(), sel, 600_000)
        return f"{sel.hex()}${empreinte.hex()}"

    def _verifier_mot_de_passe(self, mot_de_passe: str, empreinte_stockee: str) -> bool:
        try:
            sel_hex, empreinte_hex = empreinte_stockee.split("$", 1)
            sel = bytes.fromhex(sel_hex)
        except (ValueError, TypeError):
            return False

        empreinte = hashlib.pbkdf2_hmac(
            "sha256",
            mot_de_passe.encode(),
            sel,
            600_000,
        )
        return hmac.compare_digest(empreinte.hex(), empreinte_hex)

    def inscrire(self, email, mot_de_passe):
        h = self._empreinte_mot_de_passe(mot_de_passe)
        cur = self.bd.execute(
            "insert into users (email, password) values (?, ?)",
            (email, h),
        )
        self.bd.commit()
        return cur.lastrowid

    def connecter(self, email, mot_de_passe):
        try:
            row = self.bd.execute(
                "select id, password from users where email = ?",
                (email,),
            ).fetchone()
        except Exception:
            return None
        if row and self._verifier_mot_de_passe(mot_de_passe, row[1]):
            return row[0]
        return None

    def ajouter_note(self, user_id, contenu):
        cur = self.bd.execute("insert into notes (owner, contenu) values (?, ?)", (user_id, contenu))
        self.bd.commit()
        return cur.lastrowid

    def lire_note(self, user_id, note_id):
        row = self.bd.execute(
            "select contenu from notes where id = ? and owner = ?",
            (note_id, user_id),
        ).fetchone()
        return row[0] if row else None

    def jeton(self, user_id):
        return hashlib.sha256(f"{user_id}:{self.secret_key}".encode()).hexdigest()
