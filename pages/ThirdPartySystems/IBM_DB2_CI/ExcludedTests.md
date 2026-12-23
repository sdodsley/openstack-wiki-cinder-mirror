---
title: "ThirdPartySystems/IBM DB2 CI/ExcludedTests"
source: https://wiki.openstack.org/wiki/ThirdPartySystems/IBM_DB2_CI/ExcludedTests
wayback: https://web.archive.org/web/20220525111846/https://wiki.openstack.org/wiki/ThirdPartySystems/IBM_DB2_CI/ExcludedTests
content_first_captured: 2022-05-25
content_last_captured: 2022-05-25
wiki_revision_id: 86735
---

# ThirdPartySystems/IBM DB2 CI/ExcludedTests

## Project nova

**Ignored files:**

test_baremetal_nodes.py

Reason: needs baremetal

test_attach_interfaces.py

Reason: needs neutron(Neutron is now having an issue)

test_live_block_migration_negative.py

Reason: SkipTest: Live migration is not enabled

**Excluded Tests:** tempest.api.compute.servers.test_list_server_filters.ListServerFiltersTestJSON.test_list_servers_filtered_by_name_regex[gate] #DB2 does not support this for now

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

tempest.api.volume.admin.test_volumes_backup.VolumesBackupsTest.test_volume_backup_create_get_detailed_list_restore_delete tempest.api.volume.admin.test_volumes_backup.VolumesBackupsV1Test.test_volume_backup_export_import

Reason: Needs swift supporting db2 installed

## Project neutron

## Project heat

**Ignored Files:**

test_non_empty_stack.py

Reason: Issue of tempest.conf

test_swift_resources.py

Reason: Needs swift

test_neutron_resources

Reason: Needs neutron

**Excluded tests:** None
