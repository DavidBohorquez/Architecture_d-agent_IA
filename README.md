# Architecture d'Agent Basé sur l'Utilité - Voiture Intelligente

## 📋 Table des matières

1. [Vue d'ensemble](#vue-densemble)
2. [Questions d'architecture](#questions-darchitecture)
3. [Problématique d'apprentissage](#problématique-dapprentissage)
4. [Intégration avec l'algorithme génétique](#intégration-avec-lalgorithme-génétique)
5. [Structure du projet](#structure-du-projet)
6. [Installation et utilisation](#installation-et-utilisation)

---

## 🎯 Vue d'ensemble

Ce projet implémente un **agent basé sur l'utilité** pour une voiture intelligente qui choisit sa vitesse de manière optimale en fonction de trois critères :
- **Sécurité** : Minimiser les risques d'accident
- **Rapidité** : Minimiser le temps de trajet
- **Consommation** : Minimiser la consommation de carburant

### Cas d'usage

La voiture doit choisir entre trois vitesses :
- **Lent** : 50 km/h (sécuritaire, lent, économique)
- **Normal** : 80 km/h (équilibré)
- **Rapide** : 120 km/h (rapide, moins sécuritaire, consommateur)

L'agent prend en compte les conditions de route (sèche, mouillée, glacée, neige) et le niveau de trafic (faible, moyen, élevé).

---

## 🏗️ Questions d'architecture

### 1. Choix de l'architecture

#### Question : Parmi les architectures suivantes, laquelle choisiriez-vous et pourquoi ?

**Réponse : Agent basé sur l'utilité**

#### Justification détaillée

##### ❌ Agent réactif simple
**Pourquoi ne pas choisir cette architecture ?**
- Un agent réactif simple répond uniquement aux stimuli immédiats sans considérer les conséquences à long terme
- Il ne peut pas faire de compromis entre plusieurs objectifs (sécurité vs rapidité)
- Trop limité pour notre cas d'usage qui nécessite une évaluation multi-critères

##### ❌ Agent à buts
**Pourquoi ne pas choisir cette architecture ?**
- Un agent à buts fonctionne de manière binaire : le but est atteint ou non
- Il ne permet pas de quantifier les compromis entre objectifs
- Dans notre cas, nous avons besoin de nuancer les décisions (ex: un peu moins de sécurité pour gagner du temps)

##### ✅ Agent basé sur l'utilité
**Pourquoi cette architecture est la meilleure ?**

1. **Gestion des compromis** : Permet de quantifier et comparer différents objectifs (sécurité, rapidité, consommation)
2. **Flexibilité** : Les poids de la fonction d'utilité peuvent être ajustés selon les préférences
3. **Décision optimale** : Choisit toujours l'action maximisant l'utilité dans l'état actuel
4. **Simplicité** : Plus simple qu'un agent apprenant pour un environnement déterministe
5. **Interprétabilité** : Les décisions sont explicables via la fonction d'utilité

##### ❌ Agent apprenant (Q-learning, DQN, etc.)
**Pourquoi ne pas choisir cette architecture ?**
- Nécessite un temps d'apprentissage important avec de nombreuses interactions
- Complexité accrue pour un problème relativement simple
- Notre environnement est déterministe et les règles sont connues
- Un agent basé sur l'utilité est plus adapté quand les critères d'évaluation sont bien définis

#### Composants de l'architecture choisie

L'agent basé sur l'utilité se compose de 5 éléments principaux :

##### 1. **Modèle d'environnement** (`environment.py`)
- Représente l'état du monde (conditions de route, trafic, distance restante, etc.)
- Simule les effets des actions sur l'environnement
- Gère les changements dynamiques (conditions météo, trafic)

**Composants :**
- `EtatEnvironnement` : Structure de données représentant l'état actuel
- `Environnement` : Classe gérant la simulation de l'environnement

##### 2. **Fonction d'utilité** (`agent.py` - `FonctionUtilite`)
- Calcule l'utilité d'une action dans un état donné
- Formule : **U = α·sécurité + β·rapidité - γ·consommation**
  - α = poids sécurité (défaut: 0.5)
  - β = poids rapidité (défaut: 0.3)
  - γ = poids consommation (défaut: 0.2)

**Méthodes :**
- `calculer_utilite()` : Calcule l'utilité globale
- `_calculer_securite()` : Score de sécurité (0-1)
- `_calculer_rapidite()` : Score de rapidité (0-1)
- `_calculer_consommation()` : Score de consommation (0-1)

##### 3. **Mécanisme de décision** (`agent.py` - `AgentBaseUtilite.choisir_action()`)
- Évalue toutes les actions possibles
- Sélectionne l'action avec l'utilité maximale
- Utilise une recherche exhaustive (3 actions possibles)

##### 4. **Composant de perception** (`agent.py` - `AgentBaseUtilite.percevoir()`)
- Lit l'état actuel de l'environnement
- Simule les capteurs de la voiture (vitesse, conditions route, trafic)
- Retourne un `EtatEnvironnement`

##### 5. **Composant d'action** (`agent.py` - `AgentBaseUtilite.agir()`)
- Exécute l'action choisie (changement de vitesse)
- Met à jour l'environnement
- Retourne les résultats de l'action

#### Cycle de vie de l'agent

```
┌─────────────┐
│ Perception  │ → Lit l'état de l'environnement
└──────┬──────┘
       │
       ▼
┌─────────────┐
│  Décision   │ → Calcule l'utilité de chaque action
│             │ → Choisit l'action maximisant l'utilité
└──────┬──────┘
       │
       ▼
┌─────────────┐
│   Action    │ → Applique la vitesse choisie
└──────┬──────┘
       │
       ▼
   [Répéter]
```

---

## 🎓 Problématique d'apprentissage

### Formulation de la problématique

**Problématique principale :**

> **Comment optimiser les paramètres de la fonction d'utilité (poids α, β, γ) pour maximiser la performance globale de l'agent dans différentes conditions de route et de trafic, tout en respectant un compromis acceptable entre sécurité, rapidité et consommation ?**

### Problématiques spécifiques

#### 1. **Optimisation des poids de la fonction d'utilité**
- **Question** : Quels sont les poids optimaux (α, β, γ) qui maximisent l'utilité globale ?
- **Défi** : Les poids doivent être adaptés à différents contextes (route sèche vs glacée, trafic faible vs élevé)

#### 2. **Adaptation contextuelle**
- **Question** : Comment adapter les poids selon les conditions environnementales ?
- **Défi** : Un même ensemble de poids peut ne pas être optimal dans toutes les situations

#### 3. **Compromis multi-objectifs**
- **Question** : Comment équilibrer sécurité, rapidité et consommation selon les préférences de l'utilisateur ?
- **Défi** : Ces objectifs sont souvent contradictoires (plus rapide = moins sûr et plus consommateur)

#### 4. **Généralisation**
- **Question** : Comment trouver des poids qui fonctionnent bien dans une variété de scénarios ?
- **Défi** : Éviter le surapprentissage sur des conditions spécifiques

### Exemples de problématiques possibles

1. **Optimisation pour sécurité maximale** : Trouver les poids qui minimisent les risques d'accident
2. **Optimisation pour efficacité énergétique** : Trouver les poids qui minimisent la consommation
3. **Optimisation pour rapidité** : Trouver les poids qui minimisent le temps de trajet
4. **Optimisation équilibrée** : Trouver les poids qui offrent le meilleur compromis global

---

## 🧬 Intégration avec l'algorithme génétique

### Comment combiner l'agent IA avec l'algorithme génétique ?

#### Approche hybride

L'algorithme génétique optimise les **paramètres de la fonction d'utilité**, tandis que l'agent utilise ces paramètres pour prendre des décisions optimales.

```
┌─────────────────────────────────────────────────────────┐
│              ALGORITHME GÉNÉTIQUE                        │
│  (Optimise les poids α, β, γ de la fonction d'utilité)  │
└────────────────────┬────────────────────────────────────┘
                     │
                     ▼
         ┌───────────────────────┐
         │  Paramètres optimaux  │
         │  (α, β, γ)            │
         └───────────┬───────────┘
                     │
                     ▼
┌─────────────────────────────────────────────────────────┐
│              AGENT BASÉ SUR L'UTILITÉ                   │
│  (Utilise les paramètres pour prendre des décisions)   │
└────────────────────┬───────────────────────────────────┘
                     │
                     ▼
         ┌───────────────────────┐
         │  Performance          │
         │  (Score de fitness)   │
         └───────────┬───────────┘
                     │
                     ▼
         [Retour à l'algorithme génétique]
```

### Quels aspects de l'agent seraient optimisés génétiquement ?

#### Paramètres optimisés

1. **Poids de sécurité (α)** : Influence de la sécurité dans la décision
2. **Poids de rapidité (β)** : Influence de la rapidité dans la décision
3. **Poids de consommation (γ)** : Influence de la consommation dans la décision

#### Représentation génétique

Chaque individu (chromosome) est représenté par un vecteur de 3 valeurs :

```python
Chromosome = [α, β, γ]
Exemple: [0.5, 0.3, 0.2]
```

#### Fonction de fitness

La fonction `evaluer_parametres()` dans `genetic_integration.py` :

1. **Crée un agent** avec les paramètres à évaluer
2. **Simule plusieurs cycles** de décision
3. **Calcule un score** basé sur :
   - Moyenne des utilités obtenues
   - Bonus si le trajet est terminé rapidement
   - Pénalité si le trajet n'est pas terminé

```python
Score = moyenne(utilités) + bonus_temps
```

### Schéma d'interaction entre les deux approches

```
┌─────────────────────────────────────────────────────────────────┐
│                    ALGORITHME GÉNÉTIQUE                         │
│                                                                  │
│  1. Initialisation                                              │
│     └─> Population de N individus (poids aléatoires)            │
│                                                                  │
│  2. Évaluation (pour chaque individu)                           │
│     ├─> Créer agent avec paramètres                            │
│     ├─> Simuler trajet                                          │
│     └─> Calculer score de fitness                               │
│                                                                  │
│  3. Sélection                                                   │
│     └─> Garder les meilleurs individus                          │
│                                                                  │
│  4. Croisement (Crossover)                                       │
│     └─> Créer nouveaux individus à partir des parents           │
│                                                                  │
│  5. Mutation                                                    │
│     └─> Modifier légèrement certains paramètres                 │
│                                                                  │
│  6. Répéter jusqu'à convergence                                 │
└─────────────────────────────────────────────────────────────────┘
                            │
                            │ Paramètres optimaux
                            ▼
┌─────────────────────────────────────────────────────────────────┐
│                    AGENT BASÉ SUR L'UTILITÉ                     │
│                                                                  │
│  Pour chaque cycle :                                             │
│                                                                  │
│  1. Perception                                                  │
│     └─> Lire état environnement                                 │
│                                                                  │
│  2. Décision                                                    │
│     ├─> Calculer utilité pour chaque action                      │
│     └─> Choisir action maximisant l'utilité                     │
│                                                                  │
│  3. Action                                                      │
│     └─> Appliquer vitesse choisie                               │
│                                                                  │
│  4. Retour feedback                                             │
│     └─> Utilité obtenue → Score de fitness                      │
└─────────────────────────────────────────────────────────────────┘
```

### Comment gérer le compromis temps d'apprentissage/performance ?

#### Stratégies proposées

##### 1. **Réduction du nombre de cycles d'évaluation**

**Problème** : Évaluer chaque individu avec 100 cycles est long.

**Solution** :
- Utiliser un nombre réduit de cycles (10-20) pour une évaluation rapide
- Augmenter le nombre de cycles uniquement pour les meilleurs individus
- Utiliser une évaluation progressive : d'abord 5 cycles, puis 10 pour les meilleurs, puis 20 pour le top 10%

```python
def evaluer_parametres(parametres, nb_cycles=10):
    # Évaluation rapide avec peu de cycles
    ...
```

##### 2. **Parallélisation**

**Solution** :
- Évaluer plusieurs individus en parallèle
- Utiliser le multiprocessing Python pour distribuer les évaluations

##### 3. **Échantillonnage intelligent**

**Solution** :
- Ne pas tester toutes les combinaisons de conditions
- Utiliser un échantillon représentatif (ex: 3 conditions de route × 3 niveaux de trafic = 9 scénarios)

##### 4. **Arrêt anticipé (Early stopping)**

**Solution** :
- Arrêter l'évaluation si le score est clairement mauvais
- Arrêter l'algorithme génétique si la convergence est atteinte (pas d'amélioration depuis X générations)

##### 5. **Cache des évaluations**

**Solution** :
- Mémoriser les scores déjà calculés pour éviter de réévaluer les mêmes paramètres

##### 6. **Réduction de la population**

**Solution** :
- Commencer avec une petite population (20-30 individus)
- Augmenter progressivement si nécessaire

#### Compromis recommandé

| Aspect | Configuration rapide | Configuration optimale |
|--------|---------------------|------------------------|
| **Cycles d'évaluation** | 5-10 cycles | 20-50 cycles |
| **Taille population** | 20 individus | 50-100 individus |
| **Nombre de générations** | 10-20 | 50-100 |
| **Temps estimé** | 1-5 minutes | 30-60 minutes |
| **Qualité solution** | Bonne | Optimale |

#### Exemple de configuration équilibrée

```python
# Configuration équilibrée (compromis temps/performance)
POPULATION_SIZE = 30
MAX_GENERATIONS = 30
EVALUATION_CYCLES = 15
MUTATION_RATE = 0.1
CROSSOVER_RATE = 0.7
```

---

## 📁 Structure du projet

```
Architecture_d-agent_IA/
│
├── enums.py                 # Énumérations (Vitesse, ConditionRoute, Trafic)
├── environment.py           # Modèle d'environnement (Environnement, EtatEnvironnement)
├── agent.py                 # Agent et fonction d'utilité
│   ├── FonctionUtilite      # Calcule l'utilité des actions
│   ├── AgentBaseUtilite     # Agent principal
│   └── ParametresUtilite    # Paramètres optimisables
├── genetic_integration.py   # Fonction d'évaluation pour algorithme génétique
├── main.py                  # Exemple d'utilisation
└── README.md                # Documentation complète
```

### Description des modules

#### `enums.py`
Définit les types énumérés utilisés dans tout le projet :
- `Vitesse` : Actions possibles (LENT, NORMAL, RAPIDE)
- `ConditionRoute` : État de la route (SECHE, MOUILLEE, GLACE, NEIGE)
- `Trafic` : Niveau de trafic (FAIBLE, MOYEN, ELEVE)

#### `environment.py`
Gère la simulation de l'environnement :
- `EtatEnvironnement` : Structure représentant l'état actuel
- `Environnement` : Classe principale simulant l'environnement et les effets des actions

#### `agent.py`
Contient la logique de l'agent :
- `FonctionUtilite` : Calcule l'utilité selon la formule U = α·sécurité + β·rapidité - γ·consommation
- `AgentBaseUtilite` : Agent avec perception, décision et action
- `ParametresUtilite` : Encapsule les paramètres optimisables

#### `genetic_integration.py`
Fournit la fonction de fitness pour l'algorithme génétique :
- `evaluer_parametres()` : Évalue la performance d'un ensemble de paramètres

#### `main.py`
Démonstration complète avec :
- Simulation de trajet
- Statistiques de performance
- Comparaison de différents paramètres

---

## 🚀 Installation et utilisation

### Prérequis

- Python 3.7 ou supérieur
- Aucune dépendance externe (bibliothèque standard uniquement)

### Installation

```bash
# Cloner ou télécharger le projet
cd Architecture_d-agent_IA
```

### Utilisation de base

```bash
# Exécuter la démonstration
python main.py
```

### Utilisation programmatique

```python
from enums import ConditionRoute, Trafic
from environment import Environnement
from agent import AgentBaseUtilite

# Créer l'environnement
env = Environnement(
    condition_route=ConditionRoute.SECHE,
    trafic=Trafic.MOYEN,
    distance_totale=50.0
)

# Créer l'agent
agent = AgentBaseUtilite()

# Exécuter un cycle
cycle = agent.cycle_agent(env)
print(f"Action choisie: {cycle['action'].value}")
print(f"Utilité: {cycle['utilite']}")
```

### Personnalisation des poids

```python
from agent import AgentBaseUtilite, FonctionUtilite

# Créer une fonction d'utilité personnalisée
fonction_utilite = FonctionUtilite(
    poids_securite=0.7,    # Privilégier la sécurité
    poids_rapidite=0.2,
    poids_consommation=0.1
)

# Créer l'agent avec cette fonction
agent = AgentBaseUtilite(fonction_utilite)
```

### Intégration avec algorithme génétique

```python
from genetic_integration import evaluer_parametres
from agent import ParametresUtilite

# Tester un ensemble de paramètres
params = ParametresUtilite(0.5, 0.3, 0.2)
score = evaluer_parametres(params, nb_cycles=10)
print(f"Score: {score}")
```

---

## 📊 Exemple de résultats

### Simulation type

```
Cycle 1:
  État : Route: Sèche, Trafic: Moyen, Distance: 50.00km, Vitesse: 0.0km/h
  Action choisie : Normal
  Utilité : 0.450
  Distance restante : 43.40 km
  Temps écoulé : 0.10 h

Cycle 2:
  État : Route: Sèche, Trafic: Moyen, Distance: 43.40km, Vitesse: 68.0km/h
  Action choisie : Normal
  Utilité : 0.450
  ...
```

### Statistiques

```
Nombre de décisions : 15
Répartition des actions :
  - Lent : 2 fois
  - Normal : 10 fois
  - Rapide : 3 fois
Utilité moyenne : 0.445
Utilité max : 0.520
Utilité min : 0.320
```

---

## 🔬 Améliorations futures

1. **Algorithme génétique complet** : Implémenter l'algorithme génétique complet (sélection, croisement, mutation)
2. **Apprentissage adaptatif** : Adapter les poids selon les conditions en temps réel
3. **Apprentissage par renforcement** : Intégrer Q-learning pour améliorer les décisions
4. **Interface graphique** : Visualiser les décisions de l'agent
5. **Données réelles** : Utiliser des données réelles de routes et de trafic

---

## 📝 Licence

Ce projet est fourni à des fins éducatives.

---

## 👤 Auteur

Projet réalisé dans le cadre du cours d'Architecture d'agent IA - Ynov M1

