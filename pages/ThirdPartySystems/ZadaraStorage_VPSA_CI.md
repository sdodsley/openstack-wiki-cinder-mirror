---
title: "ThirdPartySystems/ZadaraStorage VPSA CI"
source: https://wiki.openstack.org/wiki/ThirdPartySystems/ZadaraStorage_VPSA_CI
wayback: https://web.archive.org/web/20240717133933/https://wiki.openstack.org/wiki/ThirdPartySystems/ZadaraStorage_VPSA_CI
content_first_captured: 2024-07-17
content_last_captured: 2026-09-02
wiki_revision_id: 177232
categories: "ThirdPartySystems"
distinct_versions_archived: 2
---

# ThirdPartySystems/ZadaraStorage VPSA CI

**3rd party system:** ZadaraStorage VPSA CI

- **Gerrit Account**: zadara
- **Contact Information**: openstack-dev@zadarastorage.com, shlomi@zadarastorage.com (irc: savihou)
- **Intent**: Third Party CI for Zadara Storage VPSA Storage Array
- **Structure**: Zuul, Jenkins, Common OpenStack CI solution, AWS
- **Method**: Monitoring the gerrit stream, instantiate a DevStack VM volume tests using Zadara's VPSA as a Cinder(Block)/Manila(NAS) backend driver
- **OpenStack Programs**: Cinder, Manila
- **Current Status**: enabled

---

**Recheck trigger**: "run-ZadaraStorage VPSA CI"
