# UNIVERSAL_LOG v8.11.3 — Rapport de la phase C et des bras complémentaires (6 décembre 2026)

## Verdict

**Critère gelé de la phase C : ATTEINT sur les 4 systèmes H₀.** Sous la variante
primaire `katz27`, à α = 0,03, la borne supérieure Wilson 95 % du taux de rejet
MaxT vaut 2,95 % (white_noise), 2,34 % (ar1_085), 2,71 % (ar2_osc) et 2,09 %
(arma11), toutes ≤ 4,50 % exigés, sur 1 000 graines neuves par système
(graine maîtresse 20261206, aucune graine de la phase B réutilisée). Les taux
ponctuels (1,90 %, 1,40 %, 1,70 %, 1,20 %) sont tous sous le nominal de 3 %,
et même significativement sous le nominal au sens Wilson (borne supérieure
< 3,00 % sur les 4 systèmes) : à n = 300, le contrôle MaxT sans Katz est
conservateur, pas seulement contrôlé. Poolé H₀ : 62/4000 (1,55 %, [1,21 % ; 1,98 %]) à α = 0,03.

Le témoin `agents28` (Katz inclus) confirme l'inflation mesurée en phase B,
amplifiée par la précision de 1 000 graines : ar1_085 9,50 % et ar2_osc
11,60 % à α = 0,03, Katz pilotant 89/95 et 114/116 rejets. Sur white_noise
et arma11, les deux variantes donnent des taux voisins et sous le nominal.
L'exclusion de Katz de MaxT (il reste calculé parmi les 29 agents) est donc
confirmée hors échantillon comme nécessaire au contrôle sur systèmes
autocorrélés, à n = 300.

Surveillance nommée avant run, PCA_Participation sur ar2_osc sous katz27 :
pilote de 10/17 rejets à α = 0,03 et 23/41 à α = 0,05, taux ajusté par agent
13/1000 à α = 0,03 et 29/1000 à α = 0,05 — sous le nominal dans les deux
cas. C'est le pilote dominant sur les trois systèmes autocorrélés (ar1_085,
ar2_osc, arma11) mais pas sur white_noise (1/37 à α = 0,05). Aucune exclusion
n'est décidée sur la phase C, conformément au protocole gelé ; toute décision
sur PCA_Participation exigera son propre protocole découverte/confirmation.

Bras taille (descriptif, 50 graines, aucun critère) : à n = 800 le contrôle
tient (katz27 : 0/50 et 0/50 à α = 0,03) ; à n = 100, white_noise tient
(1/50) mais ar1_085 casse même sans Katz : 7/50 (14,00 %) à α = 0,03 sous
katz27, pilote Sevcik ×4 — le contrôle à n = 300 ne se transporte pas à
n = 100 sur système autocorrélé. Bras puissance (50 graines) : henon 50/50
aux trois alpha, lorenz63 19/50 et garch11 5/50 à α = 0,03, comptes
identiques sous les deux variantes : la puissance mesurée ici ne dépend pas
de Katz.

Zéro échec de protocole sur les 22 artefacts (8 000 essais phase C, 400 bras
taille, 300 bras puissance), rétention IAAFT médiane et minimale 1,0 partout.

## Protocole gelé (PROTOCOLE_PHASE_C_v8.11.3.md, gelé avant lancement)

- Monolithe `UNIVERSAL_LOG_v8.11.3_agents_monolith.py`, SHA-256
  `67cf9b4d17271b11cda32de00a67a9b975657a82f1ea22faf17b2197c77cacda`, vérifié
  par le driver au chargement ; driver `run_campaign_v8113.py`, SHA-256
  `13b37e89f3dcf1c990c4e9f7515ca543b4a0b27a6115452a2613246bd02c5f32` (hash
  enregistré dans les 22 rapports embarqués, identique partout).
- Variantes séparées, jamais fusionnées : `katz27` primaire (MaxT 27 agents,
  Katz exclu via `exclude_boundary_sensitive=True`, calculé parmi les 29),
  `agents28` témoin (MaxT 28 agents, défaut du monolithe).
