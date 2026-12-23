---
title: "ThirdPartySystems/Brocade VDX CI"
source: https://wiki.openstack.org/wiki/ThirdPartySystems/Brocade_VDX_CI
wayback: https://web.archive.org/web/20161204124536/https://wiki.openstack.org/wiki/ThirdPartySystems/Brocade_VDX_CI
content_first_captured: 2016-12-04
content_last_captured: 2019-09-20
wiki_revision_id: 61397
categories: "ThirdPartySystems"
---

# ThirdPartySystems/Brocade VDX CI

**3rd party system:** Brocade VDX CI

- **Gerrit Account**: bci
- **Contact Information**: openstack_gerrit@brocade.com, Shiv Haris shivharis@gmail.com IRC: shivharis
- **Intent**: To continuously test all Neutron patches against Brocade VDX ML2 Driver
- **Structure**: Written own Zuul like server, tempest tests to test
- **Method**: using devstack to pull in openstack components (which pulls in the patchset under test, then run tempest tests
- **OpenStack Programs**: Neutron, Tempest, Devstack
- **Current Status**: in production, non-voting

---
