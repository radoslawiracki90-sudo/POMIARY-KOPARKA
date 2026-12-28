  if(msg.reconnecting){
   list.textContent='Łączę z ostatnim czujnikiem · '+msg.reconnecting
   const other=document.createElement('button')
   other.textContent='Wybierz inny czujnik'
   other.style='display:block;margin:16px auto'
   other.onclick=()=>{other.disabled=true;Tablet.scanInstead(id)}
   list.append(other)
  }
  if(msg.scanning)list.textContent='Szukam WT… Zamknij WitMotion na telefonie.'
  if(msg.devices||msg.finished){
   if(phase!=='pick')return
   if(msg.devices)found=msg.devices
   if(msg.finished)finished=true
   const render=()=>{
    const devices=found.map((name,index)=>({name,index,wt:/^(WT[0-9]|WIT)/i.test(name.trim())}))
    const shown=devices.filter(d=>d.wt||all).sort((a,b)=>Number(b.wt)-Number(a.wt))
    const key=JSON.stringify([shown,all,finished,devices.length>shown.length])
    if(key===previous)return
    previous=key
    list.replaceChildren()
    const status=document.createElement('p')
    status.textContent=finished?'Skanowanie zakończone.':'Szukam czujników WT…'
    if(finished&&!shown.length)status.textContent='Brak WT. Włącz czujnik i odłącz WitMotion na telefonie. Na Androidzie 8–11 włącz też lokalizację.'
    list.append(status)
    for(const {name,index,wt} of shown){
     const b=document.createElement('button')
     b.textContent=name
     b.style='margin:6px 0;width:100%;'+(wt?'color:#061729;background:#56e6d5':'')
     b.onclick=()=>{
      if(id!==ticket||phase!=='pick')return
      phase='connect';$('pickBle').close();ws.send(String(index));note('Łączenie…');controls()
     }
     list.append(b)
    }
    if(all||devices.length>shown.length){
     const toggle=document.createElement('button')
     toggle.textContent=all?'Tylko WT':'Pokaż pozostałe urządzenia'
     toggle.onclick=()=>{all=!all;render()}
     list.append(toggle)
    }
   }
   render()
  }
