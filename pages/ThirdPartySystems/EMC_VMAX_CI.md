---
title: "ThirdPartySystems/EMC VMAX CI"
source: https://wiki.openstack.org/wiki/ThirdPartySystems/EMC_VMAX_CI
wayback: https://web.archive.org/web/20190721005014/https://wiki.openstack.org/wiki/ThirdPartySystems/EMC_VMAX_CI
content_first_captured: 2019-07-21
content_last_captured: 2026-08-14
wiki_revision_id: 157465
categories: "ThirdPartySystems"
---

# ThirdPartySystems/EMC VMAX CI

**3rd party system:** Dell EMC VMAX CI

- **Gerrit Account**: emc-vmax-ci
- **Contact Information**: emc.vmax.ci@emc.com
- **Intent**: Ensure that OpenStack will run properly with Dell EMC VMAX
- **Structure**: devstack-gate, Zuul, Jenkins, fully upstream components with local configuration
- **Method**: Using Zuul to connect to Gerrit
- **OpenStack Programs**: Cinder and Tempest
- **Current Status**: enabled, non-voting

---

**Recheck trigger:** "run dell-emc-vmax"

Other Dell EMC CI systems:

[EMC VNX CI](EMC_VNX_CI.md)

[EMC CoprHD CI](EMC_CoprHD_CI.md)

[EMC XtremIO CI](EMC_XIO_CI.md)

[EMC ScaleIO CI](EMC_ScaleIO_CI.md)

[EMC VNX Manila CI](EMC_VNX_Manila_CI.md)

[EMC Isilon CI](EMC_Isilon_CI.md)

[EMC Unity Manila CI](EMC_Unity_Manila_CI.md)

[EMC Unity CI](EMC_Unity_CI.md)
