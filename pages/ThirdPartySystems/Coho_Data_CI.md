---
title: "ThirdPartySystems/Coho Data CI"
source: https://wiki.openstack.org/wiki/ThirdPartySystems/Coho_Data_CI
wayback: https://web.archive.org/web/20190820211607/https://wiki.openstack.org/wiki/ThirdPartySystems/Coho_Data_CI
content_first_captured: 2019-08-20
content_last_captured: 2019-08-20
wiki_revision_id: 150399
categories: "ThirdPartySystems"
distinct_versions_archived: 2
---

# ThirdPartySystems/Coho Data CI

**3rd party system:** Coho Data Storage CI

- **Gerrit Account**: coho-openstack-ci
- **Contact Information**: ravi.iyer@cohodata.com, stephen@cohodata.com, emil.rose@cohodata.com, openstack-ci@cohodata.com
- **Intent**: Test Openstack changes against the Coho Data Cinder driver
- **Structure**: Nodepool, Zuul, Jenkins, fully upstream components with local configuration
- **Method**: Using Zuul to connect to Gerrit
- **OpenStack Programs**: Cinder and Tempest
- **Current Status**: enabled, non-voting

---

**Recheck trigger:** "recheck CohoData"
