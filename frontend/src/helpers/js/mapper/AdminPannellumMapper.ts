import { PanoramaHotSpotModel } from "@helpers/model/proxy/Panorama";
import { PannellumMapper } from "./PannellumMapper";
import { BasicHotSpot, HotSpotType, InfoHotSpot, LinkHotSpot } from "@helpers/model/extension/HotSpotExtension";
import { AdminHotSpot, AdminInfoHotSpot, AdminLinkHotSpot } from "@helpers/model/extension/AdminHotSpotExtension";

export class AdminPannellumMapper extends PannellumMapper {

    constructor() {
        super();
    }
    
    mapPanoramaHotSpotModelToHotSpot(panoramaHotSpotModel: PanoramaHotSpotModel): BasicHotSpot {
        var hotSpot = super.mapPanoramaHotSpotModelToHotSpot(panoramaHotSpotModel);

        var adminHotSpot : AdminHotSpot;
        switch (panoramaHotSpotModel.hotSpotType) {
            case HotSpotType.INFO:
                adminHotSpot = new AdminInfoHotSpot(hotSpot as InfoHotSpot);
                break;
            case HotSpotType.LINK:
                adminHotSpot = new AdminLinkHotSpot(hotSpot as LinkHotSpot);
                break;
            default:
                adminHotSpot = null;
                break;
        }

        return adminHotSpot;
    }
}