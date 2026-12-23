---
title: "ThirdPartySystems/NetApp FC CI"
source: https://wiki.openstack.org/wiki/ThirdPartySystems/NetApp_FC_CI
wayback: https://web.archive.org/web/20191015232923/https://wiki.openstack.org/wiki/ThirdPartySystems/NetApp_FC_CI
content_first_captured: 2019-10-15
content_last_captured: 2019-10-15
wiki_revision_id: 98809
categories: "ThirdPartySystems"
---

# ThirdPartySystems/NetApp FC CI

**3rd party system:** NetApp FC CI

- **Gerrit Account**: netapp-fc-ci
- **Contact Information**: xdl-openstack-jenkins@netapp.com, andrew.kerr@netapp.com (akerr), alex.meade@netapp.com (ameade)
- **Intent**: Test Openstack with NetApp Fibre Channel Cinder drivers using storage arrays
- **Structure**: Nodepool, Zuul, Jenkins, modified upstream components with local configuration
- **Method**: Using Zuul to connect to Gerrit
- **OpenStack Programs**: Cinder
- **Current Status**: now merged with the 'netapp-ci' system

---

**Recheck trigger:** "run-netapp-ci"
