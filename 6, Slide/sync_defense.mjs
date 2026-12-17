// The current 21+5 PowerPoint owns all artwork, tables, and rich text styling.
// Apply notes.md to named fields only, keeping the other slides byte-identical.
import { FileBlob, PresentationFile } from '@oai/artifact-tool'
import JSZip from 'jszip'
import fs from 'node:fs'
import path from 'node:path'
import assert from 'node:assert/strict'
import crypto from 'node:crypto'
import { pathToFileURL } from 'node:url'

const [dir,tmp] = process.argv.slice(2)
const ppt = path.join(dir,'thesis-slide.pptx'), md = path.join(dir,'script-thesis.md')
const source = fs.readFileSync(ppt), original = fs.readFileSync(md,'utf8')
const [brief,script] = fs.readFileSync(process.env.THESIS_NOTES || path.join(process.env.USERPROFILE,'OneDrive','Desktop','notes.md'),'utf8').replaceAll('\r','').split('## PHẦN B:')
const deck = await PresentationFile.importPptx(await FileBlob.load(ppt))
const zip = await JSZip.loadAsync(source)
const ref = path.join(tmp,'reference.pptx')
fs.writeFileSync(ref,source)
const fontPolicy = {basis:'reference',families:['Arial','Consolas','Segoe UI Symbol'],
 referencePath:ref,referenceSha256:crypto.createHash('sha256').update(source).digest('hex')}
const initial=deck.slides.items.length===27
assert.ok(initial || deck.slides.items.length===26)
if(initial){
 const {records}=await deck.inspect({select:'$.slides[7]',include:['id']})
 assert.match(await zip.file('ppt/slides/slide8.xml').async('string'),/Auction|đấu giá/i)
 deck.delete(records[0].id)
}
assert.equal(deck.slides.items.length,26)
const pages = deck.slides.items
const part = n=>'ppt/slides/slide'+n+'.xml'
const notesPart = n=>'ppt/notesSlides/notesSlide'+n+'.xml'
const textNodes = xml=>[...xml.matchAll(/<a:t(?: [^>]*)?>(.*?)<\/a:t>/gs)].map(m=>m[1])
const decode = t=>t.replaceAll('&lt;','<').replaceAll('&gt;','>').replaceAll('&amp;','&')

