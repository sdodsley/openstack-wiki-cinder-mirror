---
title: "ThirdPartySystems/DellEMC PowerVault ME CI"
source: https://wiki.openstack.org/wiki/ThirdPartySystems/DellEMC_PowerVault_ME_CI
wayback: https://web.archive.org/web/20210128042453/https://wiki.openstack.org/wiki/ThirdPartySystems/DellEMC_PowerVault_ME_CI
content_first_captured: 2021-01-28
content_last_captured: 2021-01-28
wiki_revision_id: 176620
categories: "ThirdPartySystems"
---

# ThirdPartySystems/DellEMC PowerVault ME CI

**3rd party system:** DellEMC PowerVault ME CI

- **Gerrit Account**: dellpvme-ci
- **Contact Information**: cinder+dellpvme@tristero.net
- **Intent**: Ensure that OpenStack will run properly with Dell EMC PowerVault ME Series storage arrays
- **Structure**: sos-ci derivative
- **Method**: sos-ci monitors gerrit and uses ansible to run tempest tests against PowerVault arrays
- **OpenStack Programs**: cinder
- **Current Status**: under construction, non-voting

---

**Recheck trigger:** "run-dellpvme-ci"
