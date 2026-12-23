---
title: "Midokura-third-party-testing"
source: https://wiki.openstack.org/wiki/Midokura-third-party-testing
wayback: https://web.archive.org/web/20211127051645/https://wiki.openstack.org/wiki/Midokura-third-party-testing
content_first_captured: 2021-11-27
content_last_captured: 2021-11-27
wiki_revision_id: 60551
---

# Midokura-third-party-testing

## Introduction

Midokura Third-Party Testing (MTPT) runs a set of Tempest tests on every new patch submitted for review to the upstream master branch of the OpenStack Neutron project. The patch is tested using the Midonet plugin on a Devstack environment to ensure that the patch works with it.

The OpenStack gerrit account name for MTPT is “Midokura CI”.

## System Setup

Currently, MTPT runs check-tempest-neutron-midonet-plugin job on a CI system based on Jenkins, Zuul, Gearman and Nodepool to meet the OpenStack requirements.

MTPT is voting +1 on a success and 0 on a failure. To retrigger a build post a comment with "recheck midokura".

## List of Publicly Available Logs

Public logs for the testing results are stored in: <http://3rdparty-logs.midokura.com/>

## Contact Information

For any questions or comments, please contact: Lucas Eznarriaga <lucas@midokura.com>, Tomoe Sugihara <tomoe@midokura.com> or <mido-openstack-dev@midokura.com> and on IRC: luqas
