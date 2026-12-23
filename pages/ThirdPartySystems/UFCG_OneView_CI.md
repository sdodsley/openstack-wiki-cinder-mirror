---
title: "ThirdPartySystems/UFCG OneView CI"
source: https://wiki.openstack.org/wiki/ThirdPartySystems/UFCG_OneView_CI
wayback: https://web.archive.org/web/20190819054913/https://wiki.openstack.org/wiki/ThirdPartySystems/UFCG_OneView_CI
content_first_captured: 2019-08-19
content_last_captured: 2026-09-04
wiki_revision_id: 153586
categories: "ThirdPartySystems"
distinct_versions_archived: 2
---

# ThirdPartySystems/UFCG OneView CI

**3rd party system:** UFCG OneView CI

- **Gerrit Account**: ufcg-oneview-ci
- **Contact Information**: Rafael Xavier <marcusrafael@lsd.ufcg.edu.br>, Ricardo Araujo <ricardo@lsd.ufcg.edu.br>, IRC: xavierr, ricardoas
- **Intent**: To continuously test power, management, deploy with iscsi_pxe_oneview driver and agent_pxe_oneview driver to all Ironic/drivers patches.
- **Structure**: Zuul, Jenkins, Nodepool, Gearman, DevStack, Tempest
- **Method**: At present, as part of the CI setup 3 jobs have been created as following:<br>**check-dsvm-ironic-oneview-power-and-management**<br>- An HP ProLiant BL460c Gen8 machine has been configured with KVM.<br>  - VM with Jenkins Master.<br>  - VM with Jenkins Slave to run power and management tests with fake_oneview driver.<br>- Using Zuul to intercept Gerrit event stream.<br>- Each test run uses a fresh devstack.<br>**dsvm-tempest-ironic-iscsi_pxe_oneview**<br>- An HP ProLiant BL460c Gen8 machine has been configured with KVM.<br>  - VM with Jenkins Master.<br>  - VM with Jenkins Slave to run deploy tests with iscsi pxe oneview driver.<br>- An HP ProLiant BL465c Gen8 machine to be the baremetal.<br>- Using Zuul to intercept Gerrit event stream.<br>- Each test run uses a fresh devstack.<br>**dsvm-tempest-ironic-agent_pxe_oneview**<br>- An HP ProLiant BL460c Gen8 machine has been configured with KVM.<br>  - VM with Jenkins Master.<br>  - VM with Jenkins Slave to run deploy tests with agent pxe oneview driver.<br>- An HP ProLiant BL465c Gen8 machine to be the baremetal.<br>- Using Zuul to intercept Gerrit event stream.<br>- Each test run uses a fresh devstack.
- **OpenStack Programs**: Ironic/drivers
- **Current Status**: enabled, non-voting To re-run the job on a patch, leave a comment with "oneview: recheck".

---
