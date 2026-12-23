---
title: "ThirdPartySystems/vArmour CI"
source: https://wiki.openstack.org/wiki/ThirdPartySystems/vArmour_CI
wayback: https://web.archive.org/web/20161204124541/https://wiki.openstack.org/wiki/ThirdPartySystems/vArmour_CI
content_first_captured: 2016-12-04
content_last_captured: 2019-08-20
wiki_revision_id: 68089
categories: "ThirdPartySystems"
---

# ThirdPartySystems/vArmour CI

**3rd party system:** vArmour Networks CI

- **Gerrit Account**: varmourci
- **Contact Information**: Gary Duan <gduan@varmour.com>, vArmour CI Test <openstack-ci-test@varmour.com>
- **Intent**: Test Neutron patches with vArmour L3 and FWaaS Plugin
- **Structure**: Jenkins, devstack, Gerrit Plugin
- **Method**: -<br>1. Jenkins gerrit plugin listens to events and trigger internal script<br>2. The script invokes devstack and writes proper configuration to vArmour plugins<br>3. The script brings up vArmour service VM and runs tempest test<br>4. After the test is done, the script gather the logs and votes according to the test result.
- **OpenStack Programs**: Neutron
- **Current Status**: in-production, voting

---
