---
title: "ThirdPartySystems/NEC CI"
source: https://wiki.openstack.org/wiki/ThirdPartySystems/NEC_CI
wayback: https://web.archive.org/web/20161204125347/https://wiki.openstack.org/wiki/ThirdPartySystems/NEC_CI
content_first_captured: 2016-12-04
content_last_captured: 2019-08-19
wiki_revision_id: 81175
categories: "ThirdPartySystems"
---

# ThirdPartySystems/NEC CI

**3rd party system:** NEC CI

- **Gerrit Account**: nec-openstack-ci
- **Contact Information**: Akihiro Motoki (amotoki on IRC / motoki at da.jp.nec.com) / Email nec-openstack-ci@iaas.jp.nec.com
- **Intent**: Test neutron changes with tempest using the NEC OpenFlow plugin
- **Structure**: zuul, tempest, devstack, customized version of devstack-gate
- **Method**: Each test run uses a fresh VM. devstack and OpenFlow controller run on a single node. After tempest tests are completed, logs are copied to the log server and the used VM is destroyed.
- **OpenStack Programs**: Neutron
- **Current Status**: Currently Stopped due to the CI infra problem that HTTPS connection under proxy fails with new python package [production, voting (+1 if succeeded, 0 if failed)]

---
