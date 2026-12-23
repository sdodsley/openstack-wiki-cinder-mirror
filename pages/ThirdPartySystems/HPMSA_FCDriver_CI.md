---
title: "ThirdPartySystems/HPMSA FCDriver CI"
source: https://wiki.openstack.org/wiki/ThirdPartySystems/HPMSA_FCDriver_CI
wayback: https://web.archive.org/web/20200926131411/https://wiki.openstack.org/wiki/ThirdPartySystems/HPMSA_FCDriver_CI
content_first_captured: 2020-09-26
content_last_captured: 2020-09-26
wiki_revision_id: 83931
categories: "ThirdPartySystems"
---

# ThirdPartySystems/HPMSA FCDriver CI

**3rd party system:** HPMSA FCDriver CI

- **Gerrit Account**: HPMSA FCDriver CI <vedams_hp_ci@vedams.com>
- **Contact Information**: nikeshmahalka@vedams.com IRC nickname: nikeshm
- **Intent**: Provide CI for HPMSA FC drivers
- **Structure**: jenkins master and nodepool managed jenkins slaves,zuul (reference: <https://github.com/rasselin/os-ext-testing>)
- **Method**: zuul is monitoring gerrit events,triggering jenkins job for check pipeline for FC
- **OpenStack Programs**: Cinder
- **Current Status**: in production

---
