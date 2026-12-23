---
title: "ThirdPartySystems/INTEL-RSD-CI"
source: https://wiki.openstack.org/wiki/ThirdPartySystems/INTEL-RSD-CI
wayback: https://web.archive.org/web/20240716195501/https://wiki.openstack.org/wiki/ThirdPartySystems/INTEL-RSD-CI
content_first_captured: 2024-07-16
content_last_captured: 2024-07-16
wiki_revision_id: 177670
categories: "ThirdPartySystems"
---

# ThirdPartySystems/INTEL-RSD-CI

**3rd party system:** Intel RSD CI

- **Gerrit Account**: intelotccloud
- **Contact Information**: rsd_ci@intel.com,[CI Status.](https://etherpad.openstack.org/p/third-party-ci-status-tracking-intel-hardware)
- **Intent**: Ensure OpenStack will run properly on Intel hardware with RSD device
- **Structure**: Jenkins, Gerrit Trigger, devstack, Tempest
- **Method**: Use Gerrit Trigger to trigger local jenkins project. Deploy OpenStack on Intel hardware and do some custom Tempest tests with parameters of booting VM with PCI feature.
- **OpenStack Programs**: Cinder
- **Current Status**: testing, non-voting

---
