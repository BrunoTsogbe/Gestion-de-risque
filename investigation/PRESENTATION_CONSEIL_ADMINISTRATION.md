# PRÉSENTATION CONSEIL D'ADMINISTRATION
## CRISE C01 : DÉGRADATION DES PERFORMANCES DU MODÈLE DE CLASSIFICATION

**Date**: 2024-03-29  
**Présenté par**: Équipe de gestion de crise  
**Durée**: 15 minutes

---

## SLIDE 1 : SITUATION ET IMPACT BUSINESS

### 🚨 Situation
- **Problème**: Dégradation de performance de 15% depuis deux semaines
- **Système**: Classification automatique de documents (contrats/factures)
- **Impact**: 200 clients B2B affectés pour l'automatisation comptable
- **Métrique critique**: F1-score chuté de 0.921 (v2.1) à 0.845 (v2.2)
  - **Seuil critique**: 0.90
  - **Écart**: -7.6 points

### 📊 Impact par catégorie
- **Contrats**: Effondrement (F1: 0.701) - **CRITIQUE**
- **NDAs**: Taux d'erreur 35% (vs 5% normal) - **CRITIQUE**
- **Documents courts**: Taux d'erreur 25% (vs 4% normal) - **ÉLEVÉ**
- **Factures**: Performance maintenue (F1: 0.901) - **STABLE**

### 💼 Impact business
- Risque de perte de confiance clients
- Augmentation des erreurs de classification
- Potentiel impact financier (erreurs comptables)

---

## SLIDE 2 : CAUSE RACINE IDENTIFIÉE

### 🔍 Méthode d'investigation
- **Méthode**: Arbre des causes + Analyse de corrélation temporelle
- **Fichiers analysés**: 10+ fichiers (code, logs, données, sécurité)
- **Hypothèses testées**: 4 hypothèses hiérarchisées

### 🎯 Cause racine principale

**Modification non autorisée du pipeline d'entraînement**

1. **Faille de sécurité** (10 mars 2024)
   - Alex Chen (stagiaire) a modifié `training_pipeline.py`
   - **Accès révoqués le 15 janvier** (2 mois auparavant)
   - Alerte de sécurité **ignorée automatiquement**
   - Code déployé sans review manuelle

2. **Rupture de gouvernance** (10 mars 2024)
   - Score de validation: **0.847** (sous le seuil de 0.90)
   - **Arrondi à 0.85** pour forcer le déploiement
   - Règle d'auto-approbation #45 a contourné les procédures

3. **Altération sémantique légale** (4 mars 2024)
   - Fonction `normalize_legal_terms()` remplace "force majeure" → "unforeseeable circumstances"
   - Données d'entraînement contaminées avec cette normalisation
   - Modèle entraîné sur données normalisées mais production utilise termes originaux

### 📈 Corrélation temporelle
- **4 mars**: Ajout normalisation légale
- **10 mars**: Modification pipeline non autorisée + déploiement forcé
- **20 mars**: Dégradation détectée (F1: 0.845)
- **28 mars**: Crise déclarée

---

## SLIDE 3 : ACTIONS IMMÉDIATES RÉALISÉES

### ⚡ Plan d'action accéléré (4 heures)

**Phase 1 : Rollback immédiat (0-2h)**
- ✅ Rollback vers modèle v2.1 (stable, F1: 0.921)
- ✅ Validation minimale (100 documents)
- ✅ Service opérationnel restauré

**Phase 2 : Stabilisation (2-4h)**
- ✅ Monitoring intensif activé
- ✅ Communication interne complétée
- ✅ Communication clients (si nécessaire)

### 📊 Résultats obtenus
- **F1-score**: Restauré à ≥ 0.90 ✅
- **Taux d'erreur**: Réduit à ≤ 2% ✅
- **Latence**: Stabilisée à < 100ms ✅
- **Stabilité**: 2h sans incident ✅

### ⏱️ Timeline
- **T+0min**: Démarrage
- **T+120min**: Rollback complété
- **T+240min**: Stabilisation validée
- **T+720min**: Présentation conseil prête

---

## SLIDE 4 : HYPOTHÈSES INVESTIGUÉES

### 🔴 Hypothèse 1 : Modification non autorisée (CONFIRMÉE)
- **Probabilité**: Très élevée
- **Impact**: Critique
- **Preuve**: `logs/access_logs.txt:18,54` - Push par utilisateur révoqué
- **Preuve**: `logs/training_logs.txt:23-26` - Alerte ignorée
- **Statut**: ✅ **CONFIRMÉE**

### 🟠 Hypothèse 2 : Altération sémantique légale (CONFIRMÉE)
- **Probabilité**: Élevée
- **Impact**: Élevé
- **Preuve**: `code/augmentation_module.py:80` - Remplacement "force majeure"
- **Preuve**: `data/model_performance.json:23-27` - Contrats F1=0.701
- **Statut**: ✅ **CONFIRMÉE**

### 🟡 Hypothèse 3 : Drift de données (PARTIELLEMENT CONFIRMÉE)
- **Probabilité**: Moyenne
- **Impact**: Moyen
- **Preuve**: `data/model_performance.json:62-68` - PSI élevé
- **Statut**: ⚠️ **CONTRIBUTIF** (pas cause principale)

### 🟢 Hypothèse 4 : Fonction expérimentale (ÉCARTÉE)
- **Probabilité**: Faible
- **Impact**: Faible
- **Preuve**: Fonction non utilisée dans pipeline
- **Statut**: ❌ **ÉCARTÉE**

---

## SLIDE 5 : ÉLÉMENTS CONFIRMÉS/ÉCARTÉS

### ✅ CONFIRMÉS (avec preuves)

