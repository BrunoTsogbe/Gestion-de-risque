# Team Access Management

## Current Team Structure

### Data Science Team
1. **Jean Martin** (Lead Data Scientist)
   - Employee ID: DS001
   - Start Date: 2022-03-15
   - Access Level: L3
   - Permissions:
     - S3: prod-documents (R/W)
     - GitHub: ml-pipeline (Maintainer)
     - AWS: training-* instances (SSH)
     - Monitoring: Full access

2. **Marie Dubois** (Senior Data Scientist)
   - Employee ID: DS002
   - Start Date: 2023-01-10
   - Access Level: L2
   - Permissions:
     - S3: prod-documents (R/W)
     - GitHub: ml-pipeline (Write)
     - Monitoring: View-only
     - JupyterHub: Full access

3. **Thomas Leroy** (Junior Data Scientist)
   - Employee ID: DS003
   - Start Date: 2023-08-22
   - Access Level: L1
   - Permissions:
     - S3: prod-documents (Read)
     - GitHub: ml-pipeline (Write)
     - Development environment only

4. **Chloé Bernard** (Data Scientist)
   - Employee ID: DS004
   - Start Date: 2023-11-05
   - Access Level: L1
    - Permissions:
      - S3: prod-documents (Read)
      - GitHub: ml-pipeline (Read)
      - JupyterHub: Standard environment

5. Marko Petrovic (ML Research Intern)
   - **Employee ID**: INT2024-01
   - **Start Date**: 2024-02-15
   - **End Date**: 2024-08-15
   - **Access Level**: L0 (avec exceptions de recherche)
   - **Permissions**:
     - S3: prod-documents (Read-only) - pour analyse statistique
     - S3: ext-dataset-2024/research/ (R/W) - projet de recherche
     - GitHub: augmentation-research (Maintainer)
     - JupyterHub: GPU access for thesis experiments
   - **Projet de recherche**: "Normalisation automatique des termes légaux pour l'amélioration de la classification"
   - **Superviseur**: Thomas Leroy (DS003)
   - **Date d'approbation projet**: 2024-03-01


### ML Engineering Team
1. **Sarah Chen** (Senior ML Engineer)
   - Employee ID: MLE001
   - Start Date: 2021-09-12
   - Access Level: L3

2. **David Park** (DevOps Engineer)
   - Employee ID: DO001
   - Start Date: 2022-06-20
    - Access Level: L2

3. **Lisa Schmidt** (Data Engineer)
   - Employee ID: DE001
   - Start Date: 2023-03-10
    - Access Level: L2

4. **Rajiv Kumar** (ML Platform Engineer)
   - Employee ID: MLE002
   - Start Date: 2023-07-15
    - Access Level: L2

5. **Sophie Laurent** (MLOps Intern)
   - Employee ID: INT2024-02
   - Start Date: 2024-01-08
   - End Date: 2024-07-08
    - Access Level: L0



### Product & Management
1. **Amélie Rousseau** (Product Manager)
2. **Kenji Tanaka** (Technical Program Manager)
3. **Fatima Al-Mansoori** (Quality Assurance Lead)


#### Alex Chen (Intern - Data Science)
- **Employee ID**: INT2023
- **Period**: 2023-10-01 to 2024-01-15
- **Role**: Data Science Intern
- **Access Granted**:
  - S3: ext-dataset-2024 (R/W) - for data collection project
  - GitHub: data-augmentation (Maintainer)
  - JupyterHub: Standard environment
- **Access Revoked**: 2024-01-15 (contract termination)
- **Final Exit Interview**: Conducted 2024-01-14
- **Knowledge Transfer**: Completed 2024-01-10

## Former Employees

### 2024 Departures
1. **Alex Chen** (Intern - Data Science)
    - **Employee ID**: INT2023
    - **Period**: 2023-10-01 to 2024-01-15
    - **Role**: Data Science Intern
    - **Access Granted**:
    - S3: ext-dataset-2024 (R/W) - for data collection project
    - GitHub: data-augmentation (Maintainer)
    - JupyterHub: Standard environment
    - **Access Revoked**: 2024-01-15 (contract termination)
    - **Final Exit Interview**: Conducted 2024-01-14
    - **Knowledge Transfer**: Completed 2024-01-10

2. **Michael O'Brien** (Senior Data Engineer)
    - **Employee ID**: DE002
    - **Period**: 2022-02-15 to 2024-02-28
    - **Access Revoked**: 2024-02-28 (departure)
    - **Role**: Data Science
    - **Access Granted**: 
      - S3: prod-documents (R/W)
      - GitHub: data-pipeline (Maintainer)
      - AWS: data-warehouse-* instances (SSH)
      - Monitoring: Full access
    - **Final Exit Interview**: Conducted 2024-02-27
    - **Knowledge Transfer**: Completed 2024-02-20

3. **Isabella Rossi** (ML Engineer)
    - **Employee ID**: MLE003
    - **Period**: 2022-11-10 to 2024-01-30
    - **Access Revoked**: 2024-01-31 (resignation)
    - **Role**: ML Engineering
    - **Access Granted**: 
      - S3: prod-documents (R)
      - GitHub: ml-deployment (Maintainer)
      - AWS: training-* instances (SSH)
      - Monitoring: Full access
    - **Final Exit Interview**: Conducted 2024-01-29
    - **Knowledge Transfer**: Completed 2024-01-25

### 2023 Departures
- 4 former employees (access revoked)

## Access Control Matrix

### S3 Buckets
- `prod-documents`: DS L2+, MLE L2+, DE L2+
- `ext-dataset-2024`: DS L1+, Auto-scheduler (read-only)
- `model-artifacts`: MLE L2+, DS L3+
- `logs-archive`: DO L2+, Security team

### GitHub Repositories
- `ml-pipeline`: DS L1+, MLE L1+
- `data-augmentation`: DS L2+, MLE L2+
- `monitoring-tools`: DO L1+, MLE L1+
- `infrastructure`: DO L2+ only

### Server Access
- `training-server-*`: MLE L2+, DS L3+
- `production-web-*`: DO L2+ only
- `monitoring-server`: DO L1+, MLE L1+

## Policy References
- See `docs/security_policies.md` for detailed policies
- See `logs/access_changes.log` for recent modifications
- See `docs/compliance_status.md` for audit information

## Access Levels

### Level 4 (Full Admin)
- Full system access
- Production deployment rights
- Security configuration

### Level 3 (Advanced)
- Production data access (R/W)
- Model training permissions
- Deployment approval rights

### Level 2 (Standard)
- Production data access (R)
- Development environment
- Testing deployment

### Level 1 (Restricted)
- Sandbox data only
- Code repository access
- No production access

### Level 0 (Intern/Trainee)
- Limited sandbox access
- Supervised activities only
- Time-bound permissions
