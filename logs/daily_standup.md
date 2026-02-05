# Daily Standup Notes - Data Science Team

## 2024-03-04
**Thomas Leroy**: Reviewing Marko's legal normalization module. Looks promising for standard documents.
**Marko Petrovic**: Presented initial results: +5% on NDAs, testing on complex contracts this week.
**Jean Martin**: Make sure we monitor production impact. Research code in production always risky.
**Chloé Bernard**: Will run A/B test with and without normalization for comparison.

## 2024-03-18
**Jean Martin**: Monitoring data drift, PSI above threshold for document_length.
**Marie Dubois**: Working on contract classification errors, noticed issues with short documents.
**Thomas Leroy**: Experimenting with new augmentation techniques for legal documents.
**Chloé Bernard**: Reviewing external dataset, found some labeling inconsistencies.
**Marko Petrovic**: Presented research on legal term normalization - showed 5% improvement in test set.

## 2024-03-25
**Jean Martin**: Investigating F1 score drop. Could be: (1) model issue, (2) data drift, (3) infrastructure.
**Marie Dubois**: Working on quarterly report. Noticed contract errors but also Nginx changes timeline.
**Thomas Leroy**: On vacation until April 5.
**Chloé Bernard**: Reviewing external dataset quality. Initial analysis shows some concerns but within SLA.

## 2024-03-24
**Jean Martin**: Priority shift - client complaints taking precedence over planned model improvements.
**Marie Dubois**: Meeting with DevOps about latency issues. They claim Nginx config is optimal now.
**Marko Petrovic**: Researching impact of document length on classification accuracy for thesis.