---
title: "ThirdPartySystems/Brocade Vyatta CI"
source: https://wiki.openstack.org/wiki/ThirdPartySystems/Brocade_Vyatta_CI
wayback: https://web.archive.org/web/20161204124335/https://wiki.openstack.org/wiki/ThirdPartySystems/Brocade_Vyatta_CI
content_first_captured: 2016-12-04
content_last_captured: 2019-09-16
wiki_revision_id: 60602
categories: "ThirdPartySystems"
---

# ThirdPartySystems/Brocade Vyatta CI

**3rd party system:** Brocade Vyatta CI

- **Gerrit Account**: gerrit account
- **Contact Information**: DL-GRP-VYATTA-OSS@Brocade.com
- **Intent**: To continuously test all Neutron patches against Brocade Vyatta Plugins
- **Structure**: Jenkins to receive gerrit events, Scripts to trigger tests based on gerrit events, Devstack to setup OpenStack environments, Tempest to test
- **Method**: Using Jenkins to receive triggers from Gerrit
- **OpenStack Programs**: Neutron
- **Current Status**: In production

---
