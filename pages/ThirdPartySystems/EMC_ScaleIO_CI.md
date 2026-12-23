---
title: "ThirdPartySystems/EMC ScaleIO CI"
source: https://wiki.openstack.org/wiki/ThirdPartySystems/EMC_ScaleIO_CI
wayback: https://web.archive.org/web/20190922014044/https://wiki.openstack.org/wiki/ThirdPartySystems/EMC_ScaleIO_CI
content_first_captured: 2019-09-22
content_last_captured: 2019-09-22
wiki_revision_id: 138780
categories: "ThirdPartySystems"
---

# ThirdPartySystems/EMC ScaleIO CI

**3rd party system:** EMC ScaleIO Cinder Driver

- **Gerrit Account**: emc-scaleio-ci
- **Contact Information**: emc.scaleio.ci@emc.com
- **Intent**: Ensure that OpenStack will run properly with EMC ScaleIO
- **Structure**: Nodepool, Zuul, Jenkins, fully upstream components with local configuration
- **Method**: Using Zuul to connect to Gerrit
- **OpenStack Programs**: Cinder and Tempest
- **Current Status**: enabled, non-voting

---

**Recheck trigger:** "run emc-scaleio"

Other EMC CI systems:

[EMC VMAX CI](EMC_VMAX_CI.md)

[EMC VNX CI](EMC_VNX_CI.md)

[EMC XtremIO CI](EMC_XIO_CI.md)

[EMC CoprHD CI](EMC_CoprHD_CI.md)

[EMC VNX Manila CI](EMC_VNX_Manila_CI.md)

[EMC Isilon CI](EMC_Isilon_CI.md)

[EMC Unity Manila CI](EMC_Unity_Manila_CI.md)

[EMC Unity CI](EMC_Unity_CI.md)
