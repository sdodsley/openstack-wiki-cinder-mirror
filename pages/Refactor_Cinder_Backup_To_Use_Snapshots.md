---
title: "Refactor Cinder Backup To Use Snapshots"
source: https://wiki.openstack.org/wiki/Refactor_Cinder_Backup_To_Use_Snapshots
wayback: https://web.archive.org/web/20190822175947/https://wiki.openstack.org/wiki/Refactor_Cinder_Backup_To_Use_Snapshots
content_first_captured: 2019-08-22
content_last_captured: 2021-09-18
wiki_revision_id: 35744
---

# Refactor Cinder Backup To Use Snapshots

Backups can be more efficient, and not require any lien on the volume being backed up, if they are based on a snapshot rather than a volume.

This can be enabled by making snapshots full objects. See [Snapshot_as_full_objects](Snapshot_as_full_objects.md) which is part of the [CERSS](https://web.archive.org/web/2026/https://wiki.openstack.org/wiki/CERSS) initiative.

The steps to backing up a Volume would be:

- Create an anonymous snapshot.
- Put Backup objects from the anonymous snapshot.
- Delete the anonymous snapshot.

Requests would also be allowed to use an existing snapshot and to create a named snapshot which would then be backed up.

As with snapshot replication, the Volume Driver will have the option to instruct the storage backend to directly post the backup to the object storage system without having to transfer the payload through the cinder node.
