# UNIVERSAL_LOG v8.11.3 — Protocole gelé phase C et bras complémentaires

Gelé le 6 décembre 2026, avant tout lancement. Aucun paramètre ne change en
cours de lot sans nouveau protocole et go explicite de Zackary. Code gelé :
monolithe `UNIVERSAL_LOG_v8.11.3_agents_monolith.py`, SHA-256
`67cf9b4d17271b11cda32de00a67a9b975657a82f1ea22faf17b2197c77cacda`, vérifié
par le driver au chargement. Driver : `run_campaign_v8113.py` de ce dépôt
(hash enregistré dans chaque rapport produit).

## Variantes, toujours séparées

- `katz27` : variante primaire. MaxT sur 27 agents, Katz exclu via
  `exclude_boundary_sensitive=True` ; Katz reste calculé parmi les 29 agents.
- `agents28` : variante témoin. MaxT sur 28 agents calibrables, défaut du
  monolithe. Elle sert de contraste, jamais de verdict principal.
- Les deux variantes sont lancées séparément et rapportées séparément,
  jamais fusionnées.

## Bras 1 — Phase C confirmatoire (le verdict principal)

- Systèmes H₀ : white_noise, ar1_085, ar2_osc, arma11.
- n = 300 points, 1 000 graines par système, 199 substituts IAAFT,
  profil `full_scientific`, tau fixe.
- Graine maîtresse NOUVELLE : 20261206. Aucune graine de la phase B
  (maîtresse 42) n'est réutilisée : la phase C est entièrement
  hors-échantillon par rapport à la découverte Katz et à la phase B.
- Alpha principal 0,03 ; 0,01 et 0,05 rapportés aussi.
- Critère gelé, par système H₀, sous katz27 : borne supérieure Wilson 95 %
  du taux de rejet MaxT à α = 0,03 ≤ 0,045. À 1 000 graines, un taux
  ponctuel de 3,0 % donne une borne supérieure d'environ 4,2 % ; le critère
  échoue si le taux ponctuel dépasse environ 3,3 %.
- Critères secondaires gelés : taux d'échec du protocole < 2 % par système ;
  rétention médiane des substituts communs ≥ 0,95 ; taux ajusté par agent
  rapporté.
- Surveillance nommée avant run : PCA_Participation sur ar2_osc (pilote de
  7/10 rejets à α = 0,05 en phase B sous katz27, taux nominal respecté).
  On rapporte sa part des rejets ; aucune exclusion n'est décidée sur la
  phase C. Si son taux de pilote dépasse nettement les autres agents, la
  suite sera un protocole de découverte/confirmation séparé, comme pour Katz.
- Si un système échoue au critère : publié comme tel, avec ses chiffres.
  Pas de relance avec d'autres graines pour « repasser », pas de changement
  de critère après lecture des résultats.
- Exécution : GitHub Actions, matrice par système, 4 workers, un run par
  variante. Réplication locale optionnelle ensuite, à graines identiques,
  si Zackary le demande ; la comparaison Git/local suit la méthode phase B.

## Bras 2 — Taille (n ∈ {100, 800})

- Systèmes H₀ : white_noise, ar1_085. n = 100 puis n = 800, 50 graines par
  combinaison, 199 substituts IAAFT, profil `full_scientific`, tau fixe.
- Graine maîtresse : 20261206 (même famille neuve que la phase C ; les
  systèmes et n diffèrent, donc aucune collision d'essai avec la phase C).
- Variantes : katz27 primaire, agents28 témoin, lancées séparément.
- Lecture gelée : taux de rejet à α = 0,01 / 0,03 / 0,05 avec IC Wilson,
  par n et par système. Bras descriptif : aucun critère de passage, aucune
  décision d'exclusion sur 50 graines. Il dit si le contrôle tient quand la
  série raccourcit ou s'allonge, rien de plus.

## Bras 3 — Puissance (systèmes H₁)

- Systèmes : lorenz63, henon, garch11. n = 300, 50 graines par système,
  199 substituts IAAFT, profil `full_scientific`, tau fixe.
- Graine maîtresse : 20261206.
- Variantes : katz27 primaire, agents28 témoin, lancées séparément.
- Lecture gelée : taux de rejet à α = 0,01 / 0,03 / 0,05 avec IC Wilson,
  agents pilotes des rejets. Jamais mélangé au taux de faux positifs H₀.
  Référence phase B rapportée par l'autre IA (non remesurée ici) :
  lorenz63 8/15, henon 15/15, garch11 1/15 à α = 0,03 sous les deux
  variantes — la puissance ne dépendait pas de Katz sur ces tirages.

## Exclusions et limites nommées

- `sine_pure`, `quasiperiodic`, `multiharmonic` : exclus tant que leur
  interprétation H₀ spectrale sous IAAFT n'est pas tranchée par Zackary.
- 199 substituts donnent une résolution p minimale de 0,005 : les p
  individuelles BH/Holm à α = 0,03 ne sont pas tranchées par ce protocole.
  Un bras 999 substituts (B ≥ 933) serait un protocole séparé.
- La phase C juge le contrôle du taux de faux positifs de MaxT sur ces
  4 systèmes synthétiques H₀, à n = 300. Elle ne dit rien sur des données
  réelles ni sur d'autres régimes.

## Provenance et publication

- Chaque run produit : rapport JSON (variante, systèmes, graines, hash
  monolithe, hash driver, empreinte d'environnement, taux, pilotes),
  checkpoints par essai, export parquet. Artefacts GitHub conservés 90 jours.
- Rapport de phase C rédigé après les runs, verdict d'abord, chiffres
  ensuite, provenance complète, échecs publiés tels quels.
- Lancement : uniquement sur go explicite de Zackary, bras par bras ou
  ensemble, variantes séparées dans tous les cas.
