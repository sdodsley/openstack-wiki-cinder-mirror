---
title: "ThirdPartySystems/Vedams-LenovoStorage FCISCSI CI"
source: https://wiki.openstack.org/wiki/ThirdPartySystems/Vedams-LenovoStorage_FCISCSI_CI
wayback: https://web.archive.org/web/20161204123000/https://wiki.openstack.org/wiki/ThirdPartySystems/Vedams-LenovoStorage_FCISCSI_CI
content_first_captured: 2016-12-04
content_last_captured: 2019-09-16
wiki_revision_id: 129225
categories: "ThirdPartySystems"
---

# ThirdPartySystems/Vedams-LenovoStorage FCISCSI CI

**3rd party system:** Vedams-LenovoStorage FCISCSI CI

- **Gerrit Account**: vedams_lenovo_ci@vedams.com <Vedams-LenovoStorage FCISCSI CI>
- **Contact Information**: cinder@tristero.net
- **Intent**: Provide CI for Lenovo FC and iSCSI drivers
- **Structure**: jenkins master and nodepool managed jenkins slaves,zuul (reference: <https://github.com/rasselin/os-ext-testing>)
- **Method**: zuul is monitoring gerrit events,triggering jenkins jobs for check pipeline for FC and iSCSI
- **OpenStack Programs**: cinder
- **Current Status**: down while hardware is replaced, back up by 8-30-16

---

**Recheck trigger:** recheck Lenovo