- Phase C : white_noise, ar1_085, ar2_osc, arma11 ; n = 300, 1 000 graines
  par système, 199 substituts IAAFT, profil `full_scientific`, tau fixe,
  graine maîtresse neuve 20261206. Alpha principal 0,03 ; 0,01 et 0,05
  rapportés aussi. Critère gelé par système sous katz27 : borne supérieure
  Wilson 95 % ≤ 0,045 à α = 0,03 (à 1 000 graines, cela passe jusqu'à
  32 rejets ; 33 rejets donneraient 4,60 %). Critères secondaires : échec
  < 2 % par système, rétention médiane ≥ 0,95, taux ajusté par agent rapporté.
- Bras taille : white_noise, ar1_085, n ∈ {100, 800}, 50 graines par
  combinaison. Bras puissance : lorenz63, henon, garch11, n = 300,
  50 graines par système. Même graine maîtresse 20261206, lecture
  descriptive gelée, aucun critère de passage.
- `sine_pure`, `quasiperiodic`, `multiharmonic` exclus (interprétation H₀
  spectrale sous IAAFT non tranchée). 199 substituts : résolution p minimale
  0,005 ; les p individuelles BH/Holm à α = 0,03 ne sont pas tranchées ici.

## Phase C — rejets (IC Wilson 95 %, recalculés depuis les checkpoints)

### katz27 (primaire)

| Système H₀ | α = 0,01 | α = 0,03 | α = 0,05 | Échecs | Rétention méd. |
|---|---|---|---|---|---|
| white_noise | 10/1000 (1,00 %, [0,54 % ; 1,83 %]) | 19/1000 (1,90 %, [1,22 % ; 2,95 %]) | 37/1000 (3,70 %, [2,70 % ; 5,06 %]) | 0/1000 | 1,0 |
| ar1_085 | 5/1000 (0,50 %, [0,21 % ; 1,17 %]) | 14/1000 (1,40 %, [0,84 % ; 2,34 %]) | 30/1000 (3,00 %, [2,11 % ; 4,25 %]) | 0/1000 | 1,0 |
| ar2_osc | 1/1000 (0,10 %, [0,02 % ; 0,56 %]) | 17/1000 (1,70 %, [1,06 % ; 2,71 %]) | 41/1000 (4,10 %, [3,04 % ; 5,51 %]) | 0/1000 | 1,0 |
| arma11 | 3/1000 (0,30 %, [0,10 % ; 0,88 %]) | 12/1000 (1,20 %, [0,69 % ; 2,09 %]) | 22/1000 (2,20 %, [1,46 % ; 3,31 %]) | 0/1000 | 1,0 |
| **Poolé H₀** | **19/4000 (0,47 %, [0,30 % ; 0,74 %])** | **62/4000 (1,55 %, [1,21 % ; 1,98 %])** | **130/4000 (3,25 %, [2,74 % ; 3,85 %])** | **0/4000** | **1,0** |

### agents28 (témoin)

| Système H₀ | α = 0,01 | α = 0,03 | α = 0,05 | Échecs | Rétention méd. |
|---|---|---|---|---|---|
| white_noise | 10/1000 (1,00 %, [0,54 % ; 1,83 %]) | 19/1000 (1,90 %, [1,22 % ; 2,95 %]) | 37/1000 (3,70 %, [2,70 % ; 5,06 %]) | 0/1000 | 1,0 |
| ar1_085 | 52/1000 (5,20 %, [3,99 % ; 6,76 %]) | 95/1000 (9,50 %, [7,83 % ; 11,48 %]) | 137/1000 (13,70 %, [11,71 % ; 15,97 %]) | 0/1000 | 1,0 |
| ar2_osc | 67/1000 (6,70 %, [5,31 % ; 8,42 %]) | 116/1000 (11,60 %, [9,76 % ; 13,73 %]) | 166/1000 (16,60 %, [14,42 % ; 19,03 %]) | 0/1000 | 1,0 |
| arma11 | 5/1000 (0,50 %, [0,21 % ; 1,17 %]) | 18/1000 (1,80 %, [1,14 % ; 2,83 %]) | 30/1000 (3,00 %, [2,11 % ; 4,25 %]) | 0/1000 | 1,0 |
| **Poolé H₀** | **134/4000 (3,35 %, [2,84 % ; 3,95 %])** | **248/4000 (6,20 %, [5,49 % ; 6,99 %])** | **370/4000 (9,25 %, [8,39 % ; 10,19 %])** | **0/4000** | **1,0** |

