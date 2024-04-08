import { BasicHotSpot, InfoHotSpot, LinkHotSpot } from "./HotSpotExtension";
import { HotSpot, HotSpotClickHandlerArgs } from "../Pannellum";
import { AdminConfiguration } from "../proxy/AdminUtils";
import { Button, PickList, PickListOption, TextInput } from "@helpers/template/Common";

import * as panrm from "@helpers/mapper/PanoramaMapper";
import { AdminPanoramaHandler } from "@helpers/handler/AdminPanoramaHandler";

declare const ADMIN_CONFIG: AdminConfiguration;

export abstract class AdminHotSpot extends BasicHotSpot {
    mockedHotSpot: BasicHotSpot;

    
    abstract applyHotSpotConfigDetail(): void;

    abstract buildHotSpotConfigDetails(containerSelector: string): void;

    abstract simulateHotSpotClick(containerSelector: string): void;
    
    constructor(mockedHotSpot: BasicHotSpot) {
        super();
        this.clickHandlerArgs = new HotSpotClickHandlerArgs();
        this.mockedHotSpot = mockedHotSpot;
        
        this.syncWithMockedHotSpot();
    }
    
    syncWithMockedHotSpot(): void {
        this.id = this.mockedHotSpot.id;
        this.hotSpotType = this.mockedHotSpot.hotSpotType;
        this.pitch = this.mockedHotSpot.pitch;
        this.yaw = this.mockedHotSpot.yaw;
        this.text = this.mockedHotSpot.text;
        this.type = this.mockedHotSpot.type;
        this.URL = this.mockedHotSpot.URL;
        this.nextScene = this.mockedHotSpot.nextScene;
        //this.sceneId = this.mockedHotSpot.sceneId;
        this.cssClass = this.mockedHotSpot.cssClass;
        this.video = this.mockedHotSpot.video;
        this.image = this.mockedHotSpot.image;
        this.width = this.mockedHotSpot.width;
        this.attributes = this.mockedHotSpot.attributes;
        this.targetPitch = this.mockedHotSpot.targetPitch;
        this.targetYaw = this.mockedHotSpot.targetYaw;
        this.targetHfov = this.mockedHotSpot.targetHfov;
    }
    
    cleanHotSpotConfig(containerSelector: string): void {
        $(containerSelector).empty();
    }

    buildHotSpotConfig(containerSelector: string) {
        var btnRow = $("<div>")
            .addClass("row justify-content-between")
            .append(
                $(Button("save_hotspot_definition", "Save"))
                    .addClass("col-4")
                    .on("click", () => { this.saveHotSpotConfigChanges() })
            )
            .append(
                $(Button("delete_hotspot_definition", "Delete"))
                    .addClass("col-4")
                    .on("click", () => { this.deleteHotSpot() })
            );
        
        this.cleanHotSpotConfig(containerSelector);
        this.buildHotSpotConfigDetails(containerSelector);
        $(containerSelector).append(btnRow);
    }

    saveHotSpotConfigChanges(): void {
        globalThis.panoramaHandler.viewer.removeHotSpot(this.id);

        this.applyHotSpotConfigDetail();
        this.syncWithMockedHotSpot();

        globalThis.panoramaHandler.viewer.addHotSpot(this);
        globalThis.panoramaHandler.focusHotSpot(this);

        var changeHotSpotRequestBody = panrm.mapBasicHotSpotToChangePanoramaHotSpotModel(
            this.mockedHotSpot,
            globalThis.panoramaHandler.viewer.getScene(),
            ADMIN_CONFIG.csrf_token
        );

        var requestUrl = ADMIN_CONFIG.urls.change_hotspot
            .replace("__PK__", changeHotSpotRequestBody.changeId.toString());
        
        $.ajax({
            url: requestUrl,
            method: "POST",
            data: changeHotSpotRequestBody,
            success: function (response) {
            },
            error: function (error) {
                console.error("Failed to add hotspot:", error);
            }
        });
    }

    deleteHotSpot(): void {
        globalThis.panoramaHandler.viewer.removeHotSpot(this.id);

        var deleteHotSpotRequestBody = panrm.mapBasicHotSpotToDeletePanoramaHotSpotModel(
            this.mockedHotSpot,
            ADMIN_CONFIG.csrf_token
        );
        var requestUrl = ADMIN_CONFIG.urls.change_hotspot
            .replace("__PK__", deleteHotSpotRequestBody.deleteId.toString());
        
        $.ajax({
            url: requestUrl,
            method: "DELETE",
            beforeSend: function(xhr) {
                xhr.setRequestHeader("X-CSRFToken", deleteHotSpotRequestBody.csrfmiddlewaretoken);
            },        
            data: deleteHotSpotRequestBody,
            success: function (response) {
                $(ADMIN_CONFIG.html_strings.hotSpot_config_container)
                    .empty();
            },
            error: function (error) {
                console.error("Failed to add hotspot:", error);
            }
        });
    };

