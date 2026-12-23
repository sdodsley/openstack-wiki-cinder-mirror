---
title: "ThirdPartySystems/SolidFire CI"
source: https://wiki.openstack.org/wiki/ThirdPartySystems/SolidFire_CI
wayback: https://web.archive.org/web/20161204124107/https://wiki.openstack.org/wiki/ThirdPartySystems/SolidFire_CI
content_first_captured: 2016-12-04
content_last_captured: 2019-08-19
wiki_revision_id: 98015
categories: "ThirdPartySystems"
---

# ThirdPartySystems/SolidFire CI

**3rd party system:** SolidFire CI

- **Gerrit Account**: sfci
- **Contact Information**: john.griffith@solidfire.com, openstack.ci@solidfire.com
- **Intent**: Third party CI for SolidFire
- **Structure**: uses sos-ci, (ansible) and my own OpenStack Private Cloud
- **Method**: Monitor gerrit stream, deploy instance, fire up devstack with current cinder patch, run dsvm-full using SolidFire as backend device for Cinder
- **OpenStack Programs**: Cinder
- **Current Status**: in production

---

**Recheck trigger:** "recheck-solidfire"
