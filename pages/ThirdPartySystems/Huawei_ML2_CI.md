---
title: "ThirdPartySystems/Huawei ML2 CI"
source: https://wiki.openstack.org/wiki/ThirdPartySystems/Huawei_ML2_CI
wayback: https://web.archive.org/web/20161204124031/https://wiki.openstack.org/wiki/ThirdPartySystems/Huawei_ML2_CI
content_first_captured: 2016-12-04
content_last_captured: 2019-08-18
wiki_revision_id: 65109
categories: "ThirdPartySystems"
---

# ThirdPartySystems/Huawei ML2 CI

**3rd party system:** Huawei ML2 CI

- **Gerrit Account**: huawei-ci
- **Contact Information**: huawei-openstack-ci@huawei.com, Xurong Yang <yangxurong@huawei.com>
- **Intent**: Test Huawei ML2 plugin (ml2_huawei)
- **Structure**: Zuul, Gearman, Nodepool, Jenkins, DevStack, Tempest
- **Method**: Use Zuul to trigger on Neutron commits, trigger Jenkins job to run DevStack, then Tempest network API and basic scenario tests.
- **OpenStack Programs**: Neutron
- **Current Status**: testing, non-voting

---
