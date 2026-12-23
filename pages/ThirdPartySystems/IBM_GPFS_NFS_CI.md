---
title: "ThirdPartySystems/IBM GPFS NFS CI"
source: https://wiki.openstack.org/wiki/ThirdPartySystems/IBM_GPFS_NFS_CI
wayback: https://web.archive.org/web/20190723071429/https://wiki.openstack.org/wiki/ThirdPartySystems/IBM_GPFS_NFS_CI
content_first_captured: 2019-07-23
content_last_captured: 2026-08-15
wiki_revision_id: 153538
categories: "ThirdPartySystems"
---

# ThirdPartySystems/IBM GPFS NFS CI

**3rd party system:** IBM GPFS NFS CI

- **Gerrit Account**: imanilaci
- **Contact Information**: digvijay.ukirde@in.ibm.com
- **Intent**: Ensure that OpenStack will run properly with IBM GPFS storage systems with NFS configuration
- **Structure**: Nodepool, Zuul, Jenkins, fully upstream components with local configuration
- **Method**: Using Zuul to connect to Gerrit
- **OpenStack Programs**: Cinder
- **Current Status**: testing, non-voting

---

**Recheck trigger:** "run ibmgpfs-ci"
