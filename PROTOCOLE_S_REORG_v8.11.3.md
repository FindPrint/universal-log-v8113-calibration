# UNIVERSAL_LOG v8.11.3 — Protocole gelé campagne confirmatoire S_reorg

Gelé le 6 décembre 2026, avant tout lancement, sur décision de Zackary
(« Les deux, S_reorg d'abord »). Même monolithe gelé que les phases B et C :
SHA-256 `67cf9b4d17271b11cda32de00a67a9b975657a82f1ea22faf17b2197c77cacda`,
vérifié par le driver au chargement. Aucun paramètre ne change en cours de
lot sans nouveau protocole.

## Question

La statistique collective S_reorg (réorganisation des 406 paires
d'estimateurs entre avant et après un point de rupture, calibrée par
substituts IAAFT de la série entière) détecte-t-elle une réorganisation
dynamique à marginale identique, sans réagir à un simple changement
marginal ni sous stationnarité ?

## État avant campagne (mesuré, nommé)

- Banc v8.11.3, 19 substituts, 1 graine, ici : H2b Lorenz→IAAFT p = 0,05
  détecté ; H2a AR(1)→permutation des mêmes valeurs p = 0,70 non détecté.
- Rapport externe apporté par Zackary, 39 substituts : H0 p = 0,750 ;
  H1 marginal p = 0,675 ; H2b p = 0,025 ; réplication 10 graines :
  H0 0/10 rejets, H2b 6/10 rejets à α = 0,05, séparation sans recouvrement.
  Fenêtres annoncées de longueur 60 dans cette réplication, contre 75
  (`mid // 2` à n = 300) dans le driver apporté : écart nommé, tranché
  ci-dessous avant lancement.

## Protocole gelé

- Bancs, tous les cinq du monolithe, aucun retiré :
  `H0_stationary_ar1`, `H1_marginal_shift`,
  `H2_dynamic_reorg_same_marginal`, `H2a_exact_same_values_permuted`,
  `H2b_same_marginal_iaaft`.
- n = 300 points, rupture au milieu (mid = 150), 200 graines par banc,
  graine maîtresse NOUVELLE 20261207, graine d'essai = maîtresse + i,
  i = 0..199. Aucune graine des phases B/C ni des bancs exploratoires
  n'est réutilisée comme confirmatoire.
- 199 substituts IAAFT par essai, graine des substituts = graine d'essai
  + 1000, tau fixe, 10 fenêtres par côté, **longueur de fenêtre 60**
  explicite (le choix de la réplication rapportée, pas le 75 du driver
  apporté).
- Statistique primaire : **support commun** (`p_value_common`), symétrique
  et comparable entre observé et substituts. Support adaptatif rapporté en
  secondaire, jamais substitué après lecture.
- Alpha principal 0,03 ; 0,05 rapporté aussi. Décomposition R_j par agent
  conservée en entier dans chaque checkpoint (pas seulement le top agent).
- Exécution : GitHub Actions sur `universal-log-v8113-calibration`,
  matrice par banc, 4 workers, checkpoints par essai, artefacts 90 jours.

## Critères gelés, jugés tels quels

1. **Contrôle H0** : rejets support commun à α = 0,03 ≤ 6/200
   (borne supérieure Wilson 95 % ≤ 6,5 %).
2. **Spécificité H1** : rejets à α = 0,03 ≤ 6/200. Un changement purement
   marginal ne doit pas déclencher S_reorg.
3. **Puissance H2b** : rejets à α = 0,03 ≥ 100/200 (50 %). C'est le cœur
   de l'hypothèse : réorganisation dynamique à marginale et spectre
   identiques.
4. H2 et H2a : descriptifs, taux et IC Wilson rapportés, aucun critère.
   H2a est attendu faible ou nul d'après le banc exploratoire ; le
   confirmer proprement fait partie du résultat.
5. Taux d'échec du protocole < 2 % par banc ; statut
   `insufficient_null_resolution` compté et nommé s'il apparaît
   (impossible à 199 substituts pour α = 0,03, p_min = 0,005).

Si un critère échoue : publié comme tel, avec ses chiffres. Pas de
relance avec d'autres graines, pas de changement de fenêtre, de support
ou d'alpha après lecture des résultats. Toute suite = nouveau protocole.

## Lecture gelée

- Les trois critères ensemble disent si S_reorg est un détecteur
  collectif valide de réorganisation dynamique, distinct des estimateurs
  individuels et du MaxT calibré en phases B/C.
- Le domaine de validité phase C s'applique : n = 300 ici, au-dessus du
  plancher recommandé ; rien n'est affirmé pour n < 300.
- Rapport après runs : verdict d'abord, taux par banc avec IC Wilson aux
  deux alpha, S_reorg observé (médiane, plage), R_j agrégé, provenance
  complète, publié dans le dépôt.

## Suite après S_reorg

Validation multidomaine v8.12.0 sur données réelles, avec le domaine de
validité établi embarqué : katz27 en MaxT primaire, 29 agents conservés,
avertissement explicite si n < 300 sur série autocorrélée. Protocole
séparé, gelé avant lancement, après le verdict S_reorg.
