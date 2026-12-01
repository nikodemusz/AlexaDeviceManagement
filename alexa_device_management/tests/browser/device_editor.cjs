// Local browser regression test; HTTP/API fixtures never contact HA or Alexa.
const {chromium} = require(process.env.ADM_PLAYWRIGHT_MODULE || 'playwright');
const fs = require('node:fs');
const path = require('node:path');
const http = require('node:http');
const assert = require('node:assert/strict');
const web = path.resolve(__dirname, '../../rootfs/opt/alexa_device_management/web/static');
const artifacts = process.env.ADM_UI_ARTIFACTS || fs.mkdtempSync(path.join(require('node:os').tmpdir(), 'adm-ui-'));
fs.mkdirSync(artifacts, {recursive:true});
const entities = [
  {entity_id:'switch.relay_a',domain:'switch',name:'Leselampe',category_suggestion:'SWITCH'},
  {entity_id:'switch.relay_b',domain:'switch',name:'Steckdose',category_suggestion:'SWITCH'},
  {entity_id:'sensor.temperature',domain:'sensor',name:'Temperatur',device_class:'temperature',state:'21',category_suggestion:'TEMPERATURE_SENSOR'},
];
const hoodFan = {entity_id:'fan.hood',domain:'fan',name:'Lüfter',supported_features:49,percentage_step:25};
const hoodLight = {entity_id:'switch.hood_light',domain:'switch',name:'Haubenlicht'};
let configuration = {schema_version:6,native_enabled:true,native_revision:'initial',entities:{},virtual_groups:[]};
for (const [index,e] of entities.entries()) configuration.entities[e.entity_id] = {
  enabled:true,name:e.name,group_mode:index<2?'combined':'',logical_device_name:index<2?'Wohnzimmer Relais':e.name,
  native_endpoint_ids:[index<2?'native:relay':'native:temperature'],read_only:index===2,
  display_category:index<2?'SWITCH':'TEMPERATURE_SENSOR',display_category_mode:'standard',
  capability_mode:'standard',capabilities:[index<2?'Alexa.PowerController':'Alexa.TemperatureSensor']};
for (const entity of [hoodFan, hoodLight]) {
  configuration.entities[entity.entity_id] = {
    enabled:true, name:entity.name, native_endpoint_ids:[`native:ha:${entity.entity_id}`],
    display_category:entity.domain === 'fan' ? 'OTHER' : 'LIGHT', display_category_mode:'standard',
    read_only:false, capability_mode:'standard', capabilities:['Alexa.PowerController']
  };
}
const devices = [{device_id:'relay',name:'Doppelrelais',area_id:'living',area_name:'Wohnzimmer',entities:entities.slice(0,2)},
  {device_id:'sensor',name:'Raumsensor',area_id:'living',area_name:'Wohnzimmer',entities:entities.slice(2)},
  {device_id:'hood',name:'Dunstabzug',area_id:'living',area_name:'Wohnzimmer',entities:[hoodFan, hoodLight]}];
