---
title: "ThirdPartySystems/HPE Proliant iLO drivers CI"
source: https://wiki.openstack.org/wiki/ThirdPartySystems/HPE_Proliant_iLO_drivers_CI
wayback: https://web.archive.org/web/20190822163100/https://wiki.openstack.org/wiki/ThirdPartySystems/HPE_Proliant_iLO_drivers_CI
content_first_captured: 2019-08-22
content_last_captured: 2019-08-22
wiki_revision_id: 164987
categories: "ThirdPartySystems"
distinct_versions_archived: 2
---

# ThirdPartySystems/HPE Proliant iLO drivers CI

## Overview

This article describes the CI test environment and setup details for HPE Proliant iLO drivers.

**3rd party system:** HPE Proliant CI

- **Gerrit Account**: proliantci
- **Contact Information**: ankit.kumar5@hpe.com paresh.sao@hpe.com.
- **Intent**: Ensure that OpenStack will run properly with HPE Proliant CI
- **Structure**: Zuul, Jenkins, fully upstream components with local configuration, Tempest, Devstack
- **Method**: Using Zuul to connect to Gerrit
- **OpenStack Programs**: Ironic
- **Current Status**: testing in ci-sandbox

---

**Recheck trigger:**ilorecheck

Patches we are not testing:

```
       all-files-match-any:
         - ^.*\.rst$
         - ^doc/.*$
         - ^ironic/tests/.*$
         - ^devstack/.*$
         - ^tools/.*$
         - ^tox.ini$
```

**Maintenance plan:** "None"

## Jobs

At present, as part of the CI setup 3 job has been created as following:

##### **hpe-gen9-dsvm-ironic-standalone-wholedisk-uefi-ilo-virtual-media-iscsi**

- In order to set up the third party CI, services like nova (by default), neutron, swift, ironic and tempest have been enabled.
- An **HPE DL320e Gen8** machine has been configured to act as the bare metal system.
- The configuration of different role playing parameters for this job is:

```
 hardware_type: ilo
 boot_interface: "ilo-virtual-media"
 deploy_interface: "iscsi"   
 boot mode: bios
 boot option: netboot
 partition image
 secure boot: no
```

- **test_baremetal_server_ops** is the tempest scenario test which gets run as part of this and it tests the basic provisioning on the bare metal system so configured.

##### **hpe-gen9-dsvm-ironic-standalone-wholedisk-uefi-ilo-pxe-direct**

- In order to set up the third party CI, services like nova (by default), neutron, swift, ironic and tempest have been enabled.
- An **HPE DL180 Gen9** machine has been configured to act as the bare metal system.
- The configuration of different role playing parameters for this job is:

```
 hardware_type: ilo
 boot_interface: "ilo-pxe"
 deploy_interface: "direct"  
 boot mode: uefi
 boot option: netboot
 partition image
 secure boot: yes
```

- **test_baremetal_server_ops** is the tempest scenario test which gets run as part of this and it tests the basic provisioning on the bare metal system so configured.

##### **hpe-gen9-dsvm-ironic-standalone-wholedisk-uefi-ilo-virtual-media-direct**

- In order to set up the third party CI, services like nova (by default), neutron, swift, ironic and tempest have been enabled.
- An **HPE DL180 Gen9** machine has been configured to act as the bare metal system.
- The configuration of different role playing parameters for this job is:

```
 hardware_type: ilo
 boot_interface: "ilo-virtual-media"
 deploy_interface: "direct"
 boot mode: uefi
 boot option: netboot
 partition image
 secure boot: yes
```

- **test_baremetal_server_ops** is the tempest scenario test which gets run as part of this and it tests the basic provisioning on the bare metal system so configured.
