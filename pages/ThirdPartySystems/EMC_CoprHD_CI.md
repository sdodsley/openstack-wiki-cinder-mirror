---
title: "ThirdPartySystems/EMC CoprHD CI"
source: https://wiki.openstack.org/wiki/ThirdPartySystems/EMC_CoprHD_CI
wayback: https://web.archive.org/web/20190917230725/https://wiki.openstack.org/wiki/ThirdPartySystems/EMC_CoprHD_CI
content_first_captured: 2019-09-17
content_last_captured: 2026-08-15
wiki_revision_id: 160980
categories: "ThirdPartySystems"
---

# ThirdPartySystems/EMC CoprHD CI

**3rd party system:** Dell EMC CorpHD CI

- **Gerrit Account**: emc-corphd-ci
- **Contact Information**: emc.vipr.ci@emc.com
- **Intent**: Ensure that OpenStack will run properly with EMC CoprHD
- **Structure**: Nodepool, Zuul, Jenkins, fully upstream components with local configuration
- **Method**: Using Zuul to connect to Gerrit
- **OpenStack Programs**: Cinder and Tempest
- **Current Status**: enabled, non-voting

---

**CI trigger:** "run emc-coprhd"

Other EMC CI systems:

[EMC VMAX CI](EMC_VMAX_CI.md)

[EMC VNX CI](EMC_VNX_CI.md)

[EMC XtremIO CI](EMC_XIO_CI.md)

[EMC ScaleIO CI](EMC_ScaleIO_CI.md)

[EMC VNX Manila CI](EMC_VNX_Manila_CI.md)

[EMC Isilon CI](EMC_Isilon_CI.md)

[EMC Unity Manila CI](EMC_Unity_Manila_CI.md)

[EMC Unity CI](EMC_Unity_CI.md)
