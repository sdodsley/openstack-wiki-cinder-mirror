---
title: "ThirdPartySystems/SandStone Storage CI"
source: https://wiki.openstack.org/wiki/ThirdPartySystems/SandStone_Storage_CI
wayback: https://web.archive.org/web/20260829133127/https://wiki.openstack.org/wiki/ThirdPartySystems/SandStone_Storage_CI
content_first_captured: 2026-08-29
content_last_captured: 2026-08-29
wiki_revision_id: 174534
categories: "ThirdPartySystems"
distinct_versions_archived: 2
---

# ThirdPartySystems/SandStone Storage CI

**3rd party system:** SandStone Storage CI

- **Gerrit Account**: SandStone Storage CI
- **Contact Information**: yangziguan@szsandstone.com
- **Intent**: Test SandStone Storage driver
- **Structure**: Zuul, Nodepool, Zookeeper, DevStack, Tempest
- **Method**: Use Zuul to trigger on Cinder commits, trigger job to run DevStack, then Tempest volume API and basic scenario tests.
- **OpenStack Programs**: Cinder
- **Current Status**: enabled

---
