---
title: "ThirdPartySystems/Seagate CI"
source: https://wiki.openstack.org/wiki/ThirdPartySystems/Seagate_CI
wayback: https://web.archive.org/web/20190822024158/https://wiki.openstack.org/wiki/ThirdPartySystems/Seagate_CI
content_first_captured: 2019-08-22
content_last_captured: 2026-08-29
wiki_revision_id: 171105
categories: "ThirdPartySystems"
---

# ThirdPartySystems/Seagate CI

**3rd party system:** Seagate CI

- **Gerrit Account**: seagate-ci
- **Contact Information**: cinder+seagate@tristero.net
- **Intent**: Provide CI for Seagate FC and iSCSI drivers
- **Structure**: packer/sos-ci/ansible
- **Method**: sos-ci invokes ansible to run tempest tests against FC and iSCSI configurations
- **OpenStack Programs**: cinder
- **Current Status**: running

---

**Recheck trigger:** run-seagate-ci
