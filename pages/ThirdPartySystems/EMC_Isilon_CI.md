---
title: "ThirdPartySystems/EMC Isilon CI"
source: https://wiki.openstack.org/wiki/ThirdPartySystems/EMC_Isilon_CI
wayback: https://web.archive.org/web/20190818195743/https://wiki.openstack.org/wiki/ThirdPartySystems/EMC_Isilon_CI
content_first_captured: 2019-08-18
content_last_captured: 2019-08-18
wiki_revision_id: 138782
categories: "ThirdPartySystems"
---

# ThirdPartySystems/EMC Isilon CI

**3rd party system:** EMC Isilon Manila Driver

- **Gerrit Account**: emc-isilon-ci
- **Contact Information**: emc.isilon.ci@emc.com
- **Intent**: Ensure that OpenStack will run properly with EMC Isilon
- **Structure**: Nodepool, Zuul, Jenkins, fully upstream components with local configuration
- **Method**: Using Zuul to connect to Gerrit
- **OpenStack Programs**: Manila and Tempest
- **Current Status**: enabled, non-voting

---

**CI trigger:** "run emc-isilon"

Other EMC CI systems:

[EMC VMAX CI](EMC_VMAX_CI.md)

[EMC VNX CI](EMC_VNX_CI.md)

[EMC XIO CI](EMC_XIO_CI.md)

[EMC ScaleIO CI](EMC_ScaleIO_CI.md)

[EMC CoprHD CI](EMC_CoprHD_CI.md)

[EMC VNX Manila CI](EMC_VNX_Manila_CI.md)

[EMC Unity Manila CI](EMC_Unity_Manila_CI.md)

[EMC Unity CI](EMC_Unity_CI.md)
