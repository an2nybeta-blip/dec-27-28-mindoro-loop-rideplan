const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage();
await p.goto('file://'+require('path').resolve(__dirname,'..','mindoro-loop-ride.html')+'');await p.waitForTimeout(600);
await p.evaluate(()=>document.querySelectorAll('details').forEach(x=>x.setAttribute('open','')));await p.emulateMedia({media:'print'});
await p.pdf({path:require('path').resolve(__dirname,'..','mindoro-loop-ride.pdf'),format:'A4',printBackground:true,margin:{top:'12mm',bottom:'14mm',left:'10mm',right:'10mm'},displayHeaderFooter:true,headerTemplate:'<span></span>',footerTemplate:'<div style="font-size:8px;width:100%;text-align:center;color:#666">Dec 27–28 · Mindoro Loop · Tonying Travels RidePlan · updated Dec 17, 2026 · page <span class="pageNumber"></span>/<span class="totalPages"></span></div>'});
await b.close()})()
