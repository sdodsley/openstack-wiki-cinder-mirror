---
title: "ThirdPartySystems/Pengyun Cinder CI"
source: https://wiki.openstack.org/wiki/ThirdPartySystems/Pengyun_Cinder_CI
wayback: https://web.archive.org/web/20191216072307/https://wiki.openstack.org/wiki/ThirdPartySystems/Pengyun_Cinder_CI
content_first_captured: 2019-12-16
content_last_captured: 2019-12-16
wiki_revision_id: 172145
---

# ThirdPartySystems/Pengyun Cinder CI

|  |  |
| --- | --- |
| Gerrit Account | pengyun |
| Contact | openstack-cinder@pengyunnetwork.com |
| Intent | Test Cinder changes against Zettastor Block Storage |
| Structure | ansible installed [sos-ci](https://github.com/j-griffith/sos-ci%20sos-ci) setup with some modifications |
| Method | sos-ci monitors Gerrit event stream and triggers test builds, ansible based installation in Devstack instances, running volume related tempest tests vs. Cinder changes |
| Programs | Cinder |
| Status | enabled |
| Recheck trigger | run-PENGYUN Zettastor CI |
