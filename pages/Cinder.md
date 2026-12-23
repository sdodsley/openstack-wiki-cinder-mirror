---
title: "Cinder"
source: https://wiki.openstack.org/wiki/Cinder
wayback: https://web.archive.org/web/20260815005907/https://wiki.openstack.org/wiki/Cinder
content_first_captured: 2026-08-15
content_last_captured: 2026-08-26
wiki_revision_id: 187677
categories: "Cinder"
distinct_versions_archived: 58
---

# Cinder

**Note:** The wiki.openstack.org pages are for development team collaboration and documentation. If you are looking for official project documentation, please go to <https://docs.openstack.org/cinder/latest/>.

**Official Title:** OpenStack Block Storage Cinder

**PTL:** Jon Bernard <jobernar@redhat.com>

**Mission Statement:**

> To implement services and libraries to provide on demand, self-service access to Block Storage resources. Provide Software Defined Block Storage via abstraction and automation on top of various traditional backend block storage devices.

**Jump to the Active Etherpads List**

## Description

Cinder is a Block Storage service for OpenStack. It's designed to present storage resources to end users that can be consumed by the OpenStack Compute Project (Nova). This is done through the use of either a reference implementation (LVM) or plugin drivers for other storage. The short description of Cinder is that it virtualizes the management of block storage devices and provides end users with a self service API to request and consume those resources without requiring any knowledge of where their storage is actually deployed or on what type of device.

## Documentation

For a quick overview of the Cinder project's organization, deliverables, and processes, take a look at our [Getting Started](https://docs.openstack.org/cinder/latest/contributor/contributing.html) page.

See <https://docs.openstack.org/cinder> for the official cinder documentation.

## Core Team

