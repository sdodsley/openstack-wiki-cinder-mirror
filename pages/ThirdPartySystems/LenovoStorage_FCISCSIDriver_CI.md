---
title: "ThirdPartySystems/LenovoStorage FCISCSIDriver CI"
source: https://wiki.openstack.org/wiki/ThirdPartySystems/LenovoStorage_FCISCSIDriver_CI
wayback: https://web.archive.org/web/20190824224006/https://wiki.openstack.org/wiki/ThirdPartySystems/LenovoStorage_FCISCSIDriver_CI
content_first_captured: 2019-08-24
content_last_captured: 2019-08-24
wiki_revision_id: 83252
categories: "ThirdPartySystems"
---

# ThirdPartySystems/LenovoStorage FCISCSIDriver CI

**3rd party system:** LenovoStorage FCISCSIDriver CI

- **Gerrit Account**: shankeri@vedams.com <LenovoStorage FCISCSIDriver CI>
- **Contact Information**: nikeshmahalka@vedams.com IRC nickname: nikeshm
- **Intent**: Provide CI for Lenovo FC and iSCSI drivers
- **Structure**: jenkins master and nodepool managed jenkins slaves,zuul (reference: <https://github.com/rasselin/os-ext-testing>)
- **Method**: zuul is monitoring gerrit events,triggering jenkins jobs for check pipeline for FC and iSCSI
- **OpenStack Programs**: cinder
- **Current Status**: in production

---