Lecture du critère gelé (katz27, α = 0,03, borne supérieure ≤ 4,50 %) :
- white_noise : 19/1000, borne supérieure 2,95 % ≤ 4,50 % — **atteint**.
- ar1_085 : 14/1000, borne supérieure 2,34 % ≤ 4,50 % — **atteint**.
- ar2_osc : 17/1000, borne supérieure 2,71 % ≤ 4,50 % — **atteint**.
- arma11 : 12/1000, borne supérieure 2,09 % ≤ 4,50 % — **atteint**.

Critères secondaires : échec 0/1000 par système et par variante (< 2 %
atteint) ; rétention médiane 1,0 et minimale 1,0 partout (≥ 0,95 atteint) ;
admissibilité alpha 1000/1000 aux trois alpha, partout.

## Pilotes des rejets, phase C

### katz27

- white_noise α = 0,03 : Autocorr1 ×9, Danco ×6, PermutationEntropy ×2, MFA ×2. α = 0,05 : Autocorr1 ×12, Danco ×10, PermutationEntropy ×8, MFA ×3, MFDFASpectrum ×2, PCA_Participation ×1, KolmogorovLZ ×1.
- ar1_085 α = 0,03 : PCA_Participation ×5, Autocorr1 ×4, Danco ×4, MFDFASpectrum ×1. α = 0,05 : PCA_Participation ×11, Danco ×9, Autocorr1 ×6, Sevcik ×1, KolmogorovLZ ×1, MFDFASpectrum ×1, GraphCluster ×1.
- ar2_osc α = 0,03 : PCA_Participation ×10, Autocorr1 ×4, Sevcik ×1, MFA ×1, GrassbergerProcaccia ×1. α = 0,05 : PCA_Participation ×23, Autocorr1 ×10, MFA ×5, Sevcik ×1, MFDFASpectrum ×1, GrassbergerProcaccia ×1.
- arma11 α = 0,03 : PCA_Participation ×8, Autocorr1 ×3, CorrelationD2 ×1. α = 0,05 : PCA_Participation ×12, Autocorr1 ×6, CorrelationD2 ×1, MFA ×1, Danco ×1, Hurst ×1.

### agents28

- white_noise α = 0,03 : Autocorr1 ×9, Danco ×6, PermutationEntropy ×2, MFA ×2. α = 0,05 : Autocorr1 ×12, Danco ×10, PermutationEntropy ×8, MFA ×3, MFDFASpectrum ×2, PCA_Participation ×1, KolmogorovLZ ×1.
- ar1_085 α = 0,03 : Katz ×89, Danco ×4, MFDFASpectrum ×1, Autocorr1 ×1. α = 0,05 : Katz ×122, Danco ×9, PCA_Participation ×2, KolmogorovLZ ×1, MFDFASpectrum ×1, Autocorr1 ×1, GraphCluster ×1.
- ar2_osc α = 0,03 : Katz ×114, MFA ×1, GrassbergerProcaccia ×1. α = 0,05 : Katz ×158, MFA ×4, PCA_Participation ×2, MFDFASpectrum ×1, GrassbergerProcaccia ×1.
- arma11 α = 0,03 : Katz ×8, PCA_Participation ×6, Autocorr1 ×3, CorrelationD2 ×1. α = 0,05 : Katz ×12, PCA_Participation ×10, Autocorr1 ×4, CorrelationD2 ×1, MFA ×1, Danco ×1, Hurst ×1.

Taux ajusté par agent (p_maxT_by_agent ≤ α, sur 1000), tête du classement :

