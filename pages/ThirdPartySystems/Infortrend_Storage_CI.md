---
title: "ThirdPartySystems/Infortrend Storage CI"
source: https://wiki.openstack.org/wiki/ThirdPartySystems/Infortrend_Storage_CI
wayback: https://web.archive.org/web/20260905114326/https://wiki.openstack.org/wiki/ThirdPartySystems/Infortrend_Storage_CI
content_first_captured: 2026-09-05
content_last_captured: 2026-09-05
wiki_revision_id: 177965
categories: "ThirdPartySystems"
distinct_versions_archived: 3
---

# ThirdPartySystems/Infortrend Storage CI

**3rd party system:** Infortrend CI

- **Gerrit Account**: InfortrendCI
- **Contact Information**: Chengwei.Chou@infortrend.com, Bill.Sung@infortrend.com, Kuirong.Chen@infortrend.com
- **Intent**: Test tempest for volume and share driver on Infortrend Storage products
- **Structure**: Jenkins Job Builder, Zuul to receive gerrit events, Devstack, Tempest
- **Method**: Using Zuul to connect to Gerrit
- **OpenStack Programs**: Cinder, Manila
- **Current Status**: enabled, reporting to gerrit

---

**Common trigger:** "run Infortrend" **Recheck trigger:** "recheck Infortrend"
