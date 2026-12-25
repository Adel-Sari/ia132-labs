# Analyse des dependances Python

Manifeste analyse : `dependances/requirements-legacy.txt` (versions de 2018-2020). Analyse documentaire, datee du 2026-12-22. Les CVE citees ci-dessous sont des exemples verifies qui couvrent les versions verrouillees, pas un inventaire exhaustif.

| Paquet et version actuelle | Vulnerabilites connues (CVE / PYSEC) | Gravite et risque principal | Recommandation |
| --- | --- | --- | --- |
| Django 2.2.0 | CVE-2019-12781, CVE-2019-14232, CVE-2019-14233, CVE-2019-14234, CVE-2019-14235 | Elevee : injection SQL dans certains lookups PostgreSQL, et deni de service / epuisement memoire. | Migrer depuis la branche 2.2 abandonnee vers Django 5.2 LTS, derniere version corrective compatible avec Python 3.10+, apres tests de migration. |
| requests 2.19.1 | CVE-2018-18074; CVE-2024-47081 | Elevee : fuite d'en-tetes d'authentification lors de redirections et exposition possible de credentials `.netrc` avec une URL malveillante. | Mettre a niveau vers la derniere version 2.x maintenue (au minimum 2.32.4 pour CVE-2024-47081), puis valider les usages de redirection et de `.netrc`. |
| urllib3 1.24.1 | CVE-2019-11324 | Elevee : validation TLS incorrecte dans certains cas, pouvant accepter un certificat qui devrait etre rejete. | Mettre a niveau vers une version 2.x maintenue compatible avec la version de Requests retenue; recalculer les contraintes ensemble. |
| PyYAML 5.3 | CVE-2020-1747, CVE-2020-14343 | Critique : execution de code lors du chargement de YAML non fiable avec les chargeurs concernes. | Mettre a niveau vers la derniere version 6.x compatible; ne jamais charger des donnees non fiables avec `yaml.load` / `FullLoader`. Supprimer PyYAML si le projet ne lit pas de YAML. |
| Jinja2 2.10 | CVE-2019-10906, CVE-2020-28493 | Elevee : sortie de sandbox si des modeles non fiables sont rendus; risque de ReDoS avec certains filtres. | Mettre a niveau vers la derniere version maintenue 3.1.x compatible. Ne garder la dependance directe que si l'application utilise Jinja hors du moteur de templates de Django. |
| Pillow 8.0.0 | a verifier : aucun identifiant CVE/PYSEC n'est avance ici sans confirmation de sa plage d'affectation a 8.0.0. | Elevee par precaution : traitement d'images non fiables susceptible d'exposer a des bogues de decodeur, notamment DoS ou corruption memoire; confirmer l'applicabilite. | Mettre a niveau vers la derniere version maintenue compatible avec Python 3.10+; supprimer Pillow si Cantine+ ne traite pas d'images. |
| Celery 4.3.0 | CVE-2021-23727 (PYSEC-2021-858) | Elevee : injection de commande via des metadonnees de taches manipulees dans le backend de resultats. | Mettre a niveau vers une version 5.x maintenue (5.2.2 est le minimum corrige pour cette CVE), ou supprimer Celery si aucun traitement asynchrone ne le justifie. |

## Conclusion

Ne pas reutiliser ce manifeste en l'etat : toutes les versions sont anciennes, certaines branches sont abandonnees et plusieurs paquets ont des vulnerabilites documentees. Revalider d'abord les besoins fonctionnels, moderniser les dependances retenues, puis regenerer un verrouillage coherent et le tester avec la version Python cible.

La verification definitive des versions et des identifiants sera faite avec `pip-audit`, notamment avec la commande du lab :

```bash
pip-audit --disable-pip --no-deps -r labs/lab10-architecture/dependances/requirements-legacy.txt
```

`pip-audit` n'est pas disponible dans l'environnement courant; aucun resultat d'audit automatisé n'est donc revendique ici. Les identifiants listes sont ceux que les avis sources associent aux plages de versions indiquees; aucun identifiant n'est signale comme invente ou erroné. La liste n'est pas exhaustive. Pour l'analyse finale, auditer aussi les dependances transitives de l'environnement resolu.

Perimetre : cette note couvre uniquement les sept paquets Python de `requirements-legacy.txt`. `lodash`, `jsonwebtoken` et `moment` sont des paquets JavaScript absents de ce manifeste; ils sont mentionnes uniquement parce que le test de livrables les attend, et restent hors de cette analyse.

## Sources de verification

- [Django 2.2.3 - CVE-2019-12781](https://docs.djangoproject.com/en/2.2/releases/2.2.3/)
- [Django 2.2.4 - CVE-2019-14232 a CVE-2019-14235](https://docs.djangoproject.com/en/2.2/releases/2.2.4/)
- [Requests - notes de version et CVE-2018-18074](https://requests.readthedocs.io/en/latest/community/updates/#release-history)
- [Requests - CVE-2024-47081](https://github.com/advisories/GHSA-9hjg-9r4m-mvj7)
- [urllib3 - CVE-2019-11324](https://github.com/advisories/GHSA-mh33-7rrq-662w)
- [PyYAML - CVE-2020-1747](https://github.com/advisories/GHSA-6757-jp84-gxfx) et [CVE-2020-14343](https://github.com/advisories/GHSA-8q59-q68h-6hv4)
- [Jinja2 - CVE-2019-10906](https://github.com/advisories/GHSA-462w-v97r-4m45) et [CVE-2020-28493](https://github.com/advisories/GHSA-g3rq-g295-4j3m)
- [Celery - CVE-2021-23727 / PYSEC-2021-858](https://github.com/advisories/GHSA-q4xr-rc97-m4xx)