- katz27 white_noise : α = 0,03 → Autocorr1 9, Danco 6, MFA 2, PermutationEntropy 2 ; α = 0,05 → Autocorr1 12, Danco 10, PermutationEntropy 9, MFDFASpectrum 4.
- katz27 ar1_085 : α = 0,03 → PCA_Participation 8, Autocorr1 4, Danco 4, MFA 1 ; α = 0,05 → PCA_Participation 15, Autocorr1 9, Danco 9, Sevcik 2.
- katz27 ar2_osc : α = 0,03 → PCA_Participation 13, Autocorr1 5, GrassbergerProcaccia 1, MFA 1 ; α = 0,05 → PCA_Participation 29, Autocorr1 16, MFA 5, MFDFASpectrum 3.
- katz27 arma11 : α = 0,03 → PCA_Participation 9, Autocorr1 7, CorrelationD2 1, GrassbergerProcaccia 1 ; α = 0,05 → PCA_Participation 15, Autocorr1 12, Sevcik 2, CorrelationD2 1.
- agents28 white_noise : α = 0,03 → Autocorr1 9, Danco 6, MFA 2, PermutationEntropy 2 ; α = 0,05 → Autocorr1 12, Danco 10, PermutationEntropy 9, MFDFASpectrum 4.
- agents28 ar1_085 : α = 0,03 → Katz 89, PCA_Participation 8, Autocorr1 4, Danco 4 ; α = 0,05 → Katz 122, PCA_Participation 15, Autocorr1 9, Danco 9.
- agents28 ar2_osc : α = 0,03 → Katz 114, PCA_Participation 12, Autocorr1 5, GrassbergerProcaccia 1 ; α = 0,05 → Katz 158, PCA_Participation 29, Autocorr1 16, MFA 5.
- agents28 arma11 : α = 0,03 → Katz 11, PCA_Participation 9, Autocorr1 7, CorrelationD2 1 ; α = 0,05 → Katz 15, PCA_Participation 15, Autocorr1 12, Sevcik 2.

