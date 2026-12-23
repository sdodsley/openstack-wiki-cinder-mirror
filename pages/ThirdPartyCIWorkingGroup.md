---
title: "ThirdPartyCIWorkingGroup"
source: https://wiki.openstack.org/wiki/ThirdPartyCIWorkingGroup
wayback: https://web.archive.org/web/20160527164950/https://wiki.openstack.org/wiki/ThirdPartyCIWorkingGroup
content_first_captured: 2016-05-27
content_last_captured: 2026-08-31
wiki_revision_id: 90090
---

# ThirdPartyCIWorkingGroup

## Third Party CI Working Group Mission Statement

The Third Party CI working group is a grass-roots effort focused on cross-project technical issues and development needed to make it easier for downstream OpenStack CI operators to deploy, customize and operate CI for their platform or project driver. If you are operating a third party CI system, come join us and help us make it easier to deploy, operate and maintain.

- Drive the maintenance and improvement of requirements and deployment documentation
- Work closely with the Infrastructure team to improve consumability of CI components, this can include refactoring code, documentation patches, and reviewing patchsets
- Work closely with OpenStack projects that require third party testing in order to improve the quality of the projects code
- Provide a forum for Third Party CI operators to share best-practices and tools

### Technical Team Meetings

The working group meets every other Tuesday, 1700UTC in #openstack-meeting.

## Development Priorities

- **Liberty**
  - Proposed summit session topics for Liberty focus
    - <https://etherpad.openstack.org/p/liberty-third-party-ci-working-group>
- **Kilo**
  - Summit session
    - <https://etherpad.openstack.org/p/kilo-third-party-items>
  - Documentation Improvements
    - <https://etherpad.openstack.org/p/third-party-ci-documentation>
    - <https://review.openstack.org/#/q/topic:third-party-ci-documentation,n,z>
  - Puppet Module Split-out
    - <https://etherpad.openstack.org/p/puppet-module-split-sprint>
    - <https://review.openstack.org/#/q/topic:module-split,n,z>
  - Monitoring Dashboard
    - <https://review.openstack.org/#/c/135170>
  - In-Tree Third Party CI (was openstack-ci or downstream-ci, now downstream-puppet)
    - Spec: <https://review.openstack.org/#/c/139745/>
    - <https://review.openstack.org/#/q/topic:downstream-puppet,n,z>
    - <https://review.openstack.org/#/q/topic:openstackci,n,z>
  - Helpful CI tools repository
    - Starting with index in this page
    - Proposal ideas: <https://etherpad.openstack.org/p/third-party-ci-wg-repo>
    - Proposal to create stackforge repo: <https://review.openstack.org/#/c/175520/>
    - Stackforge repo: <https://github.com/stackforge/third-party-ci-tools>

## Highlighting Third Party CI Systems

Every few weeks we schedule a Third Party CI team to come to a work group meeting and share details about their environment, how they overcame challenges they found, and tools they created to help them maintain their system. If you would like to get on the schedule to talk about your CI system, contact one of the work group chairs to be put on the agenda.

### Past Highlighted CI Systems Presentations

- IBM PowerKVM
  - <http://eavesdrop.openstack.org/meetings/third_party/2015/third_party.2015-02-04-15.00.log.html>
- Pure Storage
  - <http://eavesdrop.openstack.org/meetings/third_party/2015/third_party.2015-02-18-15.01.log.html>
- Intel Networking
  - <http://eavesdrop.openstack.org/meetings/third_party/2015/third_party.2015-03-18-15.00.log.html>
- Linaro ARM64 CI
  - <http://eavesdrop.openstack.org/meetings/third_party/2015/third_party.2015-04-01-15.01.log.html>
- HP Storage CI
  - <http://eavesdrop.openstack.org/meetings/third_party/2015/third_party.2015-04-15-15.01.log.html>

## Third Party CI System Tools Repository

- <https://github.com/stackforge/third-party-ci-tools/>
