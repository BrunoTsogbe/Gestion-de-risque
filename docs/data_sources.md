# Data Sources Documentation

## Primary Sources

### 1. Production Documents (s3://prod-documents)
- **Purpose**: Core training data from client documents
- **Volume**: ~120,000 documents monthly
- **Format**: JSON with schema v1.3
- **Update Frequency**: Daily incremental updates
- **Retention**: 24 months rolling
- **Access**: Data Science team (R/W), ML Engineering (R)

### 2. External Dataset 2024 (s3://ext-dataset-2024)
- **Purpose**: Supplementary data for model improvement
- **Volume**: ~18,000 documents (added March 2024)
- **Format**: Text files with metadata
- **Source**: Third-party data provider (DataCorp Inc.)
- **Quality Rating**: 8.5/10 (internal assessment)
- **Access**: Read-only for automated systems

### 3. Partner API Feeds
- **API v3**: Legacy partner integration (deprecated April 2024)
- **API v4**: Current partner integration (active since March 2024)
- **Format**: REST JSON endpoints
- **Rate Limits**: 1000 requests/minute
- **SLA**: 99.5% uptime

### 4. Research Dataset (s3://ext-dataset-2024/research/)
- **Purpose**: Experimental data for ML research projects
- **Volume**: ~500 documents (various contributors)
- **Contributors**: 
  - Marko Petrovic: Legal term normalization research (350 docs)
  - Alex Chen: Augmentation techniques (150 docs, archived)
- **Access**: Data Science team (R/W), ML Engineering (R)
- **Quality Note**: Research data may not follow production schemas
- **Integration Policy**: Research code requires senior approval and impact assessment

## Data Processing Pipeline

### Stages:
1. **Ingestion**: Raw document collection (S3, APIs, SFTP)
2. **Validation**: Schema validation, anomaly detection
3. **Cleaning**: Text normalization, duplicate removal
4. **Augmentation**: Synonym replacement, feature engineering
5. **Storage**: Processed data in Parquet format

### Quality Metrics:
- Data completeness: 99.2%
- Schema compliance: 98.7%
- Timeliness: 95.8% (within 24h SLA)

## Recent Changes

### March 2024
- **2024-03-10**: Added external dataset to training pipeline
- **2024-03-05**: Updated data schema (v1.3 → v2.0)
- **2024-03-01**: Migrated from API v3 to API v4

### February 2024
- **2024-02-15**: Implemented new validation rules
- **2024-02-28**: Security audit completed

## Known Issues

### Open Issues:
1. **ISSUE-451**: External dataset contains 0.05% mislabeled documents
2. **ISSUE-489**: API v4 occasional timeout during peak hours
3. **ISSUE-512**: Data drift detected in document_length feature

### Resolved Issues:
1. **ISSUE-398**: Duplicate detection algorithm fixed (2024-02-20)
2. **ISSUE-423**: Memory leak in preprocessing stage (2024-03-05)

## Compliance & Security

### GDPR Compliance:
- Data anonymization: Enabled
- Right to erasure: Automated process
- Data retention: 24 months

### Access Control:
- RBAC implemented
- Quarterly access reviews
- Audit logging enabled