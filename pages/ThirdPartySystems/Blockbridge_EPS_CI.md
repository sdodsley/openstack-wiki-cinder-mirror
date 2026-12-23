---
title: "ThirdPartySystems/Blockbridge EPS CI"
source: https://wiki.openstack.org/wiki/ThirdPartySystems/Blockbridge_EPS_CI
wayback: https://web.archive.org/web/20190824011040/https://wiki.openstack.org/wiki/ThirdPartySystems/Blockbridge_EPS_CI
content_first_captured: 2019-08-24
content_last_captured: 2019-08-24
wiki_revision_id: 151834
categories: "ThirdPartySystems"
distinct_versions_archived: 2
---

# ThirdPartySystems/Blockbridge EPS CI

**3rd party system:** Blockbridge EPS CI

- **Gerrit Account**: blockbridge
- **Contact Information**: openstack-ci@blockbridge.com, Joshua Huber <jhuber@blockbridge.com>, IRC: uberjay
- **Intent**: To test openstack cinder with the Blockbridge EPS iSCSI driver against the Blockbridge storage software.
- **Structure**: Nodepool, Zuul, Jenkins and devstack, based on the os-ext-testing repository. (<https://github.com/rasselin/os-ext-testing>)
- **Method**: Zuul watches the Gerrit event stream and triggers the dsvm-tempest-blockbridge Jenkins job. Devstack test nodes with embedded Blockbridge software are created on demand by nodepool.
- **OpenStack Programs**: Cinder
- **Current Status**: maintenance; System currently down and in the process of migrating to a openstack-infra project-config based CI setup. Was previously using os-ext-testing based system.

---

**Recheck trigger:** "recheck blockbridge"
