export declare class PanoramaModel {
    id: string;
    title: string;
    height: number;
    description?: string;
    initalPanoramaRoomId?: string;
    sceneFadeDuration: number;
    autoLoad: boolean;
    created_at: string;

    panoramaRooms: Array<PanoramaRoomModel>;
}

export declare class PanoramaRoomModel {
    id: string;
    title: string;
    hfov: number;
    pitch: number;
    yaw: number;
    northOffset: number;
    type: string;
    imageUrl?: string;
    created_at: string;

    panoramaHotSpots: Array<PanoramaHotSpotModel>;
}

export class PanoramaHotSpotModel {
    id: string;
    pitch: number;
    yaw: number;
    hotSpotType: HotSpotType;
    text: string;
    URL?: string;
    sceneId?: string;
    cssClass?: string;
    video?: string;
    image?: string;
    width?: number;
    attributes?:  Record<string, string>;
    targetPitch?: number;
    targetYaw?: number;
    targetHfov?: number;
    created_at: string;
}

export class RequestPanoramaHotSpotModel extends PanoramaHotSpotModel {
    csrfmiddlewaretoken: string;
    panorama_room: string;
}

export class AddPanoramaHotSpotModel extends RequestPanoramaHotSpotModel {
}

export class ChangePanoramaHotSpotModel extends RequestPanoramaHotSpotModel {
    changeId: string;
}

export class DeletePanoramaHotSpotModel {
    csrfmiddlewaretoken: string;
    deleteId: string;
}

export enum HotSpotType {
    INFO = "INFO",
    LINK = "LINK"
}