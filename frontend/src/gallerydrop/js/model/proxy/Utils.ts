export declare class Configuration {
    readonly csrf_token: string;
    readonly edit_key: string;
    readonly urls: Urls;
    readonly html_strings: HtmlStrings;
}

export declare class Urls {
    readonly requestImagePage: string;
    readonly requestImage: string;
}

export declare class HtmlStrings {
    readonly saveButton: string;
    readonly sendButton: string;
    readonly sendButtonConfirmed: string;
    readonly sendConfirmModal: string;
    readonly gallery: string;
    readonly editedMsg: string;
    readonly countMsg: string;
    readonly imageFilter: string;
}