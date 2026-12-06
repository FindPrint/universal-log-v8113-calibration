# Grammaire de tension contextuelle × champion v8.11.3 — Rapport de campagne

**6 décembre 2026. Protocole gelé avant lancement** (`PROTOCOLE.md`, go de
Zackary 13h03 EST : « Lance tout, champion katz27 en primaire »).
Provenance complète : `PROVENANCE.md`. Analyse : `analyse_resultats.py` →
`analyse_resultats.json`. Campagne descriptive (n courts, 64 à 357) :
aucun claim FWER, verdicts discrets seulement, aucun score composite.

## Verdict

1. **Le contexte porte le verdict, mesurablement.** Retirer un seul flux du
   contexte change le verdict discret dans **10,1 %** des rotations (moteur 1,
   ordre 1), retirer une paire dans **15,2 %**, un triplet sélectionné dans
   **30,4 %**. Côté champion 29 agents : **8,0 %** des ablations changent le
   verdict. La signature d'une cible n'est pas une propriété de la cible
   seule ; c'est une propriété cible × contexte.
2. **Les flux peu communs comptent à l'ajout, pas au retrait.** Retirer un
   peu commun change le verdict aussi souvent que retirer un commun
   (10,0 % contre 10,2 % ; paires : aucune différence par catégorie). Mais
   **ajouter** les peu communs à la base change **13,8 %** des verdicts, et
   l'effet est concentré : Ising quantique **45 %**, Ising classique
   **33 %**, WDBC malin **23 %**, strates cliniques GBSG 2–10 %. Les flux
   peu communs portent de l'information là où le système est physique ou
   tumoral, peu dans les strates cliniques.
3. **Le champion se comporte comme la calibration l'avait prédit.** Katz
   pilote le MaxT agents28 dans **11,7 %** des 780 signatures (premier
   pilote, 91 fois). Significatifs à α = 0,03 : **106** en agents28,
   **97** en katz27 ; 12 perdus, 3 gagnés. L'exclusion de Katz retire de
   l'inflation, elle n'en crée pas — cohérent avec les phases B et C, sur
   des données entièrement différentes.
4. **Les deux moteurs concordent à 86,9 % — sauf sur le quantique, où ils
   s'inversent totalement.** Sur Ising quantique, le champion dit
   NONLINEAR_STRUCTURE pour **7 cibles sur 7**, le moteur 1 dit nul à
   **91 %**. Sur Ising classique, les deux disent majoritairement nul.
   Lecture proposée (hypothèse nommée, pas une preuve) : les deux nuls
   posent deux questions différentes. Les flux quantiques sont des courbes
   déterministes lisses (diagonalisation exacte, sans bruit) : l'entropie
   de permutation du résidu est très loin de ses substituts IAAFT, mais la
   permutation par blocs préserve la lissité locale, donc les z-scores du
   moteur 1 restent petits. Les flux classiques portent le bruit
   d'échantillonnage Monte Carlo : les deux nuls voient du bruit. Le
   désaccord mesure la différence des loupes, pas une erreur d'un moteur.
