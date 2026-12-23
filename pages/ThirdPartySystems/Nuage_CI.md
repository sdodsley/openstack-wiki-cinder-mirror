---
title: "ThirdPartySystems/Nuage CI"
source: https://wiki.openstack.org/wiki/ThirdPartySystems/Nuage_CI
wayback: https://web.archive.org/web/20161204124627/https://wiki.openstack.org/wiki/ThirdPartySystems/Nuage_CI
content_first_captured: 2016-12-04
content_last_captured: 2019-08-19
wiki_revision_id: 69667
categories: "ThirdPartySystems"
---

# ThirdPartySystems/Nuage CI

**3rd party system:** Nuage Networks CI (Continuous Integration) System

- **Gerrit Account**: nuage-ci
- **Contact Information**: Sailaja Yanamandra <y.sailaja@gmail.com>, <nuage-ci@nuagenetworks.net>; IRC: skata
- **Intent**: Continuous testing of the Neutron patches with the Nuage Plugin
- **Structure**: Jenkins, devstack, tempest, vagrant, custom scripts
- **Method**: Nuage-CI methodology<br>1. Events are received with Jenkins<br>2. The Jenkins job launch a custom script that spawn a VM, apply the patch and run tempest<br>3. If the test is successful, the script vote +1, if the test in unsuccessful an email is sent to the Nuage CI administrator for consideration before voting -1
- **OpenStack Programs**: Neutron, Tempest
- **Current Status**: Voting

---
