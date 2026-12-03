# Rentabilité du minage de Bitcoin

**Auteur :** CHANAOUI Maria
**Projet :** Bitcoin Mining Pool Simulator + Profitability (TP3 Blockchain, travail en équipe)

## Question

Un mineur de Bitcoin gagne-t-il de l'argent aujourd'hui, et de quoi dépend sa rentabilité ?

## 1. D'où viennent les revenus du mineur

À chaque bloc trouvé, le mineur reçoit :
- **la récompense de bloc** : 3,125 BTC depuis le halving d'avril 2024 (elle était de 6,25 BTC avant) ;
- **les frais de transaction** payés par les utilisateurs dont les transactions sont dans le bloc.

Un mineur seul a très peu de chances de trouver un bloc. Il rejoint donc une **pool** : les membres mettent leur puissance en commun et la pool partage les gains selon la part de travail de chacun, en prélevant des frais (souvent 1 à 3 %).

## 2. Les 4 facteurs de la rentabilité

**Difficulté du réseau.** Bitcoin ajuste la difficulté tous les 2 016 blocs (environ 2 semaines) pour garder un bloc toutes les 10 minutes. Quand plus de machines minent, la difficulté monte et chaque machine gagne moins. Quand des mineurs s'arrêtent, elle baisse : fin novembre 2026, le dernier ajustement l'avait réduite de 9,1 %.

**Prix du Bitcoin.** Les revenus sont en BTC mais les coûts sont en dollars ou en dirhams. Fin novembre 2026, le BTC valait environ 60 000 $, soit 52,6 % sous son record de 126 080 $ (octobre 2025). Une baisse du prix réduit directement les revenus.

**Coût de l'électricité.** C'est le principal coût variable. Une machine tourne 24 h sur 24, donc quelques centimes de différence par kWh décident si elle est rentable ou non.

**Matériel (ASIC).** Ce qui compte est l'efficacité, mesurée en joules par térahash (J/TH) : moins une machine consomme pour le même calcul, plus elle résiste quand les marges baissent. Exemple : l'Antminer S21 de Bitmain fait 200 TH/s pour 3 500 W, soit 17,5 J/TH.

## 3. L'indicateur utilisé par les mineurs : le hashprice

Le **hashprice** résume difficulté, prix du BTC et frais en un seul chiffre : le revenu en dollars d'1 PH/s (1 000 TH/s) pendant 1 jour. Selon Luxor, il était de **29,36 $ par PH/s par jour** fin novembre 2026, proche de ses plus bas historiques (environ 27,7 $).

## 4. Calcul pour 1 Antminer S21

Hypothèses : hashprice 29,36 $/PH/s/jour, frais de pool 2 %, machine à 200 TH/s et 3 500 W.

- Revenu brut : 0,2 PH/s × 29,36 $ = **5,87 $ par jour**
- Revenu après frais de pool : **5,75 $ par jour** (environ 0,000096 BTC)
- Électricité consommée : 3,5 kW × 24 h = **84 kWh par jour**

| Prix de l'électricité | Coût par jour | Profit par jour |
|---|---|---|
| 0,04 $/kWh | 3,36 $ | +2,39 $ |
| 0,05 $/kWh | 4,20 $ | +1,55 $ |
| 0,07 $/kWh | 5,88 $ | -0,13 $ |
| 0,10 $/kWh | 8,40 $ | -2,65 $ |

**Seuil de rentabilité : environ 0,068 $ par kWh.** Au-dessus, la machine perd de l'argent chaque jour.

**Retour sur investissement.** Avec une machine à environ 4 700 $ (prix affiché par Kryptex) et une électricité à 0,05 $/kWh, il faut environ 8 ans pour rembourser le matériel, si le hashprice reste stable. En pratique la difficulté remonte quand le prix repart, donc ce délai est incertain.

## 5. Conclusion

Fin 2026, le minage n'est rentable que pour les mineurs qui ont une électricité très bon marché (moins de 0,07 $/kWh) et des machines récentes. C'est pour cela que le hashrate du réseau a baissé de 8 % sur un an, une première depuis l'interdiction du minage en Chine en 2021 : les mineurs les moins efficaces éteignent leurs machines. Pour un particulier qui paie l'électricité au tarif résidentiel, le minage n'est pas rentable.

## Sources

- KuCoin News, « Bitcoin Hash Rate Drops 8% Year-Over-Year » (24 nov. 2026), données Glassnode et Luxor : https://www.kucoin.com/news/flash/bitcoin-hash-rate-drops-8-year-over-year-first-decline-since-2021-china-mining-ban
- Hashrate Index (Luxor), « Bitcoin Difficulty Is Down Year Over Year for the Second Time Ever » (juil. 2026) : https://hashrateindex.com/blog/bitcoin-difficulty-is-down-year-over-year-for-the-second-time-ever/
- Bitmain, fiche technique de l'Antminer S21 : https://support.bitmain.com/hc/en-us/articles/23794895251609-S21-Specification
- Kryptex, fiche et prix de l'Antminer S21 200Th : https://pool.kryptex.com/device/asic/bitmain/antminer-s21-200th

## Outils utilisés

Recherche web et assistant d'IA (Claude, Anthropic) pour la collecte des chiffres, les calculs et la rédaction. J'ai vérifié les calculs et les sources.
