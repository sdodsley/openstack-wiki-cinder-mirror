---
title: "ThirdPartySystems/Hyper-V CI"
source: https://wiki.openstack.org/wiki/ThirdPartySystems/Hyper-V_CI
wayback: https://web.archive.org/web/20190918091420/https://wiki.openstack.org/wiki/ThirdPartySystems/Hyper-V_CI
content_first_captured: 2019-09-18
content_last_captured: 2026-09-05
wiki_revision_id: 144948
categories: "ThirdPartySystems"
distinct_versions_archived: 2
---

# ThirdPartySystems/Hyper-V CI

**3rd party system:** Microsoft Hyper-V CI

- **Gerrit Account**: hyper-v-ci
- **Contact Information**: hyper-v_ci@microsoft.com, Peter Pouliot (primeministerp), Octavian Ciuhandu (ociuhandu)
- **Intent**: Continuous Integration for compute-hyperv and networking-hyperv for Microsoft Hyper-V
- **Structure**: Zuul, Jenkins, OpenStack on OpenStack (undercloud and overcloud), Microsoft Hyper-V Server 2012R2
- **Method**: testing all compute-hyperv and networking-hyperv patches to ensure they work on Microsoft Hyper-V Server
- **OpenStack Programs**: compute-hyperv, networking-hyperv
- **Current Status**: testing, voting

---

**Recheck trigger:** "check hyper-v"
