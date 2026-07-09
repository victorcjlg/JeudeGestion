from flask import Flask, render_template, request, redirect, url_for
from datetime import datetime, timedelta

from models import db, Joueur, Batiment, Construction
from batiments import BATIMENTS

app = Flask(__name__)

app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///database.db"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

db.init_app(app)


# ==========================================================
# Initialisation des bâtiments
# ==========================================================

def initialiser_batiments():

    if Batiment.query.first():
        return

    db.session.add_all(BATIMENTS)
    db.session.commit()


with app.app_context():
    db.create_all()
    initialiser_batiments()


# ==========================================================
# Accueil
# ==========================================================

@app.route("/")
def accueil():

    joueurs = Joueur.query.all()

    return render_template(
        "accueil.html",
        joueurs=joueurs
    )


# ==========================================================
# Création d'un joueur
# ==========================================================

@app.route("/ajouter", methods=["GET", "POST"])
def ajouter():

    if request.method == "POST":

        joueur = Joueur(
            nom=request.form["nom"],
            argent=10,
            population=100
        )

        db.session.add(joueur)
        db.session.commit()

        return redirect(url_for("accueil"))

    return render_template("ajouter.html")


# ==========================================================
# Colonie
# ==========================================================

@app.route("/joueur/<int:joueur_id>")
def joueur(joueur_id):

    joueur = Joueur.query.get_or_404(joueur_id)

    maintenant = datetime.now()

    constructions = Construction.query.filter_by(
        joueur_id=joueur.id
    ).all()

    # ------------------------------------------------------
    # Fin des constructions
    # ------------------------------------------------------

    for construction in constructions:

        if not construction.terminee:

            if construction.date_fin <= maintenant:

                construction.terminee = True

    # ------------------------------------------------------
    # Production automatique (toutes les 24 h)
    # ------------------------------------------------------

    jours = int(
        (maintenant - joueur.derniere_maj).total_seconds() // (24 * 3600)
    )

    if jours > 0:

        gain_rs = 0
        gain_h = 0

        for construction in constructions:

            if construction.terminee:

                gain_rs += construction.batiment.production_rs
                gain_h += construction.batiment.production_h

        joueur.argent += gain_rs * jours
        joueur.population += gain_h * jours

        # On conserve les heures restantes
        joueur.derniere_maj += timedelta(days=jours)

    db.session.commit()

    # Recharge les constructions
    constructions = Construction.query.filter_by(
        joueur_id=joueur.id
    ).all()

    batiments = Batiment.query.order_by(
        Batiment.palier,
        Batiment.nom
    ).all()

    # ------------------------------------------------------
    # Tableau de bord
    # ------------------------------------------------------

    production_rs = 0
    production_h = 0

    nb_batiments = 0
    nb_constructions = 0

    historique = {}

    for construction in constructions:

        if not construction.terminee:

            reste = construction.date_fin - maintenant

            if reste.total_seconds() > 0:

                heures = int(reste.total_seconds() // 3600)
                minutes = int((reste.total_seconds() % 3600) // 60)

                construction.temps_restant = f"{heures} h {minutes} min"

            else:

                construction.temps_restant = "Terminée"

    return render_template(

        "joueur.html",

        joueur=joueur,
        batiments=batiments,
        constructions=constructions,
        production_rs=production_rs,
        production_h=production_h,
        nb_batiments=nb_batiments,
        nb_constructions=nb_constructions,
        historique=historique
    )


# ==========================================================
# Construire
# ==========================================================

@app.route("/construire/<int:joueur_id>/<int:batiment_id>", methods=["POST"])
def construire(joueur_id, batiment_id):

    joueur = Joueur.query.get_or_404(joueur_id)

    batiment = Batiment.query.get_or_404(batiment_id)

    if joueur.argent >= batiment.cout_rs:

        joueur.argent -= batiment.cout_rs

        construction = Construction(

            joueur_id=joueur.id,

            batiment_id=batiment.id,

            date_debut=datetime.now(),

            date_fin=datetime.now() + timedelta(hours=24),

            terminee=False

        )

        db.session.add(construction)

        db.session.commit()

    return redirect(
        url_for(
            "joueur",
            joueur_id=joueur.id
        )
    )


# ==========================================================
# Lancement
# ==========================================================
@app.route("/ajouter_rs/<int:joueur_id>", methods=["POST"])
def ajouter_rs(joueur_id):

    joueur = Joueur.query.get_or_404(joueur_id)

    montant = int(request.form["montant"])

    if montant > 0:
        joueur.argent += montant
        db.session.commit()

    return redirect(url_for("joueur", joueur_id=joueur.id))
if __name__ == "__main__":
    app.run(debug=True)