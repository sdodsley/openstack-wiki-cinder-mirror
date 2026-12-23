---
title: "ThirdPartySystems/Huawei Manila CI"
source: https://wiki.openstack.org/wiki/ThirdPartySystems/Huawei_Manila_CI
wayback: https://web.archive.org/web/20161204122525/https://wiki.openstack.org/wiki/ThirdPartySystems/Huawei_Manila_CI
content_first_captured: 2016-12-04
content_last_captured: 2019-08-20
wiki_revision_id: 127933
categories: "ThirdPartySystems"
---

# ThirdPartySystems/Huawei Manila CI

**3rd party system:** Huawei Manila CI

- **Gerrit Account**: huawei-manila-ci
- **Contact Information**: huanan<huanan@huawei.com>
- **Intent**: Test Huawei Manila driver
- **Structure**: Zuul, Gearman, Nodepool, Jenkins, DevStack, Tempest
- **Method**: Use Zuul to trigger on Manila commits, trigger Jenkins job to run DevStack, then Tempest share API and basic scenario tests.
- **OpenStack Programs**: Manila
- **Current Status**: enabled

---

**Recheck trigger:** "run-huawei-manila"
