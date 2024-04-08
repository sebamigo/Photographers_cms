export declare class Pannellum {
    viewer(container: HTMLElement, config: ViewerConfiguration): Viewer;
}

export declare class Viewer {
    constructor(container: HTMLElement, config: ViewerConfiguration);
    addHotSpot(hotSpot: HotSpot, sceneId?: string) : Viewer;
    on(eventName: string, callback: Function): void;
    off(eventName: string, callback: Function): void;
    getScene(): string;
    loadScene(sceneId: string, pitch?: number|string, yaw?: number|string, hfov?: number|string): void;
    getPitch(): number;
    setPitch(pitch: number, animated?: boolean|number): void;
    getYaw(): number;
    setYaw(yaw: number, animated?: boolean|number): void;
    getHfov(): number;
    setHfov(hfov: number, animated?: boolean|number): void;
    resize(): void;
    startAutoRotate(speed: number, pitch?: number, yaw?: number): void;
    stopAutoRotate(): void;
    toggleAutorotate(): void;
    isAutorotate(): boolean;
    toggleFullscreen(): void;
    isFullscreen(): boolean;
    destroy(): void;
    getConfig(): Scene;
    removeHotSpot(id: string, sceneId?: string): void;
    setNorthOffset(offset: number): void;
}

export class ViewerConfiguration {
    default: {
        firstScene: string;
        sceneFadeDuration: number;
        autoLoad: boolean;
    };
    scenes: Array<Scene>;
}

export class Scene {
    external_id?: string;
    title: string;
    hfov: number;
    pitch: number;
    yaw: number;
    northOffset: number;
    type: string;
    panorama: string;
    hotSpots: Array<HotSpot>;
}

export class HotSpot {
    external_id?: string;
    id: string;
    pitch: number;
    yaw: number;
    type: string;
    text: string;
    URL?: string;
    //sceneId?: string; removed because we want to override the process of loading a new scene
    nextScene?: string; // we use this instead of sceneId
    cssClass?: string;
    video?: string;
    image?: string;
    width?: number;
    attributes?:  Record<string, string>;
    targetPitch?: number;
    targetYaw?: number;
    targetHfov?: number;
    createTooltipFunc?: (div: HTMLElement, args: any) => void;
    createTooltipArgs?: any;
    clickHandlerFunc?: (e: Event, args: any) => void;
    clickHandlerArgs?: HotSpotClickHandlerArgs;
    div: HTMLElement;
}

export class HotSpotClickHandlerArgs {

}