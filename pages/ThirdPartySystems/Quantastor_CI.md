---
title: "ThirdPartySystems/Quantastor CI"
source: https://wiki.openstack.org/wiki/ThirdPartySystems/Quantastor_CI
wayback: https://web.archive.org/web/20190822152312/https://wiki.openstack.org/wiki/ThirdPartySystems/Quantastor_CI
content_first_captured: 2019-08-22
content_last_captured: 2019-08-22
wiki_revision_id: 169159
---

# ThirdPartySystems/Quantastor CI

|  |  |
| --- | --- |
| Gerrit Account | quantastor-ci |
| Contact | osnexus-quantastor@msystechnologies.com |
| Intent | Test Cinder changes against Quantastor SDS Platform |
| Structure | ansible installed [sos-ci](https://github.com/j-griffith/sos-ci) setup with some [modifications](https://gitlab.com/osnexus/sos-ci) |
| Method | sos-ci monitors Gerrit event stream and triggers test builds, ansible based installation in DevStack instances, running volume related tempest tests vs. Cinder changes |
| Programs | Cinder |
| status | enabled |
| Recheck trigger | run-OSNEXUS Quantastor CI |
