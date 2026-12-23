---
title: "ThirdPartySystems/Hitachi HBSD CI"
source: https://wiki.openstack.org/wiki/ThirdPartySystems/Hitachi_HBSD_CI
wayback: https://web.archive.org/web/20190823062808/https://wiki.openstack.org/wiki/ThirdPartySystems/Hitachi_HBSD_CI
content_first_captured: 2019-08-23
content_last_captured: 2019-08-23
wiki_revision_id: 145951
categories: "ThirdPartySystems"
distinct_versions_archived: 2
---

# ThirdPartySystems/Hitachi HBSD CI

**3rd party system:** Hitachi HBSD CI

- **Gerrit Account**: hitachi-hbsd-ci
- **Contact Information**: OpenStackCI@hds.com IRC: erlon, adrianofr, lseki
- **Intent**: Ensure that OpenStack will run properly with Hitachi HBSD driver using SNM2
- **Structure**: VMWare, Zuul, Jenkins, fully upstream components with local configuration
- **Method**: Using Zuul to connect to Gerrit
- **OpenStack Programs**: Cinder and Tempest
- **Current Status**: enabled, non-voting

---

**Recheck trigger:** "run hbsd-ci"
