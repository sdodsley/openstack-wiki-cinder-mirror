---
title: "ThirdPartySystems/Cisco UCSm CI"
source: https://wiki.openstack.org/wiki/ThirdPartySystems/Cisco_UCSm_CI
wayback: https://web.archive.org/web/20161204125201/https://wiki.openstack.org/wiki/ThirdPartySystems/Cisco_UCSm_CI
content_first_captured: 2016-12-04
content_last_captured: 2019-08-23
wiki_revision_id: 121668
categories: "ThirdPartySystems"
---

# ThirdPartySystems/Cisco UCSm CI

**3rd party system:** Cisco UCSm CI

- **Gerrit Account**: cisco_ucsm_ci
- **Contact Information**: ucsm.ci@cisco.com, Nikolay Fedotov <nfedotov@cisco.com>, Yaroslav Morkovnikov <ymorkovn@cisco.com>
- **Intent**: Test Cisco UCSm plugin
- **Structure**: Zuul, Gearman, Nodepool, Jenkins, DevStack, Tempest
- **Method**: Use Zuul to trigger on Neutron commits, trigger Jenkins job to run DevStack, then Tempest network API and basic scenario tests.
- **OpenStack Programs**: Neutron
- **Current Status**: testing, non-voting

---
