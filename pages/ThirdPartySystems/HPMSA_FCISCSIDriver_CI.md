---
title: "ThirdPartySystems/HPMSA FCISCSIDriver CI"
source: https://wiki.openstack.org/wiki/ThirdPartySystems/HPMSA_FCISCSIDriver_CI
wayback: https://web.archive.org/web/20190718171540/https://wiki.openstack.org/wiki/ThirdPartySystems/HPMSA_FCISCSIDriver_CI
content_first_captured: 2019-07-18
content_last_captured: 2020-10-23
wiki_revision_id: 83249
categories: "ThirdPartySystems"
---

# ThirdPartySystems/HPMSA FCISCSIDriver CI

**3rd party system:** HPMSA FCISCSIDriver CI

- **Gerrit Account**: HPMSA FCISCSIDriver CI <lakshminarayanat@vedams.com>
- **Contact Information**: nikeshmahalka@vedams.com IRC nickname: nikeshm
- **Intent**: Provide CI for HPMSA FC and iSCSI drivers
- **Structure**: jenkins master and nodepool managed jenkins slaves,zuul (reference: <https://github.com/rasselin/os-ext-testing>)
- **Method**: zuul is monitoring gerrit events,triggering jenkins jobs for check pipeline for FC and iSCSI
- **OpenStack Programs**: cinder
- **Current Status**: in production

---
