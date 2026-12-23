---
title: "ThirdPartySystems/Nexenta Manila CI"
source: https://wiki.openstack.org/wiki/ThirdPartySystems/Nexenta_Manila_CI
wayback: https://web.archive.org/web/20161204125210/https://wiki.openstack.org/wiki/ThirdPartySystems/Nexenta_Manila_CI
content_first_captured: 2016-12-04
content_last_captured: 2019-08-19
wiki_revision_id: 104575
categories: "ThirdPartySystems"
---

# ThirdPartySystems/Nexenta Manila CI

**3rd party system:** Nexenta Manila CI

- **Gerrit Account**: Nexenta_manila_ci
- **Contact Information**: alexey.khodos@nexenta.com, ilya@nexenta.com
- **Intent**: CI for testing Nexenta Manila share backend driver
- **Structure**: uses sos-ci, (ansible) and my own OpenStack Private Cloud
- **Method**: Monitor gerrit stream, deploy instance, fire up devstack with current cinder patch, run dsvm-full using NexentaStor as backend device for Manila
- **OpenStack Programs**: Manila
- **Current Status**: testing

---