devices.push({device_id:'giant',name:'Viele Entitäten',area_id:'living',area_name:'Wohnzimmer',entities:Array.from({length:500},(_,j)=>({entity_id:`switch.giant_${j}`,domain:'switch',name:`Ausgang ${j}`}))});
for(let i=0;i<28;i++) devices.push({device_id:`d${i}`,name:`Weiteres Gerät ${i+1}`,area_id:'living',area_name:'Wohnzimmer',entities:[{entity_id:`switch.extra_${i}`,domain:'switch',name:`Ausgang ${i+1}`} ]});
for(let i=0;i<200;i++) devices.push({device_id:`basement${i}`,name:`Keller ${i}`,area_id:'basement',area_name:'Keller',entities:Array.from({length:12},(_,j)=>({entity_id:`switch.basement_${i}_${j}`,domain:'switch',name:`Ausgang ${i}-${j}`}))});
const alexaOnly=Array.from({length:125},(_,i)=>({key:`smart_home:other${i}`,serial:`other${i}`,name:`Alexa ${i}`,source:'smart_home',status:'unmatched',groups:[]}));
function overview(){return {configuration:structuredClone(configuration),alexa_connected:true,display_categories:['SWITCH','LIGHT','SMARTPLUG'],areas:[{area_id:'living',name:'Wohnzimmer'}],groups:[],alexa_only:alexaOnly,summary:{ha_devices:30,ha_entities:31,selected:3},devices:devices.map(d=>({...d,entities:d.entities.map(e=>({...e,status:'synced',export:configuration.entities[e.entity_id]||{enabled:false},native:{enabled:true,endpoint_ids:configuration.entities[e.entity_id]?.native_endpoint_ids||[]}}))}))};}
const writes=[]; const detailReads=[];
let overviewStatus = {};
const server = http.createServer(async(req,res)=>{
  const url=new URL(req.url,'http://localhost');
  if(url.pathname.startsWith('/api/')) {
    let input=''; for await(const chunk of req)input+=chunk;
    const body=input?JSON.parse(input):{};
    if(req.method==='POST')writes.push({path:url.pathname,body});
    let result={};
    if(url.pathname==='/api/device-overview'){
      result={...overview(), ...overviewStatus};
      if(url.searchParams.get('compact')==='1') {
        result.overview_snapshot='test-snapshot';
        result.devices=result.devices.map(d=>({...d,details_loaded:false}));
      }
    }
    if(url.pathname==='/api/device-overview/device-details') {
      detailReads.push(body);
      result={devices:overview().devices.filter(d=>body.device_ids.includes(d.device_id))};
    }
    if(url.pathname==='/api/ha-export/autosave'){configuration=structuredClone(body);configuration.native_revision=String(Date.now());result={configuration};}
    if(url.pathname==='/api/native-export/virtual-group')result={configuration};
    res.writeHead(200,{'Content-Type':'application/json'});res.end(JSON.stringify(result));return;
  }
  const filename=url.pathname==='/'?'device_overview.html':path.basename(url.pathname);
  if(!fs.existsSync(path.join(web,filename))){res.writeHead(404);res.end();return;}
  const content=fs.readFileSync(path.join(web,filename));
  res.writeHead(200,{'Content-Type':filename.endsWith('.js')?'text/javascript':filename.endsWith('.css')?'text/css':'text/html'});
  res.end(filename.endsWith('.html')?content.toString().replaceAll('{{INGRESS_PATH}}','').replaceAll('{{OVERVIEW_ASSET_VERSION}}','test'):content);
});

