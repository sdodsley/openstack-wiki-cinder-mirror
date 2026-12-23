---
title: "ThirdPartySystems/Intel-PCI-CI"
source: https://wiki.openstack.org/wiki/ThirdPartySystems/Intel-PCI-CI
wayback: https://web.archive.org/web/20190818153017/https://wiki.openstack.org/wiki/ThirdPartySystems/Intel-PCI-CI
content_first_captured: 2019-08-18
content_last_captured: 2026-08-30
wiki_revision_id: 169629
categories: "ThirdPartySystems"
distinct_versions_archived: 2
---

# ThirdPartySystems/Intel-PCI-CI

**3rd party system:** Intel PCI CI

- **Gerrit Account**: intelotccloud
- **Contact Information**: timothy.gresham@intel.com, pci-ci@intel.com,[CI Status.](https://etherpad.openstack.org/p/third-party-ci-status-tracking-intel-hardware)
- **Intent**: Ensure Openstack will run properly on Intel hardware with PCI device([pci_testcases](https://github.com/intel-hw-ci/Intel-Openstack-Hardware-CI/tree/master/pci_testcases))
- **Structure**: Jenkins, Gerrit Trigger, devstack, Tempest
- **Method**: Use Gerrit Trigger to trigger local jenkins project. Deploy OpenStack on Intel hardware and do some custom Tempest tests with parameters of booting VM with PCI feature.
- **OpenStack Programs**: Nova
- **Current Status**: testing, non-voting

---
