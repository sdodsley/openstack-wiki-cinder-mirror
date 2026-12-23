---
title: "ThirdPartySystems/IBM DB2 CI BACK/ExcludedTests BACK"
source: https://wiki.openstack.org/wiki/ThirdPartySystems/IBM_DB2_CI_BACK/ExcludedTests_BACK
wayback: https://web.archive.org/web/20211025131824/https://wiki.openstack.org/wiki/ThirdPartySystems/IBM_DB2_CI_BACK/ExcludedTests_BACK
content_first_captured: 2021-10-25
content_last_captured: 2021-10-25
wiki_revision_id: 73203
---

# ThirdPartySystems/IBM DB2 CI BACK/ExcludedTests BACK

## Project nova

None

## Project keystone

**Excluded Tests:**

None

## Project glance

**Excluded Tests:**

tempest.api.image.v1.test_images.ListSnapshotImagesTest.test_index_server_id

tempest.api.image.v1.test_images.ListSnapshotImagesTest.test_index_type

tempest.api.image.v1.test_images.ListSnapshotImagesTest.test_index_limit

tempest.api.image.v1.test_images.ListSnapshotImagesTest.test_index_by_change_since

Reason: Needs nova supporting db2 installed and keystone V3

## Project cinder

**Ingored Files:**

test_volumes_actions.py

Reason: Needs nova supporting db2 installed.

test_multi_backend.py

Reason: mutiple backend is not configured by devstack.

**Excluded Tests:**

tempest.api.volume.admin.test_volumes_backup.VolumesBackupsTest.test_volume_backup_create_get_detailed_list_restore_delete

Reason: Needs swift supporting db2 installed

## Project neutron

None

## Project heat

None