async function checkMobileGroupDialog(browser, url) {
  const page = await browser.newPage({
    viewport: {width: 320, height: 480}, isMobile: true, hasTouch: true, deviceScaleFactor: 1
  });
  try {
    await page.goto(url);
    await page.locator('[data-action="toggle-area"][data-area="living"]').tap();
    await page.locator('#btn-start-edit').tap();
    for (const entity of [hoodFan, hoodLight]) {
      await page.locator(`[data-combine-entity="${entity.entity_id}"]`).check();
    }
    await page.evaluate(() => window.scrollTo(0, 800));
    const scrollPosition = () => page.evaluate(() => window.scrollY);
    const listScroll = await scrollPosition();
    assert(listScroll > 500);
    await page.locator('#btn-combine-selection').tap();
    const dialog = page.locator('#virtual-group-dialog');
    const body = dialog.locator('.dialog-content');
    const save = dialog.locator('#btn-stage-virtual-group');
    await dialog.locator('#virtual-group-name').fill('Dunstabzug');
    assert.equal(await dialog.locator('[data-vgroup-profile="fan.hood"]').inputValue(), 'standard');
    assert.equal(await dialog.locator('[data-vgroup-profile="switch.hood_light"]').inputValue(), 'preserve');
    assert.match(await dialog.locator('#virtual-group-preview').textContent(), /Lüfterstufe/);
    await dialog.locator('#virtual-group-show-all').tap();

    const saveBox = await save.boundingBox();
    assert(saveBox && saveBox.x >= 0 && saveBox.x + saveBox.width <= 320 &&
      saveBox.y >= 0 && saveBox.y + saveBox.height <= 480, 'The entire group action fits in the portrait viewport');
    assert.equal(await save.evaluate(button => {
      const {x, y, width, height} = button.getBoundingClientRect();
      return document.elementFromPoint(x + width / 2, y + height / 2) === button;
    }), true);
    assert.equal(await scrollPosition(), listScroll);
    const before = await body.evaluate(element => element.scrollTop);
    const bounds = await body.boundingBox();
    const cdp = await page.context().newCDPSession(page);
    const center = Math.round(bounds.x + bounds.width / 2);
    const y = Math.round(bounds.y + bounds.height * .8);
    async function swipe(x) {
      await cdp.send('Input.dispatchTouchEvent', {type: 'touchStart', touchPoints: [{x, y}]});
      for (let distance = 25; distance <= 150; distance += 25) {
        await cdp.send('Input.dispatchTouchEvent', {type: 'touchMove', touchPoints: [{x, y: y - distance}]});
      }
      await cdp.send('Input.dispatchTouchEvent', {type: 'touchEnd', touchPoints: []});
    }
    await swipe(center);
    await page.waitForFunction(previous =>
      document.querySelector('#virtual-group-dialog .dialog-content').scrollTop > previous, before, {timeout: 2000});
    assert.equal(await scrollPosition(), listScroll);
    await page.screenshot({path: path.join(artifacts, 'group-dialog-mobile.png')});
    await body.evaluate(element => { element.scrollTop = element.scrollHeight; });
    await swipe(center);
    await swipe(3);
    assert.equal(await scrollPosition(), listScroll);
    assert.deepEqual(await save.boundingBox(), saveBox);
    await save.tap();
    await dialog.waitFor({state: 'hidden'});
    const afterSave = await scrollPosition();
    assert(afterSave > 500, 'Closing the dialog keeps the device list in view');
    await page.mouse.move(3, y);
    await page.mouse.wheel(0, 100);
    await page.waitForFunction(previous => window.scrollY > previous, afterSave, {timeout: 2000});
    await page.locator('#btn-finish-edit').tap();
    await page.locator('#btn-start-edit').waitFor();
    const saved = writes.find(write => write.path === '/api/native-export/virtual-group'
      && write.body.name === 'Dunstabzug');
    assert.deepEqual(saved?.body.profiles, {
      'fan.hood': {mode:'standard'}, 'switch.hood_light': {mode:'preserve'}
    });
  } finally {
    await page.close();
  }
}

