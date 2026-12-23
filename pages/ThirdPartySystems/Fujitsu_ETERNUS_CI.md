---
title: "ThirdPartySystems/Fujitsu ETERNUS CI"
source: https://wiki.openstack.org/wiki/ThirdPartySystems/Fujitsu_ETERNUS_CI
wayback: https://web.archive.org/web/20190722083110/https://wiki.openstack.org/wiki/ThirdPartySystems/Fujitsu_ETERNUS_CI
content_first_captured: 2019-07-22
content_last_captured: 2026-08-31
wiki_revision_id: 158685
categories: "ThirdPartySystems"
distinct_versions_archived: 2
---

# ThirdPartySystems/Fujitsu ETERNUS CI

**3rd party system:** Fujitsu ETERNUS CI

- **Gerrit Account**: Fujitsu_ETERNUS_CI
- **Contact Information**: fj-lsoft-eternusci@dl.jp.fujitsu.com<br>maintainer(s) in the above Mail-list: Takao, Indoh; Hironori, Shiina.
- **Intent**: Ensure that OpenStack will run properly with Fujitsu Eternus DX Cinder iSCSI Driver
- **Structure**: Nodepool, Zuul, Jenkins, fully upstream components with local configuration, Tempest, Devstack
- **Method**: Using Zuul to connect to Gerrit
- **OpenStack Programs**: Cinder, Tempest, Devstack, Devstack-gate
- **Current Status**: enabled, voting

---

**Recheck trigger:** "run-Fujitsu ETERNUS CI" and "recheck"  
Patches we are not testing:

```
       all-files-match-any:
         - ^.*\.rst$
         - ^doc/.*$
         - ^cinder/hacking/.*$
         - ^cinder/locale/.*$
         - ^cinder/tests/.*$
         - ^releasenotes/.*$
         - ^tools/.*$
         - ^tox.ini$
```

**Maintenance plan:** "2017/12/28 3:00am - 2018/01/04 3:00am(UTC)"  
Sorry for inconvenience.

**Other Fujitsu CI systems:**

- Fujitsu C-Fabric CI

[https://wiki.openstack.org/wiki/ThirdPartySystems/Fujitsu_C-Fabric_CI](Fujitsu_C-Fabric_CI.md)

- Fujitsu iRMC CI

[https://wiki.openstack.org/wiki/ThirdPartySystems/Fujitsu_iRMC_CI](Fujitsu_iRMC_CI~2.md)

- Fujitsu ISM CI

[https://wiki.openstack.org/wiki/ThirdPartySystems/Fujitsu_ISM_CI](Fujitsu_ISM_CI.md)
