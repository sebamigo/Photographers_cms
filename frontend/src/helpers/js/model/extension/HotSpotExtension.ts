import { HotSpot } from "@helpers/model/Pannellum";


export enum HotSpotType {
    INFO = "INFO",
    LINK = "LINK"
}

export class BasicHotSpot extends HotSpot {
    hotSpotType: HotSpotType;

    constructor() {
        super();
    }
}

export class InfoHotSpot extends BasicHotSpot {
    constructor() {
        super();
        this.hotSpotType = HotSpotType.INFO;
        this.type = "info";
    }
}

export class LinkHotSpot extends BasicHotSpot {
    constructor() {
        super();
        this.hotSpotType = HotSpotType.LINK;
        this.type = "scene";
    }

    clickHandlerFunc = (e: Event, args: any) => {
        if (!this.div.clicked) {
            this.div.clicked = true;
            globalThis.panoramaHandler.loadScene(this.nextScene);
        }
    }
}