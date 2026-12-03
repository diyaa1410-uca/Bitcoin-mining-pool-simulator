# Simulateur de rentabilité de Mining Pool Bitcoin
# Projet TP3 Blockchain - AZMOUN Diyaa

def calculer_rentabilite(hashrate_th, puissance_w, cout_kwh, prix_btc, recompense_bloc=3.125, frais_pool=0.01):
    # 1. Estimation de la part du réseau (Hashrate total estimé à 600 EH/s)
    hashrate_reseau_th = 1_065_000_000 
    part_reseau = hashrate_th / hashrate_reseau_th
    
    # 2. Revenus quotidiens estimés (environ 144 blocs par jour)
    blocs_par_jour = 144
    btc_par_jour_brut = blocs_par_jour * recompense_bloc * part_reseau
    
    # 3. Déduction des frais du pool
    btc_par_jour_net = btc_par_jour_brut * (1 - frais_pool)
    revenu_journalier_usd = btc_par_jour_net * prix_btc
    
    # 4. Coût de l'électricité
    kwh_par_jour = (puissance_w * 24) / 1000
    cout_electricite_jour = kwh_par_jour * cout_kwh
    
    # 5. Profit
    profit_jour = revenu_journalier_usd - cout_electricite_jour
    
    return {
        "Revenu brut (BTC/jour)": round(btc_par_jour_brut, 8),
        "Revenu net (BTC/jour)": round(btc_par_jour_net, 8),
        "Revenu (USD/jour)": round(revenu_journalier_usd, 2),
        "Coût électricité (USD/jour)": round(cout_electricite_jour, 2),
        "Profit net (USD/jour)": round(profit_jour, 2)
    }

# --- Test du simulateur ---
if __name__ == "__main__":
    print("--- SIMULATEUR DE MINAGE BITCOIN ---")
    # Exemple : Un ASIC de 100 TH/s, 3250W, électricité à 0.10$/kWh, BTC à 60000$
    resultats = calculer_rentabilite(
        hashrate_th=100, 
        puissance_w=3250, 
        cout_kwh=0.10, 
        prix_btc=60000
    )
    
    for cle, valeur in resultats.items():
        print(f"{cle} : {valeur}")