5. **Les interactions existent et se nomment.** Ordre 2 : synergie pure
   5,3 % (la paire change ce qu'aucun retrait seul ne changeait),
   annulation 6,9 % (la paire restaure le verdict FULL). Ordre 3 :
   synergie pure de 3e ordre 4,1 %, annulation 23,4 % (sur triplets
   sélectionnés parmi les top-5 paires, taux gonflé par la sélection,
   nommé comme tel).
6. **Stabilité BASE → FULL du champion : 87,5 %** d'accord de verdict sur
   les 48 cibles communes. Ajouter les peu communs déplace le champion
   aussi, moins que le moteur 1.

## Exécution et comptes (vérifiés sur disque)

12 systèmes × 8 flux (5 base + 3 peu communs). Moteur 1 (4 piliers,
permutations par blocs ×100, graines crc32) : ordre 1 **6 024** signatures
(3 012 principaux + 3 012 strates), ordre 2 **10 080** rotations par
paires, ordre 3 **1 040** triplets — total **17 144** évaluations
discrètes (le driver annonçait 17 124 ; l'écart vient des triplets,
dépendants des top-5 paires). Moteur 2 (29 agents, 33 IAAFT,
PYTHONHASHSEED=0) : 24 campagnes, **780** signatures, **648** ablations,
katz27 primaire et agents28 témoin lus sur les mêmes résultats, jamais
fusionnés. Porte d'équivalence avant lancement : verdicts et p MaxT
identiques au monolithe. Quatre redémarrages machine absorbés par les
checkpoints, aucun run partiel compté, 13h04 → 14h54 EST.

## Moteur 1 — détail

Verdicts FULL (toutes rotations, 12 systèmes) : NULL_CONTRADICTED 84,7 %,
SATURATED 12,1 %, DIVERGENT 2,5 %, CRITICAL 0,6 %, TENSION_SPLIT 0,1 %.
Le verdict de tension n'est presque jamais un verdict de structure : le
contexte explique linéairement l'essentiel, et ce qui reste est le plus
souvent compatible avec le nul par blocs.

Ablation ordre 1 par système : Ising classique 17,6 %, quantique 15,2 %,
WDBC bénin 12,5 %, NCI-60 12,2 %, GBSG meno0 11,0 %, WDBC malin 9,8 %,
strates restantes 4,8–9,2 %. Les systèmes physiques sont les plus
contextuels ; les strates cliniques, les moins.

Ajout de peu communs par système : quantique 45 %, classique 33 %,
WDBC malin 23 %, NCI-60 15 %, GBSG survie et grade12 10 %, autres
strates 2–7 %. C'est le résultat le plus différencié de la campagne :
le même geste (ajouter binder/entropie d'intrication/dimension fractale…)
déplace presque un verdict sur deux en quantique, un sur cinquante dans
certaines strates.

Ordre 2 : changement de paire 15,2 %, identique pour commun+commun
(15,4 %), commun+peu commun (15,2 %) et peu commun+peu commun (15,0 %).
Interactions : invariant 77,9 %, flip dominant/partagé 9,3 %, annulation
6,9 %, synergie pure 5,3 %, nouveau verdict 0,6 %.
Ordre 3 : changement 30,4 % ; invariant 46,3 %, porté par paire/simple
23,9 %, annulation de triplet 23,4 %, synergie pure 3e ordre 4,1 %,
nouveau verdict 2,3 %. Sélection top-5 nommée : ces taux décrivent les
triplets les plus prometteurs, pas un échantillon neutre.

## Moteur 2 champion — détail

Ablation : changement de verdict 8,0 % global ; par système, Ising
classique et GBSG hormon1 18,5 %, GBSG survie et NCI-60 13,0 %, quantique
**0,0 %** (verdict saturé NONLINEAR_STRUCTURE partout, aucune ablation ne
le déplace), WDBC bénin et GBSG meno1 1,9 %. Pivots les plus forts :
nodes (GBSG hormon1), pgr (GBSG hormon0), specific_heat et magnetization
(Ising classique) — retrait qui change 33 % des verdicts de leur système.

Katz : pilote agents28 dans 91/780 signatures (11,7 %), devant
PermutationEntropy (63) et PCA_Participation (50). En katz27, les pilotes
deviennent PermutationEntropy (66), Sevcik (57), Hurst et PCA_Participation
(53). p moyen : 0,393 agents28, 0,406 katz27. Significatifs α = 0,03 :
106 → 97 ; perdus 12 (WDBC malin 5, GBSG meno1 3, hormon1 2, WDBC bénin 1,
quantique 1), gagnés 3. Rétention IAAFT minimale 0,727 (intersection des
indices valides) ; p au pas de 1/(n_commun+1), résolution grossière nommée.

## Concordance des moteurs et le cas quantique

Accord majoritaire structure/nul par cible (FULL, 84 cibles) : **86,9 %**.
Par système : 100 % sur Ising classique, WDBC malin/bénin, GBSG hormon0,
meno0, meno1, grade12 ; 85,7 % sur GBSG survie, hormon1, grade3, NCI-60 ;
**0 % sur Ising quantique** — les 7 cibles en désaccord, toutes dans le
même sens (champion : structure ; moteur 1 : nul).

Ce n'est pas un bruit de mesure : c'est systématique et total. L'hypothèse
de lecture (à tester, pas démontrée) : sur des courbes déterministes
lisses, le nul IAAFT et le nul par blocs divergent par construction.
Test discriminant proposé, hors protocole actuel : ajouter un bruit
d'échantillonnage contrôlé aux flux quantiques (ou lisser les flux
classiques) et regarder quel moteur bascule. Si le champion passe au nul
avec du bruit et le moteur 1 ne bouge pas, la lecture « deux questions »
est confirmée expérimentalement.

## Limites nommées

- n courts (64–357), sous le domaine calibré FWER (n ≥ 300) : descriptif.
- Moteur 1 : nul par blocs jamais calibré ; z > 2 est une règle de lecture,
  pas un taux d'erreur contrôlé.
- Moteur 2 : 33 substituts, p minimal ~0,029 ; verdict fondé sur
  PermutationEntropy/LevinaBickel, le MaxT est lu à côté.
- Cancer = WDBC/GBSG/NCI-60, ordre des lignes = ordre du fichier source ;
  moteur 1 trie par l'axe de contrôle, moteur 2 garde l'ordre CSV. Le PDAC
  n'est pas dans cette campagne.
- Ising classique L=16 et quantique L=10, une seule graine de simulation :
  les taux décrivent ces réalisations, pas une moyenne d'ensemble.

## Suites proposées (décisions de Zackary)

1. Test discriminant bruit/lissage sur Ising quantique/classique.
2. Bras PDAC avec flux définis au protocole (forme différente).
3. Publication GitHub dans un dépôt dédié nouveau, rapport + PDF + zip,
   provenance complète — dépôt à choisir, rien publié sans son choix.

## Fichiers

`PROTOCOLE.md`, `PROVENANCE.md`, `analyse_resultats.py/.json`, données
hachées sous `data/`, résultats sous `results/` (9 CSV + 24 checkpoints
champion), moteurs et driver copiés tels quels, runner champion
`run_monolith29_champion.py`, lanceur reprenable `run_campaign.sh`,
journal `campaign.log`.
