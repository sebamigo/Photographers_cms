export declare class AdminConfiguration {
    readonly csrf_token: string;
    readonly urls: AdminUrls;
    readonly html_strings: AdminHtmlStrings;
}

export declare class AdminUrls {
    readonly add_hotspot: string;
    readonly change_hotspot: string;
    readonly change_panorama: string;
    readonly change_panoramaroom_offset: string;
    readonly change_panoramaroom_start: string;
}

export declare class AdminHtmlStrings {
    readonly preview_container: string;
    readonly hotSpot_config_container: string;
}