import "pannellum/src/js/pannellum.js";
import "pannellum/src/js/libpannellum.js";

import { InfoHotSpot, LinkHotSpot } from "@helpers/model/extension/HotSpotExtension";
import { AdminConfiguration } from "@helpers/model/proxy/AdminUtils";
import { PanoramaModel } from "@helpers/model/proxy/Panorama";
import { Pannellum } from "@helpers/model/Pannellum";

import { AdminPannellumMapper } from "@helpers/mapper/AdminPannellumMapper";
import { AdminPanoramaHandler } from "@helpers/handler/AdminPanoramaHandler";
import { AdminHotSpot, AdminInfoHotSpot, AdminLinkHotSpot } from "@helpers/model/extension/AdminHotSpotExtension";

declare const pannellum: Pannellum;
declare const ADMIN_CONFIG: AdminConfiguration;

declare const PANORAMA: PanoramaModel;

declare global {
    var panoramaHandler: AdminPanoramaHandler;
    var pnlmMapper: AdminPannellumMapper;
}

$(() => {
    console.log(PANORAMA);

    pnlmMapper = new AdminPannellumMapper();
    var viewerConfig = pnlmMapper.mapPanoramaModelToViewerConfiguration(PANORAMA);

    panoramaHandler = new AdminPanoramaHandler(pannellum, $('#panorama')[0], viewerConfig);
    panoramaHandler.setupStartMarkers();
    panoramaHandler.setupNorthMarkers();

    $("#add_hotspot").on("click", onButtonAddHotspotClicked);
    $("#add_hotspot_room_link").on("click", onButtonAddHotspotRoomLinkClicked);
    $("#set_north").on("click", onButtonSetNorthClicked);
    $("#set_start").on("click", onButtonSetStartClicked);
});

const onButtonAddHotspotClicked = () => {
    var hotSpot = new InfoHotSpot();
    hotSpot.text = "Click to add text";
    hotSpot.pitch = panoramaHandler.getCurrentViewerPitch();
    hotSpot.yaw = panoramaHandler.getCurrentViewerYaw();

    var adminHotSpot = new AdminInfoHotSpot(hotSpot);
    panoramaHandler.addHotSpot(adminHotSpot);
};

const onButtonAddHotspotRoomLinkClicked = () => {
    var hotSpot = new LinkHotSpot();
    hotSpot.pitch = panoramaHandler.getCurrentViewerPitch();
    hotSpot.yaw = panoramaHandler.getCurrentViewerYaw();
    hotSpot.text = "Click to add link";

    var adminHotSpot = new AdminLinkHotSpot(hotSpot);
    panoramaHandler.addHotSpot(adminHotSpot);
};

const onButtonSetNorthClicked = () => {
    panoramaHandler.setNorthOffset();
}

const onButtonSetStartClicked = () => {
    panoramaHandler.setStartOffset();
}