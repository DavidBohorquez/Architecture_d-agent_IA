"""
Exemple d'utilisation de l'agent basé sur l'utilité

Ce script démontre l'utilisation complète de l'agent pour une voiture intelligente.
Voir README.md pour la documentation complète et les justifications d'architecture.
"""

from enums import ConditionRoute, Trafic
from environment import Environnement
from agent import AgentBaseUtilite, ParametresUtilite
from genetic_integration import evaluer_parametres


if __name__ == "__main__":
    print("=" * 70)
    print("ARCHITECTURE D'AGENT BASÉ SUR L'UTILITÉ - VOITURE INTELLIGENTE")
    print("=" * 70)
    
    # Création de l'environnement
    print("\n1. INITIALISATION DE L'ENVIRONNEMENT")
    print("-" * 70)
    environnement = Environnement(
        condition_route=ConditionRoute.SECHE,
        trafic=Trafic.MOYEN,
        distance_totale=50.0
    )
    print(f"État initial : {environnement.get_etat()}")
    
    # Création de l'agent
    print("\n2. CRÉATION DE L'AGENT")
    print("-" * 70)
    agent = AgentBaseUtilite()
    print("Agent basé sur l'utilité créé")
    print(f"Poids : Sécurité={agent.fonction_utilite.poids_securite}, "
          f"Rapidité={agent.fonction_utilite.poids_rapidite}, "
          f"Consommation={agent.fonction_utilite.poids_consommation}")
    
    # Simulation de plusieurs cycles
    print("\n3. SIMULATION DE TRAJET")
    print("-" * 70)
    nb_cycles = 0
    max_cycles = 20
    
    while environnement.distance_restante > 0 and nb_cycles < max_cycles:
        nb_cycles += 1
        cycle = agent.cycle_agent(environnement)
        
        print(f"\nCycle {nb_cycles}:")
        print(f"  État : {cycle['etat']}")
        print(f"  Action choisie : {cycle['action'].value}")
        print(f"  Utilité : {cycle['utilite']:.3f}")
        print(f"  Distance restante : {cycle['resultat']['distance_restante']:.2f} km")
        print(f"  Temps écoulé : {cycle['resultat']['temps_ecoule']:.2f} h")
    
    # Statistiques
    print("\n4. STATISTIQUES DE L'AGENT")
    print("-" * 70)
    stats = agent.obtenir_statistiques()
    print(f"Nombre de décisions : {stats['nombre_decisions']}")
    print(f"Répartition des actions :")
    for action, count in stats['repartition_actions'].items():
        print(f"  - {action} : {count} fois")
    print(f"Utilité moyenne : {stats['utilite_moyenne']:.3f}")
    print(f"Utilité max : {stats['utilite_max']:.3f}")
    print(f"Utilité min : {stats['utilite_min']:.3f}")
    
    # Test avec différents paramètres
    print("\n5. COMPARAISON DE PARAMÈTRES")
    print("-" * 70)
    parametres_tests = [
        ParametresUtilite(0.5, 0.3, 0.2),  # Équilibré
        ParametresUtilite(0.7, 0.2, 0.1),  # Privilégie sécurité
        ParametresUtilite(0.3, 0.5, 0.2),  # Privilégie rapidité
        ParametresUtilite(0.4, 0.2, 0.4),  # Privilégie économie
    ]
    
    noms = ["Équilibré", "Sécurité", "Rapidité", "Économie"]
    
    for nom, params in zip(noms, parametres_tests):
        score = evaluer_parametres(params, nb_cycles=10)
        print(f"{nom:12} (S:{params.poids_securite:.1f}, "
              f"R:{params.poids_rapidite:.1f}, "
              f"C:{params.poids_consommation:.1f}) → Score: {score:.3f}")
    
    print("\n" + "=" * 70)
    print("SIMULATION TERMINÉE")
    print("=" * 70)

