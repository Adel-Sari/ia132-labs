# Architecture logicielle · Cantine+ (Boréalis)

## 1. Vue d’ensemble et choix architectural

Cantine+ adopte une architecture de **monolithe modulaire Python (FastAPI / Django)** appuyée par une base de données relationnelle **PostgreSQL** (hébergée au Canada pour la conformité Loi 25) et un **worker asynchrone** léger (Celery / Redis + tâche planifiée nocturne).

Ce choix répond aux contraintes clés de Boréalis (équipe de 4 développeurs, pilote à Laval en 3 sprints / 6 semaines, déploiement sur les 3 sites en 5 sprints) tout en garantissant l’intégrité transactionnelle (ACID) requise pour la gestion des **allergènes**, des créneaux de retrait et de la **paie SAP**.

## 2. Diagramme d’architecture

```mermaid
flowchart TB
    subgraph Utilisateurs["Utilisateurs (Web Responsive)"]
        EMP["Employés permanents<br/>(Consultation menu, commande, QR)"]
        CUI["Équipe Cuisine / Nutrition<br/>(Saisie menus/allergènes, KDS, scan QR)"]
        GES["Gestionnaires Boréalis<br/>(Rapports hebdomadaires)"]
    end

    subgraph External["Systèmes Externes"]
        ENTRA["Microsoft Entra ID<br/>(SSO OIDC / OAuth2)"]
        SAP["Système de Paie SAP<br/>(Interface SOAP · Batch nocturne)"]
        PSP["Prestataire Paiement Carte<br/>(Stripe / Moneris hébergé)"]
        NOTIF_EXT["Passerelles Email & SMS<br/>(SendGrid / Twilio)"]
    end

    subgraph CantinePlus["Cantine+ · Monolithe Modulaire Python (Région Canada)"]
        GW["Reverse Proxy / TLS + Cache Menu (8 h 30)"]

        subgraph App["Application Backend Python (Stateless · 2 instances)"]
            MOD_AUTH["Module Auth & Profils<br/>(Entra ID + filtre permanents)"]
            MOD_MENU["Module Menus & Allergènes<br/>(Saisie, validation, horodatage)"]
            MOD_CMD["Module Commandes & Créneaux<br/>(Cut-off 10 h 30, capacité 15 min, QR)"]
            MOD_PAY["Module Paiements & Remboursements<br/>(Carte + retenue paie)"]
            MOD_RPT["Module Cuisine & Rapports<br/>(File cuisine + agrégats Loi 25)"]
        end

        WORKER["Worker Asynchrone & Scheduler<br/>(Celery / Redis)"]
        DB[("PostgreSQL<br/>(Données transactionnelles & audit)")]
    end

    EMP & CUI & GES --> GW
    GW --> MOD_AUTH & MOD_MENU & MOD_CMD & MOD_PAY & MOD_RPT
    MOD_AUTH <-->|"Authentification SSO"| ENTRA

    MOD_MENU <--> DB
    MOD_CMD <--> DB
    MOD_PAY <--> DB
    MOD_RPT <--> DB

    MOD_PAY <-->|"Paiement & remboursement < 10 h 30"| PSP
    MOD_CMD -->|"Événement : Repas prêt"| WORKER
    WORKER -->|"Envoi Email & SMS"| NOTIF_EXT
    WORKER <-->|"Import employés permanents /<br/>Export retenues paie (SOAP nuit)"| SAP
    WORKER <--> DB