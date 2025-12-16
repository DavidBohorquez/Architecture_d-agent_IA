# Architecture d'Agent Basé sur l'Utilité - Voiture Intelligente

## 📋 Table des matières

1. [Questions d'architecture](#1-questions-darchitecture)
2. [Problématique d'apprentissage](#2-problématique-dapprentissage)
3. [Intégration avec l'algorithme génétique](#3-intégration-avec-lalgorithme-génétique)
4. [Résumé](#résumé)

---

## 1. Questions d'architecture

### 1.1 Choix de l'architecture

#### Question : Parmi les architectures suivantes, laquelle choisiriez-vous et pourquoi ?

**Réponse : Agent basé sur l'utilité**

#### 1.1.1 Justification du choix

**✅ Agent basé sur l'utilité - Pourquoi cette architecture est la meilleure :**

1. **Gestion des compromis** : Permet de quantifier et comparer différents objectifs (sécurité, rapidité, consommation) via une fonction d'utilité
2. **Flexibilité** : Les poids de la fonction d'utilité peuvent être ajustés selon les préférences
3. **Décision optimale** : Choisit toujours l'action maximisant l'utilité dans l'état actuel
4. **Simplicité** : Plus simple qu'un agent apprenant pour un environnement déterministe où les règles sont connues
5. **Interprétabilité** : Les décisions sont explicables via la fonction d'utilité

### 1.2 Décrivez les composants de votre architecture choisie

L'agent basé sur l'utilité se compose de **5 composants principaux** :

#### 1.2.1 Modèle d'environnement (`environment.py`)

- **Rôle** : Représente l'état du monde (conditions de route, trafic, distance restante, vitesse actuelle, temps écoulé)
- **Composants** :
  - `EtatEnvironnement` : Structure de données représentant l'état actuel
  - `Environnement` : Classe gérant la simulation de l'environnement et les effets des actions

#### 1.2.2 Fonction d'utilité (`agent.py` - `FonctionUtilite`)

- **Rôle** : Calcule l'utilité d'une action dans un état donné
- **Formule** : **U = α·sécurité + β·rapidité - γ·consommation**
  - α = poids sécurité (défaut: 0.5)
  - β = poids rapidité (défaut: 0.3)
  - γ = poids consommation (défaut: 0.2)
- **Méthodes** :
  - `calculer_utilite()` : Calcule l'utilité globale d'une action
  - `_calculer_securite()` : Score de sécurité (0-1) selon vitesse et conditions
  - `_calculer_rapidite()` : Score de rapidité (0-1) selon vitesse
  - `_calculer_consommation()` : Score de consommation (0-1) selon vitesse et conditions

#### 1.2.3 Mécanisme de décision (`agent.py` - `AgentBaseUtilite.choisir_action()`)

- **Rôle** : Choisit l'action optimale
- **Processus** :
  1. Évalue toutes les actions possibles (Lent, Normal, Rapide)
  2. Calcule l'utilité de chaque action via la fonction d'utilité
  3. Sélectionne l'action avec l'utilité maximale

#### 1.2.4 Composant de perception (`agent.py` - `AgentBaseUtilite.percevoir()`)

- **Rôle** : Lit l'état actuel de l'environnement
- **Simule** : Les capteurs de la voiture (vitesse actuelle, conditions de route, niveau de trafic)
- **Retourne** : Un objet `EtatEnvironnement`

#### 1.2.5 Composant d'action (`agent.py` - `AgentBaseUtilite.agir()`)

- **Rôle** : Exécute l'action choisie
- **Processus** :
  1. Applique la vitesse choisie à l'environnement
  2. Met à jour l'état de l'environnement (distance restante, temps écoulé, etc.)
  3. Retourne les résultats de l'action

#### 1.2.6 Cycle de vie de l'agent

```
Perception → Décision → Action → [Répéter]
     ↓          ↓         ↓
  Lit état   Calcule    Applique
  actuel    utilité    vitesse
```

---

## 2. Problématique d'apprentissage

### 2.1 Formulation de la problématique

**Problématique principale :**

> **Comment optimiser les paramètres de la fonction d'utilité (poids α, β, γ) pour maximiser la performance globale de l'agent dans différentes conditions de route et de trafic, tout en respectant un compromis acceptable entre sécurité, rapidité et consommation ?**

### 2.2 Cas d'usage : Voiture intelligente (choix de vitesse)

**Contexte** : La voiture doit choisir sa vitesse selon trois critères :
- **Sécurité** : Minimiser les risques d'accident
- **Rapidité** : Minimiser le temps de trajet
- **Consommation** : Minimiser la consommation de carburant

**Actions possibles** :
- **Lent** (50 km/h) : Sécuritaire, lent, économique
- **Normal** (80 km/h) : Équilibré
- **Rapide** (120 km/h) : Rapide, moins sécuritaire, consommateur

**Contraintes environnementales** :
- Conditions de route : sèche, mouillée, glacée, neige
- Niveau de trafic : faible, moyen, élevé

### 2.3 En quoi cette problématique est intéressante/challengante ?

#### 2.3.1 Compromis multi-objectifs

- Les objectifs sont **contradictoires** : plus rapide = moins sûr et plus consommateur
- Il n'existe pas de solution "parfaite", seulement des compromis
- Les poids optimaux dépendent des préférences de l'utilisateur

#### 2.3.2 Adaptation contextuelle

- Un même ensemble de poids peut ne pas être optimal dans toutes les situations
- Route glacée : privilégier sécurité
- Route sèche avec trafic faible : privilégier rapidité
- Trafic élevé : privilégier consommation (éviter arrêts/démarrages)

#### 2.3.3 Optimisation complexe

- Espace de recherche à 3 dimensions (α, β, γ)
- Les poids doivent être cohérents (ex: α + β + γ ≈ 1)
- Évaluation coûteuse : nécessite de simuler plusieurs cycles pour chaque configuration

#### 2.3.4 Généralisation

- Trouver des poids qui fonctionnent bien dans une variété de scénarios
- Éviter le surapprentissage sur des conditions spécifiques
- Équilibrer performance moyenne et robustesse

---

## 3. Intégration avec l'algorithme génétique

### 3.1 Comment combineriez-vous l'agent IA avec l'algorithme génétique ?

#### 3.1.1 Approche hybride

L'algorithme génétique **optimise les paramètres** de la fonction d'utilité (poids α, β, γ), tandis que l'agent **utilise ces paramètres** pour prendre des décisions optimales.

**Flux d'interaction** :
```
Algorithme génétique → Paramètres optimaux (α, β, γ) → Agent → Performance → Retour à l'algorithme
```

### 3.2 Quels aspects de l'agent seraient optimisés génétiquement ?

#### 3.2.1 Paramètres optimisés

1. **Poids de sécurité (α)** : Influence de la sécurité dans la décision
2. **Poids de rapidité (β)** : Influence de la rapidité dans la décision
3. **Poids de consommation (γ)** : Influence de la consommation dans la décision

#### 3.2.2 Représentation génétique

Chaque individu (chromosome) est représenté par un vecteur de 3 valeurs :
```python
Chromosome = [α, β, γ]
Exemple: [0.5, 0.3, 0.2]
```

#### 3.2.3 Fonction de fitness

La fonction `evaluer_parametres()` dans `genetic_integration.py` :

1. **Crée un agent** avec les paramètres à évaluer
2. **Simule plusieurs cycles** de décision (défaut: 10 cycles)
3. **Calcule un score** basé sur :
   - Moyenne des utilités obtenues
   - Bonus si le trajet est terminé rapidement
   - Pénalité si le trajet n'est pas terminé

**Formule** : `Score = moyenne(utilités) + bonus_temps`

### 3.3 Schéma d'interaction entre les deux approches

```
┌────────────────────────────────────────────────────────────┐
│              ALGORITHME GÉNÉTIQUE                          │
│                                                            │
│  1. Initialisation                                         │
│     └─> Population de N individus (poids aléatoires)       │
│                                                            │
│  2. Évaluation (pour chaque individu)                      │ 
│     ├─> Créer agent avec paramètres [α, β, γ]              │
│     ├─> Simuler trajet (plusieurs cycles)                  │
│     └─> Calculer score de fitness                          │
│                                                            │
│  3. Sélection                                              │
│     └─> Garder les meilleurs individus                     │
│                                                            │
│  4. Croisement (Crossover)                                 │
│     └─> Créer nouveaux individus à partir des parents        │
│                                                            │
│  5. Mutation                                               │
│     └─> Modifier légèrement certains paramètres            │
│                                                            │
│  6. Répéter jusqu'à convergence                            │
│                                                            │
└─────────────────────────┬──────────────────────────────────┘
                          │
                          │ Paramètres optimaux [α, β, γ]
                          ▼
┌─────────────────────────────────────────────────────────────┐
│              AGENT BASÉ SUR L'UTILITÉ                       │
│                                                             │
│  Pour chaque cycle :                                        │
│                                                             │
│  1. Perception                                              │
│     └─> Lire état environnement (route, trafic, distance)   │
│                                                             │
│  2. Décision                                                │
│     ├─> Calculer utilité pour chaque action (Lent/Normal/   │
│     │   Rapide) avec U = α·sécurité + β·rapidité - γ·      │ 
│     │   consommation                                        │
│     └─> Choisir action maximisant l'utilité                 │
│                                                             │
│  3. Action                                                  │
│     └─> Appliquer vitesse choisie                           │
│                                                             │
│  4. Retour feedback                                         │
│     └─> Utilité obtenue → Score de fitness                  │
└─────────────────────────────────────────────────────────────┘
```

### 3.4 Comment géreriez-vous le compromis temps d'apprentissage/performance ?

#### 3.4.1 Stratégies proposées

**1. Réduction du nombre de cycles d'évaluation**
- Utiliser un nombre réduit de cycles (10-20) pour une évaluation rapide
- Augmenter le nombre de cycles uniquement pour les meilleurs individus
- Évaluation progressive : 5 cycles → 10 pour les meilleurs → 20 pour le top 10%

**2. Parallélisation**
- Évaluer plusieurs individus en parallèle
- Utiliser le multiprocessing Python pour distribuer les évaluations

**3. Échantillonnage intelligent**
- Ne pas tester toutes les combinaisons de conditions
- Utiliser un échantillon représentatif (ex: 3 conditions × 3 trafics = 9 scénarios)

**4. Arrêt anticipé (Early stopping)**
- Arrêter l'évaluation si le score est clairement mauvais
- Arrêter l'algorithme si convergence atteinte (pas d'amélioration depuis X générations)

**5. Cache des évaluations**
- Mémoriser les scores déjà calculés pour éviter de réévaluer les mêmes paramètres

**6. Réduction de la population**
- Commencer avec une petite population (20-30 individus)
- Augmenter progressivement si nécessaire

#### 3.4.2 Compromis recommandé

| Aspect | Configuration rapide | Configuration optimale |
|--------|---------------------|------------------------|
| **Cycles d'évaluation** | 5-10 cycles | 20-50 cycles |
| **Taille population** | 20 individus | 50-100 individus |
| **Nombre de générations** | 10-20 | 50-100 |
| **Temps estimé** | 1-5 minutes | 30-60 minutes |
| **Qualité solution** | Bonne | Optimale |

**Configuration équilibrée recommandée** :
- Population : 30 individus
- Générations : 30
- Cycles d'évaluation : 15
- Temps estimé : 5-10 minutes
- Qualité : Très bonne

---

## 📝 Résumé

### Choix d'architecture : Agent basé sur l'utilité

**Justification** : Permet de gérer les compromis entre sécurité, rapidité et consommation via une fonction d'utilité quantifiable. Plus flexible qu'un agent à buts, plus adapté qu'un agent réactif, plus simple qu'un agent apprenant pour un environnement déterministe.

**Composants** :
1. Modèle d'environnement (état du monde)
2. Fonction d'utilité (U = α·sécurité + β·rapidité - γ·consommation)
3. Mécanisme de décision (maximisation de l'utilité)
4. Composant de perception (lecture de l'état)
5. Composant d'action (exécution de la vitesse)

### Problématique d'apprentissage

**Problématique** : Optimiser les paramètres (α, β, γ) de la fonction d'utilité pour maximiser la performance dans différentes conditions, tout en respectant un compromis acceptable entre sécurité, rapidité et consommation.

**Intérêt/Challenge** :
- Compromis multi-objectifs contradictoires
- Adaptation contextuelle nécessaire
- Optimisation complexe dans un espace à 3 dimensions
- Besoin de généralisation sur plusieurs scénarios

### Intégration avec algorithme génétique

**Combinaison** : L'algorithme génétique optimise les poids (α, β, γ), l'agent utilise ces poids pour prendre des décisions.

**Aspects optimisés** : Les trois poids de la fonction d'utilité (sécurité, rapidité, consommation).

**Schéma d'interaction** : Algorithme génétique génère des paramètres → Agent évalue → Retourne performance → Algorithme améliore → Répète.

**Compromis temps/performance** : Utiliser 15 cycles d'évaluation, population de 30 individus, 30 générations pour un bon équilibre (5-10 minutes, qualité très bonne).

---

## 📁 Structure du projet

```
Architecture_d-agent_IA/
├── enums.py                 # Énumérations (Vitesse, ConditionRoute, Trafic)
├── environment.py           # Modèle d'environnement
├── agent.py                 # Agent et fonction d'utilité
├── genetic_integration.py   # Fonction d'évaluation pour algorithme génétique
├── main.py                  # Exemple d'utilisation
└── README.md                # Documentation
```

---

## 👤 Auteur

Projet réalisé dans le cadre du cours Algo et dev dans la data - Ynov M1
