---
title: "ThirdPartySystems/HPMSA ISCSIDriver CI"
source: https://wiki.openstack.org/wiki/ThirdPartySystems/HPMSA_ISCSIDriver_CI
wayback: https://web.archive.org/web/20200925075750/https://wiki.openstack.org/wiki/ThirdPartySystems/HPMSA_ISCSIDriver_CI
content_first_captured: 2020-09-25
content_last_captured: 2020-09-25
wiki_revision_id: 83932
categories: "ThirdPartySystems"
---

# ThirdPartySystems/HPMSA ISCSIDriver CI

**3rd party system:** HPMSA ISCSIDriver CI

- **Gerrit Account**: HPMSA ISCSIDriver CI <lakshminarayanat@vedams.com>
- **Contact Information**: nikeshmahalka@vedams.com IRC nickname: nikeshm
- **Intent**: Provide CI for HPMSA iSCSI drivers
- **Structure**: jenkins master and nodepool managed jenkins slaves,zuul (reference: <https://github.com/rasselin/os-ext-testing>)
- **Method**: zuul is monitoring gerrit events,triggering jenkins job for check pipeline for iSCSI
- **OpenStack Programs**: Cinder
- **Current Status**: in production

---