See [current members](https://review.openstack.org/#/admin/groups/83,members).

## Project Meetings

See [Meetings/Cinder](CinderMeetings.md).

## Getting in Touch

We use the [openstack-discuss@lists.openstack.org](http://lists.openstack.org/cgi-bin/mailman/listinfo/openstack-discuss) mailing list for discussions using subjects with the prefix "[cinder]".

- Mailing list archive: <http://lists.openstack.org/pipermail/openstack-discuss/>
- For discussions prior to Mon Nov 19 00:04:26 UTC 2018, see the old "dev list" archive: <http://lists.openstack.org/pipermail/openstack-dev/>

We also hang out on IRC in **`#openstack-cinder`** ... you can find out where (that is, which IRC network we use) and get IRC tips in the [OpenStack contributor guide](https://docs.openstack.org/contributors/common/irc.html).

- IRC logs are available in: [http://eavesdrop.openstack.org/irclogs/#openstack-cinder/](http://eavesdrop.openstack.org/irclogs/%23openstack-cinder/)

## Related projects

- [Python Cinder client](https://github.com/openstack/python-cinderclient)
- [Brick](CinderBrick.md)

## Core Volume Drivers

For a list of the core drivers in each OpenStack release and the volume operations they support, see <https://docs.openstack.org/cinder/latest/reference/support-matrix.html>

## Contributing Code

For any new features, significant code changes, new drivers, or major bug fixes, please add a release note along with your patch. See the [Reno Documentation](http://docs.openstack.org/developer/reno/usage.html#creating-new-release-notes) for details on how to generate new release notes.

### How To Contribute A Driver

See [How to contribute a driver](Cinder/how-to-contribute-a-driver.md)

NOTE: For people working on getting their CI to handle Python 3, see [Cinder Third Party CI update to Python 3.7](Cinder/3rdParty-drivers-py3-update.md)

### How To Contribute A New Feature

See [How to contribute a new feature](Cinder/how-to-contribute-new-feature.md)

## Sample cinder.conf

The cinder.conf.sample is no longer maintained and tested in the source tree. Currently you can obtain a copy by running the command 'tox -e genconfig' in a cloned version of the Cinder project and then look in etc/cinder/ for the cinder.conf.sample file.

The newly generated file will have all options in the Cinder project, driver options included.

Additionally, the generated file is available in the Cinder documentation: <https://docs.openstack.org/cinder/latest/configuration/block-storage/samples/cinder.conf.html>

## Resources

### Etherpads

#### Active

- [Weekly upstream meet on wednesday](https://etherpad.opendev.org/p/cinder-hibiscus-meetings)
- [Tracking cinder check/gate failures during Xena development](https://etherpad.opendev.org/p/cinder-xena-ci-tracking)
- [Spec Review Tracking](https://etherpad.openstack.org/p/cinder-spec-review-tracking)
- [Outreachy Project Ideas](https://etherpad.openstack.org/p/cinder-outreachy-project-ideas)
- [Cinder useful links](https://etherpad.opendev.org/p/cinder-useful-links)

#### Historic

- [Default iscsihelper LIO](https://etherpad.openstack.org/p/cinder-default-iscsihelper-lio)
- [Cinder/Nova API Changes](https://etherpad.openstack.org/p/cinder-nova-api-changes)
- [Newton Midcycle](https://etherpad.openstack.org/p/newton-cinder-midcycle)
- [Newton Summit Ideas](https://etherpad.openstack.org/p/newton-cinder-summit-ideas)
- [Mitaka Final Push](https://etherpad.openstack.org/p/cinder-mataka-release-final-push)
- [Mitaka Spec Review Tracking](https://etherpad.openstack.org/p/mitaka-cinder-spec-review-tracking)
- [Mitaka Midcycle Meetup- Planning](https://etherpad.openstack.org/p/mitaka-cinder-midcycle)
- [Mitaka Summit- Planning](https://etherpad.openstack.org/p/cinder-mitaka-summit-topics)
- [Liberty Midcycle Meetup- Notes](https://etherpad.openstack.org/p/cinder-meetup-summer-2015)
- [Liberty Midcycle Meetup- Planning](https://etherpad.openstack.org/p/cinder-liberty-midcycle-meetup)

### Review Links

- [Cinder Priority Reviews Dashboard](https://review.opendev.org/dashboard/?foreach=%28project%3Aopenstack%2Fcinder+OR%0Aproject%3Aopenstack%2Fpython%2Dcinderclient+OR%0Aproject%3Aopenstack%2Fpython%2Dbrick%2Dcinderclient%2Dext+OR%0Aproject%3Aopenstack%2Fos%2Dbrick+OR%0Aproject%3Aopenstack%2Fcinderlib+OR%0Aproject%3Aopenstack%2Frbd%2Discsi%2Dclient+OR%0Aopenstack%2Fcinder%2Dtempest%2Dplugin%29+status%3Aopen&title=Cinder+Priorities+Dashboard&High+Priority+Changes=label%3AReview%2DPriority%3D2&Priority+Changes=label%3AReview%2DPriority%3D1&Blocked+Reviews=label%3AReview%2DPriority%3D%2D1)
- [Cinder Projects Review Inbox](https://review.opendev.org/dashboard/?title=Cinder+Review+Dashboard&foreach=%28project:openstack/cinder+OR%0Aproject:openstack/python-cinderclient+OR%0Aproject:openstack/os-brick+OR%0Aproject:openstack/cinderlib+OR%0Aproject:openstack/python-brick-cinderclient-ext+OR%0Aproject:openstack/rbd-iscsi-client+OR%0Aproject:openstack/cinder-tempest-plugin%29+status:open&Small+Patches=NOT+label:Code-Review%3C=-1,cinder-core+delta:%3C=10&5+Days+Without+Feedback=NOT+label:Code-Review%3C=-1+NOT+label:Code-Review%3E=1+NOT+is:reviewed+age:5d&Bug+Fixes+without+Negative+Feedback=NOT+label:Workflow%3E=1+NOT+label:Workflow%3C=-1+NOT+owner:self+limit:50+branch:master+intopic:%5Ebug.*+NOT+reviewedby:self&Blueprints+without+Negative+Feedback=NOT+label:Workflow%3E=1+NOT+label:Workflow%3C=-1+label:Verified%3E=1+NOT+owner:self+NOT+label:Code-Review%3C=-1+NOT+label:Code-Review%3E=2+limit:50+branch:master+intopic:%5Ebp.*+NOT+reviewedby:self&Needs+Final++2=label:Code-Review%3E=2+NOT+label:Code-Review%3C=-2+NOT+reviewedby:self&Patches+I+-2%27d=label:Code-Review%3C=-2,self&Stable+Branches=branch:%5Estable/.*+NOT+reviewedby:self)
- [In progress bugs](https://bugs.launchpad.net/cinder/+bugs?field.searchtext=&orderby=-importance&search=Search&field.status%3Alist=INPROGRESS&assignee_option=any&field.assignee=&field.bug_reporter=&field.bug_commenter=&field.subscriber=&field.structural_subscriber=&field.tag=-drivers&field.tags_combinator=ANY&field.has_cve.used=&field.omit_dupes.used=&field.omit_dupes=on&field.affects_me.used=&field.has_patch.used=&field.has_branches.used=&field.has_no_branches.used=&field.has_blueprints.used=&field.has_no_blueprints.used=)
- [New bugs](https://bugs.launchpad.net/cinder/+bugs?field.searchtext=&orderby=-importance&search=Search&field.status%3Alist=NEW&assignee_option=any&field.assignee=&field.bug_reporter=&field.bug_commenter=&field.subscriber=&field.structural_subscriber=&field.tag=-drivers&field.tags_combinator=ANY&field.has_cve.used=&field.omit_dupes.used=&field.omit_dupes=on&field.affects_me.used=&field.has_patch.used=&field.has_branches.used=&field.has_no_branches.used=&field.has_blueprints.used=&field.has_no_blueprints.used=)
- Stable Branches Reviews
  - [all stable and driverfix branches](https://review.openstack.org/#/dashboard/?foreach=%28project%3Aopenstack%2Fcinder+OR%0Aproject%3Aopenstack%2Fpython%2Dcinderclient+OR%0Aproject%3Aopenstack%2Fos%2Dbrick+OR%0Aproject%3Aopenstack%2Fcinderlib+OR%0Aproject%3Aopenstack%2Fpython%2Dbrick%2Dcinderclient%2Dext%29+status%3Aopen%0A%28branch%3A%5Edriverfixes%2F.%2A+OR%0Abranch%3A%5Estable%2F.%2A%29&title=Cinder+Project%3A+All+Stable+and+Driverfix+Branches&Needs+Final+%2B2=label%3ACode%2DReview%3E%3D2+NOT+label%3ACode%2DReview%3C%3D%2D2&Without+Negative+Feedback=NOT+label%3AWorkflow%3E%3D1+NOT+label%3AWorkflow%3C%3D%2D1+label%3AVerified%3E%3D1+NOT+owner%3Aself+NOT+label%3ACode%2DReview%3C%3D%2D1+NOT+label%3ACode%2DReview%3E%3D2+limit%3A50&Probably+Not=NOT+label%3AWorkflow%3E%3D1+NOT+label%3AWorkflow%3C%3D%2D1+label%3ACode%2Dreview%3C%3D%2D1+NOT+owner%3Aself+limit%3A50&Own+Patches=owner%3Aself&Patches+I+%2D2%27d=label%3ACode%2DReview%3C%3D%2D2%2Cself)
  - [stable/stein only](https://review.openstack.org/#/dashboard/?foreach=%28project%3Aopenstack%2Fcinder+OR%0Aproject%3Aopenstack%2Fpython%2Dcinderclient+OR%0Aproject%3Aopenstack%2Fos%2Dbrick+OR%0Aproject%3Aopenstack%2Fcinderlib+OR%0Aproject%3Aopenstack%2Fpython%2Dbrick%2Dcinderclient%2Dext%29%0Astatus%3Aopen%0Abranch%3Astable%2Fstein&title=Cinder+stable%2Fstein+Reviews&Needs+Final+%2B2=label%3ACode%2DReview%3E%3D2+NOT+label%3ACode%2DReview%3C%3D%2D2&Without+Negative+Feedback=NOT+label%3AWorkflow%3E%3D1+NOT+label%3AWorkflow%3C%3D%2D1+label%3AVerified%3E%3D1+NOT+owner%3Aself+NOT+label%3ACode%2DReview%3C%3D%2D1+NOT+label%3ACode%2DReview%3E%3D2+limit%3A50&Probably+Not=NOT+label%3AWorkflow%3E%3D1+NOT+label%3AWorkflow%3C%3D%2D1+label%3ACode%2Dreview%3C%3D%2D1+NOT+owner%3Aself+limit%3A50&Own+Patches=owner%3Aself&Patches+I+%2D2%27d=label%3ACode%2DReview%3C%3D%2D2%2Cself)
  - [extended maintenance (including driverfixes) only](https://review.openstack.org/#/dashboard/?foreach=%28project%3Aopenstack%2Fcinder+OR%0Aproject%3Aopenstack%2Fpython%2Dcinderclient+OR%0Aproject%3Aopenstack%2Fos%2Dbrick+OR%0Aproject%3Aopenstack%2Fcinderlib+OR%0Aproject%3Aopenstack%2Fpython%2Dbrick%2Dcinderclient%2Dext%29+status%3Aopen%0A%28branch%3A%5Edriverfixes%2F.%2A+OR%0Abranch%3Astable%2Focata+OR%0Abranch%3Astable%2Fpike%29&title=Cinder+Extended+Maintenance+Branches+Reviews&Needs+Final+%2B2=label%3ACode%2DReview%3E%3D2+NOT+label%3ACode%2DReview%3C%3D%2D2&Without+Negative+Feedback=NOT+label%3AWorkflow%3E%3D1+NOT+label%3AWorkflow%3C%3D%2D1+label%3AVerified%3E%3D1+NOT+owner%3Aself+NOT+label%3ACode%2DReview%3C%3D%2D1+NOT+label%3ACode%2DReview%3E%3D2+limit%3A50&Probably+Not=NOT+label%3AWorkflow%3E%3D1+NOT+label%3AWorkflow%3C%3D%2D1+label%3ACode%2Dreview%3C%3D%2D1+NOT+owner%3Aself+limit%3A50&Own+Patches=owner%3Aself&Patches+I+%2D2%27d=label%3ACode%2DReview%3C%3D%2D2%2Cself)

### PTG and Summit Meeting Summaries

- [2025.1 (Epoxy) PTG Summary](CinderEpoxyPTGSummary.md)
- [2024.1 (Caracal) Midcycle Summary](CinderCaracalMidCycleSummary.md)
- [2024.1 (Caracal) PTG Summary](CinderCaracalPTGSummary.md)
- [2023.2 (Bobcat) Midcycle Summary](CinderBobcatMidCycleSummary.md)
- [2023.2 (Bobcat) PTG Summary](CinderBobcatPTGSummary.md)
- [2023.1 (Antelope) Midcycle Summary](CinderAntelopeMidCycleSummary.md)
- [2023.1 (Antelope) PTG Summary](CinderAntelopePTGSummary.md)
- [Zed Midcycle Summary](CinderZedMidCycleSummary.md)
- [Zed PTG Summary](CinderZedPTGSummary.md)
- [Yoga Midcycle Summary](CinderYogaMidCycleSummary.md)
- [Yoga PTG Summary](CinderYogaPTGSummary.md)
- [Xena Mid-Cycle Summary](CinderXenaMidCycleSummary.md)
- [Xena PTG Summary](CinderXenaPTGSummary.md)
- [Wallaby Mid-Cycle Summary](CinderWallabyMidCycleSummary.md)
- [Wallaby PTG Summary](CinderWallabyPTGSummary.md)
- [Victoria Mid-Cycle Summary](CinderVictoriaMidCycleSummary.md)
- [Victoria PTG Summary](CinderVictoriaPTGSummary.md)
- [Ussuri Mid-Cycle Summary](CinderUssuriMidCycleSummary.md)
- [Ussuri PTG Summary](CinderUssuriPTGSummary.md)
- [Train Mid-Cycle Summary](CinderTrainMidCycleSummary.md)
- [Train Summit and PTG Summary](CinderTrainSummitandPTGSummary.md)
- [Stein Mid-Cycle Summary](CinderSteinMidCycleSummary.md)
- [Stein PTG Summary](CinderSteinPTGSummary.md)
- [Vancouver Summit 2018 Summary](VancouverSummit2018Summary.md)
- [Rocky PTG Summary](CinderRockyPTGSummary.md)
- [Queens PTG Summary](CinderQueensPTGSummary.md)
- [Pike PTG Summary](CinderPikePTGSummary.md)

### Cinder YouTube Channel

- [Midcycle/PTG Videos and Related Content](https://www.youtube.com/channel/UCJ8Koy4gsISMy0qW3CWZmaQ/videos)
