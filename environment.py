"""
Modèle d'environnement pour la voiture intelligente

Ce module simule l'environnement dans lequel évolue la voiture :
- EtatEnvironnement : Représente l'état actuel (route, trafic, distance, etc.)
- Environnement : Gère la simulation et les effets des actions

Voir README.md pour la documentation complète.
"""

from typing import Dict, List
from dataclasses import dataclass
import random

from enums import Vitesse, ConditionRoute, Trafic


@dataclass
class EtatEnvironnement:
    """Représente l'état actuel de l'environnement"""
    condition_route: ConditionRoute
    trafic: Trafic
    distance_restante: float  # en km
    vitesse_actuelle: float  # en km/h
    temps_ecoule: float  # en heures
    
    def __str__(self):
        return (f"Route: {self.condition_route.value}, "
                f"Trafic: {self.trafic.value}, "
                f"Distance: {self.distance_restante:.2f}km, "
                f"Vitesse: {self.vitesse_actuelle:.1f}km/h")


class Environnement:
    """Modèle de l'environnement pour la voiture intelligente"""
    
    def __init__(self, condition_route: ConditionRoute = ConditionRoute.SECHE,
                 trafic: Trafic = Trafic.MOYEN,
                 distance_totale: float = 100.0):
        """
        Initialise l'environnement
        
        Args:
            condition_route: Condition initiale de la route
            trafic: Niveau de trafic initial
            distance_totale: Distance totale à parcourir (km)
        """
        self.condition_route = condition_route
        self.trafic = trafic
        self.distance_totale = distance_totale
        self.distance_restante = distance_totale
        self.vitesse_actuelle = 0.0
        self.temps_ecoule = 0.0
        self.historique_actions: List[Vitesse] = []
        
    def get_etat(self) -> EtatEnvironnement:
        """Retourne l'état actuel de l'environnement"""
        return EtatEnvironnement(
            condition_route=self.condition_route,
            trafic=self.trafic,
            distance_restante=self.distance_restante,
            vitesse_actuelle=self.vitesse_actuelle,
            temps_ecoule=self.temps_ecoule
        )
    
    def appliquer_action(self, vitesse: Vitesse, duree: float = 0.1) -> Dict:
        """
        Applique une action (changement de vitesse) et met à jour l'environnement
        
        Args:
            vitesse: Vitesse choisie
            duree: Durée de l'action en heures (défaut: 0.1h = 6 min)
            
        Returns:
            Dictionnaire avec les résultats de l'action
        """
        # Calcul de la vitesse effective selon les conditions
        vitesse_kmh = self._calculer_vitesse_effective(vitesse)
        
        # Mise à jour de l'environnement
        distance_parcourue = vitesse_kmh * duree
        self.distance_restante = max(0, self.distance_restante - distance_parcourue)
        self.vitesse_actuelle = vitesse_kmh
        self.temps_ecoule += duree
        self.historique_actions.append(vitesse)
        
        # Variation aléatoire des conditions (simulation réaliste)
        if random.random() < 0.1:  # 10% de chance de changement
            self.condition_route = random.choice(list(ConditionRoute))
        if random.random() < 0.15:  # 15% de chance de changement
            self.trafic = random.choice(list(Trafic))
        
        return {
            'vitesse_effective': vitesse_kmh,
            'distance_parcourue': distance_parcourue,
            'distance_restante': self.distance_restante,
            'temps_ecoule': self.temps_ecoule
        }
    
    def _calculer_vitesse_effective(self, vitesse: Vitesse) -> float:
        """
        Calcule la vitesse effective selon les conditions de route et trafic
        
        Args:
            vitesse: Vitesse choisie
            
        Returns:
            Vitesse effective en km/h
        """
        # Vitesses de base (km/h)
        vitesses_base = {
            Vitesse.LENT: 50,
            Vitesse.NORMAL: 80,
            Vitesse.RAPIDE: 120
        }
        
        vitesse_base = vitesses_base[vitesse]
        
        # Réduction selon condition de route
        reduction_route = {
            ConditionRoute.SECHE: 1.0,
            ConditionRoute.MOUILLEE: 0.8,
            ConditionRoute.GLACE: 0.5,
            ConditionRoute.NEIGE: 0.6
        }
        
        # Réduction selon trafic
        reduction_trafic = {
            Trafic.FAIBLE: 1.0,
            Trafic.MOYEN: 0.85,
            Trafic.ELEVE: 0.65
        }
        
        vitesse_effective = (vitesse_base * 
                           reduction_route[self.condition_route] * 
                           reduction_trafic[self.trafic])
        
        return round(vitesse_effective, 1)

