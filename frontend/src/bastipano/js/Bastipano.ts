import "pannellum";

import { PanoramaModel } from "@helpers/model/proxy/Panorama";
import { Pannellum } from "@helpers/model/Pannellum";

import { PannellumMapper } from "@helpers/mapper/PannellumMapper";
import { PanoramaHandler } from "@helpers/handler/PanoramaHandler";

declare const pannellum: Pannellum;

declare const PANORAMA: PanoramaModel;

declare global {
    var panoramaHandler: PanoramaHandler;
    var pnlmMapper: PannellumMapper;
}

$(() => {
    pnlmMapper = new PannellumMapper();
    var viewerConfig = pnlmMapper.mapPanoramaModelToViewerConfiguration(PANORAMA);

    panoramaHandler = new PanoramaHandler(pannellum, $('#panorama')[0], viewerConfig);
});