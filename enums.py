"""
Énumérations pour l'agent de voiture intelligente
"""

from enum import Enum


class Vitesse(Enum):
    """Actions possibles pour la voiture"""
    LENT = "Lent"
    NORMAL = "Normal"
    RAPIDE = "Rapide"


class ConditionRoute(Enum):
    """Conditions de la route"""
    SECHE = "Sèche"
    MOUILLEE = "Mouillée"
    GLACE = "Glacée"
    NEIGE = "Neige"


class Trafic(Enum):
    """Niveau de trafic"""
    FAIBLE = "Faible"
    MOYEN = "Moyen"
    ELEVE = "Élevé"

