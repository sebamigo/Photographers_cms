import { HotSpot, Pannellum, ViewerConfiguration } from "@helpers/model/Pannellum";
import { PanoramaHandler } from "./PanoramaHandler";
import { AdminHotSpot, NorthMarker, StartMarker } from "@helpers/model/extension/AdminHotSpotExtension";

import * as panrm from "@helpers/mapper/PanoramaMapper";
import { AdminConfiguration } from "@helpers/model/proxy/AdminUtils";
import { TextInput, Button, PickList, PickListOption } from "@helpers/template/Common";

declare const ADMIN_CONFIG: AdminConfiguration;

export class AdminPanoramaHandler extends PanoramaHandler {

    constructor(pannellum: Pannellum, viewerElement: HTMLElement, config: ViewerConfiguration) {
        super(pannellum, viewerElement, config);
    }

    setupNorthMarkers(): void {
        this.configuration.scenes.forEach((scene) => {
            NorthMarker.setNorthMarker(scene.external_id, scene.northOffset);
        });
    }

    setupStartMarkers(): void {
        this.configuration.scenes.forEach((scene) => {
            StartMarker.setStartMarker(scene.external_id, scene.pitch, scene.yaw);
        });
    }

    addHotSpot(hotSpot: AdminHotSpot): void {
        var addHotSpotRequestBody = panrm.mapBasicHotSpotToAddPanoramaHotSpotModel(hotSpot.mockedHotSpot, this.viewer.getScene(), ADMIN_CONFIG.csrf_token);
        $.ajax({
            url: ADMIN_CONFIG.urls.add_hotspot,
            method: "POST",
            data: addHotSpotRequestBody,
            success: function (response) {
                var createdHotSpot = globalThis.pnlmMapper.mapPanoramaHotSpotModelToHotSpot(response);
                globalThis.panoramaHandler.viewer.addHotSpot(createdHotSpot);
            },
            error: function (error) {
                console.error("Failed to add hotspot:", error);
            }
        });
    }

    setNorthOffset(): void {
        var scene = this.configuration.scenes[this.viewer.getScene()];
        scene.northOffset = panoramaHandler.viewer.getYaw();
        NorthMarker.setNorthMarker(this.viewer.getScene(), scene.northOffset);

        var requestUrl = ADMIN_CONFIG.urls.change_panoramaroom_offset
            .replace("__PK__", scene.external_id.toString());

        $.ajax({
            url: requestUrl,
            method: "POST",
            data: {
                "north_offset": scene.northOffset,
                "csrfmiddlewaretoken": ADMIN_CONFIG.csrf_token
            },
            success: function (response) {
            },
            error: function (error) {
                console.error("Failed to change northOffset:", error);
            }
        });
    }

    setStartOffset(): void {
        var scene = this.configuration.scenes[this.viewer.getScene()];
        scene.pitch = panoramaHandler.viewer.getPitch();
        scene.yaw = panoramaHandler.viewer.getYaw();
        StartMarker.setStartMarker(this.viewer.getScene(), scene.pitch, scene.yaw);

        var requestUrl = ADMIN_CONFIG.urls.change_panoramaroom_start
            .replace("__PK__", scene.external_id.toString());

        $.ajax({
            url: requestUrl,
            method: "POST",
            data: {
                "pitch": scene.pitch,
                "yaw": scene.yaw,
                "csrfmiddlewaretoken": ADMIN_CONFIG.csrf_token
            },
            success: function (response) {
            },
            error: function (error) {
                console.error("Failed to change startOffset:", error);
            }
        });
    }

    focusHotSpot(hotSpot: AdminHotSpot): void {
        this.viewer.setYaw(hotSpot.yaw, 1000);
        globalThis.panoramaHandler.viewer.setPitch(hotSpot.pitch, 1000);
        $(hotSpot.div).addClass("border border-2 border-white");

        globalThis.panoramaHandler.viewer.getConfig().hotSpots.forEach((otherHotSpot: HotSpot) => {
            if (otherHotSpot !== hotSpot) {
                $(otherHotSpot.div).removeClass("border border-2 border-white");
            }
        });

        $(ADMIN_CONFIG.html_strings.preview_container).empty();
        var previewHotSpot = $($(hotSpot.div).clone());
        previewHotSpot
            .removeAttr("style")
            .removeClass("border border-2 border-white pnlm-hotspot-base");
        $(ADMIN_CONFIG.html_strings.preview_container).append(previewHotSpot);

        hotSpot.buildHotSpotConfig(ADMIN_CONFIG.html_strings.hotSpot_config_container);
    }

}