---
title: "Puppet/bp-cinder-volume-multi-backend"
source: https://wiki.openstack.org/wiki/Puppet/bp-cinder-volume-multi-backend
wayback: https://web.archive.org/web/20220521151354/https://wiki.openstack.org/wiki/Puppet/bp-cinder-volume-multi-backend
content_first_captured: 2022-05-21
content_last_captured: 2022-05-21
wiki_revision_id: 76794
---

# Puppet/bp-cinder-volume-multi-backend

## Overview

We should be able to support [Cinder-multi-backend](../Cinder-multi-backend.md)

This moving this way would allow us to support multiple concurent backends.

## user story

### Use a single cinder-volume backend

currently you can

```
   class { 'cinder::volume': }
   
   class { 'cinder::volume::iscsi':
     iscsi_ip_address => '10.0.0.2',
   }
```

### Use two or more cinder-volume backends and assign them to different types

```
 class { 'cinder::volume': }
 
 cinder::backend::rbd {'images':
   rbd_user => 'images',
   rbd_pool => 'images',
 }
 
 cinder::backend::iscsi {'local-lvm':
   iscsi_ip_address => '10.0.0.2',
 }
 
 cinder::volume_type {'standard':
   backends => ['images', 'local-lvm']
```

### Use three or more cinder-volume backends and assign them two to one type and the other to another

...

## Requirements

1. must configure as many supported backends as possible
2. must be comptible with only defining one single backend
3. must configure cinder volume_type [example](http://www.sebastien-han.fr/blog/2013/04/25/ceph-and-cinder-multi-backend/)
4. if types are default, must allow for a default type (so scheduler can consider multiple seperate providers equally)

## Components

### backends

### volume_types
