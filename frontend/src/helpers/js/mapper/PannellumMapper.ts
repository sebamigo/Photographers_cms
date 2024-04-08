import { Scene, ViewerConfiguration } from "@helpers/model/Pannellum";
import { BasicHotSpot, InfoHotSpot, LinkHotSpot } from "@helpers/model/extension/HotSpotExtension";
import { HotSpotType, PanoramaHotSpotModel, PanoramaModel, PanoramaRoomModel } from "@helpers/model/proxy/Panorama";


export class PannellumMapper {
    mapPanoramaModelToViewerConfiguration(panoramaModel: PanoramaModel) : ViewerConfiguration {
        var config = new ViewerConfiguration();
    
        config.default = {
            firstScene: panoramaModel.initalPanoramaRoomId,
            sceneFadeDuration: panoramaModel.sceneFadeDuration,
            autoLoad: panoramaModel.autoLoad
        };
        config.scenes = [];
    
        panoramaModel.panoramaRooms
            .forEach((panoramaRoom) => {config.scenes[panoramaRoom.id] = (this.mapPanoramaRoomModelToScene(panoramaRoom))});
    
        return config;
    }

    mapPanoramaRoomModelToScene(panoramaRoomModel: PanoramaRoomModel): Scene {
        var scene = {
            external_id: panoramaRoomModel.id,
            title: panoramaRoomModel.title,
            hfov: panoramaRoomModel.hfov,
            pitch: panoramaRoomModel.pitch,
            yaw: panoramaRoomModel.yaw,
            northOffset: panoramaRoomModel.northOffset,
            type: panoramaRoomModel.type,
            panorama: panoramaRoomModel.imageUrl,
            hotSpots: []
        };
    
        panoramaRoomModel.panoramaHotSpots
            .forEach((panoramaHotSpotModel) => scene.hotSpots.push(this.mapPanoramaHotSpotModelToHotSpot(panoramaHotSpotModel)));
        
        return scene;
    }

    mapPanoramaHotSpotModelToHotSpot(panoramaHotSpotModel: PanoramaHotSpotModel): BasicHotSpot {
        var hotSpot : BasicHotSpot;
    
        switch (panoramaHotSpotModel.hotSpotType) {
            case HotSpotType.INFO:
                hotSpot = new InfoHotSpot();
                break;
            case HotSpotType.LINK:
                hotSpot = new LinkHotSpot();
                break;
            default:
                hotSpot = new BasicHotSpot();
                break;
        }
        hotSpot.external_id = panoramaHotSpotModel.id,
        hotSpot.id = panoramaHotSpotModel.id,
        hotSpot.pitch = panoramaHotSpotModel.pitch;
        hotSpot.yaw = panoramaHotSpotModel.yaw;
        hotSpot.text = panoramaHotSpotModel.text;
        hotSpot.URL = panoramaHotSpotModel.URL;
        //hotSpot.sceneId = panoramaHotSpotModel.sceneId; removed because we want to override the process of loading a new scene
        hotSpot.nextScene = panoramaHotSpotModel.sceneId; // we use this instead of sceneId
        hotSpot.cssClass = panoramaHotSpotModel.cssClass;
        hotSpot.video = panoramaHotSpotModel.video;
        hotSpot.image = panoramaHotSpotModel.image;
        hotSpot.width = panoramaHotSpotModel.width;
        hotSpot.attributes = panoramaHotSpotModel.attributes;
        hotSpot.targetPitch = panoramaHotSpotModel.targetPitch;
        hotSpot.targetYaw = panoramaHotSpotModel.targetYaw;
        hotSpot.targetHfov = panoramaHotSpotModel.targetHfov;
    
        return hotSpot;
    }
}