---
title: "ThirdPartySystems/IBM z/VM CI"
source: https://wiki.openstack.org/wiki/ThirdPartySystems/IBM_z/VM_CI
wayback: https://web.archive.org/web/20190817181219/https://wiki.openstack.org/wiki/ThirdPartySystems/IBM_z/VM_CI
content_first_captured: 2019-08-17
content_last_captured: 2026-09-06
wiki_revision_id: 163046
categories: "ThirdPartySystems"
distinct_versions_archived: 2
---

# ThirdPartySystems/IBM z/VM CI

**3rd party system:** IBM z/VM CI

- **Gerrit Account**: zvmosci
- **Contact Information**: zvmosci@us.ibm.com routes to minders (currently: [Xiao Mei Zheng](https://www.openstack.org/community/members/profile/94829/xiaome-zheng))
- **Intent**: Test z/VM plugins for nova, neutron
- **Structure**: Ubuntu on x86 as controller and compute nodes driving z/VM LPAR back end via the cloudlib4zvm. For more information, please see [https://wiki.openstack.org/wiki/ZVMDriver/zVM-CI](https://web.archive.org/web/2026/https://wiki.openstack.org/wiki/ZVMDriver/zVM-CI)
- **Method**: Zuul monitoring event queue
- **OpenStack Programs**: nova, networking-zvm, nova-zvm-virt-driver
- **Current Status**: non-reporting, for more information please see <http://extbasicopstackcilog01.podc.sl.edst.ibm.com/zvm_ci_status> In each tested project status table, the first column is linked to each code patch, second column is linked to test logs.

---
