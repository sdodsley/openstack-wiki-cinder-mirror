---
title: "ThirdPartySystems/NEC V Cinder CI"
source: https://wiki.openstack.org/wiki/ThirdPartySystems/NEC_V_Cinder_CI
wayback: https://web.archive.org/web/20240624043721/https://wiki.openstack.org/wiki/ThirdPartySystems/NEC_V_Cinder_CI
content_first_captured: 2024-06-24
content_last_captured: 2024-06-24
wiki_revision_id: 184345
categories: "ThirdPartySystems"
distinct_versions_archived: 2
---

# ThirdPartySystems/NEC V Cinder CI

**3rd party system:** NEC V Cinder CI

- **Gerrit Account**: nec--v-cinder-ci
- **Contact Information**: Naoki Saito(n-saito on IRC) / Email nec-v-cinder-ci@istorage.jp.nec.com
- **Intent**: Test cinder changes with tempest using the NEC Storage V series
- **Structure**: tempest, devstack and NEC Storage V100 (FC/iSCSI combo)
- **Method**: Each test run uses a fresh VM. The VM accesses an FC HBA via PCIe passthrough. After tempest tests are completed, logs are copied to the log server and the used VM is destroyed.
- **OpenStack Programs**: Cinder
- **Current Status**: enabled, non-voting

---
