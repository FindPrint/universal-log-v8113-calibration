# UNIVERSAL_LOG v8.11.3 — Rapport formel de la phase B (6 décembre 2026)

## Verdict

Confirmation hors-échantillon complète de l'hypothèse Katz. Sur les graines
confirmatoires 25–199, qui n'ont pas servi à découvrir l'effet, la variante
`agents28` (Katz inclus dans MaxT) présente une inflation nette du taux de
faux positifs sur les systèmes autocorrélés ar1_085 (9,14 %) et ar2_osc
(9,71 %) à α = 0,03, Katz pilotant à lui seul la quasi-totalité des rejets.
La variante `katz27` (Katz exclu de MaxT, conservé parmi les 29 agents)
redescend sous le nominal sur les 4 systèmes H₀ : 1,71 % à 2,29 % en
confirmatoire, 2,14 % poolé. Le critère pré-enregistré de borne supérieure
Wilson 95 % ≤ 5,50 % par système n'est formellement atteint que sur arma11 ;
sur les trois autres systèmes la borne vaut 5,72–5,73 % par la seule largeur
mécanique de l'échantillon (n = 175–200), les taux ponctuels étant de
2,29 % à 2,50 %. C'est un manque de puissance, pas une inflation mesurée ;
la phase C (1 000 graines) est conçue pour trancher ce critère.

Reproductibilité : les 1 600 essais (800 par variante) sont identiques entre
la machine locale et GitHub Actions à graines égales — p_maxT_global, p par
agent, agent pilote, graines d'essai et IAAFT, statut et rétention IAAFT
identiques, 0 % d'échec des deux côtés. Seul écart : `provenance_hash`,
expliqué par le code : `_calibration_trial_provenance()` inclut
`_env_fingerprint()` dans la chaîne hachée (ligne 12654 du monolithe), donc
Python 3.12.16 (Git) contre 3.12.3 (local) produit volontairement une
empreinte distincte. La reproductibilité numérique entre les deux versions
de Python est parfaite.

## Protocole gelé avant lancement (6 décembre 2026, ~00 h 10 EST)

- Monolithe : `UNIVERSAL_LOG_v8.11.3_agents_monolith.py`, 14 304 lignes,
  SHA-256 `67cf9b4d17271b11cda32de00a67a9b975657a82f1ea22faf17b2197c77cacda`,
  gelé, jamais modifié pendant la campagne. Self-test 112/112 avant lancement.
- Variantes séparées, jamais fusionnées : `agents28` (MaxT sur 28 agents
  calibrables, défaut du monolithe) et `katz27` (MaxT sur 27 agents, Katz
  exclu via `exclude_boundary_sensitive=True`, fonction existante du
  monolithe injectée par le driver ; Katz reste calculé parmi les 29 agents).
- Systèmes H₀ : white_noise, ar1_085, ar2_osc, arma11. n = 300 points,
  200 graines par système, graine maîtresse 42, 199 substituts IAAFT,
  profil `full_scientific`, tau fixe.
- Graines 0–24 : pilote de découverte de l'effet Katz (ar2_osc déjà mesuré
  avant la campagne : 4/25 rejets à α = 0,03, pilote Katz dans les 5 rejets
  à α = 0,05 ; sans Katz 1/25 et 2/25). Graines 25–199 : confirmatoire.
  Les deux taux sont rapportés séparément, jamais fusionnés en un seul
  verdict confirmatoire.
- Alpha principal 0,03 ; 0,01 et 0,05 rapportés aussi.
- Critères écrits avant run, par système H₀ : borne supérieure Wilson 95 %
  du taux de rejet MaxT ≤ 0,055 à α = 0,03 ; taux d'échec du protocole
  < 2 % ; rétention médiane des substituts communs ≥ 0,95.
- `sine_pure`, `quasiperiodic`, `multiharmonic` exclus des bras : leur
  interprétation H₀ spectrale sous IAAFT n'est pas tranchée.

## Résultats — rejets à α = 0,03 (IC Wilson 95 %)

