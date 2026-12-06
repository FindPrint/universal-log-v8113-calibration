# PROVENANCE — Étude grammaire de tension contextuelle (6 déc. 2026)

## Fichiers apportés par Zackary (6 déc. 2026, 12h18 EST, upload Android)
Originaux intacts sous `~/workspace/user/files/` ; copies de travail ici.
| Fichier | Lignes | SHA-256 |
|---|---:|---|
| Universal-Log-V8-11-3-Agents-Monolith-tension-grammar-1.py (moteur 1, 4 piliers) | 14 616 | eaf1a8b6da9a07010f7d944c2816f01c9bf707b0956d8d5769aace482351b291 |
| Universal-Log-V8-11-3-Agents-Monolith-tension-grammar.py (moteur 2, 29 agents IAAFT) | 14 612 | 6d1b7b6c0729aeec2e7b03f4dce81d74bbd1ba3830fae6926b921d66ca2271e6 |
| contextual_tension_grammar.py (module autonome 4 estimateurs) | 134 | 641ea7785ca537d9bcb088bf1aa8e2c7ab1f97c536cd8814b744d65e3ac79fb0 |
| monolith_contextual_tension_study.py (driver campagne) | 663 | d86828ed3cc304a31deee5e6d11a25802fb0b825b01e2149e14be064ae691a23 |
| TLog_3.txt (théorie, classes d'ancres) | 380 | a9cf6880aa0a51697b21fdc49af921af845c13ba4728e68028251e4b82657df5 |

Diff moteur 1 vs moteur 2 : 70 lignes, uniquement la fonction grammaire
(4 estimateurs + permutations par blocs, 100, contre 29 agents + IAAFT, 33).
VERSION moteur 2 : v8.11.3-universal-agents. Tests de régression moteur 2
relancés ici le 6 déc. : all_passed = True (95 s). Le monolithe calibré
v8.11.3 de référence faisait 14 304 lignes (SHA 67cf9b4d…) ; l'écart
(~310 lignes) est la section grammaire de tension.

## Données (générées ici le 6 déc. 2026, 12h19, mode data du driver, 22 s)
- Ising classique 2D : simulation Monte Carlo du driver, L=16, 64 températures,
  graine 42. CSV SHA 35ada392… (64×8).
- Ising quantique 1D (TFIM) : diagonalisation exacte (scipy sparse eigsh),
  L=10, 64 champs transverses. CSV SHA 86688f85… (64×8).
- WDBC (UCI, archive.ics.uci.edu, wdbc.data téléchargé) : malin 212 / bénin 357,
  mesures instrumentales de noyaux cellulaires. CSV SHA 6235c2a5… / 0b3d54e1…
- GBSG (Rdatasets survival/gbsg.csv téléchargé) : événements status=1, n=299,
  + 6 strates cliniques. CSV SHA 3d85e35d…
- NCI-60 (Rdatasets ISLR/NCI60.csv téléchargé) : 64 lignées × 6 830 gènes,
  flux = PC1–PC5 + entropie/kurtosis/skewness par lignée. CSV SHA 1cec352b…
Ordre des lignes cancer = ordre du fichier source (patients/lignées), non trié.
Moteur 1 trie par l'axe de contrôle à chaque rotation ; moteur 2 garde
l'ordre CSV. Les deux faits sont nommés au protocole.

## Ce qui manque / limites nommées
- n courts (64 à 357) : sous le domaine calibré FWER (n ≥ 300, katz27,
  phase C). Campagne descriptive, aucun claim confirmatoire.
- Moteur 1 (permutations par blocs, bloc=3) : nul jamais calibré.
- Moteur 2 : 33 substituts IAAFT, p minimal 1/34 ≈ 0,0294 ; verdict
  regime_signature fondé sur PermutationEntropy/LevinaBickel, pas sur le
  MaxT ; Katz inclus par défaut (agents28) — le champion katz27 se lit sur
  les mêmes résultats via compute_maxT_global_pvalue(exclude=True).
- Graines moteur 2 via hash() : reproductibles seulement avec
  PYTHONHASHSEED=0 (imposé au lancement, aucun code touché).
- Cancer de cette étude = WDBC/GBSG/NCI60, pas le projet PDAC.