(async()=>{
  await new Promise(resolve=>server.listen(0,'127.0.0.1',resolve));
  const browser=await chromium.launch({executablePath:process.env.ADM_BROWSER_EXECUTABLE || undefined,headless:true});
  try {
    const page=await browser.newPage({viewport:{width:1440,height:1000}});
    const errors=[];page.on('pageerror',e=>errors.push(e.message));
    await page.goto(`http://127.0.0.1:${server.address().port}`);
    await page.locator('button[data-action="toggle-area"][data-area="living"]').waitFor();
    assert.equal(detailReads.length,0);
    assert.equal(await page.locator('.alexa-card').count(),25);
    await page.locator('button[data-action="more-alexa"]').click();
    assert.equal(await page.locator('.alexa-card').count(),50);
    await page.locator('#select-visible-alexa').check();
    assert.match(await page.locator('#alexa-selection-count').textContent(),/50 ausgewählt/);
    await page.locator('#select-visible-alexa').uncheck();
    await page.locator('#search').fill('Keller 190');
    await page.locator('button[data-action="toggle-area"][data-area="basement"]').waitFor();
    assert.equal(detailReads.length,0);
    await page.locator('#search').fill('');
    await page.locator('button[data-action="toggle-area"][data-area="living"]').click();
    await page.locator('[data-device-row="relay"]').waitFor();
    assert.equal(detailReads.length,1);
    assert.equal(detailReads[0].device_ids.length,25);
    assert.equal(detailReads[0].device_ids.some(id=>id.startsWith('basement')),false);
    await page.locator('#btn-start-edit').click();
    await page.locator('[data-device-row="giant"] .simple-entity-row').first().waitFor();
    assert((await page.locator('.simple-entity-row').count()) < 100);
    assert.equal(await page.locator('[data-device-row="giant"] .simple-entity-row').count(),30);
    await page.locator('[data-device-row="giant"] button[data-action="more-entities"]').click();
    assert.equal(await page.locator('[data-device-row="giant"] .simple-entity-row').count(),60);
    const name=page.locator('.export-name[data-entity="switch.relay_a"]');
    await name.fill('Leselicht');
    const existingNameInput = await name.elementHandle();
    await page.locator('button[data-action="toggle-area"][data-area="basement"]').click();
    await page.locator('[data-device-row="basement0"]').waitFor();
    assert.equal(await existingNameInput.evaluate(element => element.isConnected), true);
    assert.equal(await name.inputValue(), 'Leselicht');
    await page.locator('.export-device-name[data-entity="switch.relay_a"]').fill('Wohnzimmerbeleuchtung');
    await page.locator('.export-category[data-entity="switch.relay_a"]').selectOption('LIGHT');
    await page.locator('.export-access[data-entity="switch.relay_a"]').selectOption('read');
    assert.equal(await page.locator('.export-device-name').count(),1);
    assert.equal(await page.locator('.export-access[data-entity="sensor.temperature"] option[value="write"]').evaluate(e=>e.disabled),true);
    await page.locator('#btn-finish-edit').click();
    await page.waitForFunction(()=>!document.getElementById('btn-start-edit').classList.contains('hidden'));
    assert.equal(configuration.entities['switch.relay_a'].name,'Leselicht');
    assert.equal(configuration.entities['switch.relay_a'].display_category,'LIGHT');
    assert.equal(configuration.entities['switch.relay_a'].read_only,true);
    await Promise.all([
      page.waitForResponse(response => response.url().includes('/api/native-export/sync') && response.request().method() === 'POST'),
      page.locator('[data-action="sync-one-device"][data-device="relay"]').click(),
    ]);
    const syncWrite=writes.find(w=>w.path==='/api/native-export/sync');
    assert.deepEqual(syncWrite.body.endpoint_ids,['native:relay']);
    await page.reload();
    await page.locator('button[data-action="toggle-area"][data-area="living"]').click();
    await page.locator('[data-device-row="relay"]').waitFor();
    await page.locator('#btn-start-edit').click();
    assert.equal(await name.inputValue(),'Leselicht');
    assert.equal(await page.locator('.export-category[data-entity="switch.relay_a"]').inputValue(),'LIGHT');
    await page.locator('[data-device-row="giant"] button[data-action="more-entities"]').click();
    for (const id of ['switch.relay_a','switch.relay_b'])await page.locator(`[data-combine-entity="${id}"]`).check();
    await page.evaluate(() => window.scrollTo(0,0));
    await page.locator('#search').fill('Raumsensor');
    assert.match(await page.locator('#entity-selection-count').textContent(),/2 Entities/);
    await page.locator('#search').fill('');
    await page.reload();
    await page.locator('#btn-combine-selection').waitFor({state:'visible'});
    await page.waitForFunction(() => document.querySelectorAll('[data-device-row="giant"] .simple-entity-row').length === 60);
    assert.match(await page.locator('#entity-selection-count').textContent(),/2 Entities/);
    await page.evaluate(()=>window.scrollTo(0,document.body.scrollHeight));
    const sticky=await page.locator('#btn-finish-edit').boundingBox();assert(sticky.y>=0&&sticky.y<200);
    await page.locator('#btn-combine-selection').click();
    assert.equal(await page.locator('#virtual-group-dialog input[data-vgroup-entity]:checked').count(),2);
    assert.equal(await page.locator('#virtual-group-dialog input[data-vgroup-entity]').count(),2);
    assert.equal(await page.locator('.virtual-group-entity:visible').count(),2);
    await page.locator('#virtual-group-search').fill('Keller 190');
    await page.locator('input[data-vgroup-entity="switch.basement_190_0"]').check();
    assert.equal(await page.locator('#virtual-group-dialog input[data-vgroup-entity]:checked').count(),3);
    await page.locator('input[data-vgroup-entity="switch.basement_190_0"]').uncheck();
    await page.locator('#virtual-group-search').fill('');
    assert.equal(await page.locator('#virtual-group-dialog input[data-vgroup-entity]:checked').count(),2);
    await page.locator('#virtual-group-show-all').check();
    assert((await page.locator('#virtual-group-dialog input[data-vgroup-entity]').count()) <= 52);
    await page.locator('#virtual-group-show-all').uncheck();
    await page.locator('#virtual-group-name').fill('Gemeinsame Beleuchtung');
    await page.locator('#btn-stage-virtual-group').click();
    assert.equal(await page.locator('#entity-selection-actions').isVisible(),false);
    await page.locator('#btn-finish-edit').click();
    await page.waitForFunction(()=>!document.getElementById('btn-start-edit').classList.contains('hidden'));
    const group=writes.find(w=>w.path==='/api/native-export/virtual-group');
    assert.deepEqual(group.body.entity_ids.sort(),['switch.relay_a','switch.relay_b']);
    assert.equal(group.body.names['switch.relay_a'],'Leselicht');
    await page.locator('#btn-start-edit').click();
    await page.evaluate(()=>window.scrollTo(0,document.getElementById('content').offsetTop-190));
    await page.screenshot({path:path.join(artifacts,'editor-desktop.png')});
    await page.setViewportSize({width:390,height:844});
    await page.evaluate(()=>window.scrollTo(0,document.getElementById('content').offsetTop-160));
    await page.screenshot({path:path.join(artifacts,'editor-mobile.png')});
    assert.equal(await page.evaluate(()=>document.documentElement.scrollWidth>window.innerWidth),false);
    await page.evaluate(()=>window.scrollTo(0,document.body.scrollHeight));
    const mobileSticky=await page.locator('#btn-finish-edit').boundingBox();assert(mobileSticky.y>=0&&mobileSticky.y<200);
    const list = await browser.newPage({viewport:{width:1440,height:1000}});
    await list.goto(`http://127.0.0.1:${server.address().port}`);
    await list.locator('[data-action="toggle-area"][data-area="living"]').click();
    await list.locator('[data-device-row="relay"]').waitFor();
    const search = list.locator('#search');
    for (const viewport of [{width:1440,height:1000}, {width:390,height:844}]) {
      await list.setViewportSize(viewport);
      await list.evaluate(() => window.scrollTo(0,0));
      await list.evaluate(() => window.scrollTo(0,800));
      await search.waitFor({state:'hidden'});
      await list.evaluate(() => window.scrollBy(0,-35));
      await search.waitFor({state:'visible'});
      const position = await search.evaluate(input => ({
        top: input.getBoundingClientRect().top,
        header: document.querySelector('.topbar').getBoundingClientRect().bottom,
        scroll: window.scrollY
      }));
      assert(position.scroll > 500 && position.top >= position.header && position.top < position.header + 12);
    }
    const listPosition = () => list.locator('#content').evaluate(element => element.getBoundingClientRect().top);
    const topBefore = await listPosition();
    const detailReadsBefore = detailReads.length;
    overviewStatus = {source_cache_refreshing:true};
    const refresh = () => Promise.all([
      list.waitForResponse(response => new URL(response.url()).searchParams.get('refresh') === '1'),
      list.locator('#btn-refresh').click()
    ]);
    await refresh();
    await list.waitForFunction(() => !document.getElementById('btn-refresh').disabled);
    assert.equal(await list.locator('#notice').isVisible(),false);
    assert.equal(await listPosition(),topBefore);
    const rowBeforePoll = await list.locator('[data-device-row="relay"]').elementHandle();
    overviewStatus = {warnings:['Alexa-Bestand derzeit nicht erreichbar.', 'Letzter Bestand bleibt sichtbar.']};
    await list.locator('#notice').waitFor();
    assert.match(await list.locator('#message').textContent(),/Letzter Bestand/);
    assert.equal(await listPosition(),topBefore);
    assert.equal(await rowBeforePoll.evaluate(element => element.isConnected),true);
    assert.equal(detailReads.length,detailReadsBefore);
    await list.locator('#dismiss-notice').click();
    assert.equal(await listPosition(),topBefore);
    await refresh();
    await list.waitForFunction(() => !document.getElementById('btn-refresh').disabled);
    assert.equal(await list.locator('#notice').isVisible(),false);
    await list.close();
    await checkMobileGroupDialog(browser, `http://127.0.0.1:${server.address().port}`);
    assert.deepEqual(errors,[]);
    console.log('PASS: editor, grouping, mobile dialog save and touch scrolling, sticky controls, scroll search, and stable list during refresh.');
  } finally {await browser.close();server.close();}
})().catch(e=>{console.error(e);server.close();process.exitCode=1;});
