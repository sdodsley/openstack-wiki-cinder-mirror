---
title: "ThirdPartySystems/Hitachi HNAS CI"
source: https://wiki.openstack.org/wiki/ThirdPartySystems/HDS_HNAS_CI
wayback: https://web.archive.org/web/20191114191758/https://wiki.openstack.org/wiki/ThirdPartySystems/HDS_HNAS_CI
content_first_captured: 2019-11-14
content_last_captured: 2019-11-14
wiki_revision_id: 145953
categories: "ThirdPartySystems"
redirected_from: "ThirdPartySystems/HDS HNAS CI"
---

# ThirdPartySystems/Hitachi HNAS CI

**3rd party system:** HDS HNAS CI

- **Gerrit Account**: hds-hnas-ci
- **Contact Information**: OpenstackDevelopment@hds.com IRC: erlon, adrianofr, lseki
- **Intent**: Ensure that OpenStack will run properly with Hitachi HNAS driver
- **Structure**: VMWare, Zuul, Jenkins, fully upstream components with local configuration
- **Method**: Using Zuul to connect to Gerrit
- **OpenStack Programs**: Cinder and Tempest
- **Current Status**: enabled, non-voting

---

**Recheck trigger:** "run hnas-ci"
