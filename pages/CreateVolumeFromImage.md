---
title: "CreateVolumeFromImage"
source: https://wiki.openstack.org/wiki/CreateVolumeFromImage
wayback: https://web.archive.org/web/20151027033108/https://wiki.openstack.org/wiki/CreateVolumeFromImage
content_first_captured: 2015-10-27
content_last_captured: 2015-10-27
---

# CreateVolumeFromImage

- **Launchpad Entry**: <https://blueprints.launchpad.net/cinder/+spec/create-volume-from-image>
- **Created**: 27 Jul 2012
- **Contributors**: Unmesh Gurjar

## Summary

Add the ability in Cinder to:

1. create bootable volumes directly from glance images.
2. create an image of a volume.

**Limitations:**

1. Create volume from image: The image size needs to be in GBs (like 1GB, 2GB) for booting from the volume to work.
2. To start with, both the features are supported for ISCSI volume driver only.
3. Currently, the feature only supports Glance image service.

## Release Note

Added following features:

1. Volume can be created from an image.
2. A volume's image can be created.

## Rationale

Currently there is no way for Cinder to create a volume based on an image or copy an image onto an existing volume. By providing these extension to Cinder, this can be achieved easily.

## User stories

User creates a Volume out of an image and boots an instance using that volume. User creates an image of a volume.

## Design

1. The VolumeActionController will have extensions to:
   1. upload volume to image service
   2. create a volume from an image (served by the image service).
2. Image service client should be added.

## Implementation

### Code Changes

Extend VolumeActionController to support the following API:

**1. Create Volume from Image:**

```
    URI: /volumes
    Request Body: JSON
            {
                "volume": {
                    "display_name": "vol-007",
                    "display_description": "create volume from image",
                    "size": 1,
                    "metadata": {"contents": "junk"},
                    "imageRef": "f4cf905f-7c58-4d7b-8314-8dd8a2d1d483"
                 }
            }

    Normal Response Code: 202
    Error Response Code(s): Bad Request (400), Not Found(404)
    
    Response: JSON
            {
                "volume": {
                "status": "creating",
                "display_name": "vol-007",
                "attachments": [(0)],
                "availability_zone": "cinder",
                "created_at": "2012-08-13T10:57:17.000000",
                "display_description": "create volume from image",
                "image_id": "f4cf905f-7c58-4d7b-8314-8dd8a2d1d483",
                "volume_type": "None",
                "snapshot_id": null,
                "metadata": {},
                "id": "5cb239f6-1baf-4fe1-bd78-c852cf00fa39",
                "size": 1
                }
            }

    Response: XML
            <?xml version="1.0" encoding="UTF-8"?>
            <volume xmlns:atom="http://www.w3.org/2005/Atom" xmlns="http://docs.openstack.org/volume/api/v1" status="creating" display_name="vol-007" availability_zone="cinder" created_at="2012-08-13 10:59:19" display_description="create volume from image" volume_type="None" snapshot_id="None" id="3424c4ef-6d45-4486-b6aa-3c7d910069b9" size="1">
                <attachments />
                <metadata />
            </volume>
```

**2. Upload volume API:**

```
    URI: /volumes/<volume_id>/action
    Request body: JSON
        {
            "os-volume_upload_image": {
                "force": <force_reuse_volume_flag>,
                "container_format": <container_format>,
                "disk_format": <disk_format>,
                "image_name": <image_name>
            }
        }

    Request body: XML
        <?xml version="1.0" encoding="UTF-8"?>
        <os-volume_upload_image
            xmlns="http://docs.openstack.org/cinder/api/v1" force="True"
            container_format="bare" disk_format="raw" image_name="cirros_img">
        </os-volume_upload_image>
    
    Normal Response Code: 202
    Error Response Code(s): Bad Request (400), Not Found(404)
    
    Response: JSON
        {
            "os-volume_upload_image": {
                "id": <volume_id>,
                "updated_at": <updated_at>,
                "status": 'uploading',
                "display_description": <display_description>,
                "size": <size>,
                "volume_type": <volume_type>,
                "image_id": <id>,
                "container_format": <container_format>,
                "disk_format": <disk_format>,
                "image_name": <name>
            }
        }

    Response: XML
        <?xml version="1.0" encoding="UTF-8"?>
        <os-volume_upload_image status="uploading" container_format="bare"
            disk_format="raw" updated_at="2012-08-02 13:28:55" volume_type="None"
            image_name="cirros_img" image_id="124a18a3-6c9e-4726-902a-6a8837673b92"
            display_description="None" id="6830523b-f277-45e6-a760-1053ee5eae55"
            size="1"/>
```

**Possible exceptions required to be handled:**

1. Volume does not exist: The API should return a 'Not Found(404)' response with an appropriate error message.
2. Volume is in use: A volume is in use and the 'force' option is set to False. The API should return a 'Bad Request (400)' response with an appropriate error message.
3. Image (to create a volume from) does not exist: The API should return a 'Not Found(404)' response with an appropriate error message.
4. Insufficient permissions accessing image: The API should return a 'Bad Request (400)' response with an appropriate error message.

**API Request Parameter Details:**

1. force : This parameter value defaults to False, and should be enabled with great caution. Turning this flag to True indicates that the API can use the Volume even if it is already "in-use".
2. container_format and disk_format: These parameters default to "bare" and "raw" respectively. The values should be set appropriately.
3. imageRef: This can either be a image UUID or image href returned by the Nova API.

### Migration

No database or core API changes.

## Test/Demo Plan

TBD.

## BoF agenda and discussion

---
