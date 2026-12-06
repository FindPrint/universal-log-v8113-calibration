# PROTOCOLE GELÉ — 6 déc. 2026, go de Zackary 13h03 EST (« Lance tout, champion katz27 en primaire ») — Grammaire de tension contextuelle × champion v8.11.3

Demande de Zackary, 6 déc. 2026 : tester le pipeline apporté sur tout le projet
actuel, sur le champion — Ising classique et quantique, cancérologie,
rotation cible/axe de contrôle sur tous les flux, flux peu communs, ablation
de chaque flux, toutes les possibilités contrôle/cible en enlevant/ajoutant,
retour scientifique détaillé, robuste, propre, reproductible.

## Systèmes (12) et flux (8 par système : 5 base + 3 peu communs)
- ising_classical_2d (n=64) : temperature, magnetization, energy,
  susceptibility, specific_heat + binder_cumulant, domain_wall_density,
  cluster_size_entropy.
- ising_quantum_1d (n=64) : transverse_field, ground_energy, transverse_mag,
  zz_corr_nn, energy_gap + entanglement_entropy, fidelity_susceptibility,
  schmidt_gap.
- cancer_wdbc_malignant (212) / benign (357) : mean_radius, mean_texture,
  mean_smoothness, mean_compactness, mean_concavity + mean_fractal_dim,
  symmetry_se, worst_fractal_dim.
- cancer_gbsg_survival (299) + 6 strates : rfstime, age, size, nodes, er
  + pgr, log_pgr_er_ratio, nodal_size_density.
- cancer_nci60_genes (64) : pc1..pc5_expr + expr_shannon_entropy,
  expr_kurtosis, expr_skewness.

## Bras
1. Moteur 1 (4 piliers, permutations par blocs ×100, graines crc32) :
   - Ordre 1 : BASE, ADD chaque peu commun, FULL, REMOVE chaque flux ;
     toutes rotations contrôle×cible. 502 signatures/système, 6 024 total.
   - Ordre 2 : retrait de chaque paire (28 configs), 840/système, 10 080.
   - Strates GBSG : ordres 1+2 sur les 6 strates (inclus ci-dessus).
   - Ordre 3 : triplets issus des top-5 paires par système (~1 020,
     compté exactement au run, règle de sélection gelée dans le driver).
   Total annoncé par le driver : 17 124 évaluations discrètes.
2. Moteur 2 (29 agents, 33 IAAFT) : 12 systèmes × BASE/FULL = 24 campagnes,
   ~780 analyze(), ablation un-par-un de chaque flux du contexte.
   - Bras primaire CHAMPION katz27 : p MaxT avec exclusion Katz lu sur les
     mêmes résultats (compute_maxT_global_pvalue, exclude_boundary_sensitive
     =True), aucun code moteur touché, driver augmenté pour l'enregistrer.
   - Bras témoin agents28 : p_maxT_global tel quel (Katz inclus).
   - Jamais fusionnés. Driver MaxT enregistré par signature.

## Règles gelées
- PYTHONHASHSEED=0 partout (graines hash() du moteur 2).
- Verdicts discrets seulement, aucun score composite, aucune moyenne.
- Descriptif : n courts, hors domaine calibré ; aucun claim FWER.
  α = 0,03 ; p moteur 2 au pas de 1/34.
- Lecture gelée avant résultats : taux de transformation par ablation et
  par ordre ; flux pivots (retrait qui change le plus de verdicts) ;
  peu communs contre communs ; concordance moteur 1 / moteur 2 ;
  part des signatures où Katz pilote le MaxT ; stabilité BASE→FULL.
- Exécution locale par étapes reprenables (chaque étape saute si son CSV
  existe), gardien anti-redémarrage ; coût mesuré : moteur 1 ≈ 0,06–0,37
  s/signature, moteur 2 ≈ 0,4–2,6 s/analyze ; total estimé ≈ 1 h locale.
- Publication après verdict : rapport + PDF + GitHub (dépôt à choisir,
  jamais le dépôt cancer), provenance complète.

## Hors campagne (décisions séparées)
- PDAC : forme différente (expression), bras séparé à geler si demandé.
- Campagne S_reorg (run GitHub 47675355076) : indépendante, verdict en attente.
