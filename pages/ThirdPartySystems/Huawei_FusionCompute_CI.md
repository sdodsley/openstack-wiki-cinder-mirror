---
title: "ThirdPartySystems/Huawei FusionCompute CI"
source: https://wiki.openstack.org/wiki/ThirdPartySystems/Huawei_FusionCompute_CI
wayback: https://web.archive.org/web/20190821073800/https://wiki.openstack.org/wiki/ThirdPartySystems/Huawei_FusionCompute_CI
content_first_captured: 2019-08-21
content_last_captured: 2026-09-04
wiki_revision_id: 134120
categories: "ThirdPartySystems"
---

# ThirdPartySystems/Huawei FusionCompute CI

**3rd party system:** Huawei FusionCompute CI

- **Gerrit Account**: huawei-fusioncompute-ci
- **Contact Information**: zhidong<zhidong@huawei.com>
- **Intent**: Test Huawei FusionCompute driver
- **Structure**: Zuul, Gearman, Nodepool, Jenkins, DevStack, Tempest
- **Method**: Use Gerrit trigger to trigger on Nova commits, trigger Jenkins job to run DevStack, then Tempest share API and basic scenario tests.
- **OpenStack Programs**: Nova
- **Current Status**: testing

---
