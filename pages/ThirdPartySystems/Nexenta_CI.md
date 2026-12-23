---
title: "ThirdPartySystems/Nexenta CI"
source: https://wiki.openstack.org/wiki/ThirdPartySystems/Nexenta_CI
wayback: https://web.archive.org/web/20240528002350/https://wiki.openstack.org/wiki/ThirdPartySystems/Nexenta_CI
content_first_captured: 2024-05-28
content_last_captured: 2026-08-29
wiki_revision_id: 182316
categories: "ThirdPartySystems"
distinct_versions_archived: 3
---

# ThirdPartySystems/Nexenta CI

**3rd party system:** Nexenta CI

- **Gerrit Account**: nexentaci
- **Contact Information**: akhodos@tintri.com, alex.deiter@gmail.com
- **Intent**: Third party CI for NexentaStor
- **Structure**: Uses Ansible and a mix of VMware VMs and bare-metal
- **Method**: Monitor gerrit stream, deploy instance, fire up devstack with current cinder or manila patch, run dsvm-full using NexentaStor as backend device for Cinder/Manila
- **OpenStack Programs**: Cinder, Manila
- **Current Status**: reporting to gerrit

---

**Recheck trigger:** "run-nexentaci"
