---
title: "ThirdPartySystems/TOYOU ACS5000 CI"
source: https://wiki.openstack.org/wiki/ThirdPartySystems/TOYOU_ACS5000_CI
wayback: https://web.archive.org/web/20210128062927/https://wiki.openstack.org/wiki/ThirdPartySystems/TOYOU_ACS5000_CI
content_first_captured: 2021-01-28
content_last_captured: 2021-01-28
wiki_revision_id: 177348
categories: "ThirdPartySystems"
---

# ThirdPartySystems/TOYOU ACS5000 CI

**3rd party system:** TOYOU ACS5000 CI

- **Gerrit Account**: caiqilong, yangheng
- **Contact Information**: caiql@toyou.com.cn, yangheng@toyou.com.cn
- **Intent**: Test TOYOU ACS5000 storage driver
- **Structure**: Zuul, Gearman, Nodepool, Jenkins, DevStack, Tempest
- **Method**: Use Zuul to trigger on Cinder commits, trigger Jenkins job to run DevStack, then Tempest volume API and basic scenario tests.
- **OpenStack Programs**: Cinder
- **Current Status**: non-voting, enabled

---
