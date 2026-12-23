---
title: "ThirdPartySystems/VEDAMS DOTHILLDRIVER CI"
source: https://wiki.openstack.org/wiki/ThirdPartySystems/VEDAMS_DOTHILLDRIVER_CI
wayback: https://web.archive.org/web/20200922025239/https://wiki.openstack.org/wiki/ThirdPartySystems/VEDAMS_DOTHILLDRIVER_CI
content_first_captured: 2020-09-22
content_last_captured: 2020-09-22
wiki_revision_id: 83176
categories: "ThirdPartySystems"
---

# ThirdPartySystems/VEDAMS DOTHILLDRIVER CI

**3rd party system:** VEDAMS DOTHILLDRIVER CI

- **Gerrit Account**: VEDAMS DOTHILLDRIVER CI <nikeshmahalka@vedams.com>
- **Contact Information**: nikeshmahalka@vedams.com IRC nickname: nikeshm
- **Intent**: Provide CI for DotHill FC and iSCSI drivers
- **Structure**: jenkins master and nodepool managed jenkins slaves,zuul (reference: <https://github.com/rasselin/os-ext-testing>)
- **Method**: zuul is monitoring gerrit events,triggering jenkins jobs for check pipeline for FC and iSCSI
- **OpenStack Programs**: Cinder
- **Current Status**: in production

---
