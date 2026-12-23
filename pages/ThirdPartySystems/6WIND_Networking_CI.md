---
title: "ThirdPartySystems/6WIND Networking CI"
source: https://wiki.openstack.org/wiki/ThirdPartySystems/6WIND_Networking_CI
wayback: https://web.archive.org/web/20161204124716/https://wiki.openstack.org/wiki/ThirdPartySystems/6WIND_Networking_CI
content_first_captured: 2016-12-04
content_last_captured: 2026-09-02
wiki_revision_id: 93822
categories: "ThirdPartySystems"
---

# ThirdPartySystems/6WIND Networking CI

**3rd party system:** Name of 3rd party system

- **Gerrit Account**: openstack-networking-ci
- **Contact Information**: Francesco Santoro <francesco.santoro@6wind.com>, Maxime Leroy <maxime.leroy@6wind.com>, Vincent Jardin <vincent.jardin@6wind.com>
- **Intent**: Continous testing of networking-6wind Neutron plugin
- **Structure**: Jenkins/Zuul Trigger, devstack, tempest
- **Method**: Receive events from Gerrit via Zuul; Deploy a VM, apply the patch and install devstack; Run tempest tests
- **OpenStack Programs**: Neutron, Nova, Tempest, Devstack
- **Current Status**: testing

---
