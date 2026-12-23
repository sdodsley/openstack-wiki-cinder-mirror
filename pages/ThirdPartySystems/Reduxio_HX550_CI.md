---
title: "ThirdPartySystems/Reduxio HX550 CI"
source: https://wiki.openstack.org/wiki/ThirdPartySystems/Reduxio_HX550_CI
wayback: https://web.archive.org/web/20190819060656/https://wiki.openstack.org/wiki/ThirdPartySystems/Reduxio_HX550_CI
content_first_captured: 2019-08-19
content_last_captured: 2019-08-19
wiki_revision_id: 143298
categories: "ThirdPartySystems"
---

# ThirdPartySystems/Reduxio HX550 CI

**3rd party system:** Reduxio HX550 CI

- **Gerrit Account**: reduxio-devops
- **Contact Information**: noam@reduxio.com
- **Intent**: A CI system for verifying our cinder driver
- **Structure**: jenkins, zuul, nodepool, devstack, based on the opensource project-config.
- **Method**: Running one server with all CI software (jenkins zuul nodepool etc.) and another server with devstack - with default volume created using our cinder driver and backend storage.
- **OpenStack Programs**: cinder
- **Current Status**: CI system set up and awaiting verification

---
