# UNIVERSAL_LOG v8.11.3 — calibration MaxT

Dépôt dédié à la calibration de l'instrument UNIVERSAL_LOG v8.11.3 gelé
(SHA-256 `67cf9b4d17271b11cda32de00a67a9b975657a82f1ea22faf17b2197c77cacda`).
Créé le 6 décembre 2026 pour ne pas mélanger ce travail au dépôt cancer
`tlogNext-cancer-pdac`, où la phase B a été exécutée.

## Contenu

- `RAPPORT_PHASE_B_v8.11.3.md` — rapport formel de la phase B : verdict,
  tables, IC Wilson, pilotes, provenance complète.
- `PROTOCOLE_PHASE_C_v8.11.3.md` — protocole gelé de la phase C
  confirmatoire (1 000 graines, graine maîtresse neuve 20261206, critère
  Wilson ≤ 0,045 à α = 0,03 par système sous katz27) et des bras taille
  (n ∈ {100, 800}) et puissance (lorenz63, henon, garch11).
- `RAPPORT_PHASE_C_v8.11.3.md` — rapport de la phase C et des bras
  (6 décembre 2026) : critère gelé atteint sur les 4 systèmes H₀ sous
  katz27, tables, pilotes, provenance complète.
- `phaseC/` — analyse indépendante recalculée depuis les checkpoints des
  22 artefacts (`analyse_phaseC.json`) et son script (`analyze_phaseC.py`).
- `UNIVERSAL_LOG_v8.11.3_agents_monolith.py` — monolithe gelé, jamais
  modifié ; hash vérifié par les drivers au chargement.
- `run_phaseB_v8113.py` — driver exact de la phase B (SHA-256
  `e36be4a1ef9fb84ec1bf3291817b320b22f90bf85fb2576e40c3bfef32ccdebc`).
- `run_campaign_v8113.py` — driver générique phase C et bras.
- `phaseB/` — rapports JSON locaux de la phase B et comparaison Git/local.
- `.github/workflows/universal-log-v8113-phaseC.yml` — workflow manuel,
  bras et variante en entrées ; les deux variantes se lancent séparément.

## Règles

- Variantes `katz27` (primaire) et `agents28` (témoin) toujours séparées,
  jamais fusionnées.
- Protocole gelé avant lancement ; aucun paramètre ne change en cours de
  lot sans nouveau protocole.
- Échecs publiés tels quels ; pas de relance avec d'autres graines pour
  « repasser » un critère.
- Provenance toujours nommée : code, hash, graines, environnement, ce qui
  manque.
