---
title: "Cinder/how-to-contribute-a-driver"
source: https://wiki.openstack.org/wiki/Cinder/how-to-contribute-a-driver
wayback: https://web.archive.org/web/20260830055727/https://wiki.openstack.org/wiki/Cinder/how-to-contribute-a-driver
content_first_captured: 2026-08-30
content_last_captured: 2026-08-30
wiki_revision_id: 184980
categories: "Cinder"
distinct_versions_archived: 9
---

# Cinder/how-to-contribute-a-driver

# How To Contribute a driver to Cinder

### Deadline for the Current Development Cycle

The deadline for new backend drivers is **Milestone 2** of the current development cycle. **By this deadline, your driver should have working third party CI and no code review issues.** You can find the date of Milestone 2 on the [current release](https://releases.openstack.org/index.html) schedule. (Take the link for the "Series" name, and a link to the release schedule will be at the top of the page.) If you are working toward the *next* cycle, and the schedule has not yet been posted, you can get a rough idea by looking at previous release schedules.

For clarification, a patch is also considered a new driver when it's introducing a new protocol into the driver. For example, if your driver supports iSCSI, but your patch proposes support for FibreChannel, that's a new driver patch.

### All About Cinder Drivers

See [All About Cinder Drivers](https://docs.openstack.org/cinder/latest/drivers-all-about.html) for general information about drivers, including a discussion of "supported" vs. "unsupported" drivers and driver compliance.

### Third Party CI Requirement Policy

See [third party CI](tested-3rdParty-drivers.md) wiki.

For people working on getting their CI to handle Python 3, see [Cinder Third Party CI update to Python 3.7](3rdParty-drivers-py3-update.md)

### Before you write any code

- Read the [How To Contribute Page](https://web.archive.org/web/2026/https://wiki.openstack.org/wiki/How_To_Contribute#If_you.27re_a_developer).

- Read the [Cinder wiki page](../Cinder.md).

- Understand how Cinder works, what it's used for, why the other projects in OpenStack may or may not use it. Fully understand the difference between ephemeral storage on the Nova side versus the persistent storage offered by Cinder

- Cinder offers a reference implementation that should be used as a model. The reference implementation driver file is [cinder/volume/drivers/lvm.py](https://github.com/openstack/cinder/blob/master/cinder/volume/drivers/lvm.py), not to be mistaken for cinder/volume/driver.py which is the base class that all of the drivers inherit from. Note that there are a lot of options that show up there regarding iSCSI targets etc, but this gives you an idea of the expectations in terms of features that are implemented and some of the behaviors. I strongly recommend loading up [devstack](http://devstack.org) (you're going to need it to test your driver anyway) and play around with the default LVM. It's really important that you get a feel for how Cinder works and interacts with the other OpenStack projects before you get too far along.

- You must submit a [blueprint](https://web.archive.org/web/2026/https://wiki.openstack.org/wiki/Blueprints) in [Launchpad](https://launchpad.net/cinder) introducing your driver, so that it can be targeted for a release, and prioritized to receive code reviews. This will also get your effort to contribute a driver some visibility within the Cinder community. Do this right away so that you don't get any surprises later. You don't need a [cinder spec](https://github.com/openstack/cinder-specs) for most drivers. (If a spec is required for some reason, we will let you know.)

- We have a development channel on OFTC: #openstack-cinder. There are developers here round the clock, it's a great resource for you get started. Log in, ask questions, don't stare at code in isolation for a week... if you're stuck on something just ask. There's also no need to start off with "Can I ask a question"... you likely won't get a response. Just type in your question, that way anybody monitoring the channel that might know the answer can step in and answer.

### Writing Code

- You must implement all of the methods that exist as [core features](https://docs.openstack.org/cinder/latest/contributor/drivers.html).

- Your driver should not make any state changes. (e.g. make Cinder database calls). The [volume manager](https://github.com/openstack/cinder/blob/master/cinder/volume/manager.py) is responsible for making state changes after the driver is done talking to the storage backend. Your driver should try not to read from database if possible.

- Unit tests for new code are required.

- Make sure you're not duplicating a configuration option that already exists. To verify this, you'll need to need look at the [cinder/etc/cinder.conf.sample file](https://docs.openstack.org/cinder/latest/configuration/block-storage/samples/cinder.conf.html).
  - Every effort should be made to reuse common config options before introducing driver-specific ones.
  - If options are added, you will need to run "tox -e genopts" to update the opts.py file that is used to generate our configuration references.

- Make sure to follow the [OpenStack Style Guide](http://docs.openstack.org/developer/hacking/). Very likely you'll get nit pick reviews otherwise, which is not productive either way.

- Cinder's [manager layer](https://github.com/openstack/cinder/blob/master/cinder/volume/manager.py) will log useful information like failures from the driver that are raised. However, you're more than welcome to add additional logging, but please follow our [logging guideline](http://specs.openstack.org/openstack/openstack-specs/specs/log-guidelines.html). (NOTE: In order to assist operators using public internet search engines to troubleshoot problems, log messages are no longer translated.)

- Cryptography
  - Drivers must not use md5 for any security-related purpose. (In fact, drivers should avoid using it at all, because some security audits only allow a "yes"/"no" checkbox for md5 use ... but that's up to the vendor.)
    - If md5 *is* being used for a non security-related purpose, the code must use oslo.utils and not call hashlib directly to access md5. Here's an example of how to do this: <https://review.opendev.org/c/openstack/os-brick/+/756151>
  - Any cryptography done by a driver should be implemented by using a well-respected cryptographic library. *Under no circumstances should a driver implement its own cryptographic functions.*

### Submitting Driver For Review

When submitting your driver, please include a release note along with your patch. See the [Reno Documentation](http://docs.openstack.org/developer/reno/usage.html#creating-new-release-notes) for details on how to generate new release notes.

The release note should be something along the lines of:

```
---
features:
 - Added backend driver for vendor storage.
```

- All new code must be Python 3 only. Unit tests will be run with all of the current cycle's supported runtimes, but additional runtime testing should be performed. Check the [supported runtimes](https://governance.openstack.org/tc/reference/runtimes/) for the current cycle.
  - for the Yoga cycle: python 3.8 and python 3.9

- Do **NOT** bother the Cinder team for reviews. We are aware of your patch being posted.

- Make sure your commit message follows the [OpenStack project guidelines](https://web.archive.org/web/2026/https://wiki.openstack.org/wiki/GitCommitMessages).

- Make sure your driver has appropriate [third party testing](tested-3rdParty-drivers.md) done. It is required that your CI posts the [necessary tests pass](tested-3rdParty-drivers.md). Since your driver is not yet merged, follow [instructions](tested-3rdParty-drivers.md) to have you unmerged driver properly tested.

- Documentation is now kept in the openstack/cinder repo. At a minimum, please add a basic description of your driver and its configuration options under the [volume driver section of the Configuration reference](https://github.com/openstack/cinder/tree/master/doc/source/configuration/block-storage/drivers).

- [Post your review](http://docs.openstack.org/infra/manual/developers.html#development-workflow).

### After Your Driver Is Added

Congratulations! You're not done yet though. After your driver has been merged there are still some things that need to be done.

- Make sure there is documentation for your driver so that operators know how to configure it
  - documentation is stored in the same repository where you committed your driver code
  - files go in **cinder/doc/source/configuration/block-storage/drivers**
  - look at the other files in that directory to get an idea of what's expected
    - note: for a backup driver, your doc goes in **cinder/doc/source/configuration/block-storage/backup**
- Update **cinder/doc/source/reference/support-matrix.ini** with the appropriate information for your driver
- Continue to be available on IRC and attend the weekly meetings in case questions come up.
- Subscribe to receive bugs for your driver! The Cinder team will be triaging bugs and will tag bugs with the name of your company that are related to your driver. To subscribe:
  - Go to <https://bugs.launchpad.net/openstack/cinder/+bug>
  - Click 'Subscribe to bug mail'
  - Click the radio button "are added and changed in any way"
  - Click checkbox 'Bugs must match this filter (...)"
  - Click tags
  - With "match all tags" selected type in the field the name of your company.
