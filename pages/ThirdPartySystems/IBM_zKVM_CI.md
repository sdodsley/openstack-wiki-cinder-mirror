---
title: "ThirdPartySystems/IBM zKVM CI"
source: https://wiki.openstack.org/wiki/ThirdPartySystems/IBM_zKVM_CI
wayback: https://web.archive.org/web/20260901201227/https://wiki.openstack.org/wiki/ThirdPartySystems/IBM_zKVM_CI
content_first_captured: 2026-09-01
content_last_captured: 2026-09-01
wiki_revision_id: 166513
categories: "ThirdPartySystems"
---

# ThirdPartySystems/IBM zKVM CI

**3rd party system:** IBM zKVM CI

- **Gerrit Account**: ibm-zkvm-ci
- **Contact Information**: Cathy Zhang (mail: *bjzhjing@linux.vnet.ibm.com*, IRC: *Cathyz*), or just zkvm-ci@linux.vnet.ibm.com
- **Intent**: Ensure that OpenStack will run properly on KVM on z Systems (s390x architecture)
- **Structure**: Zuul, Jenkins, Nodepool, fully upstream components with local configuration
- **Method**: Using Zuul to connect to Gerrit
- **OpenStack Programs**: nova (tempest.api.compute & tempest.scenario)
- **Current Status**: reporting, non-voting. Please see ci-watch for current status: <http://ci-watch.tintri.com/project?project=nova&time=7+days>

---
