---
title: "ThirdPartySystems/VMware CI"
source: https://wiki.openstack.org/wiki/ThirdPartySystems/VMWARE_CI
wayback: https://web.archive.org/web/20220526050940/https://wiki.openstack.org/wiki/ThirdPartySystems/VMWARE_CI
content_first_captured: 2022-05-26
content_last_captured: 2022-05-26
wiki_revision_id: 177019
categories: "ThirdPartySystems"
redirected_from: "ThirdPartySystems/VMWARE CI"
distinct_versions_archived: 2
---

# ThirdPartySystems/VMware CI

**3rd party system:** VMware NSX CI

- **Gerrit Account**: 9008
- **Contact Information**: Kobi Samoray (ksamoray dot vmware dot com), Hui Jiang (jhui dot vmware dot com)
- **Intent**: Validate Neutron changes with NSX plugin backend, Validate Nova changes with vCenter driver, Validate Cinder changes with vCenter VMDK driver
- **Structure**: customized version of devstack-gate, devstack, tempest
- **Method**: Each test run uses a fresh devstack + VMware NSX + vCenter infrastructure. Infrastructure setup is performed with an ad hoc script and internal deployment tools. Neutron: smokeserial job, full job (non voting), largeops job. Nova: smokeserial job
- **OpenStack Programs**: Neutron, Nova, stackforge/vmware-nsx (which is obviously not a program)
- **Current Status**: voting<br>On 2014-01-09 there has been a regression in the NSX plugin which now always fails tempest.test.scenario.test_network_basic_ops when the route is put administratively down. The issue will be fixed soon. In the meanwhile the CI is keeping voting to try and avoid introduction of further regressions. Please ignore VMware NSX CI failures in TestNetworkBasicOps<br>To run the job on a patch, leave a comment with "vmware-recheck-patch".<br>Please see [here](https://web.archive.org/web/2026/https://wiki.openstack.org/wiki/NovaVMware/Minesweeper/Status) for current status and a history of service disruptions.

---
