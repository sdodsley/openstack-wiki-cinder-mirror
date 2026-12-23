---
title: "ThirdPartySystems/HPMSA CI"
source: https://wiki.openstack.org/wiki/ThirdPartySystems/HPMSA_CI
wayback: https://web.archive.org/web/20190819225212/https://wiki.openstack.org/wiki/ThirdPartySystems/HPMSA_CI
content_first_captured: 2019-08-19
content_last_captured: 2026-08-29
wiki_revision_id: 159197
categories: "ThirdPartySystems"
---

# ThirdPartySystems/HPMSA CI

**3rd party system:** HPMSA CI

- **Gerrit Account**: hpmsa-ci
- **Contact Information**: cinder@tristero.net
- **Intent**: Provide CI for HPE MSA FC and iSCSI drivers
- **Structure**: packer/sos-ci/ansible
- **Method**: sos-ci invokes ansible to run tempest tests against FC and iSCSI configurations
- **OpenStack Programs**: cinder
- **Current Status**: running

---

**Recheck trigger:** run-hpmsa-ci
