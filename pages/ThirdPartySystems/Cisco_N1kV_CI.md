---
title: "ThirdPartySystems/Cisco N1kV CI"
source: https://wiki.openstack.org/wiki/ThirdPartySystems/Cisco_N1kV_CI
wayback: https://web.archive.org/web/20161204124720/https://wiki.openstack.org/wiki/ThirdPartySystems/Cisco_N1kV_CI
content_first_captured: 2016-12-04
content_last_captured: 2019-08-20
wiki_revision_id: 73031
categories: "ThirdPartySystems"
---

# ThirdPartySystems/Cisco N1kV CI

**3rd party system:** Cisco Cisco N1kv CI

- **Gerrit Account**: cisco_n1kv_ci
- **Contact Information**: n1kv.ci@cisco.com, Nikolay Fedotov <nfedotov@cisco.com>, Richard Winters <riwinter@cisco.com>
- **Intent**: Test Cisco Nexus 1000v switch plugin
- **Structure**: Zuul, Gearman, Nodepool, Jenkins, DevStack, Tempest
- **Method**: Use Zuul to trigger on Neutron commits, trigger Jenkins job to run DevStack, then Tempest network API and basic scenario tests.
- **OpenStack Programs**: Neutron
- **Current Status**: testing, non-voting

---
