// Cloudflare Worker: POST /dealer-lead
// Set BITRIX_WEBHOOK_URL as a secret, e.g. https://YOUR-PORTAL.bitrix24.ru/rest/USER_ID/TOKEN/crm.lead.add.json
// Set ALLOWED_ORIGIN to the public site origin (no trailing slash).
const json=(data,status=200,origin="")=>new Response(JSON.stringify(data),{status,headers:{"Content-Type":"application/json; charset=utf-8","Cache-Control":"no-store",...(origin?{"Access-Control-Allow-Origin":origin,"Vary":"Origin"}:{})}});
const clean=(v,max=500)=>typeof v==="string"?v.trim().slice(0,max):"";
export default {async fetch(request,env){
 const origin=request.headers.get("Origin")||"";
 const allowed=env.ALLOWED_ORIGIN||"https://myprotasov-tech.github.io";
 if(request.method==="OPTIONS")return origin===allowed?new Response(null,{status:204,headers:{"Access-Control-Allow-Origin":allowed,"Access-Control-Allow-Methods":"POST, OPTIONS","Access-Control-Allow-Headers":"Content-Type","Access-Control-Max-Age":"600","Vary":"Origin"}}):new Response(null,{status:403});
 if(request.method!=="POST")return json({ok:false,error:"Method not allowed"},405);
 if(origin!==allowed)return json({ok:false,error:"Forbidden"},403);
 if(!env.BITRIX_WEBHOOK_URL || !/^https:\/\/[^/]+\.bitrix24\.(?:ru|com|kz|by)\/rest\/\d+\/[^/]+\/crm\.lead\.add\.json$/.test(env.BITRIX_WEBHOOK_URL))return json({ok:false,error:"Integration not configured"},503,allowed);
 if(Number(request.headers.get("Content-Length")||0)>12000)return json({ok:false,error:"Payload too large"},413,allowed);
 let data;try{data=await request.json()}catch{return json({ok:false,error:"Invalid JSON"},400,allowed)}
 if(!data || typeof data!=="object")return json({ok:false,error:"Invalid request"},400,allowed);
 if(clean(data.website))return json({ok:true},200,allowed); // honeypot
 const company=clean(data.company,200),contact=clean(data.contact,160),phone=clean(data.phone,60),email=clean(data.email,160),city=clean(data.region,160),comment=clean(data.comment,2000);
 if(!company||!contact||!phone||!email||!city||!comment||data.consent!==true||!/^\S+@\S+\.\S+$/.test(email))return json({ok:false,error:"Проверьте обязательные поля"},400,allowed);
 const parts=contact.split(/\s+/);const name=parts.shift();const lastName=parts.join(" ");
 const fields={TITLE:"STANDARD HORIZON - стать дилером",NAME:name,LAST_NAME:lastName,COMPANY_TITLE:company,PHONE:[{VALUE:phone,VALUE_TYPE:"WORK"}],EMAIL:[{VALUE:email,VALUE_TYPE:"WORK"}],COMMENTS:"Город: "+city+"\nКомментарий: "+comment+"\nСогласие на обработку данных: подтверждено",SOURCE_ID:env.BITRIX_SOURCE_ID||"WEB"};
 let response,payload;try{response=await fetch(env.BITRIX_WEBHOOK_URL,{method:"POST",headers:{"Content-Type":"application/json"},body:JSON.stringify({fields,params:{REGISTER_SONET_EVENT:"N"}})});payload=await response.json()}catch{return json({ok:false,error:"CRM unavailable"},502,allowed)}
 if(!response.ok||payload.error||!payload.result)return json({ok:false,error:"CRM rejected request"},502,allowed);
 return json({ok:true},200,allowed);
}};