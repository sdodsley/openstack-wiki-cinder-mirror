---
title: "ThirdPartySystems/HPE Storage CI"
source: https://wiki.openstack.org/wiki/ThirdPartySystems/HPE_Storage_CI
wayback: https://web.archive.org/web/20240716201554/https://wiki.openstack.org/wiki/ThirdPartySystems/HPE_Storage_CI
content_first_captured: 2024-07-16
content_last_captured: 2026-08-29
wiki_revision_id: 184236
categories: "ThirdPartySystems"
distinct_versions_archived: 4
---

# ThirdPartySystems/HPE Storage CI

**3rd party system:** HPE Storage CI

- **Gerrit Account**: hp-storage-blr-ci
- **Contact Information**: senthil.vasudevan@hpe.com, raghavendra-uddhav.tilay@hpe.com, irc: raghavendrat, msdu-openstack@groups.ext.hpe.com
- **Intent**: Test Openstack with HPE Cinder drivers using storage arrays
- **Structure**: Nodepool, Zuul, Jenkins, fully upstream components with local configuration (<http://docs.openstack.org/infra/openstackci/third_party_ci.html>)
- **Method**: Using Zuul to connect to Gerrit
- **OpenStack Programs**: cinder, manila, os-brick
- **Current Status**: enabled, non-voting

---

**Recheck trigger:** "run-HPE Storage CI"
