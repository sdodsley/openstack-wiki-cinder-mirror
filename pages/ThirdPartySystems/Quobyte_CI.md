---
title: "ThirdPartySystems/Quobyte CI"
source: https://wiki.openstack.org/wiki/ThirdPartySystems/Quobyte_CI
wayback: https://web.archive.org/web/20260829133143/https://wiki.openstack.org/wiki/ThirdPartySystems/Quobyte_CI
content_first_captured: 2026-08-29
content_last_captured: 2026-08-29
wiki_revision_id: 186979
categories: "ThirdPartySystems"
distinct_versions_archived: 5
---

# ThirdPartySystems/Quobyte CI

**3rd party system:** Quobyte CI

- **Gerrit Account**: quobyteci
- **Contact Information**: primary contact: silvan@quobyte.com (kaisers@IRC); backup contacts (in order): robert@quobyte.com (mrlarkin@IRC), felix@quobyte.com, bjoern@quobyte.com,
- **Intent**: Test Cinder, OS-Brick, and Nova changes against [Quobyte](../Quobyte.md) drivers
- **Structure**: Single host with Jenkins & local Quobyte installation
- **Method**: Jenkins Gerrit plugin monitors the Gerrit event stream and triggers test builds, ansible based installation in DevStack instances, running volume related tempest as well as cinder-plugin tests vs. Cinder, OS-Brick, and Nova changes on a Quobyte backend based setup.
- **OpenStack Programs**: Cinder, OS-Brick, and Nova
- **Current Status**: enabled

---

#### Quobyte CI Specific Rechecks

All CI systems run by Quobyte support rechecking by adding the comment 'run-Quobyte CI' to the patch set in question.  
**Recheck trigger:** "run-Quobyte CI"
