export const TextInput = (id: string, name: string, prefilled_content: string) => `
<div class="row">
  <p class="col-4 d-flex align-items-center ps-0 my-1">${name}</p>
  <input class="col-8" type="text" id="${id}" value="${prefilled_content}"></input>
</div>
`;

export const Button = (id: string, text: string) => `
<button id="${id}" class="btn btn-primary">${text}</button>
`;

export const TwoElementRow = (element1: string, element2: string) => `
<div class="row justify-content-between">
<div class="col-5">${element1}</div>
<div class="col-5">${element2}</div>
</div>
`;

export const PickList = (id: string, options: PickListOption[]) => `
<select id="${id}">
${options.map((option) => `<option value="${option.key}">${option.value}</option>`).join("")}
</select>
`;

export class PickListOption {
    constructor(public key: string, public value: string) { }
}