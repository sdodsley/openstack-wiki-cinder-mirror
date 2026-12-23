---
title: "ThirdPartySystems/HPE Storage BLR CI"
source: https://wiki.openstack.org/wiki/ThirdPartySystems/HPE_Storage_BLR_CI
wayback: https://web.archive.org/web/20191210154943/https://wiki.openstack.org/wiki/ThirdPartySystems/HPE_Storage_BLR_CI
content_first_captured: 2019-12-10
content_last_captured: 2019-12-10
wiki_revision_id: 130044
categories: "ThirdPartySystems"
---

# ThirdPartySystems/HPE Storage BLR CI

**3rd party system:** HPE Storage BLR CI

- **Gerrit Account**: hp-cinder-blr-ci
- **Contact Information**: hp.cinder.blr.ci@groups.ext.hpe.com, irc: cbader
- **Intent**: Test Openstack with HPE Cinder drivers using storage arrays
- **Structure**: Nodepool, Zuul, Jenkins, fully upstream components with local configuration (<http://docs.openstack.org/infra/openstackci/third_party_ci.html>)
- **Method**: Using Zuul to connect to Gerrit
- **OpenStack Programs**: cinder, manila, os-brick
- **Current Status**: enabled, non-voting, Currently being brought up to replace the HPE CI.

---

**Recheck trigger:** "run-HPE Storage BLR CI"
