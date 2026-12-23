---
title: "ThirdPartySystems/Cisco Tail-f CI"
source: https://wiki.openstack.org/wiki/ThirdPartySystems/Cisco_Tail-f_CI
wayback: https://web.archive.org/web/20161204122950/https://wiki.openstack.org/wiki/ThirdPartySystems/Cisco_Tail-f_CI
content_first_captured: 2016-12-04
content_last_captured: 2019-08-21
wiki_revision_id: 69887
categories: "ThirdPartySystems"
---

# ThirdPartySystems/Cisco Tail-f CI

**3rd party system:** Cisco Tail-f CI

- **Gerrit Account**: cisco_tailf_ci
- **Contact Information**: tailf.ci@cisco.com, Nikolay Fedotov <nfedotov@cisco.com>, Richard Winters <riwinter@cisco.com>
- **Intent**: Test Tail-f NCS ML2 plugin
- **Structure**: Zuul, Gearman, Nodepool, Jenkins, DevStack, Tempest
- **Method**: Use Zuul to trigger on Neutron commits, trigger Jenkins job to run DevStack, then Tempest network API and basic scenario tests.
- **OpenStack Programs**: Neutron
- **Current Status**: testing, non-voting

---
