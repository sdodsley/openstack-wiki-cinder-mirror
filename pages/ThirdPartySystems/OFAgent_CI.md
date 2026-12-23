---
title: "ThirdPartySystems/OFAgent CI"
source: https://wiki.openstack.org/wiki/ThirdPartySystems/OFAgent_CI
wayback: https://web.archive.org/web/20161204124221/https://wiki.openstack.org/wiki/ThirdPartySystems/OFAgent_CI
content_first_captured: 2016-12-04
content_last_captured: 2026-08-15
wiki_revision_id: 77681
categories: "ThirdPartySystems"
---

# ThirdPartySystems/OFAgent CI

**3rd party system:** OFAgent CI

- **Gerrit Account**: neutronryu
- **Contact Information**: YAMAMOTO Takashi <yamamoto@valinux.co.jp>, Fumihiko Kakuma <kakuma@valinux.co.jp>
- **Intent**: Test OFAgent mechanism driver, Ryu plugin
- **Structure**: Zuul, Gearman, Nodepool, Jenkins, DevStack, Tempest
- **Method**: Use Zuul to trigger on Neutron commits, trigger Jenkins job to run DevStack, then Tempest network API and basic scenario tests. <https://github.com/osrg/ryu-neutron-zuul-ci/tree/master/doc> (Installation documentation in Japanese)
- **OpenStack Programs**: Neutron
- **Current Status**: production, voting (+1 on success, -1 on failure)

---
