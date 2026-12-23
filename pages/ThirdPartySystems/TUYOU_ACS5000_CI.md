---
title: "ThirdPartySystems/TUYOU ACS5000 CI"
source: https://wiki.openstack.org/wiki/ThirdPartySystems/TUYOU_ACS5000_CI
wayback: https://web.archive.org/web/20210228104636/https://wiki.openstack.org/wiki/ThirdPartySystems/TUYOU_ACS5000_CI
content_first_captured: 2021-02-28
content_last_captured: 2021-02-28
wiki_revision_id: 176634
categories: "ThirdPartySystems"
---

# ThirdPartySystems/TUYOU ACS5000 CI

**3rd party system:** Name of 3rd party system

- **Gerrit Account**: TOYOU ACS5000 CI
- **Contact Information**: caiql@toyou.com.cn
- **Intent**: Ensure that OpenStack/Cinder will run properly with TOYOU ACS5000 driver
- **Structure**: Zuul, Gearman, Nodepool, Jenkins, DevStack, Tempest
- **Method**: Use Zuul to trigger on Cinder commits, trigger Jenkins job to run
- **OpenStack Programs**: Cinder
- **Current Status**: non-voting, disabled

---

**Recheck trigger:** "run-TOYOU ACS5000 CI"
