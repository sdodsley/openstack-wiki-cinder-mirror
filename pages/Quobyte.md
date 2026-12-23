---
title: "Quobyte"
source: https://wiki.openstack.org/wiki/Quobyte
wayback: https://web.archive.org/web/20160322092811/https://wiki.openstack.org/wiki/Quobyte
content_first_captured: 2016-03-22
content_last_captured: 2023-02-06
wiki_revision_id: 89829
distinct_versions_archived: 2
---

# Quobyte

[Quobyte`s](http://www.quobyte.com) smart storage software offers a single storage system for block (Cinder), object (S3) and shared file system (Manila) out-of-the box with monitoring, automation and one-click-management ready to go in 1 hour on most Linux distributions. Quobyte`s shared storage solution means easy data sharing among VMs, proper file system backups such as private NAS without extra appliances or run multi-VM applications like LAMP-stacks with one shared storage.

Furthermore, several additional core features enable convenient use of OpenStack such as: multi-tenancy, isolation, storage and VMs on one server and the use of commodity hardware. Quobyte allows reconfiguration at runtime without storage service interruption. Storage behaviour is fully configurable via flexible policies which also control automation and hardware independent configuration.

## Quobyte Drivers

Starting with the Kilo release (2015-1) OpenStack provides the following Drivers out of the Box :

- [Cinder/Quobyte](Cinder/Quobyte.md)
- [Nova/Quobyte](https://web.archive.org/web/2026/https://wiki.openstack.org/wiki/Nova/Quobyte)
- [Manila/Quobyte](https://web.archive.org/web/2026/https://wiki.openstack.org/wiki/Manila/Quobyte)

## Quobyte Continuous Integration

Quobyte drivers are tested by our third party CI systems, current status can be checked at

- [ThirdPartySystems](ThirdPartySystems.md)
  - [ThirdPartySystems/Quobyte CI](ThirdPartySystems/Quobyte_CI.md)
