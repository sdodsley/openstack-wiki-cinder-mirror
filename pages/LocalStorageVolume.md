---
title: "LocalStorageVolume"
source: https://wiki.openstack.org/wiki/LocalStorageVolume
wayback: https://web.archive.org/web/20160617003357/https://wiki.openstack.org/wiki/LocalStorageVolume
content_first_captured: 2016-06-17
content_last_captured: 2026-09-05
wiki_revision_id: 67132
categories: "Spec"
---

# LocalStorageVolume

|  |  |
| --- | --- |
|  | **Old Design Page**<br>This page was used to help design a feature for a previous release of OpenStack. It may or may not have been implemented. As a result, this page is unlikely to be updated and could contain outdated information. It was last updated on 2014-11-02 |

---

- **Launchpad Cinder blueprint**: [local-storage-volume](https://blueprints.launchpad.net/cinder/+spec/local-storage-volume)
- **Created**: 19 September 2012
- **Last updated**: 09 October 2012
- **Drafter**: [Rongze Zhu](https://launchpad.net/~zrzhit) [Hui Cheng](https://launchpad.net/~freedomhui)
- **Contributor**: [Rongze Zhu](https://launchpad.net/~zrzhit) [Hui Cheng](https://launchpad.net/~freedomhui)

## Glossary

**Qcow2**: The QCOW2 image format is one of the disk image formats supported by the QEMU processor emulator.

**Incremental Snapshot**: This snapshots are incremental backups, meaning that only the blocks on the device that have changed since your last snapshot will be saved.

**Pointer Table**: The pointer in table is point to a data block. Pointer table is used by the implementation of incremental snapshot.

## Summary

The goal of this blueprint is to implement a plugin for cinder. This will allow to create volume in local storage and back up point-in-time snapshots of your data to Swift for durable recovery. This snapshots are incremental backups, meaning that only the blocks on the volume that have changed since your last snapshot will be saved.

Even though the snapshots are saved incrementally, when you delete a snapshot, only the data not needed for any other snapshot is removed. So regardless of which prior snapshots have been deleted, all active snapshots will contain all the information needed to restore the volume. In addition, the time to restore the volume is the same for all snapshots, offering the restore time of full backups with the space savings of incremental.

All in a word, our solutions is local storage + qcow2 image + dependent snapshot + swift. This is like [cloudstack:local storage for data volumes](http://wiki.cloudstack.org/display/RelOps/Local+storage+for+data+volumes), but we have incremental snapshot than cloundstack.

The name of the plugin is ***island***.

## Rationale

- high speed and low latency in local disk I/O
- point-in-time snapshot
- incremental snapshot
- cost reduction from using inexpensive local disks
- raid 10 in local storage have a better reliability.
- user create snapshot in A region, he can create volume in B region from the snapshot.
- the qcow2 image of volume will really created when the volume was attaching.

## Use cases

### Use case 1: Create volume

1. cinder-api create a new volume DB item;
2. island do noting.

*NOTE*: It create the qcow2 image of the volume when the volume is attaching.

### Use case 2: Create volume from snapshot

1. cinder-api create a new volume DB item and set volume['snapshot_id'];
2. island do nothing.

### Use case 3: Delete volume

1. island check the status of snapshots of the volume.
2. cinder-api destroy volume DB item.

### Use case 4: Create snapshot

1. island use qemu monitor command to create snapshot in image;
2. island upload incremental snapshot to swift;
3. island delete old snapshot in image.

*NOTE*: snapshot can be created when the volume state is attached. When the volume is detached, there are not changes in volume, so it don't need to create snapshot.

### Use case 5: Delete snapshot

1. island delete snapshot in swift.

### Use case 6: Attach volume

1. island create the qcow2 image of the volume.
2. if the volume is new volume, goto (5);
3. if the volume is new volume from snapshot, download the snapshot and write it to the qcow2 image, goto (5);
4. if the volume is old volume, download the last snapshot and write it to the qcow2 image;
5. update volume['host'] to new host which the instance besides. the volume is attached to the instance.

### Use case 7: Detach volume

1. island create a new snapshot DB item, set snapshot['volume_id'] to the volume.
2. island use qemu monitor command to create snapshot in image;
3. island upload incremental snapshot to swift;
4. island delete the qcow2 image of the volume;

## Requirements

R1. Support qcow2 image.

R2. Modify qemu-kvm, add tow new monitor command to support point-in-time snapshot when the volume was attached.

R3. Install swift, upload snapshot in qcow2 image to swift.

R4. modify attach_volume API, add *host* parameter.

## Design Ideas

The qcow2 image format can store all incremental snapshots in one image. Its implementation detail is in [The QCOW2 Image Format](http://people.gnome.org/~markmc/qcow-image-format.html). We copy the *design idea* and use *the idea* to store all incremental snapshots of a volume in swift. All active snapshots will contain all the information needed to restore the volume.

Our design is like the follow picture.

## Pre-requisites

## Development Resources

## Work in Progress

## Discussion

---
