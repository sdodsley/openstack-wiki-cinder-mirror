---
title: "ThirdPartySystems/ProphetStor CI"
source: https://wiki.openstack.org/wiki/ThirdPartySystems/ProphetStor_CI
wayback: https://web.archive.org/web/20161204124533/https://wiki.openstack.org/wiki/ThirdPartySystems/ProphetStor_CI
content_first_captured: 2016-12-04
content_last_captured: 2026-08-29
wiki_revision_id: 129030
categories: "ThirdPartySystems"
---

# ThirdPartySystems/ProphetStor CI

**3rd party system:** ProphetStor CI

- **Gerrit Account**: prophetstor.ci
- **Contact Information**: Rick Chen(rick on IRC) / Email rick.chen@prophetstor.com
- **Intent**: Test cinder changes with tempest using the ProphetStor volume driver plugin
- **Structure**: zuul, tempest, devstack, customized version of devstack-gate
- **Method**: Each test run uses a fresh VM. devstack and OpenFlow controller run on a single node. After tempest tests are completed, logs are copied to the log server and the used VM is destroyed.
- **OpenStack Programs**: Cinder
- **Current Status**: enabled

---

**Recheck trigger:** "run ProphetStor CI"
