"""
Agent basé sur l'utilité pour la voiture intelligente

Ce module contient :
- FonctionUtilite : Calcule l'utilité selon U = α·sécurité + β·rapidité - γ·consommation
- AgentBaseUtilite : Agent avec perception, décision et action
- ParametresUtilite : Paramètres optimisables par algorithme génétique

Voir README.md pour la documentation complète.
"""

from typing import Dict, List, Tuple, Optional
from enums import Vitesse, ConditionRoute, Trafic
from environment import EtatEnvironnement, Environnement


class FonctionUtilite:
    """Calcule l'utilité d'une action selon : U = sécurité + rapidité - consommation"""
    
    def __init__(self, poids_securite: float = 0.5, 
                 poids_rapidite: float = 0.3, 
                 poids_consommation: float = 0.2):
        """
        Initialise la fonction d'utilité avec des poids
        
        Args:
            poids_securite: Poids de la sécurité (défaut: 0.5)
            poids_rapidite: Poids de la rapidité (défaut: 0.3)
            poids_consommation: Poids de la consommation (défaut: 0.2)
        """
        self.poids_securite = poids_securite
        self.poids_rapidite = poids_rapidite
        self.poids_consommation = poids_consommation
    
    def calculer_utilite(self, vitesse: Vitesse, etat: EtatEnvironnement) -> float:
        """
        Calcule l'utilité d'une action dans un état donné
        
        Args:
            vitesse: Vitesse à évaluer
            etat: État actuel de l'environnement
            
        Returns:
            Score d'utilité (plus élevé = meilleur)
        """
        securite = self._calculer_securite(vitesse, etat)
        rapidite = self._calculer_rapidite(vitesse, etat)
        consommation = self._calculer_consommation(vitesse, etat)
        
        # Utilité = sécurité + rapidité - consommation
        utilite = (self.poids_securite * securite + 
                  self.poids_rapidite * rapidite - 
                  self.poids_consommation * consommation)
        
        return round(utilite, 3)
    
    def _calculer_securite(self, vitesse: Vitesse, etat: EtatEnvironnement) -> float:
        """
        Calcule le score de sécurité (0-1, 1 = très sûr)
        
        Plus la vitesse est élevée, moins c'est sûr
        Les conditions de route et le trafic affectent la sécurité
        """
        # Score de base selon vitesse
        scores_vitesse = {
            Vitesse.LENT: 0.9,
            Vitesse.NORMAL: 0.7,
            Vitesse.RAPIDE: 0.4
        }
        
        score_base = scores_vitesse[vitesse]
        
        # Modificateurs selon conditions
        modificateur_route = {
            ConditionRoute.SECHE: 1.0,
            ConditionRoute.MOUILLEE: 0.8,
            ConditionRoute.GLACE: 0.5,
            ConditionRoute.NEIGE: 0.6
        }
        
        modificateur_trafic = {
            Trafic.FAIBLE: 1.0,
            Trafic.MOYEN: 0.9,
            Trafic.ELEVE: 0.7
        }
        
        securite = (score_base * 
                   modificateur_route[etat.condition_route] * 
                   modificateur_trafic[etat.trafic])
        
        return min(1.0, max(0.0, securite))
    
    def _calculer_rapidite(self, vitesse: Vitesse, etat: EtatEnvironnement) -> float:
        """
        Calcule le score de rapidité (0-1, 1 = très rapide)
        
        Plus la vitesse est élevée, plus c'est rapide
        """
        scores_vitesse = {
            Vitesse.LENT: 0.3,
            Vitesse.NORMAL: 0.6,
            Vitesse.RAPIDE: 1.0
        }
        
        # La rapidité est affectée par les conditions mais moins que la sécurité
        modificateur_route = {
            ConditionRoute.SECHE: 1.0,
            ConditionRoute.MOUILLEE: 0.95,
            ConditionRoute.GLACE: 0.9,
            ConditionRoute.NEIGE: 0.92
        }
        
        modificateur_trafic = {
            Trafic.FAIBLE: 1.0,
            Trafic.MOYEN: 0.95,
            Trafic.ELEVE: 0.85
        }
        
        rapidite = (scores_vitesse[vitesse] * 
                   modificateur_route[etat.condition_route] * 
                   modificateur_trafic[etat.trafic])
        
        return min(1.0, max(0.0, rapidite))
    
    def _calculer_consommation(self, vitesse: Vitesse, etat: EtatEnvironnement) -> float:
        """
        Calcule le score de consommation (0-1, 1 = très consommatrice)
        
        Plus la vitesse est élevée, plus c'est consommateur
        """
        scores_vitesse = {
            Vitesse.LENT: 0.3,  # Faible consommation
            Vitesse.NORMAL: 0.6,  # Consommation moyenne
            Vitesse.RAPIDE: 1.0   # Forte consommation
        }
        
        # Conditions difficiles augmentent la consommation
        modificateur_route = {
            ConditionRoute.SECHE: 1.0,
            ConditionRoute.MOUILLEE: 1.1,
            ConditionRoute.GLACE: 1.2,
            ConditionRoute.NEIGE: 1.15
        }
        
        modificateur_trafic = {
            Trafic.FAIBLE: 1.0,
            Trafic.MOYEN: 1.05,
            Trafic.ELEVE: 1.1  # Arrêts/démarrages augmentent consommation
        }
        
        consommation = (scores_vitesse[vitesse] * 
                       modificateur_route[etat.condition_route] * 
                       modificateur_trafic[etat.trafic])
        
        return min(1.0, max(0.0, consommation))


