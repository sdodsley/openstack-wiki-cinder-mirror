---
title: "ThirdPartySystems/Nexenta Edge CI"
source: https://wiki.openstack.org/wiki/ThirdPartySystems/Nexenta_Edge_CI
wayback: https://web.archive.org/web/20161204123733/https://wiki.openstack.org/wiki/ThirdPartySystems/Nexenta_Edge_CI
content_first_captured: 2016-12-04
content_last_captured: 2024-07-16
wiki_revision_id: 98012
categories: "ThirdPartySystems"
---

# ThirdPartySystems/Nexenta Edge CI

**3rd party system:** Nexenta Edge CI

- **Gerrit Account**: nexentaedge
- **Contact Information**: zohar.mamedov@nexenta.com, mikhail.khodos@nexenta.com, ilya@nexenta.com, nexentaedge@gmail.com
- **Intent**: Third party CI for Nexenta Edge
- **Structure**: uses sos-ci, (ansible) and my own OpenStack Private Cloud
- **Method**: Monitor gerrit stream, deploy instance, fire up devstack with current cinder patch, run dsvm-full using Nexenta Edge as backend device for Cinder
- **OpenStack Programs**: Cinder
- **Current Status**: reporting to gerrit

---

**Recheck trigger:** "recheck-nedge"
