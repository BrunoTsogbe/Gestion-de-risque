# Internal Communications - Performance Issues

## Email from Thomas Leroy (2024-03-03)
Subject: Approval for Marko's research code integration

Team,
I've reviewed Marko Petrovic's legal term normalization module and approved it for integration into our augmentation pipeline. The module shows promise for improving classification of standardized legal documents.

However, note that this changes the semantic content of legal texts. We should monitor classification accuracy on contracts closely for the next 2 weeks.

- Thomas

## Email from DevOps (2024-03-21)
Subject: Nginx configuration changes completed

Team,
We've completed the Nginx optimization as planned. Please note:
- Latency increased by ~40ms as expected
- This is temporary while we tune the new configuration
- No impact on accuracy expected

## Email from Data Science (2024-03-22)
Subject: Model v2.2 performance monitoring

The new model shows slightly lower metrics but within acceptable range.
We're monitoring closely. The external dataset integration seems successful.

## Slack thread (2024-03-23)
@jean.martin: Anyone else seeing contract classification errors?
@marie.dubois: Yes, but also seeing latency spikes. Could be related?
@david.park: Latency should be fixed now. Maybe separate issue?