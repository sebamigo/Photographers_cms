import JSZip from "jszip";
import { ImageCarousel } from "./template/ImageCarousel";

declare var IMAGE_URLS: Array<string>;

$(() => {
    var first = true;
    IMAGE_URLS.forEach((url) => {
        $(".carousel-inner").append(ImageCarousel(url, first));
        first = false;
    });

    $(".dw-button").on("click", async () => {
        const zip = new JSZip();

        await Promise.all(IMAGE_URLS.map(async (url, index) => {
            const response = await fetch(url);
            const blob = await response.blob();
            zip.file(`Illustration-${index}.jpg`, blob);
        }));

        zip.generateAsync({ type: "blob" }).then((content) => {
            saveZipAs(content, "Gallerydrop.zip");
        });
    });
});

function saveZipAs(content: Blob, filename: string) {
    const a = document.createElement("a");
    const url = URL.createObjectURL(content);
    a.href = url;
    a.download = filename;
    a.click();
    URL.revokeObjectURL(url);
}