Confrontation inter-variantes à graines identiques : trial_seed et iaaft_seed
identiques sur 1000/1000 essais par système (les deux variantes voient les
mêmes séries et les mêmes substituts ; seul l'ensemble MaxT diffère).
p_maxT_global identique sur 741/1000 (white_noise), 264/1000 (ar1_085),
128/1000 (ar2_osc), 617/1000 (arma11) : l'écart se concentre là où Katz
pilotait.

## Bras taille — n ∈ {100, 800} (descriptif, 50 graines)

| Variante | Système | n | α = 0,01 | α = 0,03 | α = 0,05 | Pilotes α = 0,03 |
|---|---|---|---|---|---|---|
| katz27 | white_noise | 100 | 1/50 (2,00 %, [0,35 % ; 10,50 %]) | 1/50 (2,00 %, [0,35 % ; 10,50 %]) | 1/50 (2,00 %, [0,35 % ; 10,50 %]) | PermutationEntropy ×1 |
| katz27 | white_noise | 800 | 0/50 (0,00 %, [0,00 % ; 7,13 %]) | 0/50 (0,00 %, [0,00 % ; 7,13 %]) | 1/50 (2,00 %, [0,35 % ; 10,50 %]) | — |
| katz27 | ar1_085 | 100 | 4/50 (8,00 %, [3,15 % ; 18,84 %]) | 7/50 (14,00 %, [6,95 % ; 26,19 %]) | 7/50 (14,00 %, [6,95 % ; 26,19 %]) | Sevcik ×4, MFA ×1, PCA_Participation ×1, PermutationEntropy ×1 |
| katz27 | ar1_085 | 800 | 0/50 (0,00 %, [0,00 % ; 7,13 %]) | 0/50 (0,00 %, [0,00 % ; 7,13 %]) | 0/50 (0,00 %, [0,00 % ; 7,13 %]) | — |
| agents28 | white_noise | 100 | 1/50 (2,00 %, [0,35 % ; 10,50 %]) | 1/50 (2,00 %, [0,35 % ; 10,50 %]) | 1/50 (2,00 %, [0,35 % ; 10,50 %]) | PermutationEntropy ×1 |
| agents28 | white_noise | 800 | 0/50 (0,00 %, [0,00 % ; 7,13 %]) | 0/50 (0,00 %, [0,00 % ; 7,13 %]) | 1/50 (2,00 %, [0,35 % ; 10,50 %]) | — |
| agents28 | ar1_085 | 100 | 7/50 (14,00 %, [6,95 % ; 26,19 %]) | 11/50 (22,00 %, [12,75 % ; 35,24 %]) | 12/50 (24,00 %, [14,30 % ; 37,41 %]) | Katz ×9, MFA ×1, PermutationEntropy ×1 |
| agents28 | ar1_085 | 800 | 0/50 (0,00 %, [0,00 % ; 7,13 %]) | 2/50 (4,00 %, [1,10 % ; 13,46 %]) | 2/50 (4,00 %, [1,10 % ; 13,46 %]) | Katz ×2 |

Lecture gelée : aucun critère, aucune exclusion sur 50 graines. Le fait
saillant est ar1_085 à n = 100 : 7/50 sous katz27 à α = 0,03 (IC
[6,95 % ; 26,19 %], entièrement au-dessus du nominal), 11/50 sous agents28 ;
à n = 800, 0/50 sous katz27 et 2/50 (Katz ×2) sous agents28. White_noise
reste sous le nominal aux deux tailles et sous les deux variantes.
Échecs 0/50 partout, rétention médiane 1,0 partout.

## Bras puissance — systèmes H₁ (50 graines, jamais mélangé au H₀)

| Variante | Système | α = 0,01 | α = 0,03 | α = 0,05 | Pilotes α = 0,03 |
|---|---|---|---|---|---|
| katz27 | lorenz63 | 15/50 (30,00 %, [19,10 % ; 43,75 %]) | 19/50 (38,00 %, [25,86 % ; 51,85 %]) | 22/50 (44,00 %, [31,16 % ; 57,69 %]) | VisibilityGraph ×12, Sevcik ×7 |
| katz27 | henon | 50/50 (100,00 %, [92,87 % ; 100,00 %]) | 50/50 (100,00 %, [92,87 % ; 100,00 %]) | 50/50 (100,00 %, [92,87 % ; 100,00 %]) | LyapunovRosenstein ×23, Danco ×18, InformationD1 ×8, LocalPCA ×1 |
| katz27 | garch11 | 1/50 (2,00 %, [0,35 % ; 10,50 %]) | 5/50 (10,00 %, [4,35 % ; 21,36 %]) | 5/50 (10,00 %, [4,35 % ; 21,36 %]) | CorrelationD2 ×3, GrassbergerProcaccia ×1, PermutationEntropy ×1 |
| agents28 | lorenz63 | 15/50 (30,00 %, [19,10 % ; 43,75 %]) | 19/50 (38,00 %, [25,86 % ; 51,85 %]) | 22/50 (44,00 %, [31,16 % ; 57,69 %]) | VisibilityGraph ×10, Katz ×7, Sevcik ×2 |
| agents28 | henon | 50/50 (100,00 %, [92,87 % ; 100,00 %]) | 50/50 (100,00 %, [92,87 % ; 100,00 %]) | 50/50 (100,00 %, [92,87 % ; 100,00 %]) | LyapunovRosenstein ×23, Danco ×18, InformationD1 ×8, LocalPCA ×1 |
| agents28 | garch11 | 1/50 (2,00 %, [0,35 % ; 10,50 %]) | 5/50 (10,00 %, [4,35 % ; 21,36 %]) | 5/50 (10,00 %, [4,35 % ; 21,36 %]) | CorrelationD2 ×3, GrassbergerProcaccia ×1, PermutationEntropy ×1 |

Comptes identiques sous les deux variantes aux trois alpha et sur les trois
systèmes ; seuls les pilotes lorenz63 diffèrent (Katz ×7 sous agents28,
remplacés par VisibilityGraph/Sevcik sous katz27, sans perte de rejets).
Référence phase B rapportée par l'autre IA (non remesurée ici, 15 graines,
α = 0,03) : lorenz63 8/15, henon 15/15, garch11 1/15 — compatible avec
19/50, 50/50 et 5/50 mesurés ici, aux incertitudes près. Échecs 0/50
partout, rétention médiane 1,0 partout.

## Provenance complète

