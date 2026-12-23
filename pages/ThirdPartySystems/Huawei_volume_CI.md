---
title: "ThirdPartySystems/Huawei volume CI"
source: https://wiki.openstack.org/wiki/ThirdPartySystems/Huawei_volume_CI
wayback: https://web.archive.org/web/20161204125538/https://wiki.openstack.org/wiki/ThirdPartySystems/Huawei_volume_CI
content_first_captured: 2016-12-04
content_last_captured: 2019-07-22
wiki_revision_id: 127931
categories: "ThirdPartySystems"
---

# ThirdPartySystems/Huawei volume CI

**3rd party system:** Huawei volume CI

- **Gerrit Account**: huawei-volume-ci
- **Contact Information**: huanan<huanan@huawei.com>
- **Intent**: Test Huawei volume driver
- **Structure**: Zuul, Gearman, Nodepool, Jenkins, DevStack, Tempest
- **Method**: Use Zuul to trigger on Cinder commits, trigger Jenkins job to run DevStack, then Tempest volume API and basic scenario tests.
- **OpenStack Programs**: Cinder
- **Current Status**: enabled

---

**Recheck trigger:** "run-huawei-volume"
