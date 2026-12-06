# UNIVERSAL_LOG v8.11.3 — Rapport campagne confirmatoire S_reorg

## Verdict

**Critère de puissance H2b NON atteint : 92/200 rejets à α = 0,03 en support
commun, sous le seuil gelé de 100/200.** Contrôle H0 et spécificité H1
atteints. Jugés tels quels, les trois critères gelés ne sont donc pas
tous satisfaits : à ce protocole, S_reorg n'est pas validé comme
détecteur collectif de réorganisation dynamique à la puissance exigée.
Échec publié comme échec ; aucune relance avec d'autres graines, aucun
changement de fenêtre, de support ou d'alpha après lecture.

| Critère gelé (support commun, α = 0,03) | Seuil | Mesuré | Jugement |
|---|---|---|---|
| 1. Contrôle H0_stationary_ar1 | ≤ 6/200 | 6/200 (3,0 %, [1,4 % ; 6,4 %]) | **atteint, exactement à la borne** |
| 2. Spécificité H1_marginal_shift | ≤ 6/200 | 4/200 (2,0 %, [0,8 % ; 5,0 %]) | **atteint** |
| 3. Puissance H2b_same_marginal_iaaft | ≥ 100/200 | 92/200 (46,0 %, [39,2 % ; 52,9 %]) | **NON atteint (−8 rejets)** |
| 5. Échec du protocole par banc | < 2 % | 0/200 sur les 5 bancs | **atteint** |

Précisions de lecture, sans changer le jugement :

- H0 tombe exactement sur la borne (6/200 = 3,0 %) ; sa borne supérieure
  Wilson 95 % est 6,4 %, sous les 6,5 % notés au protocole.
- L'IC Wilson 95 % de H2b, [39,2 % ; 52,9 %], contient 50 % : ces 200
  graines ne prouvent pas que la puissance vraie est sous 50 %, mais le
  critère gelé portait sur le compte observé, et il échoue.
- À α = 0,05 (rapporté, pas le critère), H2b rejette 111/200 (55,5 %).
- H2, descriptif, rejette fort : 158/200 à α = 0,03. Ce n'est pas le
  critère de puissance gelé et cela ne le remplace pas : H2b, marginale
  et spectre identiques par IAAFT, était le cœur de l'hypothèse.
- H2a, descriptif, rejette 19/200 (9,5 %) à α = 0,03, au-dessus du
  nominal : l'attente gelée « faible ou nul » n'est pas confirmée.
- Support adaptatif, secondaire : H0 7/200 à α = 0,03 (aurait dépassé
  la borne de 6 s'il avait été primaire — il ne l'est pas), H1 4/200,
  H2b 92/200, identique au support commun sur le compte H2b.

## Protocole gelé (rappel)

