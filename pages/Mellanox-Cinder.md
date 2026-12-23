---
title: "Mellanox-Cinder"
source: https://wiki.openstack.org/wiki/Mellanox-Cinder
wayback: https://web.archive.org/web/20190717040843/https://wiki.openstack.org/wiki/Mellanox-Cinder
content_first_captured: 2019-07-17
content_last_captured: 2023-08-19
wiki_revision_id: 142309
distinct_versions_archived: 2
---

# Mellanox-Cinder

# Overview

Mellanox added iSCSI Extensions for RDMA (iSER) that does not need the TCP layer. Therefore, it provides lower latency and higher performance.  
It permits data to be transferred directly into and out of SCSI computer memory buffers, which connects computers to storage devices, without intermediate data copies.  
iSER is a server network protocol that extends the Internet Small Computer System Interface (iSCSI) protocol to use Remote Direct Memory Access (RDMA).  
  
Please contact Mellanox for further information and benchmark results.

## Installation

Provisioned through standard Cinder installation.

## Configuration

In order to enable iSER, adjust these values at **/etc/cinder/cinder.conf**:

```
iscsi_ip_address = <ipoib/roce_address>
iscsi_protocol = iser
volume_driver = cinder.volume.drivers.lvm.LVMVolumeDriver
```

**iscsi_ip_address** is required to do a "discovery" over the IB/RoCE interface from the initiator side.

**volume_driver** points cinder to use the LVMVolumeDriver.

Restart Cinder service

```
#/etc/init.d/openstack-cinder-volume restart
```

For troubleshooting issues, refer to section Known Issues

# Known Issues

(1) “scsi-target-utils” package:

**Note**: For RH6.4 or below, “scsi-target-utils” package version needs to be 1.0.38 and above. If you use RDO installation, you should check the version. The RPM can be found at <http://www.mellanox.com/downloads/solutions/rpms/>

```
#wget http://www.mellanox.com/downloads/solutions/rpms/scsi-target-utils-1.0.39-v1.0.39.c1135a.x86_64.rpm
#rpm -Uvh scsi-target-utils-1.0.39-v1.0.39.c1135a.x86_64.rpm
```

In addition, RH6.5 includes “scsi-target-utils” package with version 1.0.24-10. This version number is sufficient and no further action is needed for RHEL6.5.

(2) Using old versions of Openstack (Havana release or lower), boot Instance from volume fails when iSER is enabled:

Steps to reproduce the bug:

- Create new volume with image source.

- Launch a new instance boot from the above volume using iSER transport.

The bug is defined here: [[1]](https://bugs.launchpad.net/nova/+bug/1253578)

A patch can be found here: [[2]](http://www.mellanox.com/downloads/solutions/openstack/havana/patches/volume.patch)

To apply the patch, run the following commands on **all nova-compute nodes**:

```
# wget http://www.mellanox.com/downloads/solutions/openstack/havana/patches/volume.patch 
# patch -p1 < volume.patch
# service nova-compute restart 
```

(3) Flow control:

In case the network is Ethernet, make sure that flow control is enabled on the switches on the relevant ports across the network.

(4) Linux-IO (LIO) support limitation:

Open-source implementation of SCSI target in Openstack can be managed by either TGT or LIO.  
In Openstack, iSER is supported over TGT only until the Kilo version, and iSER support over LIO is available from the Kilo release.  
Please use iscsi_helper parameter to specify the ISCSI target type (for more details, please follow: [Cinder editional options](http://docs.openstack.org/kilo/config-reference/content/section_volume-misc.html)).

# References

1. [LVM driver documentation](http://docs.openstack.org/kilo/config-reference/content/lvm-volume-driver.html)

2. [OpenStack solution page at Mellanox site](http://www.mellanox.com/openstack/)

3. [Legacy source repository](https://github.com/mellanox-openstack)

4. [Mellanox OFED web page](http://www.mellanox.com/page/products_dyn?product_family=26)

5. [Cinder-controller for Havana](http://docs.openstack.org/havana/install-guide/install/yum/content/cinder-controller.html)

6. [Cinder-node for Havana](http://docs.openstack.org/havana/install-guide/install/yum/content/cinder-node.html)

Return to [Mellanox-OpenStack](https://web.archive.org/web/2026/https://wiki.openstack.org/wiki/Mellanox-OpenStack) wiki page.

For more details, please direct any inquiries to [openstack@mellanox.com](mailto:openstack@mellanox.com).
