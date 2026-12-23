---
title: "ThirdPartySystems/IBM SDN-VE CI"
source: https://wiki.openstack.org/wiki/ThirdPartySystems/IBM_SDN-VE_CI
wayback: https://web.archive.org/web/20161204125351/https://wiki.openstack.org/wiki/ThirdPartySystems/IBM_SDN-VE_CI
content_first_captured: 2016-12-04
content_last_captured: 2019-08-21
wiki_revision_id: 69150
categories: "ThirdPartySystems"
---

# ThirdPartySystems/IBM SDN-VE CI

**3rd party system:** IBM SDN-VE CI System

- **Gerrit Account**: ibmsdnve
- **Contact Information**: email : ibmsdnve@us.ibm.com ; Daya Kamath daya_k@yahoo.com
- **Intent**: to test all neutron changes against the IBM SDN-VE Neutron plugin, and IBM SDN-VE Controller
- **Structure**: Triggered by Gerrit on changes to the openstack/neutron project, managed by Zuul. Please post a comment 'recheck IBM SDNVE-CI' to recheck your patch against this CI
- **Method**: fetch and merge the patch, build devstack with IBM SDN-VE plugin, connect to IBM SDN-VE Controller, run tempest tests
- **OpenStack Programs**: IBM SDN-VE plugin
- **Current Status**: voting, +1 on success, 0 on failure, currently runs a subset of tempest/api/network tests

---
