---
title: "ThirdPartySystems/Vedams SCST CI"
source: https://wiki.openstack.org/wiki/ThirdPartySystems/Vedams_SCST_CI
wayback: https://web.archive.org/web/20161204125534/https://wiki.openstack.org/wiki/ThirdPartySystems/Vedams_SCST_CI
content_first_captured: 2016-12-04
content_last_captured: 2019-08-18
wiki_revision_id: 98079
categories: "ThirdPartySystems"
---

# ThirdPartySystems/Vedams SCST CI

**3rd party system:** Name of 3rd party system

- **Gerrit Account**: venkatakrishna
- **Contact Information**: Venkata Krishna (irc: krishna_vedams, email: venkatakrishnat@vedams.com),Nikesh Mahalka (irc: nikeshm, email: nikeshmahalka@vedams.com)
- **Intent**: To test new cinder patches against LVM system using SCST Target helper
- **Structure**: using SOSCI (<https://github.com/j-griffith/sos-ci>)
- **Method**: This CI monitors Gerrit Stream with OpenStack Third Party CI account and launch nova instances on getting desired gerrit events and run tempest volume tests
- **OpenStack Programs**: cinder
- **Current Status**: operational

---

**Recheck trigger:** 'recheck scst'
