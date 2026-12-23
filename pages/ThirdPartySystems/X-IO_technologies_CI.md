---
title: "ThirdPartySystems/X-IO technologies CI"
source: https://wiki.openstack.org/wiki/ThirdPartySystems/X-IO_technologies_CI
wayback: https://web.archive.org/web/20190824064144/https://wiki.openstack.org/wiki/ThirdPartySystems/X-IO_technologies_CI
content_first_captured: 2019-08-24
content_last_captured: 2019-08-24
wiki_revision_id: 145500
categories: "ThirdPartySystems"
distinct_versions_archived: 2
---

# ThirdPartySystems/X-IO technologies CI

**3rd party system:** X-IO OpenStack CI

- **Gerrit Account**: xio-ise-iscsi-ci
- **Contact Information**: openstack-ci@x-io.com
- **Intent**: Ensure that OpenStack will run properly with FC and ISCSI ISE.
- **Structure**: Zuul, Jenkins, fully upstream components with local configuration
- **Method**: Using Zuul to connect to Gerrit
- **OpenStack Programs**: Cinder and Tempest
- **Current Status**: Operational

---

**Recheck trigger:** "recheck x-io"
