import { Pannellum, Viewer, ViewerConfiguration } from "@helpers/model/Pannellum";
import { PanoramaConfiguration } from "@helpers/model/proxy/Utils";
import { SceneListElement } from "@helpers/template/Bastipano";

declare const PANORAMA_CONFIG: PanoramaConfiguration;


export class PanoramaHandler {
    viewer: Viewer;
    configuration: ViewerConfiguration;

    constructor(pannellum: Pannellum, viewerElement: HTMLElement, config: ViewerConfiguration) {
        this.configuration = config;
        this.viewer = pannellum.viewer(viewerElement, this.configuration);

        this.setTitleBarSceneName(
            this.configuration.default.firstScene
        );
        this.viewer.on("scenechange", (sceneId: string) => {
            this.markSceneInSceneList(sceneId);
            this.setTitleBarSceneName(sceneId);
        });

        this.setupSceneList();
        this.setupControls();
    }

    setupSceneList(): void {
        var sceneList = $(PANORAMA_CONFIG.html_strings.scenelist_container + " .scenes");
        this.configuration.scenes.forEach((scene) => {
            var sceneElement = $(SceneListElement(scene.external_id, scene.title))
                .on("click", () => {
                    this.markSceneInSceneList(scene.external_id);
                    this.loadScene(scene.external_id);
                });
            if(scene.external_id === this.configuration.default.firstScene) {
                sceneElement.addClass("current");
            }
            sceneList.append(sceneElement);
        });
    }

    markSceneInSceneList(sceneId: string): void {
        $(PANORAMA_CONFIG.html_strings.scenelist_container + " .scenes .scene").removeClass("current");
        $(PANORAMA_CONFIG.html_strings.scenelist_container + ` .scenes .scene[data-id="${sceneId}"]`).addClass("current");
    }

    setupControls(): void {
        $(PANORAMA_CONFIG.html_strings.scenelist_toggle).on("click", () => {
            $(PANORAMA_CONFIG.html_strings.scenelist_container).toggleClass("enabled");
            $(PANORAMA_CONFIG.html_strings.scenelist_toggle).toggleClass("enabled");
        });

        $(PANORAMA_CONFIG.html_strings.fullscreen_toggle).on("click", () => {
            $(PANORAMA_CONFIG.html_strings.fullscreen_toggle).toggleClass("enabled");
            this.viewer.toggleFullscreen();
        });
    }

    setTitleBarSceneName(sceneId: string): void {
        $(PANORAMA_CONFIG.html_strings.titleBar_container + " .sceneName")
            .text(this.configuration.scenes[sceneId].title);
    }

    getCurrentViewerPitch(): number {
        return this.viewer.getPitch();
    }

    getCurrentViewerYaw(): number {
        return this.viewer.getYaw();
    }

    loadScene(sceneId: string): void {
        var currentNorthOffset = this.configuration.scenes[this.viewer.getScene()].northOffset;
        var newNorthOffset = this.configuration.scenes[sceneId].northOffset;
        var newYaw = this.viewer.getYaw() - currentNorthOffset + newNorthOffset;

        this.viewer.loadScene(sceneId, this.viewer.getPitch(), newYaw, this.viewer.getHfov());
    }
}