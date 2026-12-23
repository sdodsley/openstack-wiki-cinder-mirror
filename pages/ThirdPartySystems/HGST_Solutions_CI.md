---
title: "ThirdPartySystems/HGST Solutions CI"
source: https://wiki.openstack.org/wiki/ThirdPartySystems/HGST_Solutions_CI
wayback: https://web.archive.org/web/20190822174145/https://wiki.openstack.org/wiki/ThirdPartySystems/HGST_Solutions_CI
content_first_captured: 2019-08-22
content_last_captured: 2026-08-15
wiki_revision_id: 151747
categories: "ThirdPartySystems"
distinct_versions_archived: 2
---

# ThirdPartySystems/HGST Solutions CI

**3rd party system:** HGST Solutions CI

- **Gerrit Account**: hgst-solutions-ci
- **Contact Information**: Earle F. Philhower, III <earle.philhower.iii@hgst.com>
- **Intent**: CI system running HGST Flash Software Suite to verify OpenStack Cinder and OS-Brick.
- **Structure**: OpenStack Mitaka 1-node box under Ubuntu 16.04, 32 cores, 32GB DRAM, 550GB FlashMAX II SSD for Nova instances. Tempest concurrency of 3.
- **Method**: Standard os-ext-testing setup courtesy of rasselin. VMs start up, create a loopback SSD inside them, the HGST driver software is installed, devstack-gate run using TEMPEST_DRIVER=hgst, regex="volume" and appropriate options.
- **OpenStack Programs**: Cinder, OS-Brick
- **Current Status**: Enabled, updated 3/3/2007 to Xenial for devstack image.

---

**Recheck trigger**="rerun-HGST" (no quotes)