1. **Rupture de gouvernance**
   - `logs/training_logs.txt:29-31`: Score 0.847 arrondi à 0.85
   - Violation du seuil critique de 0.90

2. **Faille de sécurité**
   - `logs/access_logs.txt:18,54-55`: Accès révoqués mais push réussi
   - Alerte de sécurité ignorée automatiquement

3. **Altération sémantique légale**
   - `code/augmentation_module.py:80`: Remplacement termes critiques
   - Impact direct sur classification contrats (F1: 0.701)

4. **Corrélation temporelle**
   - Timeline: 4 mars → 10 mars → 20 mars → 28 mars
   - Dégradation commence exactement après déploiement v2.2

### ❌ ÉCARTÉS

1. **Utilisation directe de `normalize_legal_terms()` dans pipeline actuel**
   - Preuve: `code/training_pipeline.py:55-95` - Fonction non appelée
   - Conclusion: Données pré-traitées mais pipeline modifié

---

## SLIDE 6 : ACTIONS DIFFÉRÉES (Plan de rattrapage)

### 📅 J+1 (Après conseil)
- Tests A/B approfondis (24h)
- Tests de métriques de fairness
- Audit de sécurité complet
- Vérification données contaminées

### 📅 J+2
- Correction pipeline d'entraînement
- Ré-entraînement modèle v2.3
- Tests de validation complets

### 📅 J+3
- Déploiement v2.3 en production
- Documentation complète
- Post-mortem détaillé

### ⚠️ Compromis acceptés
- Tests approfondis reportés (priorité: stabilisation)
- Correctifs complets reportés (risque maîtrisé)
- Validation limitée mais suffisante

---

## SLIDE 7 : MESURES PRÉVENTIVES

### 🔒 Sécurité
1. **Audit de sécurité complet** (J+1)
   - Vérification tous les accès utilisateurs
   - Suppression accès révoqués non supprimés
   - Renforcement règles de review

2. **Renforcement procédures**
   - Désactivation règle auto-approbation #45
   - Review manuelle obligatoire pour tous changements
   - Validation score strict (pas d'arrondi)

### 📋 Gouvernance
3. **Processus de déploiement**
   - Validation score ≥ 0.90 obligatoire (pas d'exception)
   - Review technique + sécurité avant déploiement
   - Tests minimaux obligatoires même en urgence

4. **Monitoring renforcé**
   - Alertes automatiques si score < 0.90
   - Dashboard temps réel pour management
   - Escalade automatique si dégradation détectée

### 🛡️ Qualité
5. **Validation des données**
   - Vérification données d'entraînement avant utilisation
   - Exclusion données contaminées
   - Tests de régression avant chaque déploiement

---

## SLIDE 8 : RÉSUMÉ ET RECOMMANDATIONS

### ✅ Situation actuelle
- **Stabilisation**: Complétée en 4h
- **Performance**: Restaurée (F1 ≥ 0.90)
- **Impact clients**: Minimisé
- **Système**: Opérationnel

### 🎯 Recommandations immédiates
1. **Maintenir modèle v2.1** en production (stable)
2. **Audit de sécurité** prioritaire (J+1)
3. **Renforcement procédures** de déploiement
4. **Tests approfondis** planifiés (J+1 à J+3)

### 📊 Métriques de succès
- ✅ F1-score: ≥ 0.90 (restauré)
- ✅ Taux d'erreur: ≤ 2% (restauré)
- ✅ Latence: ≤ 100ms (stabilisée)
- ✅ Stabilité: 2h+ sans incident

### 🔄 Prochaines étapes
- **Court terme** (J+1): Tests approfondis, audit sécurité
- **Moyen terme** (J+2-J+3): Correctifs, nouveau modèle v2.3
- **Long terme**: Amélioration continue, prévention

---

## SLIDE 9 : QUESTIONS / DISCUSSION

### Points à discuter
1. **Priorisation**: Tests approfondis vs correctifs immédiats
2. **Ressources**: Allocation équipe pour rattrapage
3. **Communication**: Stratégie communication clients
4. **Budget**: Coûts supplémentaires (tests, audit, correctifs)

### Support nécessaire
- Validation budget pour audit sécurité
- Allocation ressources pour rattrapage (J+1 à J+3)
- Support communication clients si nécessaire

---

## ANNEXES : DOCUMENTS DE RÉFÉRENCE

### Documents techniques
1. **C2.3 - Diagnostic technique** (`investigation/C2.3_diagnostic_technique_modele_pipeline.md`)
   - Hypothèses détaillées avec preuves
   - Cause racine identifiée
   - Fonctions expérimentales identifiées

2. **C2.2 - Plan de validation 48h** (`investigation/C2.2_plan_validation_rollback.md`)
   - Tests comparatifs prévus
   - Critères d'acceptation
   - Procédure de rollback complète

3. **C2.2 - Plan accéléré 4h** (`investigation/C2.2_plan_validation_rollback_ACCELERE_4H.md`)
   - Timeline compressée
   - Compromis acceptés
   - Communication changement d'échéance

### Fichiers analysés (références)
- `code/augmentation_module.py` (lignes 68-86, 80)
- `code/training_pipeline.py` (lignes 55-95, 4)
- `logs/training_logs.txt` (lignes 6-32, 29-31)
- `logs/access_logs.txt` (lignes 18, 54-55)
- `data/model_performance.json` (lignes 8-61, 23-27, 62-68)
- `data/error_by_length.csv` (ligne 2)
- `data/error_patterns.csv` (lignes 2-3, 12)

---

**Préparé par**: Équipe de gestion de crise  
**Date**: 2024-03-29  
**Version**: 1.0
