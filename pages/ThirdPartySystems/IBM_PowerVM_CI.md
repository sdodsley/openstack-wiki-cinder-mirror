---
title: "ThirdPartySystems/IBM PowerVM CI"
source: https://wiki.openstack.org/wiki/ThirdPartySystems/IBM_PowerVM_CI
wayback: https://web.archive.org/web/20190824045819/https://wiki.openstack.org/wiki/ThirdPartySystems/IBM_PowerVM_CI
content_first_captured: 2019-08-24
content_last_captured: 2019-08-24
wiki_revision_id: 161584
categories: "ThirdPartySystems"
distinct_versions_archived: 2
---

# ThirdPartySystems/IBM PowerVM CI

**3rd party system:** IBM PowerVM CI

- **Gerrit Account**: powervmci
- **Contact Information**: IBM PowerVM CI <powervm-os-ci-maintainers@wwpdl.vnet.ibm.com>
- **Intent**: Run full OpenStack Tempest suite with IBM PowerVM drivers
- **Structure**: [puppet-openstackci](http://docs.openstack.org/infra/openstackci/) based, running upstream components (Zuul, Nodepool, Jenkins, JJB) with local configuration. Currently runs tempest on Ubuntu PPC64LE using the configuration [published here](https://github.com/powervm/powervm-ci). To re-run the CI on a given change, leave a comment of "powervm:recheck". To run additional volume tests, also leave of a comment of "powervm:volume-check".
- **Method**: Zuul monitoring event queue
- **OpenStack Programs**: nova-powervm (reporting and gating), networking-powervm (reporting and gating), ceilometer-powervm (reporting and gating), nova (reporting and non-voting), neutron (silent), ceilometer (silent)
- **Current Status**: Logs are [published here](http://184.172.12.213/) and preserved for one week after a run completes.

---