`PROTOCOLE_S_REORG_v8.11.3.md`, gelé le 6 décembre 2026 avant lancement,
sur décision de Zackary (« Les deux, S_reorg d'abord »). Question : la
statistique collective S_reorg (réorganisation des 406 paires
d'estimateurs entre avant et après un point de rupture, calibrée par
substituts IAAFT de la série entière) détecte-t-elle une réorganisation
dynamique à marginale identique, sans réagir à un simple changement
marginal ni sous stationnarité ?

- 5 bancs du monolithe, aucun retiré ; n = 300, rupture au milieu
  (mid = 150), 200 graines par banc, graine maîtresse NOUVELLE 20261207,
  graine d'essai = maîtresse + i, i = 0..199 ; aucune graine des phases
  B/C ni des bancs exploratoires réutilisée comme confirmatoire.
- 199 substituts IAAFT par essai, graine des substituts = graine
  d'essai + 1000, tau fixe, 10 fenêtres par côté, longueur de fenêtre
  60 explicite (pas le 75 du driver apporté).
- Statistique primaire : support commun (`p_value_common`) ; support
  adaptatif secondaire, jamais substitué après lecture. Alpha principal
  0,03 ; 0,05 rapporté aussi. Rejet = p ≤ α. p_min = 0,005 à 199
  substituts.
- H2 et H2a descriptifs, aucun critère. Échec du protocole < 2 % par
  banc ; `insufficient_null_resolution` compté et nommé s'il apparaît.
- Domaine de validité phase C : n = 300 ici ; rien n'est affirmé pour
  n < 300.

Descripteurs des bancs dans les checkpoints (`desc`) : H0
`stationary_null`, H1 `marginal_change_only`, H2
`dynamic_reorganization_matched_moments`, H2a
`exact_identical_marginal_permuted_order`, H2b
`exact_identical_marginal_iaaft_phase`.

## Rejets par banc (recalculés depuis les checkpoints, IC Wilson 95 %)

| Banc | Commun α=0,03 (primaire) | Commun α=0,05 | Adaptatif α=0,03 | Adaptatif α=0,05 |
|---|---|---|---|---|
| H0_stationary_ar1 | 6/200 (3,0 %, [1,4 % ; 6,4 %]) | 13/200 (6,5 %, [3,8 % ; 10,8 %]) | 7/200 (3,5 %, [1,7 % ; 7,0 %]) | 13/200 (6,5 %, [3,8 % ; 10,8 %]) |
| H1_marginal_shift | 4/200 (2,0 %, [0,8 % ; 5,0 %]) | 7/200 (3,5 %, [1,7 % ; 7,0 %]) | 4/200 (2,0 %, [0,8 % ; 5,0 %]) | 8/200 (4,0 %, [2,0 % ; 7,7 %]) |
| H2_dynamic_reorg_same_marginal | 158/200 (79,0 %, [72,8 % ; 84,1 %]) | 180/200 (90,0 %, [85,1 % ; 93,4 %]) | 137/200 (68,5 %, [61,8 % ; 74,5 %]) | 167/200 (83,5 %, [77,7 % ; 88,0 %]) |
| H2a_exact_same_values_permuted | 19/200 (9,5 %, [6,2 % ; 14,4 %]) | 31/200 (15,5 %, [11,1 % ; 21,2 %]) | 21/200 (10,5 %, [7,0 % ; 15,5 %]) | 33/200 (16,5 %, [12,0 % ; 22,3 %]) |
| H2b_same_marginal_iaaft | 92/200 (46,0 %, [39,2 % ; 52,9 %]) | 111/200 (55,5 %, [48,6 % ; 62,2 %]) | 92/200 (46,0 %, [39,2 % ; 52,9 %]) | 109/200 (54,5 %, [47,6 % ; 61,3 %]) |

## S_reorg observé par banc

| Banc | Support | Médiane | Q1–Q3 | Plage (min–max) | Moyenne | p médiane |
|---|---|---|---|---|---|---|
| H0_stationary_ar1 | common | 0,2995 | 0,2596–0,3465 | 0,1684–0,4835 | 0,3059 | 0,535 |
| H0_stationary_ar1 | adaptive | 0,2985 | 0,2614–0,3467 | 0,1660–0,4835 | 0,3064 | 0,562 |
| H1_marginal_shift | common | 0,2995 | 0,2615–0,3478 | 0,1684–0,4835 | 0,3063 | 0,587 |
| H1_marginal_shift | adaptive | 0,2991 | 0,2616–0,3480 | 0,1660–0,4835 | 0,3063 | 0,613 |
| H2_dynamic_reorg_same_marginal | common | 0,5178 | 0,4862–0,5536 | 0,3809–0,6942 | 0,5200 | 0,015 |
| H2_dynamic_reorg_same_marginal | adaptive | 0,5037 | 0,4698–0,5302 | 0,3982–0,6595 | 0,5007 | 0,020 |
| H2a_exact_same_values_permuted | common | 0,3472 | 0,3050–0,4001 | 0,2034–0,6176 | 0,3567 | 0,270 |
| H2a_exact_same_values_permuted | adaptive | 0,3454 | 0,3100–0,3950 | 0,2218–0,6198 | 0,3557 | 0,285 |
| H2b_same_marginal_iaaft | common | 0,3894 | 0,3454–0,4278 | 0,2640–0,5680 | 0,3866 | 0,045 |
| H2b_same_marginal_iaaft | adaptive | 0,3887 | 0,3462–0,4283 | 0,2640–0,5680 | 0,3868 | 0,045 |

Lecture descriptive : les distributions S_reorg de H0 et H1 sont
quasi superposées (médianes communes 0,2995 et 0,2995 ; à graine
égale, écart absolu médian 0,0019, maximum 0,0388, et 49/200 valeurs
S communes exactement identiques entre H0 et H1) — cohérent avec la
spécificité mesurée, sans mécanisme affirmé ici. H2 est nettement
décalé (médiane 0,5178), H2b intermédiaire (0,3894), H2a faiblement
décalé (0,3472) avec une queue haute (max 0,6176).

Paires : `n_pairs_observed` médiane 406 sur les 5 bancs ;
`n_pairs_common` médiane 405 (H0), 406 (H1), 351 (H2), 351 (H2a),
406 (H2b) — le support commun se réduit surtout sur H2/H2a.

## R_j agrégé

Définition du driver : pour chaque agent j, R_j = moyenne des
`(delta_rho_post_minus_pre)^2` sur les paires ok impliquant j, par
essai. Agrégation ci-dessous : moyenne et médiane de R_j sur les 200
essais du banc, et nombre d'essais où j est le top agent. Table
complète des 29 agents dans `s_reorg/analyse_sreorg.json`.

### H0_stationary_ar1 — 8 plus grands R_j moyens

| Agent | R_j moyen | R_j médian | Essais top |
|---|---|---|---|
| Katz | 0,4015 | 0,3531 | 26/200 |
| Skewness | 0,3973 | 0,3626 | 23/200 |
| Petrosian | 0,3756 | 0,3273 | 21/200 |
| Kurtosis | 0,3482 | 0,3365 | 8/200 |
| PermutationEntropy | 0,3445 | 0,3020 | 13/200 |
| PersistentHomology | 0,3377 | 0,2929 | 11/200 |
| SampleEn | 0,3278 | 0,2988 | 10/200 |
| GraphCluster | 0,3254 | 0,2980 | 6/200 |

### H1_marginal_shift — 8 plus grands R_j moyens

| Agent | R_j moyen | R_j médian | Essais top |
|---|---|---|---|
| Katz | 0,4001 | 0,3563 | 26/200 |
| Skewness | 0,3974 | 0,3623 | 21/200 |
| Petrosian | 0,3756 | 0,3279 | 21/200 |
| Kurtosis | 0,3482 | 0,3382 | 8/200 |
| PermutationEntropy | 0,3444 | 0,3025 | 13/200 |
| PersistentHomology | 0,3375 | 0,2941 | 11/200 |
| SampleEn | 0,3278 | 0,2984 | 10/200 |
| GraphCluster | 0,3252 | 0,2977 | 7/200 |

### H2_dynamic_reorg_same_marginal — 8 plus grands R_j moyens

| Agent | R_j moyen | R_j médian | Essais top |
|---|---|---|---|
| FisherDimension | 0,7484 | 0,7605 | 22/200 |
| DFA | 0,7325 | 0,7054 | 27/200 |
| PCA_Participation | 0,7297 | 0,7039 | 34/200 |
| LocalPCA | 0,7230 | 0,6998 | 33/200 |
| Autocorr1 | 0,6704 | 0,6487 | 15/200 |
| Katz | 0,6638 | 0,6283 | 15/200 |
| LyapunovRosenstein | 0,6431 | 0,6076 | 15/200 |
| Kurtosis | 0,6210 | 0,6118 | 4/200 |

### H2a_exact_same_values_permuted — 8 plus grands R_j moyens

| Agent | R_j moyen | R_j médian | Essais top |
|---|---|---|---|
| PCA_Participation | 0,4715 | 0,4386 | 29/200 |
| Autocorr1 | 0,4629 | 0,4474 | 28/200 |
| Petrosian | 0,4381 | 0,3963 | 17/200 |
| LocalPCA | 0,4172 | 0,4104 | 12/200 |
| Katz | 0,4132 | 0,3911 | 17/200 |
| Higuchi | 0,4055 | 0,3790 | 5/200 |
| LevinaBickel | 0,3954 | 0,3718 | 8/200 |
| GrassbergerProcaccia | 0,3910 | 0,3622 | 5/200 |

### H2b_same_marginal_iaaft — 8 plus grands R_j moyens

| Agent | R_j moyen | R_j médian | Essais top |
|---|---|---|---|
| Katz | 0,5877 | 0,5597 | 35/200 |
| TwoNN | 0,5717 | 0,5638 | 29/200 |
| Sevcik | 0,5621 | 0,5593 | 22/200 |
| InformationD1 | 0,5153 | 0,4969 | 24/200 |
| Skewness | 0,5064 | 0,5100 | 19/200 |
| LyapunovRosenstein | 0,4936 | 0,4901 | 6/200 |
| Petrosian | 0,4767 | 0,4512 | 10/200 |
| PermutationEntropy | 0,4733 | 0,4612 | 11/200 |

Lecture descriptive, sans critère : les profils R_j de H0 et H1 sont
quasi identiques (Katz, Skewness, Petrosian en tête dans les deux).
H2 concentre de très grands R_j sur FisherDimension, DFA,
PCA_Participation, LocalPCA. H2b met Katz, TwoNN, Sevcik,
InformationD1 en tête. H2a met PCA_Participation et Autocorr1 en
tête. Aucun agent seul ne porte le verdict : la statistique jugée
reste S_reorg collective en support commun.

### R_j moyen, 29 agents × 5 bancs

| Agent | H0 | H1 | H2 | H2a | H2b |
|---|---|---|---|---|---|
| Autocorr1 | 0,279 | 0,279 | 0,670 | 0,463 | 0,197 |
| BoxCounting | 0,263 | 0,263 | 0,549 | 0,312 | 0,323 |
| CorrelationD2 | 0,297 | 0,297 | 0,595 | 0,390 | 0,353 |
| DFA | 0,248 | 0,248 | 0,732 | 0,270 | 0,452 |
| Danco | 0,317 | 0,317 | 0,440 | 0,316 | 0,385 |
| FisherDimension | 0,319 | 0,320 | 0,748 | 0,336 | 0,449 |
| GraphCluster | 0,325 | 0,325 | 0,225 | 0,337 | 0,353 |
| GrassbergerProcaccia | 0,291 | 0,291 | 0,600 | 0,391 | 0,376 |
| Higuchi | 0,313 | 0,313 | 0,568 | 0,406 | 0,304 |
| Hurst | 0,233 | 0,233 | 0,455 | 0,265 | 0,158 |
| InformationD1 | 0,298 | 0,298 | 0,375 | 0,317 | 0,515 |
| Katz | 0,401 | 0,400 | 0,664 | 0,413 | 0,588 |
| KolmogorovLZ | 0,292 | 0,292 | 0,217 | 0,305 | 0,355 |
| Kurtosis | 0,348 | 0,348 | 0,621 | 0,385 | 0,364 |
| LevinaBickel | 0,301 | 0,301 | 0,284 | 0,395 | 0,369 |
| LocalPCA | 0,298 | 0,298 | 0,723 | 0,417 | 0,413 |
| LyapunovRosenstein | 0,305 | 0,305 | 0,643 | 0,343 | 0,494 |
| MFA | 0,235 | 0,235 | 0,247 | 0,251 | 0,422 |
| MFDFASpectrum | 0,247 | 0,247 | 0,458 | 0,252 | 0,178 |
| PCA_Participation | 0,309 | 0,309 | 0,730 | 0,472 | 0,417 |
| PermutationEntropy | 0,345 | 0,344 | 0,328 | 0,369 | 0,473 |
| PersistentHomology | 0,338 | 0,338 | 0,611 | 0,331 | 0,440 |
| Petrosian | 0,376 | 0,376 | 0,559 | 0,438 | 0,477 |
| SampleEn | 0,328 | 0,328 | 0,271 | 0,374 | 0,323 |
| Sevcik | 0,288 | 0,288 | 0,598 | 0,372 | 0,562 |
| Skewness | 0,397 | 0,397 | 0,249 | 0,370 | 0,506 |
| SpectralBeta | 0,268 | 0,268 | 0,621 | 0,352 | 0,230 |
| TwoNN | 0,324 | 0,324 | 0,465 | 0,335 | 0,572 |
| VisibilityGraph | 0,302 | 0,302 | 0,265 | 0,339 | 0,183 |

## Intégrité et confrontation

- 5 artefacts, 201 entrées chacun : 200 checkpoints + 1 rapport JSON.
- trial_id 0..199 complets sur chaque banc ; graines vérifiées
  20261207 + trial_id ; n = 300, 199 substituts, fenêtre 60,
  10 fenêtres/côté dans les 1 000 checkpoints.
- Statut `ok` : 200/200 par banc. Échecs : 0. 
  `insufficient_null_resolution` : 0. Reprises depuis checkpoint : 0.
- Recalcul depuis les checkpoints contre rapports embarqués :
  0 écart sur les champs confrontés (graine, statut, S et p communs et
  adaptatifs, n_pairs_common, top agent, provenance_hash) et comptes
  de rejets identiques aux deux alpha et aux deux supports, 5/5 bancs.
- 200 provenance_hash distincts par banc.

## Provenance complète

- Dépôt : FindPrint/universal-log-v8113-calibration (public).
- Run GitHub Actions : 47675355076, « UNIVERSAL_LOG v8.11.3 S_reorg
  confirmatoire », attempt 1, branche main, tête
  e174e01ef402a9b06a7ff548e965ac5c65a53f1c, créé 2026-12-06T16:49:20Z,
  terminé 2026-12-06T20:40:42Z, conclusion success.
  https://github.com/FindPrint/universal-log-v8113-calibration/actions/runs/47675355076
- Jobs (tous completed/success, aucun échec technique) :
  H2a 146163773271, 16:49:23Z–18:23:25Z ; H1 146163773214,
  16:49:24Z–18:51:18Z ; H2 146163772969, 16:49:23Z–19:25:26Z ;
  H0 146163773194, 16:49:23Z–19:39:41Z ; H2b 146163773286,
  16:49:24Z–20:40:41Z (2026-12-06, UTC).
- Monolithe gelé `UNIVERSAL_LOG_v8.11.3_agents_monolith.py`, SHA-256
  `67cf9b4d17271b11cda32de00a67a9b975657a82f1ea22faf17b2197c77cacda`,
  vérifié par le driver au chargement, identique dans les 5 rapports.
- Driver `run_s_reorg_v8113.py`, SHA-256
  `5851c34c70eb396a40dd2b3a91614796ed1e77f4dac868dbb6e7289cb2cae6ce`,
  identique dans les 5 rapports et recalculé sur le fichier du dépôt.
- Workflow `.github/workflows/universal-log-v8113-s-reorg.yml` :
  ubuntu-latest, Python 3.12, numpy 1.26.4, pandas 2.1.4,
  scipy 1.11.4, pyarrow 14.0.2, matrice par banc, 4 workers,
  artefacts 90 jours.
- Artefacts téléchargés le 2026-12-06 vers 20:54–20:55 UTC depuis la
  page du run, archivés localement sous le goal ; tailles et SHA-256 :
  - `s-reorg-H0_stationary_ar1.zip` — 236178 octets — `a6fd4edad0f2791dbf17bacd5a4ded6ed7315836d00d0a885b727ddd6c031027`
  - `s-reorg-H1_marginal_shift.zip` — 236673 octets — `67e0b48bfde628faf21754148cd2dabc7c9e909cbd923e2179bfe5b68d54a9e3`
  - `s-reorg-H2_dynamic_reorg_same_marginal.zip` — 246522 octets — `fa92e743a788e4b86b88af7f6d7518e7e9ad48702a8a765e38945ad3b5ff240d`
  - `s-reorg-H2a_exact_same_values_permuted.zip` — 247359 octets — `1d347ec375428406ae020a8ee86f844d5b0a0056aa81f9af05a107bfe98a8076`
  - `s-reorg-H2b_same_marginal_iaaft.zip` — 240043 octets — `882a729325f72217dca128ca31e268ad37e72fafdab034eaee201389628bd225`
- Analyse : recalcul indépendant depuis les checkpoints
  (`s_reorg/analyze_sreorg.py`, sortie `s_reorg/analyse_sreorg.json`),
  Wilson 95 % avec z = 1,959964, rejet p ≤ α. Les rapports embarqués
  n'ont servi qu'à la confrontation.
- Nature des lignes : séries synthétiques générées par le monolithe
  (`generate_reorg_benchmark_signals`), pas des spécimens mesurés ;
  chaque valeur S/p/R_j est une sortie instrumentale du monolithe sur
  ces séries et leurs substituts IAAFT, pas un mot humain.
- Ce qui manque : les séries brutes et les distributions S des 199
  substituts par essai ne sont pas dans les artefacts (seuls S, p,
  R_j, paires et provenance par essai y sont) ; l'environnement exact
  du runner au-delà du workflow n'est pas embarqué. Le recalcul porte
  donc sur les checkpoints, pas sur une ré-exécution du monolithe.

## Suite

Le verdict gelé est négatif sur la puissance H2b. Toute suite — autre
fenêtre, autre support, autre statistique, plus de graines — exige un
nouveau protocole gelé avant lancement, décidé par Zackary. La
validation multidomaine v8.12.0 prévue après S_reorg ne peut pas
s'appuyer sur un S_reorg « validé » : elle hérite du domaine phase C
(katz27 primaire, n ≥ 300 sur série autocorrélée) et de ce résultat
S_reorg tel quel — spécifique (H0/H1), fort sur H2 descriptif,
insuffisant sur H2b au seuil gelé, H2a au-dessus du nominal.

