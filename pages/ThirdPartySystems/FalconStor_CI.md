---
title: "ThirdPartySystems/FalconStor CI"
source: https://wiki.openstack.org/wiki/ThirdPartySystems/FalconStor_CI
wayback: https://web.archive.org/web/20190822220021/https://wiki.openstack.org/wiki/ThirdPartySystems/FalconStor_CI
content_first_captured: 2019-08-22
content_last_captured: 2019-08-22
wiki_revision_id: 154186
categories: "ThirdPartySystems"
distinct_versions_archived: 2
---

# ThirdPartySystems/FalconStor CI

**3rd party system:** FalconStor CI

- **Gerrit Account**: falconstor-ci
- **Contact Information**: openstack-ci@falconstor.com
- **Intent**: Test cinder patches against volume driver for FalconStor FreeStor Storage Server.
- **Structure**: Zuul, Jenkins, Nodepool, Upstream components with custom config, Tempest, Devstack
- **Method**: Zuul triggered by Gerrit. Jenkins runs tempest volume tests and posts results to Gerrit. Leave a comment with the words "run-FalconStor" to manually re-trigger a test job.
- **OpenStack Programs**: Cinder, Tempest, Devstack, Devstack-gate
- **Current Status**: enabled

---

**Recheck trigger:** "run-FalconStor" or "recheck"  
  
**** Maintenance ****  
3/1/2017: CI in maintenance mode for Ubuntu 16.04 LTS upgrade. Back online on 3/13/17 and is stable.  
2/3/2017: CI in maintenance mode for scheduled electric power transfer. Maintenance done and back online on 2/6/17.  
1/25/2017: CI in maintenance mode for hardware failure. Maintenance done and back online on 1/27/17.  
1/20/2017: CI in maintenance mode for scheduled electric power transfer. Maintenance done and back online on 1/23/2017.  
12/1/2016: CI in silent mode for maintenance. Maintenance done and back to reporting on 12/2/2016.  
8/4/2016: CI in silent mode for maintenance. Expected to start voting on 8/5/2016. Maintenance done and back to voting on 8/5/2016.  
7/28/2016: CI had internal issues and sent many abnormal merge-failure emails to some patches. The issues have been resolved.  
  
Sorry for any inconvenience.
