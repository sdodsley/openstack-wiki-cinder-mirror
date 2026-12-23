---
title: "Cinder/Contributing"
source: https://wiki.openstack.org/wiki/Cinder/Contributing
wayback: https://web.archive.org/web/20190822002455/https://wiki.openstack.org/wiki/Cinder/Contributing
content_first_captured: 2019-08-22
content_last_captured: 2026-08-31
wiki_revision_id: 162342
---

# Cinder/Contributing

# Contributing to Cinder

The project team hangs out on Freenode in the #openstack-cinder channel, feel free to drop by and stay as long as you want to discuss your future implementation. We use the [OpenStack](https://web.archive.org/web/2026/https://wiki.openstack.org/wiki/OpenStack) General Mailing List for our email discussions tagging the the subject with [cinder].

The project team officially meets once a week, see [Cinder's Meeting Agenda](../CinderMeetings.md)

## Setting-up cinder via devstack

The easiest way to develop on Cinder is to use [devstack](http://devstack.org).

## Possible tasks

### Update documentation

Try following the [documentation to set-up and configuring Cinder](https://docs.openstack.org/cinder/latest/contributor/index.html) to see if the documention is not wrong or out-dated would be a good first step.

Once everything's working, the next step would be to read the rest of the documentation to see if everything that's written is still true. Anything that's not clear or might be missing should be [fixed and updated](https://github.com/openstack/openstack-manuals).

To update the documentation, the best way is to [send a patch](https://web.archive.org/web/2026/https://wiki.openstack.org/wiki/Documentation/HowTo). But notifying the team via the [development mailing list](https://web.archive.org/web/2026/https://wiki.openstack.org/wiki/MailingLists#Development_List) or via IRC is fine too.

### Close old fixed bugs

Old bugs are nasty. Even when they are long dead, they clog bug views and render the lists unusable. Just look at old bugs and check if they still apply! If they don't, close them as *FixReleased* (if you can pinpoint when they were fixed) or *Invalid* (if you can't).

### Fix bugs

The best thing you can do is to kill a living bug. Just look at the list of *Confirmed* or *Triaged* and pick your target. Submit a change that fixes it. Ask for review help on the channel. A good place to start with fixing bugs is looking at bugs that are tagged with [low hanging fruit](https://bugs.launchpad.net/cinder/+bugs?field.tag=low-hanging-fruit).

### Review patches

You can review patches on the Gerrit platform for [cinder](https://review.openstack.org/#/q/status:open+project:openstack/cinder,n,z) and for [python-cinderclient](https://review.openstack.org/#/q/status:open+project:openstack/python-cinderclient,n,z).

We also have a [list](http://status.openstack.org/reviews/#cinder) of prioritized reviews that are targeted for the current milestone.

### Triage incoming bugs

It's sometimes hard to distinguish fresh bugs from false alarms. You can help by using your expertise or reproduction skills on *New* bugs. If you can confirm the issue, set the bug to *Confirmed*. If you can fix it, read the previous entry. If you need more info from the reporter, set it to *Incomplete*. And if it happens to not really be valid, set it to *Invalid*!

You can read more information about [how to do bug triaging for OpenStack](https://web.archive.org/web/2026/https://wiki.openstack.org/wiki/BugTriage).
