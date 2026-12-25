import {buildBrief, safeFileName} from './brief.mjs';
const form = document.getElementById('brief-form');
const output = document.getElementById('output');
const download = document.getElementById('download');
const status = document.getElementById('status');
let generated = null;
form.addEventListener('submit', event => {
  event.preventDefault();
  const data = new FormData(form);
  try {
    const text=buildBrief({business:data.get('business'),category:data.get('category'),goal:data.get('goal'),features:data.getAll('features'),notes:data.get('notes')});
    generated={text,name:safeFileName(data.get('business'))};
    output.textContent=text;
    download.disabled=false;
    status.textContent='Brief ready. Review it and download a local text file.';
  } catch(error) {
    generated=null; output.textContent='Your generated text will appear here.'; download.disabled=true;status.textContent=error.message;
  }
});
form.addEventListener('input', () => {
  if(generated){generated=null;download.disabled=true;status.textContent='Details changed. Generate an updated brief before downloading.';}
});
form.addEventListener('reset', () => {
  generated=null;download.disabled=true;output.textContent='Your generated text will appear here.';status.textContent='Complete the required fields to generate a brief.';
});
download.addEventListener('click',()=>{
  if(!generated) return;
  const url=URL.createObjectURL(new Blob([generated.text],{type:'text/plain;charset=utf-8'}));
  const a=document.createElement('a');a.href=url;a.download=generated.name;
  document.body.appendChild(a);a.click();a.remove();
  setTimeout(()=>URL.revokeObjectURL(url),1000);
});
