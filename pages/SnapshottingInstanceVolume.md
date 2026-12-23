---
title: "SnapshottingInstanceVolume"
source: https://wiki.openstack.org/wiki/SnapshottingInstanceVolume
wayback: https://web.archive.org/web/20160617002440/https://wiki.openstack.org/wiki/SnapshottingInstanceVolume
content_first_captured: 2016-06-17
content_last_captured: 2025-09-26
wiki_revision_id: 52402
categories: "Spec"
---

# SnapshottingInstanceVolume

|  |  |
| --- | --- |
|  | **Old Design Page**<br>This page was used to help design a feature for a previous release of OpenStack. It may or may not have been implemented. As a result, this page is unlikely to be updated and could contain outdated information. It was last updated on 2014-05-15 |

- **Launchpad Entry**: NovaSpec:snapshot-instance
- **Created**: 2010-09-01
- **Contributors**: JesseAndrews

Develop a feature to allow users to snapshot, using vdi on [XenServer](https://web.archive.org/web/2026/https://wiki.openstack.org/wiki/XenServer) snapshots, and store the snapshot in [OpenStack](https://web.archive.org/web/2026/https://wiki.openstack.org/wiki/OpenStack) Swift with user's credentials.

## Summary

Snapshotting the filesystem of an instance can allow recovery if anything bad happens. By implementing the [OpenStack](https://web.archive.org/web/2026/https://wiki.openstack.org/wiki/OpenStack) API for snapshotting an instance filesystem, we allow users to control their own destiny.

## Release Note

A method has been added to [OpenStack](https://web.archive.org/web/2026/https://wiki.openstack.org/wiki/OpenStack) compute to create a snapshot of an instance.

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

The [OpenStack](https://web.archive.org/web/2026/https://wiki.openstack.org/wiki/OpenStack) API methods are /images

- create snapshot
- list snapshots
- delete snapshot

Snapshots are created an them uploaded to Swift using the user's credentials.

## Test/Demo Plan

---
