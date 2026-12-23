---
title: "ThirdPartySystems/Virtuozzo CI"
source: https://wiki.openstack.org/wiki/ThirdPartySystems/Virtuozzo_CI
wayback: https://web.archive.org/web/20190819224232/https://wiki.openstack.org/wiki/ThirdPartySystems/Virtuozzo_CI
content_first_captured: 2019-08-19
content_last_captured: 2026-09-03
wiki_revision_id: 150436
categories: "ThirdPartySystems"
distinct_versions_archived: 2
---

# ThirdPartySystems/Virtuozzo CI

**3rd party system:** Virtuozzo CI

- **Gerrit Account**: virtuozzo6-ci
- **Contact Information**: virtuozzo6-ci@virtuozzo.com; IRC: eantyshev, mnestratov, dguryanov
- **Intent**: verification of nova patches with Virtuozzo (parallels) libvirt driver
- **Structure**: Zuul, Gearman, Nodepool, Jenkins, DevStack, Tempest
- **Method**: listen to Nova patches, triggering dsvm jobs
- **OpenStack Programs**: Nova
- **Current Status**: testing, non-voting

---

**Recheck trigger:** run-Virtuozzo CI
