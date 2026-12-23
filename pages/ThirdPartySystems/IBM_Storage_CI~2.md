---
title: "ThirdPartySystems/IBM Storage CI"
source: https://wiki.openstack.org/wiki/ThirdPartySystems/IBM_Storage_CI
wayback: https://web.archive.org/web/20260829133203/https://wiki.openstack.org/wiki/ThirdPartySystems/IBM_Storage_CI
content_first_captured: 2026-08-29
content_last_captured: 2026-08-29
wiki_revision_id: 184969
categories: "ThirdPartySystems"
distinct_versions_archived: 2
---

# ThirdPartySystems/IBM Storage CI

**3rd party system:** IBM Storage CI

- **Gerrit Account**: ibm_storage_ci
- **Contact Information**: vivek.pandey11@ibm.com
- **Intent**: Cinder external CI for the following IBM storages: Spectrum Virtualize Family, DS8000
- **Structure**: Nodepool, Zuul, Ansible, fully upstream components with local configuration
- **Method**: Monitoring Gerrit stream, trigger zuul-executor with fresh instance from nodepool. Run devstack with current Cinder patch
- **OpenStack Programs**: Cinder
- **Current Status**: enabled, non-voting

---
