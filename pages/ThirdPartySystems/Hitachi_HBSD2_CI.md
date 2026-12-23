---
title: "ThirdPartySystems/Hitachi HBSD2 CI"
source: https://wiki.openstack.org/wiki/ThirdPartySystems/Hitachi_HBSD2_CI
wayback: https://web.archive.org/web/20190819222636/https://wiki.openstack.org/wiki/ThirdPartySystems/Hitachi_HBSD2_CI
content_first_captured: 2019-08-19
content_last_captured: 2019-08-19
wiki_revision_id: 145952
categories: "ThirdPartySystems"
distinct_versions_archived: 2
---

# ThirdPartySystems/Hitachi HBSD2 CI

**3rd party system:** Hitachi HBSD2 CI

- **Gerrit Account**: hitachi-hbsd2-ci
- **Contact Information**: OpenStackCI2@hds.com IRC: erlon, adrianofr, lseki
- **Intent**: Ensure that OpenStack will run properly with Hitachi HBSD driver using HORCM
- **Structure**: VMWare, Zuul, Jenkins, fully upstream components with local configuration
- **Method**: Using Zuul to connect to Gerrit
- **OpenStack Programs**: Cinder and Tempest
- **Current Status**: enabled, non-voting

---

**Recheck trigger:** "run hbsd2-ci"
