---
title: "ThirdPartySystems/Cisco CI"
source: https://wiki.openstack.org/wiki/ThirdPartySystems/Cisco_CI
wayback: https://web.archive.org/web/20191120051549/https://wiki.openstack.org/wiki/ThirdPartySystems/Cisco_CI
content_first_captured: 2019-11-20
content_last_captured: 2019-11-20
wiki_revision_id: 68543
categories: "ThirdPartySystems"
---

# ThirdPartySystems/Cisco CI

**3rd party system:** Cisco CI

- **Gerrit Account**: cisco_neutron_ci
- **Contact Information**: cisco-openstack-neutron-ci@cisco.com, Dane LeBlanc <leblancd@cisco.com> (dane_leblanc), Nikolay Fedotov <nfedotov@cisco.com>
- **Intent**: Test Cisco ML2 Nexus switch plugin (ml2_nexus), Application Policy Infrastructure Controller (APIC) plugin (apic), Nexus 1000v virtual switch monolithic plugin (n1kv_neutron), Nexus 1000v virtual switch ML2 plugin (n1kv_neutron_ml2), Dynamic Fabric Automation plugin (dfa), Cisco VPNaaS driver (vpnaas), and Cloud Services Router plugin (csr1kv)
- **Structure**: Zuul, Gearman, Nodepool, Jenkins, DevStack, Tempest
- **Method**: Use Zuul to trigger on Neutron commits, trigger Jenkins job to run DevStack, then Tempest network API and basic scenario tests.
- **OpenStack Programs**: Neutron
- **Current Status**: testing, non-voting

---
