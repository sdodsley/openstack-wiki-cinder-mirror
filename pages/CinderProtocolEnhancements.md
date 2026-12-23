---
title: "Manila"
source: https://wiki.openstack.org/wiki/CinderProtocolEnhancements
wayback: https://web.archive.org/web/20260918035126/https://wiki.openstack.org/wiki/CinderProtocolEnhancements
content_first_captured: 2026-09-18
content_last_captured: 2026-09-18
wiki_revision_id: 187415
categories: "Manila"
redirected_from: "CinderProtocolEnhancements"
distinct_versions_archived: 3
---

# Manila

## Introduction

This page introduces the shared file system service for OpenStack -- Manila. Manila derived from the Cinder project and provides a canonical storage provisioning control plane in [OpenStack](https://web.archive.org/web/2026/https://wiki.openstack.org/wiki/OpenStack) for shared or distributed file systems similarly to the way Cinder provides such a canonical control plane for block storage.

The design and implementation of Manila provide extensibility for multiple backends (to support vendor or file system specific nuances / capabilities) but is sufficiently abstract to accommodate any of a variety of shared or distributed file system types.

File-based storage continues to be a thriving market. Diverse applications, from server virtualization to relational or distributed databases to collaborative content creation, can leverage the performance, scalability and simplicity of management associated with file-based systems, and the large ecosystem of supporting software products.

While manila was designed to provide self-service provisioning and access control of file-shares to compute instances in multi-tenant OpenStack clouds, since it serves up storage over the network it can provide file-share infrastructure for clients running in other clouds or for bare-metal, VM hosts or containerized workloads.

## Projects

### Manila

|  |  |
| --- | --- |
| Source code | <https://opendev.org/openstack/manila> |
| Bug tracker | <https://bugs.launchpad.net/manila> |
| Feature tracker | <https://blueprints.launchpad.net/manila> |
| Documentation | <https://docs.openstack.org/manila/latest/> |

### Python Manila Client

|  |  |
| --- | --- |
| Source code | <https://opendev.org/openstack/python-manilaclient> |
| Bug tracker | <https://bugs.launchpad.net/python-manilaclient> |
| Feature tracker | <https://blueprints.launchpad.net/python-manilaclient> |
| Documentation | <https://docs.openstack.org/python-manilaclient/latest/> |

### Manila UI Plugin

|  |  |
| --- | --- |
| Source code | <https://opendev.org/openstack/manila-ui> |
| Bug tracker | <https://bugs.launchpad.net/manila-ui> |
| Feature tracker | <https://blueprints.launchpad.net/manila-ui> |
| Documentation | <https://docs.openstack.org/manila-ui/latest/> |

### People

[Current Manila Core Team members](https://review.opendev.org/admin/groups/213,members)  
[Current Python Manilaclient Core Team members](https://review.opendev.org/admin/groups/3e52870181d207571dd9c17861ea36032d39cf50,members)  
[Current Manila Tempest Plugin Core Team members](https://review.opendev.org/admin/groups/e7a275c38da7a00717374ec99594754081940a92,members)  
[Current Manila UI Core Team members](https://review.opendev.org/admin/groups/1d07f67c1a283259992386e0da61c5976fd7d0e8,members)

[Launchpad Bug Supervisors](https://launchpad.net/~manila-bug-supervisors)

[Cross Project Liaisons (CPLs)](CrossProjectLiaisons.md)

| Role | Person | IRC Nick |
| --- | --- | --- |
| Project Team Lead | Carlos Eduardo da Silva | carloss |
| Core Reviewers | Goutham Pacha Ravi | gouthamr |
| Douglas Viroel | dviroel |  |
| Maari Tamm | maaritamm |  |
| Kiran Pawar | kpdev |  |
| Gireesh Awasthi | gireesh |  |
| Vida Haririan | vhari |  |
| Liron Kuchlani | lkuchlan |  |
| Bug Czar | Vida Haririan | vhari |

† - Core Reviewer(s) in openstack/python-manilaclient

‡ - Core Reviewer(s) in openstack/manila-tempest-plugin

### Meetings

[Project Agenda & Meetings](https://web.archive.org/web/2026/https://wiki.openstack.org/wiki/Manila/Meetings)

### Documentation

- [Contributor Guide](https://docs.openstack.org/manila/latest/contributor/index.html)
- [Installation Guide](https://docs.openstack.org/manila/latest/install/index.html)
- [User Guide](https://docs.openstack.org/manila/latest/user/index.html)
- [Administrator Guide](https://docs.openstack.org/manila/latest/admin/index.html)
- [API Reference](https://developer.openstack.org/api-ref/shared-file-system/)
- [Configuration Reference](https://docs.openstack.org/manila/latest/configuration/index.html)
- [Security Guide](http://docs.openstack.org/security-guide/shared-file-systems.html)

### Project Etherpads

[Etherpads](https://web.archive.org/web/2026/https://wiki.openstack.org/wiki/Manila/Etherpads)

## Design & Use Cases

The following wiki documents are design specifications. They should not be treated as documentation. Since the Newton release, design specifications are hosted [here](http://specs.openstack.org/openstack/manila-specs/)

- [Overview Presentation from Juno (Atlanta) Summit](https://web.archive.org/web/2026/https://wiki.openstack.org/wiki/Manila/JunoSummitPresentation)
- [Manila Component Design](https://web.archive.org/web/2026/https://wiki.openstack.org/wiki/Manila/design)
- [Manila Use Cases](https://web.archive.org/web/2026/https://wiki.openstack.org/wiki/Manila/usecases)

- [Manila/design](https://web.archive.org/web/2026/https://wiki.openstack.org/wiki/Manila/design)
- [Manila/design/](https://web.archive.org/web/2026/https://wiki.openstack.org/wiki/Manila/design/)
- [Manila/design/access groups](https://web.archive.org/web/2026/https://wiki.openstack.org/wiki/Manila/design/access_groups)
- [Manila/design/manila-auth-access-keys](https://web.archive.org/web/2026/https://wiki.openstack.org/wiki/Manila/design/manila-auth-access-keys)
- [Manila/design/manila-ceph-native-driver](https://web.archive.org/web/2026/https://wiki.openstack.org/wiki/Manila/design/manila-ceph-native-driver)
- [Manila/design/manila-generic-groups](https://web.archive.org/web/2026/https://wiki.openstack.org/wiki/Manila/design/manila-generic-groups)
- [Manila/design/manila-liberty-consistency-groups](https://web.archive.org/web/2026/https://wiki.openstack.org/wiki/Manila/design/manila-liberty-consistency-groups)
- [Manila/design/manila-liberty-consistency-groups/api-schema](https://web.archive.org/web/2026/https://wiki.openstack.org/wiki/Manila/design/manila-liberty-consistency-groups/api-schema)
- [Manila/design/manila-mitaka-data-replication](https://web.archive.org/web/2026/https://wiki.openstack.org/wiki/Manila/design/manila-mitaka-data-replication)
- [Manila/design/manila-newton-hpb-support](https://web.archive.org/web/2026/https://wiki.openstack.org/wiki/Manila/design/manila-newton-hpb-support)

## Known issues

[Connection to neutron failed.](https://web.archive.org/web/2026/https://wiki.openstack.org/wiki/Manila/issue-neutron-on-localhost-ipv6)

## Subpages

- [Manila/API](https://web.archive.org/web/2026/https://wiki.openstack.org/wiki/Manila/API)
- [Manila/Concepts](https://web.archive.org/web/2026/https://wiki.openstack.org/wiki/Manila/Concepts)
- [Manila/Debugging](https://web.archive.org/web/2026/https://wiki.openstack.org/wiki/Manila/Debugging)
- [Manila/Etherpads](https://web.archive.org/web/2026/https://wiki.openstack.org/wiki/Manila/Etherpads)
- [Manila/Graduation](https://web.archive.org/web/2026/https://wiki.openstack.org/wiki/Manila/Graduation)
- [Manila/IPv6](https://web.archive.org/web/2026/https://wiki.openstack.org/wiki/Manila/IPv6)
- [Manila/IcehouseDevstack](https://web.archive.org/web/2026/https://wiki.openstack.org/wiki/Manila/IcehouseDevstack)
- [Manila/Ideas Backlog](https://web.archive.org/web/2026/https://wiki.openstack.org/wiki/Manila/Ideas_Backlog)
- [Manila/Incubation Application](https://web.archive.org/web/2026/https://wiki.openstack.org/wiki/Manila/Incubation_Application)
- [Manila/JunoSummitPresentation](https://web.archive.org/web/2026/https://wiki.openstack.org/wiki/Manila/JunoSummitPresentation)
- [Manila/Kilo Network Changes](https://web.archive.org/web/2026/https://wiki.openstack.org/wiki/Manila/Kilo_Network_Changes)
- [Manila/Kilo Network Spec](https://web.archive.org/web/2026/https://wiki.openstack.org/wiki/Manila/Kilo_Network_Spec)
- [Manila/ManilaFileShareAccessOfAD](https://web.archive.org/web/2026/https://wiki.openstack.org/wiki/Manila/ManilaFileShareAccessOfAD)
- [Manila/ManilaWithGREtunnels](https://web.archive.org/web/2026/https://wiki.openstack.org/wiki/Manila/ManilaWithGREtunnels)
- [Manila/ManilaWithVXLANtunnels](https://web.archive.org/web/2026/https://wiki.openstack.org/wiki/Manila/ManilaWithVXLANtunnels)
- [Manila/Manila Storage Integration Patterns](https://web.archive.org/web/2026/https://wiki.openstack.org/wiki/Manila/Manila_Storage_Integration_Patterns)
- [Manila/Meetings](https://web.archive.org/web/2026/https://wiki.openstack.org/wiki/Manila/Meetings)
- [Manila/MountAutomation](https://web.archive.org/web/2026/https://wiki.openstack.org/wiki/Manila/MountAutomation)
- [Manila/Networking](https://web.archive.org/web/2026/https://wiki.openstack.org/wiki/Manila/Networking)
- [Manila/Networking/Gateway mediated](https://web.archive.org/web/2026/https://wiki.openstack.org/wiki/Manila/Networking/Gateway_mediated)
- [Manila/Program Application](https://web.archive.org/web/2026/https://wiki.openstack.org/wiki/Manila/Program_Application)
- [Manila/ProjectPlan](https://web.archive.org/web/2026/https://wiki.openstack.org/wiki/Manila/ProjectPlan)
- [Manila/Provide private data storage API for drivers](https://web.archive.org/web/2026/https://wiki.openstack.org/wiki/Manila/Provide_private_data_storage_API_for_drivers)
- [Manila/QoS](https://web.archive.org/web/2026/https://wiki.openstack.org/wiki/Manila/QoS)
- [Manila/Quobyte](https://web.archive.org/web/2026/https://wiki.openstack.org/wiki/Manila/Quobyte)
- [Manila/Replication Design Notes](https://web.archive.org/web/2026/https://wiki.openstack.org/wiki/Manila/Replication_Design_Notes)
- [Manila/Replication Use Cases](https://web.archive.org/web/2026/https://wiki.openstack.org/wiki/Manila/Replication_Use_Cases)
- [Manila/SAP enterprise team](https://web.archive.org/web/2026/https://wiki.openstack.org/wiki/Manila/SAP_enterprise_team)
- [Manila/SteinCycle](https://web.archive.org/web/2026/https://wiki.openstack.org/wiki/Manila/SteinCycle)
- [Manila/TrainCycle](https://web.archive.org/web/2026/https://wiki.openstack.org/wiki/Manila/TrainCycle)
- [Manila/design](https://web.archive.org/web/2026/https://wiki.openstack.org/wiki/Manila/design)
- [Manila/design/](https://web.archive.org/web/2026/https://wiki.openstack.org/wiki/Manila/design/)
- [Manila/design/access groups](https://web.archive.org/web/2026/https://wiki.openstack.org/wiki/Manila/design/access_groups)
- [Manila/design/manila-auth-access-keys](https://web.archive.org/web/2026/https://wiki.openstack.org/wiki/Manila/design/manila-auth-access-keys)
- [Manila/design/manila-ceph-native-driver](https://web.archive.org/web/2026/https://wiki.openstack.org/wiki/Manila/design/manila-ceph-native-driver)
- [Manila/design/manila-generic-groups](https://web.archive.org/web/2026/https://wiki.openstack.org/wiki/Manila/design/manila-generic-groups)
- [Manila/design/manila-liberty-consistency-groups](https://web.archive.org/web/2026/https://wiki.openstack.org/wiki/Manila/design/manila-liberty-consistency-groups)
- [Manila/design/manila-liberty-consistency-groups/api-schema](https://web.archive.org/web/2026/https://wiki.openstack.org/wiki/Manila/design/manila-liberty-consistency-groups/api-schema)
- [Manila/design/manila-mitaka-data-replication](https://web.archive.org/web/2026/https://wiki.openstack.org/wiki/Manila/design/manila-mitaka-data-replication)
- [Manila/design/manila-newton-hpb-support](https://web.archive.org/web/2026/https://wiki.openstack.org/wiki/Manila/design/manila-newton-hpb-support)
- [Manila/docs](https://web.archive.org/web/2026/https://wiki.openstack.org/wiki/Manila/docs)
- [Manila/docs/API-roadmap](https://web.archive.org/web/2026/https://wiki.openstack.org/wiki/Manila/docs/API-roadmap)
- [Manila/docs/HOWTO use manila with horizon](https://web.archive.org/web/2026/https://wiki.openstack.org/wiki/Manila/docs/HOWTO_use_manila_with_horizon)
- [Manila/docs/HOWTO use tempest with manila](https://web.archive.org/web/2026/https://wiki.openstack.org/wiki/Manila/docs/HOWTO_use_tempest_with_manila)
- [Manila/docs/Manila Developer Setup Fedora19](https://web.archive.org/web/2026/https://wiki.openstack.org/wiki/Manila/docs/Manila_Developer_Setup_Fedora19)
- [Manila/docs/Setting up DevStack with Manila on Fedora 20](https://web.archive.org/web/2026/https://wiki.openstack.org/wiki/Manila/docs/Setting_up_DevStack_with_Manila_on_Fedora_20)
- [Manila/docs/db](https://web.archive.org/web/2026/https://wiki.openstack.org/wiki/Manila/docs/db)
- [Manila/issue-neutron-on-localhost-ipv6](https://web.archive.org/web/2026/https://wiki.openstack.org/wiki/Manila/issue-neutron-on-localhost-ipv6)
- [Manila/specs/scenario-tests](https://web.archive.org/web/2026/https://wiki.openstack.org/wiki/Manila/specs/scenario-tests)
- [Manila/specs/split-storage-actions-computing-and-networking](https://web.archive.org/web/2026/https://wiki.openstack.org/wiki/Manila/specs/split-storage-actions-computing-and-networking)
- [Manila/usecases](https://web.archive.org/web/2026/https://wiki.openstack.org/wiki/Manila/usecases)

[Manila/ManilaWithGREtunnels](https://web.archive.org/web/2026/https://wiki.openstack.org/wiki/Manila/ManilaWithGREtunnels)

[Manila/ManilaWithVXLANtunnels](https://web.archive.org/web/2026/https://wiki.openstack.org/wiki/Manila/ManilaWithVXLANtunnels)

[Manila/Manila Devstack Script](https://web.archive.org/web/2026/https://wiki.openstack.org/wiki/Manila_devstack_script)

[Manila/Setting up Manila Network Plugins](https://web.archive.org/web/2026/https://wiki.openstack.org/wiki/Setting_up_Manila_Network_Plugins)

[Outreachy Applicants Guide](https://web.archive.org/web/2026/https://wiki.openstack.org/wiki/Outreachy_Applicants_Guide)
