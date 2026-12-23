---
title: "Meetings/ThirdParty"
source: https://wiki.openstack.org/wiki/Meetings/ThirdParty
wayback: https://web.archive.org/web/20190107233650/https://wiki.openstack.org/wiki/Meetings/ThirdParty
content_first_captured: 2019-01-07
content_last_captured: 2026-08-26
wiki_revision_id: 160837
categories: "Meetings"
distinct_versions_archived: 5
---

# Meetings/ThirdParty

# Weekly Third Party meetings

- Third Party meeting for all aspects of Third Party needs:
  - First Monday of the month at 1500 UTC in `#openstack-meeting`. Everyone interested in any aspect Third Party process is encouraged to attend.
  - Constant irc channel in `#openstack-third-party-ci`
  - Chair: Anita Kuno (anteaya), Lenny Verkhovsky (lennyb)
  - Please feel free to add agenda items (and your IRC nick in parenthesis).
- ~~Working Group: Third party CI operators interested in working to improving the consumability of infra CI components and sharing best practices are encouraged to attend. Details on the Third Party CI Working Group: [https://wiki.openstack.org/wiki/ThirdPartyCIWorkingGroup](../ThirdPartyCIWorkingGroup.md) `#openstack-meeting`, Monthly at first Monday of the month at 1500 UTC Sub-wiki: [https://wiki.openstack.org/wiki/ThirdPartyCIWorkingGroup](../ThirdPartyCIWorkingGroup.md) Chairs: Ramy Asselin (asselin) Please feel free to add agenda items (and your IRC nick in parenthesis).~~

## Goals for Third Party meetings

- drive the collection/aggregation of documentation towards a single place
- get OpenStack leads talking to other OpenStack leads about issues and solutions in the third party space
- to work towards a common interface for third party folks who may have contact with multiple projects
  - document the process to get started in the third party testing space
  - document information in a common interface both for projects and for third party organizations
- to provide a forum for the curious and for OpenStack programs who are not yet in this space but may be in the future
- to encourage questions from third party folks and support the sourcing of answers
- work with infra to improve consumability of infra components, this can include refactoring code, offering documentation patches and reviewing current code

## Reference links

- Common-ci - Solution for in-tree 3rd party CI system
  - Documentation: <http://docs.openstack.org/infra/openstackci/>
  - Notes for users who have set it up. These should be added back into the documentation and/or bug fixes: <https://etherpad.openstack.org/p/thirdpartyci>
- Spec to have infra host ci-watch
  - <http://specs.openstack.org/openstack-infra/infra-specs/specs/deploy-ci-dashboard.html>
- CI Watch - Third-party CI monitoring project (skylerberg)
  - Running instance of CI Watch: <http://ci-watch.tintri.com>
  - Bugs: <https://bugs.launchpad.net/ciwatch>
  - Blueprints: <https://blueprints.launchpad.net/ciwatch/>
- Patches for review
  - 3rd Party CI Tools: <https://review.openstack.org/#/q/project:stackforge/third-party-ci-tools+status:open,n,z>
  - Downstream-puppet: <https://review.openstack.org/#/q/topic:downstream-puppet+status:open,n,z>
  - CI Watch dashboard: <https://review.openstack.org/#/q/topic:ci-dashboard+status:open,n,z>
  - Enable Zuul to work behind a proxy: <https://review.openstack.org/#/c/240131/>

## Logs from past meetings

Previous meetings, with their notes and logs, can be found at

- 11/30/2015 (meetbot not working): <http://paste.openstack.org/show/480387/>
- Starting May 2014: <http://eavesdrop.openstack.org/meetings/third_party/>
- Before May 2014: <http://eavesdrop.openstack.org/meetings/third_party_ci/>