class AgentBaseUtilite:
    """
    Agent basé sur l'utilité pour la voiture intelligente
    
    Architecture :
    - Perception : Lit l'état de l'environnement
    - Décision : Choisit l'action maximisant l'utilité
    - Action : Exécute la vitesse choisie
    - Fonction d'utilité : Évalue les actions possibles
    """
    
    def __init__(self, fonction_utilite: Optional[FonctionUtilite] = None):
        """
        Initialise l'agent
        
        Args:
            fonction_utilite: Fonction d'utilité personnalisée (optionnel)
        """
        self.fonction_utilite = fonction_utilite or FonctionUtilite()
        self.historique_decisions: List[Tuple[EtatEnvironnement, Vitesse, float]] = []
    
    def percevoir(self, environnement: Environnement) -> EtatEnvironnement:
        """
        Composant de perception : lit l'état de l'environnement
        
        Args:
            environnement: Environnement à percevoir
            
        Returns:
            État perçu de l'environnement
        """
        return environnement.get_etat()
    
    def choisir_action(self, etat: EtatEnvironnement) -> Tuple[Vitesse, float]:
        """
        Composant de décision : choisit l'action maximisant l'utilité
        
        Args:
            etat: État actuel de l'environnement
            
        Returns:
            Tuple (vitesse choisie, utilité de cette action)
        """
        actions_possibles = [Vitesse.LENT, Vitesse.NORMAL, Vitesse.RAPIDE]
        
        # Calcul de l'utilité pour chaque action
        utilites = {}
        for action in actions_possibles:
            utilite = self.fonction_utilite.calculer_utilite(action, etat)
            utilites[action] = utilite
        
        # Choix de l'action avec l'utilité maximale
        meilleure_action = max(utilites, key=utilites.get)
        meilleure_utilite = utilites[meilleure_action]
        
        # Stockage de la décision pour analyse
        self.historique_decisions.append((etat, meilleure_action, meilleure_utilite))
        
        return meilleure_action, meilleure_utilite
    
    def agir(self, environnement: Environnement, vitesse: Vitesse) -> Dict:
        """
        Composant d'action : exécute l'action choisie
        
        Args:
            environnement: Environnement dans lequel agir
            vitesse: Vitesse à appliquer
            
        Returns:
            Résultat de l'action
        """
        return environnement.appliquer_action(vitesse)
    
    def cycle_agent(self, environnement: Environnement) -> Dict:
        """
        Exécute un cycle complet : perception -> décision -> action
        
        Args:
            environnement: Environnement dans lequel l'agent évolue
            
        Returns:
            Dictionnaire avec les détails du cycle
        """
        # 1. Perception
        etat = self.percevoir(environnement)
        
        # 2. Décision
        action, utilite = self.choisir_action(etat)
        
        # 3. Action
        resultat = self.agir(environnement, action)
        
        return {
            'etat': etat,
            'action': action,
            'utilite': utilite,
            'resultat': resultat
        }
    
    def obtenir_statistiques(self) -> Dict:
        """
        Retourne des statistiques sur les décisions de l'agent
        
        Returns:
            Dictionnaire avec les statistiques
        """
        if not self.historique_decisions:
            return {}
        
        actions_choisies = [action for _, action, _ in self.historique_decisions]
        utilites = [utilite for _, _, utilite in self.historique_decisions]
        
        return {
            'nombre_decisions': len(self.historique_decisions),
            'repartition_actions': {
                'Lent': actions_choisies.count(Vitesse.LENT),
                'Normal': actions_choisies.count(Vitesse.NORMAL),
                'Rapide': actions_choisies.count(Vitesse.RAPIDE)
            },
            'utilite_moyenne': sum(utilites) / len(utilites),
            'utilite_max': max(utilites),
            'utilite_min': min(utilites)
        }


class ParametresUtilite:
    """
    Représente les paramètres de la fonction d'utilité
    Peut être optimisé par un algorithme génétique
    """
    
    def __init__(self, poids_securite: float, poids_rapidite: float, poids_consommation: float):
        self.poids_securite = poids_securite
        self.poids_rapidite = poids_rapidite
        self.poids_consommation = poids_consommation
    
    def to_list(self) -> List[float]:
        """Convertit les paramètres en liste pour l'algorithme génétique"""
        return [self.poids_securite, self.poids_rapidite, self.poids_consommation]
    
    @classmethod
    def from_list(cls, params: List[float]) -> 'ParametresUtilite':
        """Crée un objet depuis une liste (pour l'algorithme génétique)"""
        return cls(params[0], params[1], params[2])
    
    def creer_fonction_utilite(self) -> FonctionUtilite:
        """Crée une fonction d'utilité avec ces paramètres"""
        return FonctionUtilite(
            poids_securite=self.poids_securite,
            poids_rapidite=self.poids_rapidite,
            poids_consommation=self.poids_consommation
        )
