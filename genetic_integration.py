"""
Intégration avec algorithme génétique

Ce module fournit la fonction d'évaluation (fitness) pour optimiser
les paramètres de la fonction d'utilité via un algorithme génétique.

La fonction evaluer_parametres() peut être utilisée comme fonction de fitness
dans un algorithme génétique pour trouver les poids optimaux (α, β, γ).

Voir README.md pour la documentation complète sur l'intégration.
"""

from agent import AgentBaseUtilite, ParametresUtilite
from environment import Environnement


def evaluer_parametres(parametres: ParametresUtilite, nb_cycles: int = 10) -> float:
    """
    Fonction de fitness pour l'algorithme génétique
    
    Évalue la performance d'un ensemble de paramètres en simulant
    plusieurs cycles de l'agent
    
    Args:
        parametres: Paramètres à évaluer
        nb_cycles: Nombre de cycles de simulation
        
    Returns:
        Score de performance (plus élevé = meilleur)
    """
    # Création de l'agent avec ces paramètres
    fonction_utilite = parametres.creer_fonction_utilite()
    agent = AgentBaseUtilite(fonction_utilite)
    
    # Simulation
    environnement = Environnement()
    utilites_totales = []
    
    for _ in range(nb_cycles):
        if environnement.distance_restante <= 0:
            break
        
        cycle = agent.cycle_agent(environnement)
        utilites_totales.append(cycle['utilite'])
    
    # Score = moyenne des utilités + bonus si trajet terminé rapidement
    score = sum(utilites_totales) / len(utilites_totales) if utilites_totales else 0
    
    # Bonus pour avoir terminé le trajet
    if environnement.distance_restante <= 0:
        score += 0.5 / (environnement.temps_ecoule + 0.1)  # Bonus inversement proportionnel au temps
    
    return score

