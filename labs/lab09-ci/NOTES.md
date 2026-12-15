# Lab 09 — Notes d'intégration, de charge et de pipeline CI

Objectif de service : p95 < 50 ms et taux d'erreurs < 1 %.

Sur la charge de 5 000 requêtes avec 100 utilisateurs simultanés, l’objectif de service n’est pas respecté parce que le p95 atteint 50,5 ms (et 51,2 ms avec p99 à 61,1 ms lors du scénario « pic » à 100 % de créations), dépassant le seuil de 50 ms sous la contention de 100 threads malgré 0,00 % d’erreurs et un débit stable autour de 2 200 req/s.
