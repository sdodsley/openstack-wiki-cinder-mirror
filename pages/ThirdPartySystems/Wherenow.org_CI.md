---
title: "ThirdPartySystems/Wherenow.org CI"
source: https://wiki.openstack.org/wiki/ThirdPartySystems/Wherenow.org_CI
wayback: https://web.archive.org/web/20161204125653/https://wiki.openstack.org/wiki/ThirdPartySystems/Wherenow.org_CI
content_first_captured: 2016-12-04
content_last_captured: 2019-08-23
wiki_revision_id: 70225
categories: "ThirdPartySystems"
---

# ThirdPartySystems/Wherenow.org CI

**3rd party system:** Wherenow.org CI

- **Gerrit Account**: wherenowjenkins
- **Contact Information**: Hugh Saunders IRC: freenode #openstack-ansible hughsaunders Timezone:UK
- **Intent**: Test multinode deploys of the playbooks in stackforge/os-ansible-deployment
- **Structure**: Jenkins + gerrit trigger plugin, running deployments on 5 clusters of 5 physical servers.
- **Method**: Deploying openstack using the playbooks in stackforge/os-ansible-deployment then testing with a subset of tempest tests.
- **OpenStack Programs**: stackforge/os-ansible-deployment
- **Current Status**: in development

---
