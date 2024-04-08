import { BasicHotSpot } from "@helpers/model/extension/HotSpotExtension";
import { AddPanoramaHotSpotModel, ChangePanoramaHotSpotModel, DeletePanoramaHotSpotModel } from "@helpers/model/proxy/Panorama";


export function mapBasicHotSpotToAddPanoramaHotSpotModel(hotSpot: BasicHotSpot, panorama_room: string, csrfToken: string): AddPanoramaHotSpotModel {
    var panoramaHotSpotModel = new AddPanoramaHotSpotModel();
    panoramaHotSpotModel.csrfmiddlewaretoken = csrfToken;
    panoramaHotSpotModel.panorama_room = panorama_room;

    panoramaHotSpotModel.pitch = hotSpot.pitch;
    panoramaHotSpotModel.yaw = hotSpot.yaw;
    panoramaHotSpotModel.hotSpotType = hotSpot.hotSpotType;
    panoramaHotSpotModel.text = hotSpot.text;
    panoramaHotSpotModel.URL = hotSpot.URL;
    //panoramaHotSpotModel.sceneId = hotSpot.sceneId; removed because we want to override the process of loading a new scene
    panoramaHotSpotModel.sceneId = hotSpot.nextScene; // we use this instead of sceneId
    panoramaHotSpotModel.cssClass = hotSpot.cssClass;
    panoramaHotSpotModel.video = hotSpot.video;
    panoramaHotSpotModel.image = hotSpot.image;
    panoramaHotSpotModel.width = hotSpot.width;
    panoramaHotSpotModel.attributes = hotSpot.attributes;
    panoramaHotSpotModel.targetPitch = hotSpot.targetPitch;
    panoramaHotSpotModel.targetYaw = hotSpot.targetYaw;
    panoramaHotSpotModel.targetHfov = hotSpot.targetHfov;

    return panoramaHotSpotModel;
}

export function mapBasicHotSpotToChangePanoramaHotSpotModel(hotSpot: BasicHotSpot, panorama_room: string, csrfToken: string): ChangePanoramaHotSpotModel {
    var panoramaHotSpotModel = new ChangePanoramaHotSpotModel();
    panoramaHotSpotModel.csrfmiddlewaretoken = csrfToken;
    panoramaHotSpotModel.changeId = hotSpot.external_id;
    panoramaHotSpotModel.panorama_room = panorama_room;

    panoramaHotSpotModel.pitch = hotSpot.pitch;
    panoramaHotSpotModel.yaw = hotSpot.yaw;
    panoramaHotSpotModel.hotSpotType = hotSpot.hotSpotType;
    panoramaHotSpotModel.text = hotSpot.text;
    panoramaHotSpotModel.URL = hotSpot.URL;
    //panoramaHotSpotModel.sceneId = hotSpot.sceneId; removed because we want to override the process of loading a new scene
    panoramaHotSpotModel.sceneId = hotSpot.nextScene; // we use this instead of sceneId
    panoramaHotSpotModel.cssClass = hotSpot.cssClass;
    panoramaHotSpotModel.video = hotSpot.video;
    panoramaHotSpotModel.image = hotSpot.image;
    panoramaHotSpotModel.width = hotSpot.width;
    panoramaHotSpotModel.attributes = hotSpot.attributes;
    panoramaHotSpotModel.targetPitch = hotSpot.targetPitch;
    panoramaHotSpotModel.targetYaw = hotSpot.targetYaw;
    panoramaHotSpotModel.targetHfov = hotSpot.targetHfov;

    return panoramaHotSpotModel;
}

export function mapBasicHotSpotToDeletePanoramaHotSpotModel(hotSpot: BasicHotSpot, csrfToken: string): DeletePanoramaHotSpotModel {
    var deletePanoramaHotSpotModel = new DeletePanoramaHotSpotModel();
    deletePanoramaHotSpotModel.csrfmiddlewaretoken = csrfToken;
    deletePanoramaHotSpotModel.deleteId = hotSpot.external_id;

    return deletePanoramaHotSpotModel;
}