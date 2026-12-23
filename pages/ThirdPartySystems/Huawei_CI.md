---
title: "ThirdPartySystems/Huawei CI"
source: https://wiki.openstack.org/wiki/ThirdPartySystems/Huawei_CI
wayback: https://web.archive.org/web/20191214050500/https://wiki.openstack.org/wiki/ThirdPartySystems/Huawei_CI
content_first_captured: 2019-12-14
content_last_captured: 2019-12-14
wiki_revision_id: 63373
categories: "ThirdPartySystems"
---

# ThirdPartySystems/Huawei CI

**3rd party system:** Huawei CI

- **Gerrit Account**: huawei-ci
- **Contact Information**: huawei-openstack-ci@huawei.com, Xurong Yang <yangxurong@huawei.com>
- **Intent**: Test Huawei ML2 plugin (ml2_huawei)
- **Structure**: Zuul, Gearman, Nodepool, Jenkins, DevStack, Tempest
- **Method**: Use Zuul to trigger on Neutron commits, trigger Jenkins job to run DevStack, then Tempest network API and basic scenario tests.
- **OpenStack Programs**: Neutron
- **Current Status**: testing, non-voting

---

**3rd party system:** Huawei CI

- **Gerrit Account**: huawei-ci
- **Contact Information**: huawei-openstack-ci@huawei.com, Zhang Ni <zhangni@huawei.com>
- **Intent**: Test Huawei SDS Hypervisor driver
- **Structure**: Zuul, Gearman, Nodepool, Jenkins, DevStack, Tempest
- **Method**: Use Zuul to trigger on Cinder commits, trigger Jenkins job to run DevStack, then Tempest volume API and basic scenario tests.
- **OpenStack Programs**: Cinder
- **Current Status**: testing, non-voting

---
