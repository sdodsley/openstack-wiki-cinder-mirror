---
title: "ThirdPartySystems/Microsoft iSCSI CI"
source: https://wiki.openstack.org/wiki/ThirdPartySystems/Microsoft_iSCSI_CI
wayback: https://web.archive.org/web/20190717182654/https://wiki.openstack.org/wiki/ThirdPartySystems/Microsoft_iSCSI_CI
content_first_captured: 2019-07-17
content_last_captured: 2019-07-17
wiki_revision_id: 150699
categories: "ThirdPartySystems"
distinct_versions_archived: 2
---

# ThirdPartySystems/Microsoft iSCSI CI

**3rd party system:** Microsoft iSCSI CI

- **Gerrit Account**: microsoft-iscsi-ci
- **Contact Information**: microsoft_cinder_ci@microsoft.com, Peter Pouliot (primeministerp), Octavian Ciuhandu (ociuhandu, ociuhandu@cloudbasesolutions.com )
- **Intent**: Continuous Integration of Cinder drivers for Windows Server iSCSI Target, SMB3 Windows and SMB3 Linux functionality
- **Structure**: Zuul, Jenkins OpenStack on OpenStack (undercloud/overcloud) and Microsoft Windows Server 2012R2 with iSCSI Target / Windows 2012R2 SMB3 / Linux SMB3 support for Block Storage
- **Method**: Testing cinder patches to ensure they work with Windows Server iSCSI Target, SMB3 Windows and SMB3 Linux Cinder drivers
- **OpenStack Programs**: cinder
- **Current Status**: testing, voting

---

**Recheck trigger:** "check microsoft-iscsi-ci"
