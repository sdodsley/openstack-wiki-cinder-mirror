---
title: "ThirdPartySystems/IBM xCAT CI"
source: https://wiki.openstack.org/wiki/ThirdPartySystems/IBM_xCAT_CI
wayback: https://web.archive.org/web/20161204124428/https://wiki.openstack.org/wiki/ThirdPartySystems/IBM_xCAT_CI
content_first_captured: 2016-12-04
content_last_captured: 2019-08-24
wiki_revision_id: 62342
---

# ThirdPartySystems/IBM xCAT CI

- IBM xCAT CI
- **Gerrit Account**: ibm-xcat-ci
- **Contact Information**: chenglch@cn.ibm.com IRC:chenglch, linggao@us.ibm.com, xcat@cn.ibm.com
- **Intent**: Ensure that OpenStack will run properly with IBM ipminative driver
- **Structure**: Zuul, Jenkins, Devstack-gate, Tempest, Custom Scripts
- **Method**: Using Zuul to connect to Gerrit, each test will spawn a fresh VM. Custom Scripts will run test case on real machine<br>to test hardware control
- **OpenStack Programs**: Ironic
- **Current Status**: production, testing,non-voting