    clickHandlerFunc = (e: Event, args: HotSpotClickHandlerArgs) => 
    {
        globalThis.panoramaHandler.focusHotSpot(this);
    }
}

export class AdminLinkHotSpot extends AdminHotSpot {
    constructor(mockedHotSpot: LinkHotSpot) {
        super(mockedHotSpot);
    }
    
    applyHotSpotConfigDetail(): void {
        this.mockedHotSpot.text = $("#hotspot_text_definition").val() as string;
        this.mockedHotSpot.nextScene = $("#hotspot_sceneId_definition").val() as string;
    }
    buildHotSpotConfigDetails(containerSelector: string): void {
        var pickListOptions = globalThis.panoramaHandler
            .configuration.scenes.map(
                (scene) => new PickListOption(scene.external_id.toString(), scene.title)
        );
        var typePicker = $("<div>")
            .addClass("row justify-content-between mb-2")
            .append(
                $("<p>")
                    .addClass("col-4 text-nowrap d-flex align-items-center ps-0 my-1")
                    .text("Link Room:")
            )
            .append(
                $(PickList("hotspot_sceneId_definition", pickListOptions))
                    .addClass("col-5")
                    .val(this.mockedHotSpot.nextScene)
            ).append(
                $(Button("delete_hotspot_definition", "Test"))
                    .addClass("col-3")
                    .on("click", () => { this.simulateHotSpotClick(containerSelector) })
            );
        
        $(containerSelector)
            .append($(TextInput("hotspot_text_definition", "Text:", this.text??"")).addClass("mb-1"))
            .append(typePicker);
    }

    simulateHotSpotClick(containerSelector: string): void {
        this.saveHotSpotConfigChanges();
        this.cleanHotSpotConfig(containerSelector);
        this.mockedHotSpot.div = this.div;
        this.mockedHotSpot.clickHandlerFunc(new Event("click"), this.clickHandlerArgs);
    }
}

export class AdminInfoHotSpot extends AdminHotSpot {
    constructor(mockedHotSpot: InfoHotSpot) {
        super(mockedHotSpot);
    }

    applyHotSpotConfigDetail(): void {
        this.mockedHotSpot.text = $("#hotspot_text_definition").val() as string;
    }

    buildHotSpotConfigDetails(containerSelector: string): void {
        $(containerSelector)
            .append($(TextInput("hotspot_text_definition", "Text:", this.text??"")).addClass("mb-1"));
    }

    simulateHotSpotClick(containerSelector: string): void {
        console.log("InfoHotSpot clicked");
    }
}

export class Marker extends BasicHotSpot {
}

class MarkerMap {
    sceneId: string;
    marker: Marker;
}

export class NorthMarker extends Marker {
    static markers: Array<MarkerMap> = [];
    constructor() {
        super();
        this.id = "$north";
        this.pitch = 0;
        this.yaw = 0;
        this.type = "north";
        this.text = "Norden";
    }

    static setNorthMarker(sceneId: string, northOffset: number): NorthMarker {
        var northMarkerMap = NorthMarker.markers.find((markerMap) => markerMap.sceneId == sceneId);
        var northMarker: NorthMarker;
        if  (!northMarkerMap) {
            northMarker = new NorthMarker();
            NorthMarker.markers.push({sceneId: sceneId as string, marker: northMarker});
        }
        else {
            northMarker = northMarkerMap.marker;
            globalThis.panoramaHandler.viewer.removeHotSpot(northMarker.id, sceneId);
        }
        northMarker.yaw = northOffset;
        globalThis.panoramaHandler.viewer.addHotSpot(northMarker, sceneId);

        return northMarker;
    }
}

export class StartMarker extends Marker {
    static markers: Array<MarkerMap> = [];
    constructor() {
        super();
        this.id = "$start";
        this.pitch = 0;
        this.yaw = 0;
        this.type = "start";
        this.text = "Startpunkt";
    }

    static setStartMarker(sceneId: string, startPitch: number, startYaw: number): StartMarker {
        var startMarkerMap = StartMarker.markers.find((markerMap) => markerMap.sceneId == sceneId);
        var startMarker: StartMarker;
        if  (!startMarkerMap) {
            startMarker = new StartMarker();
            StartMarker.markers.push({sceneId: sceneId as string, marker: startMarker});
        }
        else {
            startMarker = startMarkerMap.marker;
            globalThis.panoramaHandler.viewer.removeHotSpot(startMarker.id, sceneId);
        }
        startMarker.pitch = startPitch;
        startMarker.yaw = startYaw;
        globalThis.panoramaHandler.viewer.addHotSpot(startMarker, sceneId);

        return startMarker;
    }
}
