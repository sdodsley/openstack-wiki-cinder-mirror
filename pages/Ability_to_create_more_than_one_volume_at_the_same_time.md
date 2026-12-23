---
title: "Obsolete:Ability to create more than one volume at the same time"
source: https://wiki.openstack.org/wiki/Ability_to_create_more_than_one_volume_at_the_same_time
wayback: https://web.archive.org/web/20190716193220/https://wiki.openstack.org/wiki/Ability_to_create_more_than_one_volume_at_the_same_time
content_first_captured: 2019-07-16
content_last_captured: 2023-09-28
wiki_revision_id: 71489
categories: "Cinder"
redirected_from: "Ability to create more than one volume at the same time"
---

# Obsolete:Ability to create more than one volume at the same time

|  |  |
| --- | --- |
|  | **Old Design Page**<br>This page was used to help design a feature for a previous release of OpenStack. It may or may not have been implemented. As a result, this page is unlikely to be updated and could contain outdated information. It was last updated on 2015-01-09 |

# Ability to create more than one volume at the same time

## Summary

Currently creating multiple volumes in a single request is not supported.

## Release Date

Cinder icehouse-3

## Rationale

Creating multiple volumes will ehnance the user workload for repeatitive actions for large volume creation. The goal of the blueprint is to allow the creation of more volumes at the same time (of sequentially) from the cinder create command.

## User Stories

As a Openstack End User I want to create multiple volumes at the same time using OpenStack CLI & REST interface.

As a Openstack End User I want to create multiple volumes at the same time using OpenStack Dashboard.

## Design

Update python-cinder client to accept new optional input parameter "--num-volumes" which will iterate through a loop to create the multiple volumes.

## Implementation

### Code Changes

TBD

## Test Plan

TBD

## Demo Plan

TBD
