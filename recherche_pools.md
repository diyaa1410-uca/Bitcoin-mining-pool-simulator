# Recherche : les pools de minage Bitcoin

**Auteur : SALIKA Fatima zohra
**Projet : Bitcoin Mining Pool Simulator + Profitability
**Tâche : Rôle des pools, frais, shares et modes de paiement

## 1. Pourquoi les pools existent

Le minage de Bitcoin repose sur la recherche d'un hash valide, inférieur à une cible définie par la difficulté du réseau. La probabilité de trouver un bloc dépend de la puissance de calcul (hashrate) du mineur par rapport à celle du réseau.

En Solo Mining, un mineur disposant d'une faible puissance de calcul peut attendre longtemps avant de trouver un bloc et recevoir sa récompense. Ses revenus sont donc très irréguliers et volatils.

Pour réduire cette incertitude, les Mining Pools regroupent la puissance de calcul de plusieurs mineurs. Les récompenses obtenues sont ensuite réparties entre les participants selon leur contribution, généralement après déduction de frais.

Ainsi, les pools permettent de réduire la volatilité des revenus et d'obtenir des paiements plus fréquents et prévisibles, sans augmenter le gain espéré avant frais.

## 2. Comment fonctionne un pool

1. L'opérateur du pool construit un **modèle de bloc** (transactions choisies, transaction coinbase) et l'envoie aux mineurs (protocole Stratum).
2. Les mineurs testent des milliers de milliards de hashs et renvoient leurs résultats au pool.
3. Si l'un d'eux trouve un hash valide pour le réseau, le pool diffuse le bloc.
4. La récompense du bloc (subvention + frais de transactions) arrive au pool, qui la répartit.

Dans l'architecture classique, c'est l'opérateur qui choisit les transactions du bloc. Le protocole Stratum V2 permet aux mineurs de choisir eux-mêmes, ce qui réduit la centralisation du pouvoir de sélection des transactions.

## 3. Les shares

Pour mesurer la contribution de chaque mineur, les Mining Pools utilisent des shares, c'est-à-dire des preuves de travail dont la difficulté est inférieure à celle exigée par le réseau Bitcoin.

Share valide : un hash inférieur à la cible de difficulté fixée par le pool.

Bloc valide : un hash inférieur à la cible de difficulté du réseau, beaucoup plus exigeante.

Tout bloc valide constitue également une share valide, mais une share ne permet généralement pas de créer un bloc.

Ainsi, les shares permettent au pool de mesurer la puissance de calcul fournie par chaque participant et de répartir les récompenses proportionnellement à sa contribution.

Lien utile pour le simulateur : la probabilité qu'un hash soit une share est `difficulté_share / difficulté_réseau` fois plus grande que celle d'un bloc. Pour un mineur payé par share, l'espérance de gain par share vaut donc :

```
gain_attendu_par_share = (difficulté_share / difficulté_réseau) × récompense_du_bloc
```

## 4. Les modes de paiement

| Mode | Principe | Qui porte le risque ? | Remarque |
|---|---|---|---|
| **PPS** (Pay Per Share) | Paiement fixe par share, immédiat | Le pool | Revenu stable pour le mineur, frais plus élevés |
| **FPPS** (Full PPS) | PPS + part des frais de transactions | Le pool | Variante de PPS la plus répandue aujourd'hui |
| **PPLNS** (Pay Per Last N Shares) | Répartition selon les N dernières shares au moment du bloc | Le mineur | Revenu variable, frais souvent plus faibles, décourage le pool hopping |
| **PROP** (Proportionnel) | Chaque round, récompense partagée selon les shares du round | Le mineur | Vulnérable au *pool hopping* |

L'analyse classique de ces systèmes est celle de Meni Rosenfeld (2011), qui compare leur variance et leur résistance aux comportements opportunistes.


## 5. Les frais

Un pool prélève une commission sur les récompenses distribuées. Cette commission dépend du mode de paiement : les modes où le pool absorbe le risque (FPPS, PPS+) sont en général plus chers que le PPLNS, où la malchance est supportée par le mineur.

| Pool | Mode de paiement | Frais | Source |
|---|---|---|---|
| ViaBTC | PPS+ (par défaut) | 4 % sur la subvention, 2 % sur les frais de transaction 
| ViaBTC | PPLNS | 2 % sur l'ensemble 
| AntPool | FPPS | 2,5 % 
| AntPool | PPLNS | 0 % 
| F2Pool | FPPS | 4 % 
| F2Pool | PPLNS | 2 % 
 

## 6. Enjeux : concentration et centralisation

- Un pool qui dépasserait 50 % du hashrate pourrait théoriquement attaquer le réseau (double dépense, censure). Dans les faits, les mineurs peuvent quitter un pool devenu trop gros, ce qui limite le risque, mais la concentration reste un sujet de débat.
- Le pool contrôle aussi la sélection des transactions (sauf avec Stratum V2), ce qui pose une question de censure.



## 7. En résumé : 

Un pool de minage regroupe le hashrate de nombreux mineurs afin de **réduire la variance du revenu** : l'espérance de gain reste la même, aux frais près, mais les paiements deviennent plus réguliers. La contribution de chaque mineur est mesurée par des **shares**, des preuves de travail à difficulté réduite.

Le choix du **mode de paiement** détermine qui supporte le risque :
- **PPS / FPPS / PPS+** : le pool paie à l'avance, le revenu est stable, les frais sont plus élevés.
- **PPLNS** : le mineur est payé seulement quand un bloc est trouvé, le revenu est plus variable, les frais sont plus faibles.

Les **frais** varient selon le pool et le mode choisi (par exemple 2 % en PPLNS et 4 % sur la subvention en PPS+ chez ViaBTC).

**Paramètres du simulateur :** hashrate du mineur et du pool, difficulté du réseau, récompense du bloc, mode de paiement (PPS+ et PPLNS), frais du pool.

**Indicateurs à comparer :** revenu moyen, variance du revenu et délai avant le premier paiement.


## Sources

- Bitcoin Wiki, « Pooled mining » et « Comparison of mining pools » : https://en.bitcoin.it/wiki/Pooled_mining
- M. Rosenfeld, *Analysis of Bitcoin Pooled Mining Reward Systems*, 2011 : https://arxiv.org/abs/1112.4980
- Bitcoin.org, Developer Guide, section *Mining* : https://developer.bitcoin.org/devguide/mining.html
- mempool.space, statistiques des pools : https://mempool.space/graphs/mining/pools
- Stratum V2 : https://stratumprotocol.org
- Antpool :  https://antpoolsupport-hc.zendesk.com/hc/en-us
- F2Pool : https://f2pool.zendesk.com/hc/en-us/articles/360058887912-Mining-pools-info-payout-schemes-and-thresholds-at-f2pool
- ViaBTC : https://www.viabtc.com/en/pricing

