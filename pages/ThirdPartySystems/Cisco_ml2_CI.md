---
title: "ThirdPartySystems/Cisco ml2 CI"
source: https://wiki.openstack.org/wiki/ThirdPartySystems/Cisco_ml2_CI
wayback: https://web.archive.org/web/20161204124103/https://wiki.openstack.org/wiki/ThirdPartySystems/Cisco_ml2_CI
content_first_captured: 2016-12-04
content_last_captured: 2016-12-04
wiki_revision_id: 133013
categories: "ThirdPartySystems"
---

# ThirdPartySystems/Cisco ml2 CI

**3rd party system:** Cisco ml2 CI

- **Gerrit Account**: cisco_ml2_ci
- **Contact Information**: ml2.ci@cisco.com, Nikolay Fedotov <nfedotov@cisco.com>, Yaroslav Morkovnikov <ymorkovn@cisco.com>
- **Intent**: Test Cisco ML2 Nexus switch plugin (ml2_nexus)
- **Structure**: Zuul, Gearman, Nodepool, Jenkins, DevStack, Tempest
- **Method**: Use Zuul to trigger on Neutron commits, trigger Jenkins job to run DevStack, then Tempest network API and basic scenario tests.
- **OpenStack Programs**: Neutron
- **Current Status**: testing, non-voting

---
