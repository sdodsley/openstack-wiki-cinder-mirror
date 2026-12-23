---
title: "ThirdPartySystems/Vedams-HPMSA FCISCSIDriver CI"
source: https://wiki.openstack.org/wiki/ThirdPartySystems/Vedams-HPMSA_FCISCSIDriver_CI
wayback: https://web.archive.org/web/20190721191618/https://wiki.openstack.org/wiki/ThirdPartySystems/Vedams-HPMSA_FCISCSIDriver_CI
content_first_captured: 2019-07-21
content_last_captured: 2026-08-15
wiki_revision_id: 160751
categories: "ThirdPartySystems"
distinct_versions_archived: 2
---

# ThirdPartySystems/Vedams-HPMSA FCISCSIDriver CI

**3rd party system:** Vedams-HPMSA FCISCSIDriver CI

- **Gerrit Account**: vedams_hp_ci@vedams.com <Vedams-HPMSA FCISCSIDriver CI>
- **Contact Information**: cinder@tristero.net
- **Intent**: Provide CI for HPMSA FC and iSCSI drivers
- **Structure**: jenkins master and nodepool managed jenkins slaves,zuul (reference: <https://github.com/rasselin/os-ext-testing>)
- **Method**: zuul is monitoring gerrit events,triggering jenkins jobs for check pipeline for FC and iSCSI
- **OpenStack Programs**: cinder
- **Current Status**: Retired; replaced by [https://wiki.openstack.org/wiki/ThirdPartySystems/HPMSA_CI](HPMSA_CI.md)

---

**Recheck trigger:** recheck HPMSA
