/* Original dependency-free explorer. Data and citations live in data/papers.json. */
(() => {
  'use strict';
  const {papers, categories, config, routes, resources, ai_tasks, releases} = window.TORNADO_CATALOG;
  const $ = id => document.getElementById(id);
  const escape = value => String(value ?? '').replace(/[&<>"']/g, c => ({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
  const byId = new Map(papers.map(p => [p.id, p]));
  const exactIds = new Set(papers.map(p=>p.id.toLowerCase()));
  const categoryNames = new Map(categories.map(c => [c.id, c.name]));
  const editions = [...new Set(papers.map(p=>p.added_in).filter(Boolean))].sort((a,b)=>b.localeCompare(a,'en',{numeric:true}));
  const taskSets = new Map(ai_tasks.map(task => [task.id, new Set(task.papers)]));
  const taskIndex = new Map();
  for (const task of ai_tasks) {
    for (const id of task.papers) {
      if (!taskIndex.has(id)) taskIndex.set(id, []);
      taskIndex.get(id).push(task);
    }
  }
  taskSets.set('all', new Set(taskIndex.keys()));
  $('ai').add(new Option(`All selections / 全部选读 (${taskIndex.size})`, 'all'));
  for (const t of ai_tasks) $('ai').add(new Option(`${t.name} / ${t.name_zh} (${t.papers.length})`, t.id));
  const defaults = {q:'', ai:'', category:'', scope:'', year:'', status:'', curation:'', edition:'', sort:'newest', code:false,github:false,related:false, recent:false, pdf:false, materials:false, saved:false, route:'', limit:12};
  const state = {...defaults};
  const storageKey = 'tornadolab-reading-list-v1';
  let saved = new Set();
  let toastTimer;
  let filtered = [];
  try {
    const stored = JSON.parse(localStorage.getItem(storageKey) || '[]');
    if (Array.isArray(stored)) saved = new Set(stored.filter(id => byId.has(id)));
  } catch (_) { /* A blocked browser store must not break the explorer. */ }
  const decodeSource = u => {
    try {return decodeURIComponent(u);} catch (_) {return u;}
  };
  const pdfLabel = p => ({arxiv:'arXiv PDF',preprint:'Preprint PDF',proceedings:'Proceedings PDF',manuscript:'Manuscript PDF',report:'Report PDF'}[p.pdf_version] || 'Open PDF');
  const byline = p => p.authors.length ? p.authors.join('; ') + (p.editor_byline?' (eds.)':'') + (p.authors_complete?'':' et al. — author metadata incomplete') : 'Author not identified in available metadata';
  const isGitHub = p => p.code_url?.startsWith('https://github.com/');
  const statusLabel = p => ({abstract:'Meeting abstract / presentation', conference:'Conference paper'}[p.publication_status] || p.publication_status);
  const linkLabel = p => p.open_pdf_url===p.url ? pdfLabel(p) : p.reference_only ? 'Citing article' : p.index_only ? 'Index' : p.publication_status==='abstract' ? 'Abstract' : p.publication_status==='thesis' ? 'Thesis' : p.publication_status==='book' ? 'Book' : p.publication_status==='report' ? 'Report' : 'Paper';
  const venueLine = p => [p.venue,p.citation_locator].filter(Boolean).join(' · ');
  const plainSearch = p => [p.id,p.year,p.title,...(p.alternate_titles||[]),...p.authors,p.venue,p.doi,p.arxiv,p.pdf_version,p.url,p.code_url,p.citation_locator,p.caveat,...p.sources,...p.sources.map(decodeSource),p.method,p.inputs,p.target_and_horizon,p.summary,p.summary_zh,p.region,categoryNames.get(p.category)].join(' ').toLowerCase();
  const searchIndex = new Map(papers.map(p => [p.id,plainSearch(p)]));
  // A release can have its own DOI, be linked to a paper, or stand on its own.
  // This separate view never changes the publication count or BibTeX export.
  const {items:resourceItems,topics,types} = resources;
  const releasesByPaper = new Map();
  const resourceIndex = new Map();
  const hasRepo = r => !!r.github || r.url.startsWith('https://github.com/');
  for (const r of resourceItems) {
    if (r.paper_id) {
      if (!releasesByPaper.has(r.paper_id)) releasesByPaper.set(r.paper_id,[]);
      releasesByPaper.get(r.paper_id).push(r);
    }
    resourceIndex.set(r.id,[r.title,r.zh,r.url,r.github,r.portal,r.paper_id,byId.get(r.paper_id)?.title,
      topics[r.topic].name,topics[r.topic].zh,types[r.kind]].join(' ').toLowerCase());
  }
  const findResources = tokens => resourceItems.filter(r=>tokens.every(t=>resourceIndex.get(r.id).includes(t)));
  const resourceLink = (url,label) => url ? `<a href="${escape(url)}" target="_blank" rel="noopener noreferrer">${escape(label)} ↗</a>` : '';
  function releaseDetails(p) {
    const items = releases[p.id] || [];
    if (!items.length) return '';
    const titles = {code_url:'Author release', materials_url:'Materials', related_code_url:'Related tool', additional:'Additional release'};
    return '<section class="release-details" aria-label="Available files and attribution"><h3>What is available / 资源说明</h3>' +
      items.map(r => {
        const link = r.field==='additional' ? resourceLink(r.url,titles[r.field]) : escape(titles[r.field]);
        const evidence = r.evidence ? resourceLink(r.evidence,'Evidence') : '';
        return `<p data-field="${r.field}"><strong>${link}</strong> ${escape(r.release_scope || 'Check the linked archive for the files provided.')} ${evidence}</p>`;
      }).join('')+'</section>';
  }
  function relatedResources(p) {
    const matches = releasesByPaper.get(p.id) || [];
    const relevant = matches.filter(r=>r.portal || (r.url!==p.code_url && r.url!==p.materials_url && r.url!==p.related_code_url));
    if (!relevant.length) return '';
    return '<div class="resource-ref"><strong>Datasets and supporting releases</strong>' +
      relevant.map(r=>`<div>${resourceLink(r.url,r.title)} ${resourceLink(r.portal,r.portal?.startsWith('https://huggingface.co/')?'Weights':'Source')}</div>`).join('')+'</div>';
  }
  function resourceRow(r) {
    const name = topics[r.topic].name;
    const primary = r.url.startsWith('https://github.com/') ? 'GitHub' : r.source_key ? 'DOI' : 'Source';
    const paper = r.paper_id ? `<button class="text-button" data-open="${r.paper_id}" aria-label="Open paper for ${escape(r.title)}">Paper ↗</button>` : '';
    return `<article class="resource-item" data-resource="${r.id}">
      <div><div class="resource-tag">${escape(name)} · ${escape(types[r.kind])}</div>
      <h3>${escape(r.title)}</h3><p lang="zh-CN">${escape(r.zh)}</p></div>
      <div class="paper-links">${resourceLink(r.url,primary)}${resourceLink(r.portal,r.portal?.startsWith('https://huggingface.co/')?'Weights':'Source')}${resourceLink(r.github,'GitHub')}${paper}</div></article>`;
  }
  for (const [code,t] of Object.entries(topics)) $('resource-topic').add(new Option(t.name,code));
  for (const [code,label] of Object.entries(types)) $('resource-kind').add(new Option(label,code));
  let resourceLimit = 6;
  function showResources(updateURL=false) {
    const q = $('resource-search').value.trim();
    const topic = $('resource-topic').value;
    const kind = $('resource-kind').value;
    const github = $('resource-github').checked;
    const linked = $('resource-linked').checked;
    const result = findResources(q.toLowerCase().split(/\s+/).filter(Boolean)).filter(r=>
      (!topic || r.topic===topic) && (!kind || r.kind===kind) && (!github || hasRepo(r)) && (!linked || r.paper_id));
    $('resource-count').textContent=`${result.length} ${result.length===1?'release':'releases'} / ${resourceItems.length} resources`;
    $('resource-list').innerHTML=result.length ? result.slice(0,resourceLimit).map(resourceRow).join('') :
      '<div class="empty-state">No matching releases. Try a broader search or reset.</div>';
    $('resource-more').hidden = resourceLimit>=result.length;
    if (updateURL) {
      const params=new URLSearchParams();
      for (const [key,value] of Object.entries({q,topic,kind,github,linked})) if (value) params.set(key,value===true?'1':value);
      try {history.replaceState(null,'',location.pathname+location.search+'#resources'+(params.size?'?'+params:''));}
      catch (_) { /* Local files may restrict history. Filtering still works. */ }
    }
  }
  function selectResources(params) {
    resourceLimit=6;
    $('resource-search').value=params.get('q') || '';
    for (const field of ['topic','kind']) {
      const el=$('resource-'+field);
      el.value=params.get(field)||'';
      if (el.selectedIndex<0) el.selectedIndex=0;
    }
    for (const key of ['github','linked']) $('resource-'+key).checked=params.get(key)==='1';
  }
  for (const key of ['search','topic','kind','github','linked']) {
    $('resource-'+key).addEventListener(key==='search'?'input':'change',()=>{resourceLimit=6;showResources(true);});
  }
  $('resource-reset').addEventListener('click',()=>{selectResources(new URLSearchParams());showResources(true);});
  $('resource-more').addEventListener('click',()=>{resourceLimit+=12;showResources();});
  function notify(message) {
    $('toast').textContent = message;
    $('toast').classList.add('visible');
    clearTimeout(toastTimer);
    toastTimer = setTimeout(() => $('toast').classList.remove('visible'), 2600);
  }
  function syncHash() {
    const params = new URLSearchParams();
    for (const key of ['q','ai','category','scope','year','status','curation','edition','route']) if (state[key]) params.set(key,state[key]);
    if (state.sort !== 'newest') params.set('sort',state.sort);
    for (const key of ['code','github','materials','related','recent','pdf']) if (state[key]) params.set(key,'1');
    if (state.saved) params.set('saved','1');
    try { history.replaceState(null,'',location.pathname + location.search + '#collection' + (params.size ? '?' + params.toString() : '')); }
    catch (_) { /* file:// history policy varies between browsers. */ }
  }
  function readHash() {
    const query = location.hash.split('?')[1];
    if (!query || !location.hash.startsWith('#collection?')) return;
    const params = new URLSearchParams(query);
    for (const key of ['q','ai','category','scope','year','status','curation','edition','route']) state[key] = params.get(key) || '';
    for (const key of ['code','github','materials','related','saved','recent','pdf']) state[key] = params.get(key) === '1';
    state.sort = ['newest','oldest','title'].includes(params.get('sort')) ? params.get('sort') : 'newest';
    if (!taskSets.has(state.ai)) state.ai = '';
    if (!categories.some(c => c.id === state.category)) state.category = '';
    if (!routes.some(r => r.id === state.route)) state.route = '';
    if (!['','direct','context','transfer'].includes(state.scope)) state.scope = '';
    if (![...$('curation').options].some(option=>option.value===state.curation)) state.curation = '';
    if (![...$('status').options].some(option=>option.value===state.status)) state.status = '';
    if (state.recent || ![...editions,'earlier'].includes(state.edition)) state.edition = '';
    if (!papers.some(p => String(p.year) === state.year)) state.year = '';
  }
  function syncControls() {
    $('search').value = state.q;
    for (const key of ['ai','scope','year','status','curation','edition','sort']) $(key).value = state[key];
    for (const key of ['code','github','materials','related','recent','pdf']) $(key+'-only').checked = state[key];
    $('saved-toggle').setAttribute('aria-pressed',String(state.saved));
    $('saved-count').textContent = saved.size;
  }
  function renderCategories() {
    const rows = [{id:'',name:'All directions',name_zh:'全部方向'},...categories];
    $('category-list').innerHTML = rows.map(c => `<button class="category-button ${state.category===c.id ? 'active':''}" data-category="${escape(c.id)}" title="${escape(c.name_zh)}" aria-pressed="${state.category===c.id}"><span>${escape(c.name)}</span><small>${c.id ? papers.filter(p=>p.category===c.id).length : papers.length}</small></button>`).join('');
  }
  function card(p) {
    const shortAuthor = p.authors.length ? p.authors[0] + ((p.authors.length>1 || !p.authors_complete) ? ' et al.' : '') : 'Byline unavailable';
    const credit = p.title_disambiguation || !p.authors.length ? shortAuthor+' · '+venueLine(p) : shortAuthor;
    return `<article class="paper-card" data-id="${p.id}">
      <button class="save-button ${saved.has(p.id)?'saved':''}" data-save="${p.id}" aria-pressed="${saved.has(p.id)}" aria-label="${saved.has(p.id)?'Remove from':'Add to'} reading list: ${escape(p.title)}">${saved.has(p.id)?'★':'☆'}</button>
      <div class="paper-meta"><span class="year">${p.year}</span><span>/</span><span>${escape(statusLabel(p).toUpperCase())}</span><span>· ${escape(p.record_type.toUpperCase())}</span>${p.code_url?'<span>· CODE</span>':''}${p.related_code_url?'<span>· SOFTWARE</span>':''}${p.open_pdf_url?'<span>· PDF</span>':''}${p.materials_url?'<span>· MATERIALS</span>':''}</div>
      <h3><button data-open="${p.id}">${escape(p.title)}</button></h3>
      <p class="paper-author">${escape(credit)} · ${escape(categoryNames.get(p.category))}</p>
      ${taskIndex.has(p.id)?`<div class="task-tags" lang="zh-CN">${taskIndex.get(p.id).map(t=>escape(t.name_zh)).join(' · ')}</div>`:''}
      <p class="paper-summary">${escape(p.summary)}</p>
      <div class="paper-bottom"><span class="scope"><b class="dot ${p.scope}"></b>${p.scope}</span><div class="paper-links"><button class="text-button" data-open="${p.id}">Details</button>${p.open_pdf_url && p.open_pdf_url!==p.url?`<a href="${escape(p.open_pdf_url)}" target="_blank" rel="noopener noreferrer" aria-label="${pdfLabel(p)}: ${escape(p.title)}" title="${pdfLabel(p)}">${p.pdf_version?pdfLabel(p):'PDF'} ↗</a>`:''}${p.code_url?`<a href="${escape(p.code_url)}" target="_blank" rel="noopener noreferrer">${isGitHub(p)?'GitHub':'Code'} ↗</a>`:''}<a href="${escape(p.url)}" target="_blank" rel="noopener noreferrer" aria-label="${linkLabel(p)}: ${escape(p.title)}">${linkLabel(p)} ↗</a></div></div>
    </article>`;
  }
  function render(updateHash=true) {
    const tokens = state.q.toLowerCase().trim().split(/\s+/).filter(Boolean);
    const route = routes.find(r=>r.id===state.route);
    const allowed = taskSets.get(state.ai);
    const activeTask = ai_tasks.find(t => t.id===state.ai);
    $('task-info').textContent = activeTask ? activeTask.description : 'Selected readings from radar methods to AI. A study can appear in several groups.';
    $('task-zh').textContent = activeTask ? activeTask.description_zh : '按研究任务选读，可叠加年份、PDF、GitHub 等条件。';
    const exactId = tokens.length===1 && exactIds.has(tokens[0]) ? tokens[0] : '';
    filtered = papers.filter(p => (exactId ? p.id.toLowerCase()===exactId : tokens.every(t=>searchIndex.get(p.id).includes(t))) &&
      (!allowed || allowed.has(p.id)) && (!state.materials || p.materials_url) &&
      (!state.category || p.category===state.category) && (!state.scope || p.scope===state.scope) &&
      (!state.year || String(p.year)===state.year) && (!state.status || (state.status==='nonabstract' ? p.publication_status!=='abstract' : p.publication_status===state.status)) &&
      (!state.curation || p.record_type===state.curation ||
        (state.curation==='index' && p.index_only) ||
        (state.curation==='reference' && p.reference_only) ||
        (state.curation==='source' && !p.index_only && !p.reference_only)) &&
      (!state.edition || (state.edition==='earlier' ? !p.added_in : p.added_in===state.edition)) &&
      (!state.recent || p.added_in===config.edition) && (!state.pdf || p.open_pdf_url) &&
      (!state.code || p.code_url) && (!state.github || isGitHub(p)) && (!state.related || p.related_code_url) &&
      (!state.saved || saved.has(p.id)) && (!route || route.papers.includes(p.id)));
    filtered.sort((a,b) => state.sort==='title' ? a.title.localeCompare(b.title) :
      (state.sort==='oldest' ? a.year-b.year : b.year-a.year) ||
      Number(b.record_type==='annotated')-Number(a.record_type==='annotated') || a.title.localeCompare(b.title));
    if (route && !state.q) filtered.sort((a,b)=>route.papers.indexOf(a.id)-route.papers.indexOf(b.id));
    $('papers').innerHTML = filtered.length ? filtered.slice(0,state.limit).map(card).join('') : '<div class="empty-state"><strong>No signals in this slice.</strong><br>Try a broader term, another scope, or Reset.</div>';
    $('result-count').textContent = `${filtered.length} ${filtered.length===1?'record':'records'} / ${papers.length} in the atlas`;
    $('load-more').hidden = filtered.length <= state.limit;
    $('load-more').textContent = `More signals (${Math.min(12,Math.max(0,filtered.length-state.limit))}) ↓`;
    $('active-route').hidden = !route;
    $('active-route').textContent = route ? `Reading route: ${route.name} / ${route.name_zh} · route order; other filters still apply` : '';
    const resourceMatches = tokens.length && !exactId ? findResources(tokens).length : 0;
    const hint=$('resource-hint');
    hint.hidden = resourceMatches===0;
    hint.textContent = resourceMatches ? `See ${resourceMatches} matching ${resourceMatches===1?'resource':'resources'} ↓` : '';
    hint.href='#resources?'+new URLSearchParams({q:state.q.trim()});
    $('export-bib').disabled = $('export-csv').disabled = !filtered.length;
    renderCategories(); syncControls();
    if (updateHash) syncHash();
  }
  function reset() {
    Object.assign(state, defaults);
    render();
  }
  function savePaper(id) {
    if (!byId.has(id)) return;
    if (saved.has(id)) saved.delete(id); else saved.add(id);
    try {localStorage.setItem(storageKey,JSON.stringify([...saved]));}
    catch (_) {notify('Saved for this session. Browser storage is unavailable.');}
    render(false);
  }
  function openPaper(id) {
    const p = byId.get(id); if (!p) return;
    $('dialog-body').innerHTML = `
      <div class="dialog-meta">${p.year} / ${escape(statusLabel(p).toUpperCase())} / ${escape(p.scope.toUpperCase())} / ${escape(p.record_type.toUpperCase())}</div>
      <h2 class="dialog-title" id="dialog-title">${escape(p.title)}</h2>
      <p class="dialog-authors">${escape(byline(p))}<br>${escape(venueLine(p))}</p>
      ${(p.alternate_titles||[]).map(t=>`<p class="provenance">Also indexed as <i>${escape(t)}</i></p>`).join('')}
      <p class="dialog-abstract">${escape(p.summary)}</p><p class="dialog-zh" lang="zh-CN">${escape(p.summary_zh)}</p>
      <div class="field-grid"><div><strong>Method</strong>${escape(p.method)}</div><div><strong>Inputs</strong>${escape(p.inputs)}</div><div><strong>Target &amp; horizon</strong>${escape(p.target_and_horizon)}</div><div><strong>Research direction / region</strong>${escape(categoryNames.get(p.category))} / ${escape(p.region)}</div></div>
      <p class="caution">${escape(p.caveat)}</p>
      ${p.code_url?'':'<p class="provenance">Code repository: not verified in this snapshot. This does not mean no code exists.</p>'}
      <p class="provenance">Verification: ${escape(p.verification.level)} · checked ${escape(p.verification.checked_on)} · independently reproduced: ${p.verification.reproduced?'yes':'no'}${p.preprint_year?` · initial preprint ${p.preprint_year}`:''}.</p>
      <div class="dialog-links"><a class="button primary" href="${escape(p.url)}" target="_blank" rel="noopener noreferrer">${p.open_pdf_url===p.url?pdfLabel(p):p.reference_only?'Citing article':p.index_only?'Bibliographic index':p.publication_status==='abstract'?'Meeting record':'Primary source'} ↗</a>${p.open_pdf_url && p.open_pdf_url!==p.url?`<a class="button ghost" href="${escape(p.open_pdf_url)}" target="_blank" rel="noopener noreferrer">${pdfLabel(p)} ↗</a>`:''}${p.materials_url?`<a class="button ghost" href="${escape(p.materials_url)}" target="_blank" rel="noopener noreferrer">${p.publication_status==='abstract'?'Presentation materials':'Research materials'} ↗</a>`:''}${p.code_url?`<a class="button ghost" href="${escape(p.code_url)}" target="_blank" rel="noopener noreferrer">Author-linked code ↗</a>`:''}${p.related_code_url?`<a class="button ghost" href="${escape(p.related_code_url)}" target="_blank" rel="noopener noreferrer">Related software ↗</a>`:''}<button class="button ghost" data-copy="${p.id}">Copy BibTeX</button><button class="button ghost" data-save="${p.id}">Toggle reading list ☆</button></div>
      ${releaseDetails(p)}
      ${relatedResources(p)}
      <details><summary class="dialog-bibsummary">Inspect bibliographic metadata</summary><pre class="bib-box">${escape(p.bibtex)}</pre></details>
      <p class="provenance">Sources, versions and related material</p><div class="source-list">${p.sources.map((u,i)=>`<p><a href="${escape(u)}" target="_blank" rel="noopener noreferrer">${i+1}. ${escape(u)} ↗</a></p>`).join('')}</div>`;
    if (!$('paper-dialog').open) $('paper-dialog').showModal();
    $('paper-dialog').scrollTop=0;
  }
  // Escape spreadsheet formulas in imported titles and author names, including after whitespace.
  function exportSelection() {
    const columnNames = ['id','year','title','authors','venue','publication_status','scope','tasks','doi','url',
      'open_pdf_url','pdf_version','code_url','materials_url','related_code_url','additional_urls','release_notes',
      'method','inputs','target_and_horizon','summary','summary_zh','caveat','verification_level'];
    const quote = value => {
      let s = String(value ?? '');
      if (/^\s*[=+@-]|^[\t\r\n]/.test(s)) s = "'"+s;
      return '"'+s.replaceAll('"','""')+'"';
    };
    const rows = [columnNames.join(',')];
    for (const p of filtered) {
      const entries = releases[p.id] || [];
      const row = {...p, authors: byline(p), verification_level: p.verification.level,
        tasks:(taskIndex.get(p.id)||[]).map(t=>t.id).join(' | '),
        additional_urls:entries.filter(r=>r.field==='additional').map(r=>r.url).join(' | '),
        release_notes:entries.filter(r=>r.release_scope).map(r=>r.field+' — '+r.release_scope).join(' | ')};
      rows.push(columnNames.map(k=>quote(row[k])).join(','));
    }
    download('\uFEFF'+rows.join('\r\n')+'\r\n','tornadolab-filtered.csv','text/csv;charset=utf-8');
  }
  function download(text,filename,mime) {
    const url=URL.createObjectURL(new Blob([text],{type:mime}));
    const a=document.createElement('a');a.href=url;a.download=filename;document.body.appendChild(a);a.click();a.remove();setTimeout(()=>URL.revokeObjectURL(url),1000);
  }
  async function copyCitation(id) {
    const p=byId.get(id);if(!p)return;
    try {await navigator.clipboard.writeText(p.bibtex);notify('BibTeX copied. Verify partial author lists before submission.');}
    catch (_) {download(p.bibtex,p.id+'.bib','application/x-bibtex;charset=utf-8');notify('Clipboard unavailable; citation exported as a .bib file.');}
  }
  document.addEventListener('click',event=>{
    const open=event.target.closest('[data-open]'); if(open){openPaper(open.dataset.open);return;}
    const save=event.target.closest('[data-save]'); if(save){savePaper(save.dataset.save);return;}
    const copy=event.target.closest('[data-copy]'); if(copy){copyCitation(copy.dataset.copy);return;}
    const cat=event.target.closest('[data-category]'); if(cat){state.category=cat.dataset.category;state.route='';state.limit=12;render();return;}
    const route=event.target.closest('[data-route]'); if(route){reset();state.route=route.dataset.route;render();$('collection').scrollIntoView({behavior:matchMedia('(prefers-reduced-motion: reduce)').matches?'instant':'smooth'});}
  });
  $('search').addEventListener('input',e=>{state.q=e.target.value;state.limit=12;render();});
  for(const key of ['ai','scope','year','status','curation','edition','sort']) $(key).addEventListener('change',e=>{state[key]=e.target.value;if (key==='edition' && state.edition) state.recent=false;state.limit=12;render();});
  for (const key of ['code','github','materials','related','recent','pdf']) $(key+'-only').addEventListener('change',e=>{state[key]=e.target.checked;if (key==='recent' && state.recent) state.edition='';state.limit=12;render();});
  $('saved-toggle').addEventListener('click',()=>{state.saved=!state.saved;state.limit=12;render();});
  $('clear-filters').addEventListener('click',reset);
  $('load-more').addEventListener('click',()=>{state.limit+=12;render(false);});
  $('export-csv').addEventListener('click',exportSelection);
  $('export-bib').addEventListener('click',()=>download('% Source-linked seed; verify metadata before manuscript submission.\n\n'+filtered.map(p=>p.bibtex).join('\n'),'tornadolab-filtered.bib','application/x-bibtex;charset=utf-8'));
  $('random-hero').addEventListener('click',()=>{const pool=filtered.length?filtered:papers;openPaper(pool[Math.floor(Math.random()*pool.length)].id);});
  $('close-dialog').addEventListener('click',()=>$('paper-dialog').close());
  $('paper-dialog').addEventListener('click',e=>{if(e.target===$('paper-dialog')){const b=$('paper-dialog').getBoundingClientRect();if(e.clientX<b.left||e.clientX>b.right||e.clientY<b.top||e.clientY>b.bottom)$('paper-dialog').close();}});
  document.addEventListener('keydown',e=>{if(e.key==='/' && !['INPUT','TEXTAREA','SELECT'].includes(document.activeElement.tagName) && !$('paper-dialog').open){e.preventDefault();$('search').focus();$('collection').scrollIntoView();}});
  // A filter string is part of the URL fragment, so native anchor scrolling misses #collection.
  function restoreFilters() {
    readHash();
    state.limit = 12;
    render(false);
    if (location.hash.startsWith('#resources?') || location.hash==='#resources') {
      selectResources(new URLSearchParams(location.hash.slice('#resources?'.length)));
      showResources();
      $('resources').scrollIntoView({behavior:'instant',block:'start'});
    } else if (location.hash.startsWith('#collection?')) {
      $('collection').scrollIntoView({behavior:'instant',block:'start'});
    }
  }
  window.addEventListener('hashchange',restoreFilters);
  $('stat-count').textContent=papers.length;
  $('stat-categories').textContent=categories.length;
  $('stat-years').textContent=`${Math.min(...papers.map(p=>p.year))}—${Math.max(...papers.map(p=>p.year))}`;
  $('stat-date').textContent=config.snapshot_date;
  $('curation-counts').textContent=`${papers.filter(p=>p.record_type==='annotated').length} annotated papers · ${papers.filter(p=>p.record_type==='bibliographic').length} bibliographic records · ${papers.filter(p=>p.publication_status==='abstract').length} meeting abstracts or presentations · ${papers.filter(p=>p.code_url).length} with code (${papers.filter(isGitHub).length} on GitHub) · ${papers.filter(p=>p.related_code_url).length} with related software · ${papers.filter(p=>p.open_pdf_url).length} open PDFs · ${papers.filter(p=>p.materials_url).length} with materials`;
  for (const edition of editions) $('edition').add(new Option('Version '+edition,edition));
  if (papers.some(p=>!p.added_in)) $('edition').add(new Option('Earlier entries','earlier'));
  $('year').innerHTML+=[...new Set(papers.map(p=>p.year))].sort((a,b)=>b-a).map(y=>`<option value="${y}">${y}</option>`).join('');
  $('route-cards').innerHTML=routes.map(r=>`<button class="route-card" data-route="${r.id}"><small>${escape(r.level)}</small><span class="route-arrow" aria-hidden="true">↗</span><h3>${escape(r.name)}</h3><p>${escape(r.description)}</p></button>`).join('');
  showResources();
  restoreFilters();
})();