- Lancement : go de Zackary le 6 décembre 2026 vers 09 h 35 EST, 6 runs
  séparés (bras × variante), dépôt `FindPrint/universal-log-v8113-calibration`,
  branche main, tête `db29562e6f10714cd8457e1b09f55fee71d976ce` (rapport
  phase B + protocole gelé phase C), workflow
  `.github/workflows/universal-log-v8113-phaseC.yml`, matrice par système,
  4 workers, Python 3.12, numpy 1.26.4, pandas 2.1.4, scipy 1.11.4,
  pyarrow 14.0.2 ; empreinte d'environnement des rapports :
  `py=3.12.16|np=1.26.4|pd=2.1.4|sp=1.11.4`, export parquet, statut ok.
- Runs (tous completed/success, jobs des autres bras skipped par condition) :
  phaseC katz27 https://github.com/FindPrint/universal-log-v8113-calibration/actions/runs/47661811156
  (créé 2026-12-06T14:36:01Z, fini 15:36:21Z) ; phaseC agents28
  https://github.com/FindPrint/universal-log-v8113-calibration/actions/runs/47661836328
  (14:36:16Z – 15:24:42Z) ; size katz27
  https://github.com/FindPrint/universal-log-v8113-calibration/actions/runs/47661861062
  (14:36:32Z – 14:39:58Z) ; size agents28
  https://github.com/FindPrint/universal-log-v8113-calibration/actions/runs/47661886036
  (14:36:47Z – 14:40:55Z) ; power katz27
  https://github.com/FindPrint/universal-log-v8113-calibration/actions/runs/47661912088
  (14:37:03Z – 14:40:17Z) ; power agents28
  https://github.com/FindPrint/universal-log-v8113-calibration/actions/runs/47661937787
  (14:37:19Z – 14:40:09Z).
