const map = L.map('map').setView([-30.64, 151.50], 11);
L.tileLayer('https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png', {maxZoom:19, attribution:'© OpenStreetMap'}).addTo(map);
let marker;
let manuallySelectedPoint = null;
function setPoint(lat,lng,manual=false){
  if(marker) map.removeLayer(marker);
  marker=L.marker([lat,lng]).addTo(map);
  if(manual) manuallySelectedPoint={lat:Number(lat),lng:Number(lng)};
}
const addressInput=document.getElementById('address');
map.on('click',async e=>{
  const lat=Number(e.latlng.lat.toFixed(7));
  const lng=Number(e.latlng.lng.toFixed(7));
  setPoint(lat,lng,true);
  addressInput.value='';
  message.textContent='Map point selected. Finding the nearest address…';
  message.className='message';
  try{
    const response=await fetch('/api/address/reverse-geocode',{
      method:'POST',headers:{'Content-Type':'application/json'},
      body:JSON.stringify({lat,lng})
    });
    const result=await response.json();
    if(!response.ok||!result.ok) throw new Error(result.error||'No address found for this map point.');
    addressInput.value=result.display_name;
    message.textContent='Address added to the search bar. Click Find zoning to continue.';
    message.className='message good';
  }catch(err){
    // Keep the manually selected coordinates usable even when reverse geocoding fails.
    addressInput.value=`Map location (${lat}, ${lng})`;
    message.textContent='Map point selected. A street address could not be found, but you can still click Find zoning to check this location.';
    message.className='message good';
  }
});
const message=document.getElementById('message');
const button=document.getElementById('lookupBtn');

async function postJSON(url,payload){
  const response=await fetch(url,{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify(payload)});
  const data=await response.json();
  if(!response.ok||!data.ok) throw new Error(data.error||'Request failed.');
  return data;
}

button.addEventListener('click', async()=>{
  const address=addressInput.value.trim();
  if(!address&&!manuallySelectedPoint){
    message.textContent='Enter a property address, or click the map to choose its location.';
    message.className='message';return;
  }
  button.disabled=true;button.textContent='Finding property…';message.textContent='';
  try{
    let point;
    let resolvedAddress=address;
    if(manuallySelectedPoint){
      point=manuallySelectedPoint;
      if(address) resolvedAddress=address;
    }else{
      message.textContent='Finding the address on the map…';
      const geocoded=await postJSON('/api/address/geocode',{address});
      point={lat:geocoded.lat,lng:geocoded.lng};
      resolvedAddress=geocoded.display_name||address;
      message.textContent='Address located. Checking the zoning layer…';
    }
    const data=await postJSON('/api/zoning/lookup',{lat:point.lat,lng:point.lng});
    document.getElementById('results').classList.remove('hidden');
    document.getElementById('zoneBadge').textContent=data.zone_code;
    document.getElementById('zoneWarning').textContent=data.warning||'';
    const rules=data.rules||{};
    const controls=rules.controls||[];
    const target=document.getElementById('controls');target.innerHTML='';
    if(!rules.ok){
      const error=document.createElement('div');
      error.className='notice';
      error.textContent=rules.error||'Rules could not be loaded for this zone.';
      target.appendChild(error);
    } else {
      controls.forEach(c=>{
        const card=document.createElement('div');card.className='control';
        const name=document.createElement('div');name.className='name';name.textContent=c.label;
        const value=document.createElement('div');value.className='value';value.textContent=c.value;
        card.append(name,value);target.appendChild(card);
      });
    }
    const sourceNote=document.querySelector('.source-note');
    if(sourceNote){
      const parts=[];
      if(rules.note) parts.push(rules.note);
      if(rules.workbook_review) parts.push(rules.workbook_review);
      (rules.sources||[]).forEach(s=>parts.push(`${s.title} — ${s.chapter} (${s.url})`));
      sourceNote.textContent=parts.join(' ');
    }
    message.textContent='Zone identified: '+data.zone_code+' · '+resolvedAddress;
    message.className='message good';
    map.setView([point.lat,point.lng],16);setPoint(point.lat,point.lng,false);
    manuallySelectedPoint=null;
    document.getElementById('results').scrollIntoView({behavior:'smooth',block:'start'});
  }catch(err){message.textContent=err.message;message.className='message';}
  finally{button.disabled=false;button.innerHTML='Find zoning <span>→</span>';}
});
