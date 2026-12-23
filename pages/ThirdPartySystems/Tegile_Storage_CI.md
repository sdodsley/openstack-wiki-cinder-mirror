---
title: "ThirdPartySystems/Tegile Storage CI"
source: https://wiki.openstack.org/wiki/ThirdPartySystems/Tegile_Storage_CI
wayback: https://web.archive.org/web/20161204125548/https://wiki.openstack.org/wiki/ThirdPartySystems/Tegile_Storage_CI
content_first_captured: 2016-12-04
content_last_captured: 2019-08-20
wiki_revision_id: 105263
categories: "ThirdPartySystems"
---

# ThirdPartySystems/Tegile Storage CI

**3rd party system:** Tegile Storage CI

- **Gerrit Account**: tegile
- **Contact Information**: openstack.ci@tegile.com
- **Intent**: Third party CI for Tegile IntelliFlash arrays
- **Structure**: Zuul, Jenkins, Nodepool, Common OpenStack CI Solution
- **Method**: Monitor gerrit stream, run devstack VM volume tests using Tegile as backend device for Cinder
- **OpenStack Programs**: Cinder and Tempest
- **Current Status**: ISCSI & FC tests operational.

---

**Recheck trigger:** "run tegile"
