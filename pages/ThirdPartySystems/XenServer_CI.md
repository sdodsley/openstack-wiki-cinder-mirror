---
title: "ThirdPartySystems/XenServer CI"
source: https://wiki.openstack.org/wiki/ThirdPartySystems/XenServer_CI
wayback: https://web.archive.org/web/20161204123918/https://wiki.openstack.org/wiki/ThirdPartySystems/XenServer_CI
content_first_captured: 2016-12-04
content_last_captured: 2026-09-05
wiki_revision_id: 114233
categories: "ThirdPartySystems"
---

# ThirdPartySystems/XenServer CI

**3rd party system:** XenServer CI

- **Gerrit Account**: citrix_xenserver_ci
- **Contact Information**: openstack@citrix.com, BobBall (irc)
- **Intent**: Continuous Integration for Nova for XenServer
- **Structure**: <https://github.com/citrix-openstack/openstack-citrix-ci>, nodepool, d-g, devstack, tempest
- **Method**: Use Gerrit Trigger to queue job in openstack-citrix-ci. Use nodepool to provision XenServer 6.5 instances in Rackspace cloud. Run full tempest test (with exclusions) as in the gate.
- **OpenStack Programs**: Nova, Tempest, xenapi-os-testing
- **Current Status**: Voting. Tracking available at <http://ci-watch.tintri.com/project?project=nova>

---