| Système H₀ | agents28 conf. 25–199 | katz27 conf. 25–199 | katz27 total 0–199 | katz27 α = 0,05, 0–199 |
|---|---|---|---|---|
| white_noise | 4/175 (2,29 %, [0,89 ; 5,73]) | 4/175 (2,29 %, [0,89 ; 5,73]) | 6/200 (3,00 %, [1,38 ; 6,39]) | 8/200 (4,00 %) |
| ar1_085 | 16/175 (9,14 %, [5,71 ; 14,33]) | 4/175 (2,29 %, [0,89 ; 5,73]) | 5/200 (2,50 %, [1,07 ; 5,72]) | 6/200 (3,00 %) |
| ar2_osc | 17/175 (9,71 %, [6,15 ; 15,01]) | 4/175 (2,29 %, [0,89 ; 5,73]) | 5/200 (2,50 %, [1,07 ; 5,72]) | 10/200 (5,00 %) |
| arma11 | 8/175 (4,57 %, [2,33 ; 8,76]) | 3/175 (1,71 %, [0,58 ; 4,92]) | 3/200 (1,50 %, [0,51 ; 4,32]) | 7/200 (3,50 %) |
| Poolé H₀ | 45/700 (6,43 %, [4,84 ; 8,49]) | 15/700 (2,14 %, [1,30 ; 3,51]) | 19/800 (2,38 %, [1,53 ; 3,68]) | 31/800 (3,88 %) |

Rejets complets pilote / confirmatoire / total, α = 0,01 / 0,03 / 0,05
(identiques Git et local) :

- agents28 white_noise : pilote 0/2/3 ; confirmatoire 1/4/5 ; total 1/6/8.
- agents28 ar1_085 : pilote 1/2/3 ; confirmatoire 15/16/22 ; total 16/18/25.
- agents28 ar2_osc : pilote 2/4/5 ; confirmatoire 11/17/23 ; total 13/21/28.
- agents28 arma11 : pilote 0/0/0 ; confirmatoire 1/8/14 ; total 1/8/14.
- katz27 white_noise : pilote 0/2/3 ; confirmatoire 1/4/5 ; total 1/6/8.
- katz27 ar1_085 : pilote 0/1/1 ; confirmatoire 3/4/5 ; total 3/5/6.
- katz27 ar2_osc : pilote 0/1/2 ; confirmatoire 1/4/8 ; total 1/5/10.
- katz27 arma11 : pilote 0/0/0 ; confirmatoire 0/3/7 ; total 0/3/7.

Taux d'échec du protocole : 0/200 par système, par variante, par source
(critère < 2 % atteint). Rétention IAAFT identique Git/local.

## Agents pilotes des rejets à α = 0,05 (total 0–199)

- agents28 white_noise : PermutationEntropy ×3, MFDFASpectrum ×2, Danco ×2,
  Autocorr1 ×1.
- agents28 ar1_085 : Katz ×22, Danco ×3.
- agents28 ar2_osc : Katz ×27, MFA ×1.
- agents28 arma11 : Katz ×9, PCA_Participation ×3, Autocorr1 ×1,
  MFDFASpectrum ×1.
- katz27 white_noise : identique à agents28.
- katz27 ar1_085 : Danco ×3, PCA_Participation ×2, Autocorr1 ×1.
- katz27 ar2_osc : PCA_Participation ×7, Autocorr1 ×1, Sevcik ×1, MFA ×1.
- katz27 arma11 : PCA_Participation ×3, Autocorr1 ×3, MFDFASpectrum ×1.

Point de veille pour la phase C : sous katz27, PCA_Participation pilote
7/10 rejets sur ar2_osc à α = 0,05, sans dépasser le taux nominal
(5,00 %). C'est le seul agent à surveiller spécifiquement sur 1 000 graines.
Aucune exclusion ne sera décidée sur la phase B : toute décision sur
PCA_Participation exigera ses propres graines de découverte et de
confirmation, comme pour Katz.

## Lecture du critère pré-enregistré

