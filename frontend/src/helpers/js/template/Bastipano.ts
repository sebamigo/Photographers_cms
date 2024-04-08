export const SceneListElement = (sceneId: string, sceneTitle: string) => `
<a href="javascript:void(0)" class="scene" data-id="${sceneId}">
<li class="text text-nowrap">${sceneTitle}</li>
</a>
`;