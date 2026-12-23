---
title: "Cinder/PengyunZettastorDriver"
source: https://wiki.openstack.org/wiki/Cinder/PengyunZettastorDriver
wayback: https://web.archive.org/web/20220116200346/https://wiki.openstack.org/wiki/Cinder/PengyunZettastorDriver
content_first_captured: 2022-01-16
content_last_captured: 2022-01-16
wiki_revision_id: 172254
---

# Cinder/PengyunZettastorDriver

## Add Pengyun Zettastor Driver to Cinder

### Related blueprints

<https://blueprints.launchpad.net/cinder/+spec/pengyun-cinder-driver>

### Overview

Pengyun Zettastor is a software defined storage product, and a software running in host. the goal is to keep data more safe. Pengyun Zettastor driver interacts with the storage device both in control plane and data plane. Through control plane to send Rest request and Through data plane to transfer data, it can afford more pressure.

The purpose of this blue print is to add Pengyun Zettastor Driver to Cinder.

### Benefits of this driver

Adding the Pengyun Zettastor driver will bring the following advantages:

- Better I/O performance using Zettastor cache feature when there is a SSD in host.
- Easier Qos control.
- More stable backend storage.

### Deployment

### Work Item

#### Cinder

Add new driver in /cinder/volume/drivers path that uses iSCSI interact with Pengyun Zettastor storage., and realize cinder driver minimum features:

- Volume Create/Delete
- Volume Attach/Detach
- Snapshot Create/Delete
- Create Volume from Snapshot
- Get Volume Stats
- Copy Image to Volume
- Copy Volume to Image
- Clone Volume
- Extend Volume
