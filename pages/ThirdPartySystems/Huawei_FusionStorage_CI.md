---
title: "ThirdPartySystems/Huawei FusionStorage CI"
source: https://wiki.openstack.org/wiki/ThirdPartySystems/Huawei_FusionStorage_CI
wayback: https://web.archive.org/web/20240910030714/https://wiki.openstack.org/wiki/ThirdPartySystems/Huawei_FusionStorage_CI
content_first_captured: 2024-09-10
content_last_captured: 2026-08-29
wiki_revision_id: 160147
categories: "ThirdPartySystems"
---

# ThirdPartySystems/Huawei FusionStorage CI

**3rd party system:** Huawei FusionStorage CI

- **Gerrit Account**: Huawei FusionStorage CI
- **Contact Information**: kongfanshen@huawei.com
- **Intent**: Test Huawei FusionStorage driver
- **Structure**: Zuul, Gearman, Nodepool, Jenkins, DevStack, Tempest
- **Method**: Use Zuul to trigger on Cinder commits, trigger Jenkins job to run DevStack, then Tempest volume API and basic scenario tests.
- **OpenStack Programs**: Cinder
- **Current Status**: enabled

---

**Recheck trigger:** "run huawei-fusionstorage-ci"
