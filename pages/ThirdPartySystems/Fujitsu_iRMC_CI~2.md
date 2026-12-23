---
title: "ThirdPartySystems/Fujitsu iRMC CI"
source: https://wiki.openstack.org/wiki/ThirdPartySystems/Fujitsu_iRMC_CI
wayback: https://web.archive.org/web/20190824000508/https://wiki.openstack.org/wiki/ThirdPartySystems/Fujitsu_iRMC_CI
content_first_captured: 2019-08-24
content_last_captured: 2019-08-24
wiki_revision_id: 158684
categories: "ThirdPartySystems"
distinct_versions_archived: 2
---

# ThirdPartySystems/Fujitsu iRMC CI

**3rd party system:** Fujitsu iRMC CI

- **Gerrit Account**: Fujitsu_iRMC_CI
- **Contact Information**: fj-lsoft-irmcci@dl.jp.fujitsu.com<br>maintainer(s) in the above Mail-list: Takao, Indoh; Naohiro, Tamura.
- **Intent**: Ensure that OpenStack will run properly with Fujitsu iRMC Driver
- **Structure**: Nodepool, Zuul, Jenkins, fully upstream components with local configuration, Tempest, Devstack
- **Method**: Using Zuul to connect to Gerrit
- **OpenStack Programs**: Ironic
- **Current Status**: testing in ci-sandbox

---

**Recheck trigger:** "fujitsu-irmc-recheck" and "recheck"

Patches we are not testing:

```
       all-files-match-any:
         - ^.*\.rst$
         - ^api-ref/.*$
         - ^doc/.*$
         - ^ironic/locale/.*$
         - ^ironic/tests/.*$
         - ^releasenotes/.*$
         - ^tools/.*$
         - ^tox.ini$
```

**Maintenance plan:** "2017/12/28 3:00am - 2018/01/04 3:00am(UTC)"  
Sorry for inconvenience.

**Other Fujitsu CI systems:**

- Fujitsu ETERNUS CI

[https://wiki.openstack.org/wiki/ThirdPartySystems/Fujitsu_ETERNUS_CI](Fujitsu_ETERNUS_CI.md)

- Fujitsu C-Fabric CI

[https://wiki.openstack.org/wiki/ThirdPartySystems/Fujitsu_C-Fabric_CI](Fujitsu_C-Fabric_CI.md)

- Fujitsu ISM CI

[https://wiki.openstack.org/wiki/ThirdPartySystems/Fujitsu_ISM_CI](Fujitsu_ISM_CI.md)
