---
title: "SnapshottingInstanceVolume - Wiki"
source: https://wiki.openstack.org/SnapshottingInstanceVolume
wayback: https://web.archive.org/web/20110427231740/http://wiki.openstack.org:80/SnapshottingInstanceVolume
content_first_captured: 2011-04-27
content_last_captured: 2013-02-15
---

# SnapshottingInstanceVolume - Wiki

- **Launchpad Entry**: [snapshot-instance](https://blueprints.launchpad.net/nova/+spec/snapshot-instance)
- **Created**: 2010-09-01
- **Contributors**: [JesseAndrews](https://web.archive.org/web/2026/https://wiki.openstack.org/JesseAndrews)

Develop a feature to allow users to snapshot, using vdi on [XenServer](https://web.archive.org/web/2026/https://wiki.openstack.org/XenServer) snapshots, and store the snapshot in [OpenStack](https://web.archive.org/web/2026/https://wiki.openstack.org/OpenStack) Swift with user's credentials.

## Summary

Snapshotting the filesystem of an instance can allow recovery if anything bad happens. By implementing the [OpenStack](https://web.archive.org/web/2026/https://wiki.openstack.org/OpenStack) API for snapshotting an instance filesystem, we allow users to control their own destiny.

## Release Note

A method has been added to [OpenStack](https://web.archive.org/web/2026/https://wiki.openstack.org/OpenStack) compute to create a snapshot of an instance.

## Rationale

Rackspace/Slicehost parity

## User stories

Before performing a major upgrade a user can snapshot their instance, which allows rollback if the upgrade goes wrong.

## Assumptions

- Xen VDI (priority 1) without quiesce
- KVM's LVM (priority 2) with cow

## Design

The code to create a snapshot is added to the compute node service.

When a snapshot is requested, the state of the snapshot is periodically monitored by the service to verify completion.

## Implementation

The [OpenStack](https://web.archive.org/web/2026/https://wiki.openstack.org/OpenStack) API methods are /images

- create snapshot
- list snapshots
- delete snapshot

Snapshots are created an them uploaded to Swift using the user's credentials.

## Test/Demo Plan

---

[CategorySpec](https://web.archive.org/web/2026/https://wiki.openstack.org/CategorySpec)
