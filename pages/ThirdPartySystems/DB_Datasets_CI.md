---
title: "ThirdPartySystems/DB Datasets CI"
source: https://wiki.openstack.org/wiki/ThirdPartySystems/DB_Datasets_CI
wayback: https://web.archive.org/web/20161204124036/https://wiki.openstack.org/wiki/ThirdPartySystems/DB_Datasets_CI
content_first_captured: 2016-12-04
content_last_captured: 2019-08-23
wiki_revision_id: 85926
categories: "ThirdPartySystems"
---

# ThirdPartySystems/DB Datasets CI

**3rd party system:** DB Datasets CI

- **Gerrit Account**: turbo-hipster
- **Contact Information**: rcbau@rcbops.com
- **Intent**: Continuous integration for OpenStack nova database migrations.
- **Structure**: Deployed with zuul + nodepool + turbo-hipster
- **Method**: For each new patchset for Nova the database migrations are ran against real user datasets and timed to catch performance issues that may cause significant maintenance times for operators.
- **OpenStack Programs**: nova
- **Current Status**: In production, voting

---

[More information at Nova/Turbo-Hipster](../Nova/Turbo-Hipster.md)
