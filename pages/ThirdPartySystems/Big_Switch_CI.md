---
title: "ThirdPartySystems/Big Switch CI"
source: https://wiki.openstack.org/wiki/ThirdPartySystems/Big_Switch_CI
wayback: https://web.archive.org/web/20161204124510/https://wiki.openstack.org/wiki/ThirdPartySystems/Big_Switch_CI
content_first_captured: 2016-12-04
content_last_captured: 2019-08-23
wiki_revision_id: 60720
categories: "ThirdPartySystems"
---

# ThirdPartySystems/Big Switch CI

**3rd party system:** Big Switch CI

- **Gerrit Account**: Big Switch CI <openstack-ci@bigswitch.com>
- **Contact Information**: email openstack-ci@bigswitch.com or ping Kevin Benton <kevinbenton> on IRC
- **Intent**: Test neutron changes with tempest using the Big Switch ML2 driver and core Big Switch plugin
- **Structure**: Jenkins to receive gerrit events, Bash scripts to trigger tests based on gerrit events, Devstack to setup OpenStack environments, Tempest to test, more bash scripts to analyze failures to determine if infrastructure related or patch related and to vote
- **Method**: Each patch launches 2 VMs for each job. One for devstack and one for the controller. After tempest tests are completed, logs are copied from the devstack VM and both VMs are destroyed.
- **OpenStack Programs**: Neutron
- **Current Status**: production, voting

---
