---
title: "ThirdPartySystems/datera-ci"
source: https://wiki.openstack.org/wiki/ThirdPartySystems/datera-ci
wayback: https://web.archive.org/web/20161204123543/https://wiki.openstack.org/wiki/ThirdPartySystems/datera-ci
content_first_captured: 2016-12-04
content_last_captured: 2019-08-25
wiki_revision_id: 121504
categories: "ThirdPartySystems"
---

# ThirdPartySystems/datera-ci

**3rd party system:** Datera CI

- **Gerrit Account**: datera-ci
- **Contact Information**: mss@datera.io
- **Intent**: To test Cinder upstream patches against a real Datera storage cluster.
- **Structure**: python, aws
- **Method**: devstack/tempest vm talking to a Datera storage node.
- **OpenStack Programs**: Tempest, Cinder
- **Current Status**: enabled

---

**Recheck trigger:** "run-Datera"