const xml=f=>zip.file(f).async('string')
const esc=t=>t.replaceAll('&','&amp;').replaceAll('<','&lt;').replaceAll('>','&gt;')
const shapes=/<p:sp>[\s\S]*?<\/p:sp>/g
const getName=s=>s.match(/<p:cNvPr [^>]*name="([^"]+)"/)?.[1]
const content=s=>textNodes(s).map(decode).join('')
const tools=path.join(process.env.SKILL_DIR,'container_tools')
const {makeNativeBulletParagraphs}=await import(pathToFileURL(path.join(tools,'artifact_tool_utils.mjs')).href)
if(initial){
 // Drop the obsolete slide, then shift both sides of each slide/notes relationship.
 const rel=f=>f.replace(/\/([^/]+)$/,'/_rels/$1.rels')
 const pr='ppt/presentation.xml',rels=rel(pr)
 const lost=(await xml(rels)).match(/<Relationship [^>]*Target="slides\/slide8.xml"[^>]*\/>/)[0]
 const id=lost.match(/Id="([^"]+)"/)[1]
 zip.file(pr,(await xml(pr)).replace(new RegExp('<p:sldId [^>]*r:id="'+id+'"/>'),''))
 zip.file(rels,(await xml(rels)).replace(lost,'').replace(/Target="slides\/slide(\d+).xml"/g,(s,i)=>+i>8?'Target="slides/slide'+(i-1)+'.xml"':s))
 for(const fn of [part,notesPart]){
  for(let n=8;n<=26;n++){
   zip.file(fn(n),await xml(fn(n+1)))
   zip.file(rel(fn(n)),(await xml(rel(fn(n+1)))).replace(/(\/(?:notesSlide|slide))(\d+)(\.xml")/g,(_,a,i,b)=>a+n+b))
  }
  zip.remove(fn(27));zip.remove(rel(fn(27)))
 }
 zip.file('[Content_Types].xml',(await xml('[Content_Types].xml')).replace(/<Override [^>]*\/(?:notesSlide|slide)27\.xml"[^>]*\/>/g,''))
}
const old=original.replaceAll('\r',''),qa=old.slice(old.indexOf('## PHỤ LỤC'))
const sections=old.split('## PHỤ LỤC')[0].split(/^### Slide /m).slice(1)
assert.equal(sections.length,initial?22:21)
if(initial)sections.splice(7,1)
const requested=new Map(script.trim().split(/^### Slide /m).slice(1).map(v=>{
 const [header,action,...lines]=v.trim().split('\n')
 const [,n,title,time,len]=header.match(/^(\d+).*? – (.+) \((\d\d:\d\d – \d\d:\d\d) \| (\d+) giây\)/)
 return [+n,{title,time,len:+len,cue:action.slice(1,-1),body:lines.join('\n')}]
}))
assert.equal(requested.size,13)
Object.assign(requested.get(10),{
 cue:'[Chỉ hai cột phía trên, sau đó lần theo sơ đồ nhiệm vụ từ trái sang phải.]',
 body:'CSL cho biết trạng thái của hệ thống. Với iStar mở rộng, ta còn theo dõi được tiến độ. Mục tiêu lá có thể gắn một điều kiện OCL. Nhiệm vụ lá có tiền điều kiện và hậu điều kiện. Khi cần so sánh với mốc trước, ta dùng `@pre`.\n\nCó bốn cách đánh giá mục tiêu. Achieve chỉ cần đạt một lần. Maintain phải đúng ở mọi mốc. Sustain yêu cầu duy trì sau khi đạt, còn None chỉ xét mốc hiện tại.\n\nVới nhiệm vụ, khi tiền điều kiện đã thỏa mà hậu điều kiện chưa thỏa, USE ghi nhận PENDING, tức đang chờ. Khi hậu điều kiện thỏa, nhiệm vụ chuyển sang FULFILLED.'
})
Object.assign(requested.get(13),{
 cue:'[Chỉ hai nội dung kiểm tra, sau đó lần lượt chỉ ba dòng từ trên xuống.]',
 body:'Sau khi đồng bộ, USE kiểm tra các bất biến OCL trên trạng thái hiện tại và cập nhật tiến độ mục tiêu iStar theo lịch sử từng phiên. Để so sánh hai mốc, USE dùng @pre để đọc giá trị trước đó.\n\nUSE ưu tiên báo vi phạm và yêu cầu tạm dừng. Nếu chưa thấy vi phạm nhưng thiếu dữ liệu, JaCaMo cũng tạm dừng để tránh kết luận sai. Khi đủ dữ liệu và không có vi phạm, JaCaMo được chạy tiếp, kể cả khi còn nhiệm vụ đang chờ, tức PENDING. USE lặp lại việc kiểm tra ở mốc tiếp theo hoặc xuất kết quả khi kết thúc.'
})
const duration=[20,20,35,35,35,35,45,35,35,40,35,45,40,35,35,35,30,45,25,45,15]
const stamp=t=>[Math.floor(t/60),t%60].map(a=>String(a).padStart(2,'0')).join(':')
const plain=s=>s.replace(/[*\x60]/g,'')
const talks=[]
let elapsed=0
for(const [i,block] of sections.entries()){
 const n=i+1,len=duration[i],time=stamp(elapsed)+' – '+stamp(elapsed+=len)
 const [h,cue,,...rest]=block.split('\n')
 const body=rest.join('\n').split(/\n## PHẦN|\n---/)[0].trim()
 const t=requested.get(n)??{title:h.split(' — ')[1].split(' (')[0],time,len,cue:cue.slice(1,-1),body}
 if(n===21)t.title='Cảm ơn & Q&A'
 assert.equal(t.time,time);assert.equal(t.len,len)
 const lines=textNodes(await xml(notesPart(n))).map(decode)
 assert.ok(lines.includes('Sources'))
 const refs=lines.slice(lines.indexOf('Sources')).map(v=>n===10?v.replace(' · auction.istar',''):v)

 const notes=['['+time+' · '+len+'s] '+t.cue,...plain(t.body).split(/\n+/),...refs]
 pages[i].speakerNotes.text=notes.join('\n\n')
 talks.push({...t,notes})
}
assert.equal(elapsed,720)
const count=talks.reduce((a,t)=>a+plain(t.body).split(/\s+/).length,0)
let markdown=old.split('## Tóm tắt')[0].replace('22 slide chính','21 slide chính').replace(/\([\d.]+ từ · ~\d+ từ\/phút\)/,'('+count.toLocaleString('vi-VN')+' từ · ~'+Math.round(count/12)+' từ/phút)')
const groups=[[1,6,'Mở đầu & Đặt vấn đề'],[7,13,'Phương pháp JCM2USE'],[14,18,'Triển khai & Thực nghiệm'],[19,21,'Kết luận & Đóng góp']]
markdown+='## Tóm tắt mốc thời gian kiểm soát nhịp nói\n\n'
let pagesText=''
for(const [i,[start,end,name]] of groups.entries()){
 const time=talks[start-1].time.slice(0,5)+' – '+talks[end-1].time.slice(-5)
 markdown+='- **'+time+':** '+name+' (Slide '+start+' – '+end+')\n'
 pagesText+='\n## PHẦN '+(i+1)+': '+name.toUpperCase()+' ('+time+')\n\n'
 for(let j=start;j<=end;j++){
  const t=talks[j-1]
  pagesText+='### Slide '+j+' — '+t.title+' (\x60'+t.time+' · '+t.len+' giây\x60)\n*'+t.cue+'*\n\n'+t.body+'\n\n'
 }
}
markdown=(markdown+pagesText+'---\n\n'+qa).replaceAll('\n',original.includes('\r\n')?'\r\n':'\n')

// The final brief shortens the text only. Keep the original UET theme,
// diagram groups, native table and run-level emphasis.
const compact=new Map()
function revise(n,name,runs,pt){
 const item=pages[n-1].shapes.items.find(v=>v.name===name)
 assert.ok(item,name)
 if(typeof runs==='string')runs=[runs]
 item.text=runs.join(name==='Rectangle 19'?'\n':'')
 item.text.style={typeface:'Arial',fontSize:pt+'pt'}
 compact.set(n+':'+name,{runs,pt})
}
revise(3,'Rectangle 19',['Tác tử tự chủ,','phối hợp đạt mục tiêu chung.'],17)
revise(3,'Rectangle 26','JaCaMo (MAOP, 2013)',18)
revise(3,'Rectangle 27','Nền tảng lập trình tích hợp 3 chiều.',17)
revise(3,'Rectangle 35','Bài toán',18)
revise(3,'Rectangle 36',['Thiếu kiểm chứng đồng thời ','trạng thái',' & ','mục tiêu',' lúc chạy.'],17)
const columns=[...brief.matchAll(/(?:\*\*\d\d · (.+?):\*\* (.+?)[ ]*(?:\*\(.*)?$)/gm)].filter(m=>m[1])
assert.equal(columns.length,3)
for(const [i,[,title,detail]] of columns.entries()){
 revise(4,'Panel heading '+(41+5*i),title,17)
 revise(4,'Nội dung '+(42+5*i),detail,14)
}
const rv='Chỉ giám sát thông điệp'
pages[4].tables.items[0].cells.set(2,2,rv)
revise(5,'Vấn đề tồn đọng','Cần kiểm tra trạng thái & mục tiêu ngay khi JaCaMo chạy.',17)
revise(6,'Rectangle 26',['Dữ liệu–tổ chức (','CSL',') + mục tiêu thời gian (','iStar',').'],16)
revise(6,'Rectangle 30','Kiểm chứng lúc chạy',18)
revise(6,'Rectangle 31',['Bảo toàn định danh; tách ','hợp lệ / vi phạm / thiếu dữ liệu','.'],16)
revise(6,'Rectangle 35','Công cụ & Thực nghiệm',18)
revise(6,'Rectangle 36',['Plugin ','USE-JaCaMo','.'],16)
function applyCompact(n,s,name,generated){
 const edit=compact.get(n+':'+name)
 if(!edit)return s
 const {runs,pt}=edit
 assert.equal(content(generated.get(name)),runs.join(''),name)
 let index=0
 s=s.replace(/<a:t>.*?<\/a:t>/g,()=>'<a:t>'+esc(runs[index++])+'</a:t>')
 assert.equal(index,runs.length,name)
 s=s.replace(/sz="\d+"/g,'sz="'+pt*100+'"').replace(/(rIns|lIns)="\d+"/g,'$1="0"')
 if(n===3&&name==='Rectangle 27')s=s.replace(/ b="1"/g,' b="0"').replace(/val="0070C0"/gi,'val="19334E"')
 if(n===3&&name==='Rectangle 36')s=s.replace('cy="1143000"','cy="762000"').replace('rIns="0"','rIns="1492250"')
 if(n===4&&name.startsWith('Nội dung'))s=s.replace(/(<a:off x="\d+" y=")\d+"/,(_,a)=>a+2695575+'"')
 return s
}

for(const n of [9,10,11,12,13])for(const item of [...pages[n-1].shapes.items])if(item.name.startsWith('J21 '))item.delete()
const blue='#006BB6',navy='#003B73',ink='#132F4C',pale='#F3F7FB',white='#FFFFFF'
function box(n,name,x,y,w,h,text,pt=16,bold=false,color=ink,fill='none',align='left'){
 const shape=pages[n-1].shapes.add({geometry:'rect',name:'J21 '+name,position:{left:x,top:y,width:w,height:h},fill,line:{width:0,fill:'none',style:'solid'}})
 shape.text=text
 shape.text.style={typeface:'Arial',fontSize:pt+'pt',bold,color,alignment:align,verticalAlignment:'middle',wrap:'square',insets:0}
 return shape
}
function center(n,key,x,y,w,h,txt,pt,b,c,f){return box(n,key,x,y,w,h,txt,pt,b,c,f,'center')}
const pic=pages[8].images.items.find(i=>i.name==='Picture 12')
pic.crop={left:354/880,top:70/345,right:6/880,bottom:4/345}
pic.frame={left:419,top:165,width:810,height:810*271/520}
box(9,'Summary',53,146,339,460,'',15,false,ink,pale)
const summary=[
 ['Entity (Auction)','id, running, best_bid, winner',168],
 ['Role','auctioneer, participant',256],
 ['OrgCtx','AuctionOrg → auctionGroup\n→ auction_capabilities',344],
 ['Bất biến OCL','Kiểm tra trực tiếp dữ liệu\n+ vai trò.',468]]
for(const [key,desc,y] of summary){
 box(9,key,74,y,306,32,key,17,true,navy)
 box(9,key+' description',74,y+37,312,desc.includes('\n')?60:32,desc,15)
}
center(9,'Caption',419,600,810,43,'Mô hình CSL của Auction trên USE.',13,false,navy)
center(10,'conditions',53,150,560,60,'Điều kiện OCL',20,true,white,navy)
center(10,'timing',667,150,560,60,'Bốn kiểu đánh giá mục tiêu',19,true,white,navy)
for(const [x,y,label,desc] of [
 [53,210,'Mục tiêu lá','Tối đa một điều kiện'],
 [53,282,'Nhiệm vụ lá','Tiền điều kiện và hậu điều kiện'],
]){
 const fill=y===210?pale:'#E8F1FA'
 center(10,label,x,y,176,72,label,17,true,navy,fill)
 box(10,label+' detail',x+176,y,384,72,desc,17,false,ink,fill)
}
for(const [i,label] of ['Achieve','Maintain','Sustain','None'].entries()){
 center(10,label,667+(i%2)*280,i<2?210:282,280,72,label,18,true,navy,i<2?pale:'#E8F1FA')
}
box(10,'Progress',53,404,1174,46,'Tiến độ của một nhiệm vụ',19,true,navy)
for(const [idx,label,desc,col,fill] of [[0,'UNKNOWN','chưa xác định',navy,pale],[1,'PENDING','đang chờ','#924600','#FFF2DF'],[2,'FULFILLED','đạt','#126647','#E2F5ED']]){
 const x=53+idx*455
 center(10,'state '+idx,x,506,264,87,'',15,false,col,fill)
 center(10,'symbol '+idx,x,513,264,36,label,18,true,col)
 center(10,'meaning '+idx,x,549,264,33,desc,14,false,col)
 if(idx===2)continue
 center(10,'transition '+idx,x+264,507,191,36,['Thỏa tiền điều kiện','Thỏa hậu điều kiện'][idx],14,true,navy)
 const line=pages[9].shapes.add({name:'J21 Arrow '+idx,geometry:'rightArrow',position:{left:x+285,top:548,width:148,height:15},fill:blue,line:{style:'solid',fill:'none',width:0}})
}
for(const [i,txt,y] of [[1,'Mục tiêu\nnhóm',202],[2,'Vai trò',406],[3,'Nhiệm vụ\nlá',555]]){
 box(11,'level field '+i,47,y-52,124,110,'',14,false,ink,'#EFF5FA')
 center(11,'level '+i,48,y-42,123,30,'Tầng '+i,14,true,blue)
 center(11,'level text '+i,45,y-11,129,57,txt,14,true,navy)
}
const bullets=brief.split('### 11. Slide 12')[1].split('### 12.')[0].split('\n').filter(s=>s.startsWith('    * ')).map(s=>plain(s.slice(6)))
assert.equal(bullets.length,6)
for(let i=0;i<2;i++){
 const x=i?672:53,c=i?blue:navy
 center(12,'step '+i,x,141,555,61,i?'Bước 3 · Thuật toán 2':'Bước 2 · Thuật toán 1',18,true,white,c)
 center(12,'title '+i,x,211,555,58,i?'Chiếu CSL & Đồng bộ iStar trong USE':'Chọn mốc trong JaCaMo',17,true,c)
 box(12,'field '+i,x,275,555,345,'',15,false,ink,pale)
 const ps=makeNativeBulletParagraphs(bullets.slice(i*3,i*3+3),{marginLeftPoints:18,hangingPoints:15,spaceAfterPoints:18})
 for(const p of ps){
  p.paragraphStyle={bulletCharacter:'•',bulletSizePercent:110000}
  p.runs=p.runs[0].split(/(XML|Bảo toàn định danh|\(Trước, Sau\))/).filter(Boolean).map(run=>({run,style:{bold:['XML','Bảo toàn định danh','(Trước, Sau)'].includes(run)}}))
 }
 const sh=box(12,'bullets '+i,x+19,304,510,305,ps,17)
 sh.text.style={verticalAlignment:'top'}
 if(i)for(const t of ['XML','Bảo toàn định danh','(Trước, Sau)'])sh.text.get(t).bold=true
}
center(12,'handoff',609,397,61,51,'→',27,true,blue)
for(const [x,heading,detail] of [[53,'OCL','Kiểm tra bất biến ở mốc hiện tại'],[667,'iStar','Theo dõi mục tiêu theo từng phiên']]){
 center(13,heading,x,152,560,60,heading,21,true,white,navy)
 center(13,heading+' detail',x,212,560,69,detail,18,false,ink,pale)
}
box(13,'priority',53,321,1174,48,'Quyết định theo thứ tự ưu tiên',19,true,navy)
for(const [i,condition,decision,code,color,fill] of [
 [1,'Có vi phạm','Tạm dừng','HOLD_FAILURE','#AC2427','#FFF1F1'],
 [2,'Chưa đủ căn cứ','Tạm dừng','HOLD_UNVERIFIED','#914800','#FFF4E4'],
 [3,'Đủ căn cứ, không vi phạm','Chạy tiếp','APPROVE','#056844','#E6F6EF']
]){
 const y=388+(i-1)*82
 center(13,'order '+i,53,y,76,72,String(i),19,true,color,fill)
 box(13,'condition '+i,129,y,482,72,condition,18,true,ink,fill)
 box(13,'action '+i,611,y,252,72,decision,18,true,color,fill)
 box(13,'code '+i,863,y,364,72,code,16,false,color,fill)
}

const draft=path.join(tmp,'edited.pptx')
await (await PresentationFile.exportPptx(deck)).save(draft)
const edited=await JSZip.loadAsync(fs.readFileSync(draft))

const titles=[]
// Reuse the source package for diagrams, positioning and unchanged slides.
for(let n=1;n<=21;n++){
 let slide=await xml(part(n))
 const originalNotes=await xml(notesPart(n))
 const exported=await edited.file(part(n)).async('string')
 const rows=textNodes(await edited.file(notesPart(n)).async('string')).filter(Boolean)
 assert.deepEqual(rows.map(decode),talks[n-1].notes,'Speaker notes '+n)
 const body=rows.map(v=>'<a:p><a:r><a:t>'+v+'</a:t></a:r></a:p>').join('<a:p/>')
 zip.file(notesPart(n),originalNotes.replace(shapes,s=>s.includes('type="body"')?s.replace(/<a:p[ >][\s\S]*<\/a:p>/,()=>body):s))
 const generated=new Map(exported.match(shapes).map(s=>[getName(s),s]))
 let footer=0
 const removed={9:[34,13],10:Array.from({length:23},(_,i)=>11+i),12:Array.from({length:21},(_,i)=>97+i),13:Array.from({length:19},(_,i)=>103+i)}
 slide=slide.replace(shapes,s=>{
  const name=getName(s)
  if(n===4&&['Nhãn 43','Nhãn 48','Nhãn 53'].includes(name))return ''
  if(n===6&&['TextBox 38','Rectangle 27','Rectangle 32','Rectangle 37'].includes(name))return ''
  if(compact.has(n+':'+name))return applyCompact(n,s,name,generated)
  if(name.startsWith('J21 ')||removed[n]?.includes(Number(name.match(/^Rectangle (\d+)$/)?.[1])))return ''
  if(/^\d+ *\/ *2[12]$/.test(content(s))){
   footer++
   let j=0
   return s.replace(/<a:t>(.*?)<\/a:t>/g,(_,v)=>'<a:t>'+(j++===0?n:v.replace(/2[12]$/,'21'))+'</a:t>')
  }
  if(name==='Title'&&[9,10,11].includes(n))return s.replace(/<a:t>.*?<\/a:t>/,'<a:t>'+esc(talks[n-1].title)+'</a:t>')
  if(n===11&&/^iStar (goal (AuctionCompleted|BidNeverIncreases)|task (ObserveBid|StopAuction))$/.test(name)){
   return s.replace(/<a:ln [^>]*>.*?<\/a:ln>/,'<a:ln w="30000"><a:solidFill><a:srgbClr val="C35900"/></a:solidFill><a:prstDash val="solid"/></a:ln>')
  }
  return s
 })
 if(n===4)slide=slide.replace(/(<p:grpSpPr><a:xfrm><a:off x="\d+" y=")3187700"/g,(_,p)=>p+'3714750"')
 if(n===5){
  assert.ok(content(exported).includes(rv))
  slide=slide.replace('Chủ yếu theo dõi thông điệp',rv)
 }
 assert.equal(footer,1,'footer '+n)
 if(n===9){
  const jpg=exported.match(/<p:pic>[\s\S]*?<\/p:pic>/g).find(x=>x.includes('name="Picture 12"'))
  const crop=jpg.match(/<a:srcRect[^>]*\/>/)?.[0]
  assert.ok(crop,'CSL crop')
  slide=slide.replace(/<p:pic>[\s\S]*?<\/p:pic>/g,p=>p.includes('name="Picture 12"')?p.replace(/<a:srcRect[^>]*\/>/,'').replace('<a:stretch>',crop+'<a:stretch>').replace(/<a:xfrm>.*?<\/a:xfrm>/,'<a:xfrm><a:off x="3990975" y="1571625"/><a:ext cx="7715250" cy="4020832"/></a:xfrm>'):p)
 }
 if(n===11){
  const coord=(x)=>Math.round(x*9525)
  slide=slide.replace(/(<p:grpSpPr><a:xfrm>)<a:off [^>]+\/><a:ext [^>]+\/>(?=<a:chOff x="361950")/, '$1<a:off x="'+coord(175)+'" y="'+coord(143)+'"/><a:ext cx="'+coord(1065)+'" cy="'+coord(497)+'"/>')
  assert.equal((slide.match(/val="C35900"/g)||[]).length,4)
 }
 let id=500
 const added=exported.match(shapes).filter(s=>getName(s).startsWith('J21 ')).map(s=>s.replace(/<p:cNvPr id="\d+"/,'<p:cNvPr id="'+(++id)+'"')).join('')
 if(added)slide=slide.replace('</p:spTree>',()=>added+'</p:spTree>')
 if([3,4,6,8,10,12].includes(n)){
  const all=content(slide)+' '+talks[n-1].notes.join(' ')
  assert.doesNotMatch(all.toLowerCase().replaceAll('đánh giá','').replaceAll('giá trị',''),/auction|đấu giá|giá tốt|best_bid|safebid|bidnever|phiên [ab]\d/)
 }
 titles.push(content(slide.match(shapes).find(s=>getName(s)==='Title')||'')||talks[n-1].title)
 // Existing 21-slide edition: transfer just the changed text to the
 // original blocks, preserving artwork, groups, and PowerPoint shape IDs.
 if(!initial&&[9,12].includes(n)){
  const key={9:'J21 Bất biến OCL description',12:'J21 bullets 0'}[n]
  const replacement=textNodes(generated.get(key))
  slide=(await xml(part(n))).replace(shapes,s=>{
   if(getName(s)!==key)return s
   let j=0
   assert.equal(textNodes(s).length,replacement.length)
   return s.replace(/<a:t>.*?<\/a:t>/g,()=>'<a:t>'+replacement[j++]+'</a:t>')
  })
 }
 if(!initial && n===13 && content(await xml(part(n)))===content(slide))continue
 if(initial||[3,4,5,6,9,10,12,13].includes(n))zip.file(part(n),slide)
}
const app='docProps/app.xml'
const props=await xml(app)
let i=0
zip.file(app,props.replace('<Slides>27','<Slides>26').replace('<Notes>27','<Notes>26').replace('<vt:i4>27','<vt:i4>26').replace('size="32"','size="31"').replace(/<vt:lpstr>.*?<\/vt:lpstr>/g,s=>{
 const idx=i++-5
 if(idx<0)return s
 if(initial&&idx===7)return ''
 const j=idx-(initial&&idx>7?1:0)
 return j<21?'<vt:lpstr>'+esc(titles[j])+'</vt:lpstr>':s
}))
const candidate=path.join(tmp,'candidate.pptx')
fs.writeFileSync(candidate,await zip.generateAsync({type:'nodebuffer',compression:'DEFLATE'}))
let final=candidate
if(process.env.SKILL_DIR){
 const {finalizePresentation}=await import(pathToFileURL(path.join(tools,'artifact_tool_utils.mjs')).href)
 fs.mkdirSync(path.join(tmp,'out'))
 final=path.join(tmp,'out','thesis-slide.pptx')
 await finalizePresentation({workspaceDir:tmp,candidatePath:candidate,finalPath:final,
  pythonExecutable:process.env.RUNTIME_PYTHON,sourcePresentationPath:ref,sourceTemplatePath:ref,
  integrityValidatorPath:path.join(tools,'inspect_presentation_package_integrity.py'),
  layoutValidatorPath:path.join(tools,'inspect_presentation_layout_geometry.py'),
  layoutArgs:['--expected-slide-size-emu','12192000,6858000','--validate-bullet-geometry','--cover-role','preserve',...[5,15,24].flatMap(i=>['--require-native-table-slide',String(i)])],
  explicitTotalSlideCount:26,requiredNativeTableOwnerSlides:[5,15,24],requiredNativeChartOwnerSlides:[],
  fontPolicy,verifyArtifactToolImport:true,receiptPath:path.join(tmp,'validation.json')})
}
const before=await JSZip.loadAsync(source),after=await JSZip.loadAsync(fs.readFileSync(final))

for(let i=22;i<=26;i++)for(const fn of [part,notesPart]){
 assert.ok((await before.file(fn(i+Number(initial))).async('nodebuffer')).equals(await after.file(fn(i)).async('nodebuffer')))
}
assert.ok(fs.readFileSync(ppt).equals(source)&&fs.readFileSync(md,'utf8')===original)
fs.copyFileSync(final,ppt)
fs.writeFileSync(md,markdown)
console.log('21 + 5 slides, 720 seconds, 13 verbatim speeches.')

