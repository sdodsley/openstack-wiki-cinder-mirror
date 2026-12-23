---
title: "ThirdPartySystems/IBM STORAGE CI"
source: https://wiki.openstack.org/wiki/ThirdPartySystems/IBM_STORAGE_CI
wayback: https://web.archive.org/web/20190720154421/https://wiki.openstack.org/wiki/ThirdPartySystems/IBM_STORAGE_CI
content_first_captured: 2019-07-20
content_last_captured: 2024-09-10
wiki_revision_id: 149160
categories: "ThirdPartySystems"
---

# ThirdPartySystems/IBM STORAGE CI

**3rd party system:** IBM Storage CI

- **Gerrit Account**: ibm_storage_ci
- **Contact Information**: isaacb@il.ibm.com
- **Intent**: Cinder Continuous Integration for the following IBM storage arrays: XIV
- **Structure**: Puppet, Nodepool, Zuul, Jenkins, fully upstream components with local configuration
- **Method**: Monitoring Gerrit stream, trigger Jenkins with fresh instance. Run devstack with current Cinder patch
- **OpenStack Programs**: Cinder
- **Current Status**: enabled, non-voting

---
