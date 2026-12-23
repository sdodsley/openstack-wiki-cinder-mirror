---
title: "ThirdPartySystems/Virtuozzo Storage CI"
source: https://wiki.openstack.org/wiki/ThirdPartySystems/Virtuozzo_Storage_CI
wayback: https://web.archive.org/web/20190723152449/https://wiki.openstack.org/wiki/ThirdPartySystems/Virtuozzo_Storage_CI
content_first_captured: 2019-07-23
content_last_captured: 2026-08-29
wiki_revision_id: 150435
categories: "ThirdPartySystems"
distinct_versions_archived: 2
---

# ThirdPartySystems/Virtuozzo Storage CI

**3rd party system:** Virtuozzo Storage CI

- **Gerrit Account**: vzstorage-ci
- **Contact Information**: vzstorage-ci@virtuozzo.com; IRC: eantyshev, mnestratov, dguryanov
- **Intent**: verification of cinder and nova patches with Virtuozzo Storage volume backend driver
- **Structure**: Zuul, Gearman, Nodepool, Jenkins, DevStack, Tempest
- **Method**: listen to Cinder and Nova patches, triggering *dsvm-tempest* jobs
- **OpenStack Programs**: Cinder, Nova
- **Current Status**: enabled, non-voting

---

**Recheck trigger:** run-Virtuozzo Storage CI