- Artefacts : 22 zips téléchargés le 6 décembre 2026 (session GitHub
  connectée), un par job, conservés 90 jours côté GitHub (expiration
  2027-03-06), archivés localement avec l'analyse. Chaque zip : checkpoints
  JSON par essai (1000 phase C, 50 bras), rapport JSON de variante, export
  parquet (trials, summary, agent_observations, surrogate_results, manifest).
  SHA-256 des zips (recalculés localement ; concordance vérifiée avec les
  digests de l'API publique pour les artefacts phaseC agents28 et size katz27) :

  - `phaseC-agents28-ar1_085.zip` (83791125 octets) : `54bfdd4db5b849ffc1b56cab84ceac8b623285585d51c96bef0243d1f9e6d25c`
  - `phaseC-agents28-ar2_osc.zip` (84092256 octets) : `d4f0df34b390c83322eff7ac3a4945b18b225a79092880713c9f4e8c71106f2b`
  - `phaseC-agents28-arma11.zip` (84120067 octets) : `993449d338ed76352df1b7c0138e2d86ae0a7ce5755c43445398ac0242ac0b54`
  - `phaseC-agents28-white_noise.zip` (81818930 octets) : `6b03d34fad91cee87ad99f0143a147cbe391f56a298a7f8bf31080ebce12a787`
  - `phaseC-katz27-ar1_085.zip` (83788123 octets) : `ca2ce3626ed2e00f6e747f0e1f939b2a526a52fbfb5517d6ccafbec65ff926f6`
  - `phaseC-katz27-ar2_osc.zip` (84089315 octets) : `42aae136119aadd917a6f1f78e1bc182ac27515870b1e9b579dbb500c952b568`
  - `phaseC-katz27-arma11.zip` (84117693 octets) : `5600280bd5ad5fde37fa1cc6787228d8d88011dcde4f8c84c6cfed1f45c03a4f`
  - `phaseC-katz27-white_noise.zip` (81826373 octets) : `0d1034571db1df1197d8ea7ba53426f7a8f0825f18038b073c2418b965b0b227`
  - `power-agents28-garch11.zip` (4287732 octets) : `41723ad2a3659df075e4bfcd49fb52ae47354154d3d0cfb6ae8e870fcf96e922`
  - `power-agents28-henon.zip` (4280384 octets) : `519ff28978cac2b85bc72b58e08aadb13797cfb4e8a02b6a22ac62f7a93fac18`
  - `power-agents28-lorenz63.zip` (4436808 octets) : `f0535dd9c21366db5f4ff5842c20eff9c9159cd652fd1a7c5d589767c2c4a62e`
  - `power-katz27-garch11.zip` (4287449 octets) : `0c05e4f6a32dcc5504aefd0e0909e8095d2ea9903a785367ac68ac5bba271b2a`
  - `power-katz27-henon.zip` (4280043 octets) : `d5290d6f83c56b7097f5c52933a92cf5a0899d2c5699738e3c445f9035ea59b1`
  - `power-katz27-lorenz63.zip` (4437017 octets) : `9e809d6147f1abfae77d65f4302517122c649d897ba4161b079d960c3c4f88b6`
  - `size-agents28-ar1_085-n100.zip` (4333018 octets) : `c49f84241a74794f94e85e83bbb58010c687ec95f1ffe1074debc72f92f81859`
  - `size-agents28-ar1_085-n800.zip` (4381482 octets) : `790e2ce860d122d97bc30c7b557fa2bb3dce2b9052567e263114050d8458bd6b`
  - `size-agents28-white_noise-n100.zip` (4225369 octets) : `55bd3e3198b65a966d6deb06379c790247182921e08a24af26188de506f2ce20`
  - `size-agents28-white_noise-n800.zip` (4269211 octets) : `94e1ab992bea9a33a6bd76e448e6626ed374c27989e69978d9eca428ef7665b8`
  - `size-katz27-ar1_085-n100.zip` (4332690 octets) : `3e23867ec7918d0720a02fd87237898f5b131a97fdaa94931520356e30a29997`
  - `size-katz27-ar1_085-n800.zip` (4381252 octets) : `47dcda4f33c4b82cec7edb78ed59512e54c83ed3339afbc6a4ec55842d57beb3`
  - `size-katz27-white_noise-n100.zip` (4225250 octets) : `19a89dcad41757a4bab0c36b6b5f7d16b5b49892dd7a2d27562bedd54113109f`
  - `size-katz27-white_noise-n800.zip` (4269840 octets) : `a929ba7d02aa7d571dd3547432f9d9c70cfc2fd11b89703ee466cf08ca60fc41`

- Analyse : recalcul indépendant depuis les checkpoints (rejets, Wilson
  z = 1,959964, pilotes, échecs, rétention, taux par agent, complétude des
  trial_id 0..N−1 vérifiée sur les 22 artefacts), confronté aux rapports
  embarqués : comptes de rejets identiques sur 22/22 artefacts × 3 alpha ;
  écart Wilson maximal 2,7×10⁻⁶ (les rapports embarqués utilisent un z
  arrondi), sans effet sur aucun verdict. Script et sortie d'analyse
  publiés dans `phaseC/` de ce dépôt.
- Nature des lignes : séries synthétiques générées par le monolithe à
  graines déterministes (maîtresse 20261206), aucun système réel mesuré.
  Les p sont des p de permutation MaxT contre 199 substituts IAAFT par essai.
- Ce qui manque : pas de réplication locale de la phase C (optionnelle au
  protocole, non demandée à ce stade) ; les checkpoints bruts ne sont pas
  dans ce dépôt (artefacts GitHub jusqu'au 6 mars 2027 + archive locale) ;
  la cause du conservatisme sous katz27 (taux ~ moitié du nominal) n'est
  pas isolée par ce protocole — fait mesuré, mécanisme non tranché ; le
  bras taille à 50 graines ne tranche pas le seuil de n où ar1_085 casse
  entre 100 et 300.

## Suite (décisions de Zackary, rien n'est lancé par ce rapport)

- Le contrôle MaxT katz27 à n = 300 est confirmé hors échantillon sur ces
  4 systèmes synthétiques H₀. Il ne dit rien sur des données réelles ni
  d'autres régimes (limite nommée au protocole).
- Questions ouvertes que les chiffres posent, sans verdict : conservatisme
  (~1,55 % poolé à α = 0,03) et perte de puissance associée éventuelle ;
  PCA_Participation pilote dominant sur H₀ autocorrélés ; rupture du
  contrôle ar1_085 à n = 100 (Sevcik) ; puissance lorenz63/garch11 modeste.
  Chacune exigerait son protocole gelé découverte/confirmation séparé,
  comme Katz, avant toute exclusion ou tout changement.

