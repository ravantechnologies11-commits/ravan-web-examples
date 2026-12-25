const allowedFeatures = new Set(['Home and about', 'Service catalog', 'Portfolio or gallery', 'Enquiry form', 'WhatsApp contact link', 'Mobile-first layout']);
const allowedTypes = new Set(['Business services','Portfolio','Online catalog','Educational website','Other']);
function clean(value, limit) { return typeof value === 'string' ? value.trim().slice(0, limit) : ''; }
export function buildBrief({business, category, goal, features = [], notes = ''} = {}) {
  const name = clean(business,90), type = clean(category,80), purpose = clean(goal,500), context = clean(notes,600);
  if (!name || !allowedTypes.has(type) || !purpose) throw new Error('Complete the required project fields.');
  const selected = Array.isArray(features) ? [...new Set(features.filter(item=>allowedFeatures.has(item)))] : [];
  return ['WEBSITE PROJECT BRIEF','', 'Project: '+name,'Website type: '+type,'','Primary goal:',purpose,'','Pages and features:',...(selected.length ? selected.map(item=>'• '+item) : ['• To be confirmed']),'','Additional context:',context || 'Not specified','','Next steps: Confirm content, scope, timeline and budget with the project owner.','','Prepared using the Ravan Technologies public brief-builder demonstration. Not a quotation or commitment.'].join('\n');
}
export function safeFileName(name) {
  return (clean(name,90).toLowerCase().replace(/[^a-z0-9]+/g,'-').replace(/^-+|-+$/g,'').slice(0,60)||'website')+'-brief.txt';
}
