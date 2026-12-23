---
title: "ThirdPartySystems/CloudByte CI"
source: https://wiki.openstack.org/wiki/ThirdPartySystems/Cloudbyte_CI
wayback: https://web.archive.org/web/20161204124055/https://wiki.openstack.org/wiki/ThirdPartySystems/CloudByte_CI
content_first_captured: 2016-12-04
content_last_captured: 2019-08-23
wiki_revision_id: 133639
categories: "ThirdPartySystems"
---

# ThirdPartySystems/CloudByte CI

**3rd party system:** CloudByte CI

- **Gerrit Account**: CloudByteCI
- **Contact Information**: openstack-dev@cloudbyte.com, amit.das@cloudbyte.com, abhishek@cloudbyte.com, senthilkumar.e@cloudbyte.com, karthi.m@cloudbyte.com, kiran.mova@cloudbyteinc.com
- **Intent**: Testing CloudByte Cinder driver.
- **Structure**: Jenkins, Zuul, Gearman, Static DevStack Slave
- **Method**: Using Zuul to connect to Gerrit, trigger Jenkins job to run DevStack, then Tempest volume API and basic scenario tests.
- **OpenStack Programs**: Cinder, Tempest
- **Current Status**: Under Maintenance

---

**Recheck trigger:** "recheck cloudbyte"