Critère : borne supérieure Wilson 95 % ≤ 5,50 % à α = 0,03 par système.
Sous katz27 : arma11 passe (4,92 % en confirmatoire, 4,32 % au total) ;
white_noise, ar1_085 et ar2_osc affichent 5,72–5,73 % en confirmatoire
(6,39 %, 5,72 %, 5,72 % au total). Les taux ponctuels sont tous sous le
nominal ; l'écart au critère est la largeur mécanique de l'intervalle à
n = 175–200. Verdict formel : critère non atteint sur 3 systèmes sur 4,
sans inflation mesurée. La phase C à 1 000 graines réduit la demi-largeur
Wilson à environ ±1,0 point et tranchera définitivement, avec un critère
resserré (voir `PROTOCOLE_PHASE_C_v8.11.3.md`).

## Provenance complète

- Code gelé : monolithe SHA-256 ci-dessus ; driver de campagne phase B
  `run_phaseB_v8113.py` (dans ce dépôt), SHA-256
  `e36be4a1ef9fb84ec1bf3291817b320b22f90bf85fb2576e40c3bfef32ccdebc` ;
  driver apporté par Zackary `run_phaseB_v8_11_3.py`, SHA-256
  `16b1336792b59fa1a85c6623ac2d1bdb61c2886bd73398faaa1080ee06c54489`
  (non utilisé tel quel : il ne câblait pas `exclude_boundary_sensitive`).
- Lancement : décision de Zackary le 6 décembre 2026 vers 00 h 10 EST,
  deux variantes séparées, sur Git et localement.
- Git : dépôt `FindPrint/tlogNext-cancer-pdac`, branche main, commits
  `06b5c788cc1b3ae8decfa1ec39b878f97fc0c30d` (dossier campagne) et
  `1a97069ec245520d7dfd939953cc011e2095873a` (workflow, tête au lancement).
  Run agents28 : https://github.com/FindPrint/tlogNext-cancer-pdac/actions/runs/47612218103
  (05 h 15:54 – 05 h 27:56 UTC, completed/success). Run katz27 :
  https://github.com/FindPrint/tlogNext-cancer-pdac/actions/runs/47612250410
  (05 h 16:16 – 05 h 27:34 UTC, completed/success). 4 artefacts par run,
  un par système (200 checkpoints + rapport + export parquet), expiration
  2027-03-06. Environnement Git : py=3.12.16, numpy 1.26.4, pandas 2.1.4,
  scipy 1.11.4, pyarrow 14.0.2, 4 workers par job.
- Local : machine Muse (2 vCPU partagés, 7,7 Go RAM), unité systemd
  reprenable, 2 workers, séquentiel agents28 puis katz27. Quatre
  redémarrages machine pendant la campagne (~00 h 37, ~03 h 19, ~05 h 15 EST
  et un quatrième), reprises sur checkpoints à chaque fois, zéro checkpoint
  perdu, 800/800 par variante. Environnement local : py=3.12.3,
  numpy 1.26.4, pandas 2.1.4, scipy 1.11.4, export CSV (moteur parquet
  indisponible localement).
- Rapports locaux archivés dans ce dépôt : `phaseB/report_agents28_local.json`
  (SHA-256 `186c97efa1e90348c0e1573372ee16e06de9b2110d0d250d29fa59e74affd89a`)
  et `phaseB/report_katz27_local.json`
  (SHA-256 `5c479c2a8a9b4076b7070cba8cfbf9c1e0e12ebbd008eb3ba120bf967529ec04`).
  Comparaison Git/local : `phaseB/git_vs_local_compare.json`.
- Nature des lignes : séries synthétiques générées par le monolithe à
  graines déterministes (graine maîtresse 42), aucun système réel mesuré.
  Les p sont des p de permutation MaxT contre 199 substituts IAAFT par essai.
- Ce qui manque : les checkpoints bruts (1 600 fichiers par source) ne sont
  pas dans ce dépôt ; ils vivent dans les artefacts GitHub (jusqu'au
  6 mars 2027) et sur la machine locale. La cause de l'écart de
  `provenance_hash` est identifiée dans le code, pas seulement compatible.

## Suite

Phase C confirmatoire et bras complémentaires (taille n ∈ {100, 800},
puissance lorenz63/henon/garch11) : protocole gelé dans
`PROTOCOLE_PHASE_C_v8.11.3.md`, sur la même v8.11.3 gelée. Aucun lancement
avant le go de Zackary.
