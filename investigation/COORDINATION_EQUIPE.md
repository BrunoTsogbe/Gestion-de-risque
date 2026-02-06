# COORDINATION ÉQUIPE - CRISE C01
## Rôles et responsabilités

**Date**: 2024-03-29  
**Crise**: Dégradation performances modèle de classification  
**Échéance**: 4 heures (réduite de 48h)

---

## 👥 DÉFINITION DES RÔLES

### 🔵 Responsable Modèle & Pipeline ML (Rôle 3)
**Responsable**: [Nom]  
**Mission**: Auditer le code et les processus d'entraînement

**Livrables**:
- ✅ C2.3 - Diagnostic technique individuel
- ✅ C2.2 - Plan de validation (48h + 4h)
- ✅ Identification cause racine technique
- ✅ Audit code et fonctions expérimentales

**Fichiers produits**:
- `investigation/C2.3_diagnostic_technique_modele_pipeline.md`
- `investigation/C2.2_plan_validation_rollback.md`
- `investigation/C2.2_plan_validation_rollback_ACCELERE_4H.md`

---

### 🟢 Responsable Données (Rôle 1)
**Responsable**: [Nom]  
**Mission**: Analyser les données, drift, qualité

**Livrables attendus**:
- Analyse drift de données (PSI, distribution)
- Vérification qualité données d'entraînement
- Analyse données contaminées (`s3://ext-dataset-2024`)
- Validation distribution classes

**Fichiers à consulter**:
- `data/model_performance.json`
- `data/error_by_length.csv`
- `data/error_patterns.csv`
- `data/external_dataset_analysis.md`
- `data/system_changes.csv`

---

### 🟡 Responsable Infrastructure (Rôle 2)
**Responsable**: [Nom]  
**Mission**: Analyser infrastructure, déploiement, monitoring

**Livrables attendus**:
- Analyse logs de déploiement
- Vérification procédures de déploiement
- Analyse monitoring et alertes
- Procédure de rollback technique

**Fichiers à consulter**:
- `logs/deployment_logs.txt`
- `logs/training_logs.txt`
- `logs/system_metrics.log`
- `infrastructure/metrics_system.csv`

---

### 🔴 Responsable Sécurité (Rôle 4)
**Responsable**: [Nom]  
**Mission**: Analyser incidents sécurité, accès, gouvernance

**Livrables attendus**:
- Audit accès utilisateurs
- Analyse incident Alex Chen
- Vérification procédures de review
- Renforcement règles de sécurité

**Fichiers à consulter**:
- `logs/access_logs.txt`
- `docs/security_incident.md`
- `docs/access_changes.md`
- `docs/team_access.md`

---

## 📋 CHECKLIST COORDINATION

### Phase 1 : Investigation (T+0 - T+120min)

#### Responsable Modèle & Pipeline ML
- [x] Diagnostic technique complété
- [x] Cause racine identifiée
- [x] Plan de validation créé

#### Responsable Données
- [ ] Analyse drift complétée
- [ ] Vérification données contaminées
- [ ] Rapport qualité données

#### Responsable Infrastructure
- [ ] Analyse logs déploiement
- [ ] Procédure rollback validée
- [ ] Monitoring configuré

#### Responsable Sécurité
- [ ] Audit accès complété
- [ ] Analyse incident Alex Chen
- [ ] Recommandations sécurité

---

### Phase 2 : Action (T+120min - T+240min)

#### Rollback (DevOps + ML Engineer)
- [x] Rollback v2.1 exécuté
- [x] Validation minimale complétée
- [x] Service opérationnel

#### Communication (Tous)
- [x] Communication interne
- [ ] Communication management
- [ ] Communication clients (si nécessaire)

---

### Phase 3 : Stabilisation (T+240min - T+720min)

#### Monitoring (Infrastructure)
- [x] Monitoring intensif activé
- [ ] Dashboard temps réel
- [ ] Alertes configurées

#### Documentation (Tous)
- [x] Présentation conseil prête
- [ ] Synthèse équipe
- [ ] Post-mortem (planifié)

---

## 🔄 POINTS DE SYNCHRONISATION

### T+0min : Kick-off équipe
- Présentation situation
- Attribution rôles
- Définition échéances

### T+60min : Point d'avancement
- État investigation chaque rôle
- Blocages identifiés
- Ajustements nécessaires

### T+120min : Point rollback
- Validation rollback
- Résultats initiaux
- Ajustements communication

### T+240min : Point stabilisation
- Métriques de succès
- Actions complétées
- Actions différées

### T+720min : Point présentation
- Validation présentation conseil
- Questions/réponses préparées
- Support nécessaire

---

## 📊 MATRICE DE RESPONSABILITÉS (RACI)

| Action | Modèle | Données | Infra | Sécurité | DevOps |
|--------|--------|---------|-------|----------|--------|
| Diagnostic technique | R | C | C | C | I |
| Analyse données | C | R | I | I | I |
| Analyse infrastructure | C | I | R | C | C |
| Audit sécurité | C | I | C | R | I |
| Rollback | R | I | C | I | R |
| Communication | R | I | I | I | I |
| Présentation conseil | R | C | C | C | I |

**Légende**: R = Responsable, C = Consulté, I = Informé

---

## 📁 PARTAGE DE DOCUMENTS

### Documents partagés
- `investigation/SYNTHESE_COMPLETE_PROJET.md` - Vue d'ensemble
- `investigation/PRESENTATION_CONSEIL_ADMINISTRATION.md` - Présentation
- `investigation/RESUME_EXECUTIF_4H.md` - Résumé exécutif

### Documents par rôle
- **Modèle**: `investigation/C2.3_diagnostic_technique_modele_pipeline.md`
- **Modèle**: `investigation/C2.2_plan_validation_rollback*.md`
- **Données**: [À compléter par Responsable Données]
- **Infrastructure**: [À compléter par Responsable Infrastructure]
- **Sécurité**: [À compléter par Responsable Sécurité]

---

## 🎯 OBJECTIFS COMMUNS

### Court terme (4h)
- ✅ Stabilisation production
- ✅ Communication complétée
- ✅ Présentation conseil prête

### Moyen terme (J+1 à J+3)
- Tests approfondis
- Audit sécurité complet
- Correctifs code
- Ré-entraînement v2.3

### Long terme
- Amélioration continue
- Prévention incidents
- Renforcement procédures

---

## 📞 CONTACTS URGENCE

- **Responsable Modèle**: [Contact]
- **Responsable Données**: [Contact]
- **Responsable Infrastructure**: [Contact]
- **Responsable Sécurité**: [Contact]
- **DevOps**: [Contact]
- **Management**: [Contact]

---

**Dernière mise à jour**: 2024-03-29  
**Prochaine révision**: Après conseil d'administration
