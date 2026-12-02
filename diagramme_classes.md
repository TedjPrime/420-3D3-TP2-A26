# Diagramme de classes — TP2 GameNeuve

```mermaid
classDiagram
    direction TB

    %% ===== Patron Composite (models/) =====
    class Composant {
        <<abstract>>
        +id: int
        +nom: str
        +description: str
        +nb_ventes: int
        +image_url: str
        #_prix_brut()* float
        +prix_total() float
        +nb_items()* int
        +est_bundle()* bool
    }
    class Feuille {
        <<abstract>>
        +prix: float
        #_prix_brut() float
        +nb_items() int
        +est_bundle() bool
    }
    class Composite {
        <<abstract>>
        +rabais: float
        +enfants: list~Composant~
        +ajouter(enfant: Composant)
        +retirer(enfant: Composant)
        #_prix_brut() float
        +nb_items() int
        +est_bundle() bool
    }
    class ProduitNumerique
    class Bundle

    Composant <|-- Feuille
    Composant <|-- Composite
    Feuille <|-- ProduitNumerique
    Composite <|-- Bundle
    Composite o-- "0..*" Composant : enfants

    %% ===== Patron Stratégie : tri =====
    class StrategieTri {
        <<abstract>>
        +trier(produits)* list
    }
    class StrategieTriParNom {
        +trier(produits) list
    }
    class StrategieTriParPrix {
        +trier(produits) list
    }
    class StrategieTriParPopularite {
        +trier(produits) list
    }
    StrategieTri <|-- StrategieTriParNom
    StrategieTri <|-- StrategieTriParPrix
    StrategieTri <|-- StrategieTriParPopularite

    %% ===== Patron Stratégie : affichage =====
    class StrategieAffichage {
        <<abstract>>
        +afficher(produits)* list~dict~
    }
    class StrategieAffichageCompact {
        +afficher(produits) list~dict~
    }
    class StrategieAffichageDetaille {
        +afficher(produits) list~dict~
    }
    StrategieAffichage <|-- StrategieAffichageCompact
    StrategieAffichage <|-- StrategieAffichageDetaille

    %% ===== Contexte =====
    class Catalogue {
        -_produits: dict~int, Composant~
        -_charger(chemin: str)
        +tous() list
        +obtenir(id: int) Composant
        +afficher_produits(strategie_tri: StrategieTri, strategie_affichage: StrategieAffichage) list~dict~
    }
    Catalogue o-- "*" Composant : _produits
    Catalogue ..> ProduitNumerique : crée
    Catalogue ..> Bundle : crée
    Catalogue --> StrategieTri : délègue le tri
    Catalogue --> StrategieAffichage : délègue le formatage
    StrategieTri ..> Composant : trie
    StrategieAffichage ..> Composant : formate
    StrategieAffichageDetaille ..> Bundle : vérifie le type
```
