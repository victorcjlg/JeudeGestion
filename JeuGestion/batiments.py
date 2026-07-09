from models import Batiment

BATIMENTS = [

    # ---------- PALIER 1 ----------

    Batiment(nom="Centrale photovoltaïque", categorie="Utilitaire", palier=1, cout_rs=10, production_rs=5),
    Batiment(nom="Mine d'astéroïde", categorie="Utilitaire", palier=1, cout_rs=10, production_rs=5),
    Batiment(nom="Laboratoire scientifique", categorie="Utilitaire", palier=1, cout_rs=10, production_rs=5),

    Batiment(nom="Module de terraformation", categorie="Support de vie", palier=1, cout_rs=10, production_h=50),
    Batiment(nom="Centre d'étude de l'espace", categorie="Support de vie", palier=1, cout_rs=10, production_h=50),
    Batiment(nom="Drones de défense autonome", categorie="Support de vie", palier=1, cout_rs=10, production_h=50),

    # ---------- PALIER 2 ----------

    Batiment(nom="Laboratoire des énergies", categorie="Utilitaire", palier=2, cout_rs=20, production_rs=10),
    Batiment(nom="Chantier de construction de vaisseaux", categorie="Utilitaire", palier=2, cout_rs=20, production_rs=10),
    Batiment(nom="Pompe à chaleur d'étoile mourante", categorie="Utilitaire", palier=2, cout_rs=20, production_rs=10),

    Batiment(nom="Infirmerie", categorie="Support de vie", palier=2, cout_rs=20, production_h=150),
    Batiment(nom="Caserne militaire", categorie="Support de vie", palier=2, cout_rs=20, production_h=150),
    Batiment(nom="École de l'espace", categorie="Support de vie", palier=2, cout_rs=20, production_h=150),

    # ---------- PALIER 3 ----------

    Batiment(nom="Fermes photovoltaïques", categorie="Utilitaire", palier=3, cout_rs=30, production_rs=20),
    Batiment(nom="Module d'exploration autonome", categorie="Utilitaire", palier=3, cout_rs=30, production_rs=20),
    Batiment(nom="Robot autonome de forage d'astéroïde", categorie="Utilitaire", palier=3, cout_rs=30, production_rs=20),

    Batiment(nom="Hôpital spatial", categorie="Support de vie", palier=3, cout_rs=30, production_h=300),
    Batiment(nom="Vaisseau de guerre", categorie="Support de vie", palier=3, cout_rs=30, production_h=300),
    Batiment(nom="Université cosmique", categorie="Support de vie", palier=3, cout_rs=30, production_h=300),

    # ---------- PALIER 4 ----------

    Batiment(nom="Convertisseur de cœur d'étoile à neutron", categorie="Utilitaire", palier=4, cout_rs=50, production_rs=40),
    Batiment(nom="Duplicateur de matériaux électroniques", categorie="Utilitaire", palier=4, cout_rs=50, production_rs=40),
    Batiment(nom="Nanoréacteur de deutérium", categorie="Utilitaire", palier=4, cout_rs=50, production_rs=40),

    Batiment(nom="Étoile de la mort", categorie="Support de vie", palier=4, cout_rs=50, production_h=600),
    Batiment(nom="Vaisseau Amiral d'exploration scientifique", categorie="Support de vie", palier=4, cout_rs=50, production_h=600),
    Batiment(nom="Bibliothèque babélo-sidérale des connaissances", categorie="Support de vie", palier=4, cout_rs=50, production_h=600),

    # ---------- PALIER 5 ----------

    Batiment(nom="Application énergétique de la théorie du tout", categorie="Utilitaire", palier=5, cout_rs=60, production_rs=80),
    Batiment(nom="Ordinateur quantique", categorie="Utilitaire", palier=5, cout_rs=60, production_rs=80),

    Batiment(nom="Foyer culturel auto géré", categorie="Support de vie", palier=5, cout_rs=60, production_h=1000),
    Batiment(nom="Centre de recherche de la théorie du tout", categorie="Support de vie", palier=5, cout_rs=60, production_h=1000),
]