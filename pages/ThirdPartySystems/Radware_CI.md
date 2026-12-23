---
title: "ThirdPartySystems/Radware CI"
source: https://wiki.openstack.org/wiki/ThirdPartySystems/Radware_CI
wayback: https://web.archive.org/web/20190822160800/https://wiki.openstack.org/wiki/ThirdPartySystems/Radware_CI
content_first_captured: 2019-08-22
content_last_captured: 2026-09-07
wiki_revision_id: 145054
categories: "ThirdPartySystems"
distinct_versions_archived: 2
---

# ThirdPartySystems/Radware CI

**3rd party system:** Radware CI

- **Gerrit Account**: radware3rdparty
- **Contact Information**: OpenStack3RDPartyTesting@radware.com
- **Intent**: Continuously testing Radware's LBaas driver with each relevant change.
- **Structure**: Jenkins, Gerrit plugin, Devstack, Tempest, Log server.
- **Method**: Jenkins Gerrit plugin listens to events and triggers a new build -> Jenkins job creates new Devstack Environment with Radware lbaas and the new change -> Running tempest -> If test failed copy all logs.
- **OpenStack Programs**: Neutron
- **Current Status**: voting

---
