from flask_sqlalchemy import SQLAlchemy
from datetime import datetime

db = SQLAlchemy()


class Joueur(db.Model):
    __tablename__ = "joueurs"

    id = db.Column(db.Integer, primary_key=True)
    nom = db.Column(db.String(100), nullable=False)
    argent = db.Column(db.Integer, default=0)
    population = db.Column(db.Integer, default=0)
    derniere_maj = db.Column(db.DateTime, default=datetime.utcnow)


class Batiment(db.Model):
    __tablename__ = "batiments"

    id = db.Column(db.Integer, primary_key=True)

    nom = db.Column(db.String(100), nullable=False)
    categorie = db.Column(db.String(30), nullable=False)

    palier = db.Column(db.Integer, nullable=False)

    cout_rs = db.Column(db.Integer, nullable=False)

    production_rs = db.Column(db.Integer, default=0)
    production_h = db.Column(db.Integer, default=0)

    temps_construction = db.Column(db.Integer, default=24)


class Construction(db.Model):
    __tablename__ = "constructions"

    id = db.Column(db.Integer, primary_key=True)

    joueur_id = db.Column(
        db.Integer,
        db.ForeignKey("joueurs.id"),
        nullable=False
    )

    batiment_id = db.Column(
        db.Integer,
        db.ForeignKey("batiments.id"),
        nullable=False
    )

    date_debut = db.Column(
        db.DateTime,
        default=datetime.utcnow
    )

    date_fin = db.Column(
        db.DateTime,
        nullable=False
    )

    terminee = db.Column(
        db.Boolean,
        default=False
    )

    joueur = db.relationship(
        "Joueur",
        backref="constructions"
    )

    batiment = db.relationship(
        "Batiment",
        backref="constructions"
    )