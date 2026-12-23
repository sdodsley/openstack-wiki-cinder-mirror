---
title: "ThirdPartySystems/TOYOU TYDS CI"
source: https://wiki.openstack.org/wiki/ThirdPartySystems/TOYOU_TYDS_CI
wayback: https://web.archive.org/web/20230922082217/https://wiki.openstack.org/wiki/ThirdPartySystems/TOYOU_TYDS_CI
content_first_captured: 2023-09-22
content_last_captured: 2026-08-29
wiki_revision_id: 183404
categories: "ThirdPartySystems"
---

# ThirdPartySystems/TOYOU TYDS CI

**3rd party system:** TOYOU TYDS CI

- **Gerrit Account**: lichenxin, wurenchao
- **Contact Information**: wurc@toyou.com.cn,caiql@toyou.com.cn
- **Intent**: Test TOYOU NetStor TYDS Driver
- **Structure**: Jenkins, Gerrit Trigger, DevStack, Tempest
- **Method**: Use Gerrit Trigger to trigger on Cinder commits, trigger Jenkins job to run DevStack, then Tempest volume API and basic scenario tests.
- **OpenStack Programs**: Cinder
- **Current Status**: non-voting, enabled

---
