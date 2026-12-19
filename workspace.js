'use strict';
const el=id=>document.getElementById(id);
let articles=[];
const str=v=>typeof v==='string'?v.trim():'';
function validURL(v){try{const u=new URL(v);return ['https:','http:'].includes(u.protocol)&&!u.username&&!u.password&&v===v.trim();}catch{return false;}}
function render(){
 const q=el('search').value.toLocaleLowerCase('pt-BR').trim();
 const filtered=articles.filter(a=>[a.title,a.source,a.summary,a.relevance].join(' ').toLocaleLowerCase('pt-BR').includes(q));
 el('cards').replaceChildren();el('matches').textContent=filtered.length+' notícia(s)';
 for(const a of filtered){
  const card=document.createElement('article');card.className='card';
  const add=(tag,value,cls)=>{const n=document.createElement(tag);n.textContent=value;if(cls)n.className=cls;card.append(n);return n;};
  add('div',a.source+' · '+a.date,'meta');add('h3',a.title);add('p',a.summary);add('strong','Relevância estratégica');add('p',a.relevance);
  const link=add('a','Acessar fonte original');link.setAttribute('href',a.url);link.target='_blank';link.rel='noopener noreferrer';
  el('cards').append(card);
 }
}
function load(raw){
 const data=JSON.parse(raw);
 if(!data||!Array.isArray(data.news)||!['sector','region','date','summary'].every(k=>typeof data[k]==='string'))throw Error('Formato de briefing inválido.');
 const accepted=data.news.filter(a=>a&&['title','source','date','summary','relevance','url'].every(k=>typeof a[k]==='string'&&a[k].trim())&&validURL(a.url));
 articles=accepted;
 for(const k of ['sector','region','date','summary'])el(k).textContent=str(data[k])||'—';
 el('count').textContent=String(articles.length);
 el('status').textContent=articles.length+' notícia(s) importada(s); '+(data.news.length-articles.length)+' descartada(s) por campos ou URL inválidos. A origem e a disponibilidade das URLs não são verificadas por este visualizador.';
 el('search').value='';render();
}
el('load').onclick=async()=>{try{const f=el('file').files[0];if(f&&f.size>2000000)throw Error('Arquivo acima de 2 MB.');load(f?await f.text():el('payload').value);}catch(e){el('status').textContent='Não foi possível importar: '+e.message;}};
el('search').addEventListener('input',render);
el('feedback').addEventListener('submit',e=>{e.preventDefault();const d=new FormData(e.currentTarget);const desc=str(d.get('description'));if(!desc)return;location.href='mailto:contato@primeperformancedigital.com.br?subject='+encodeURIComponent('[ARI NEWS V2] Feedback')+'&body='+encodeURIComponent(d.get('category')+'\n'+desc);});
render();

// This standalone page has no global language selector.
const feedbackSection = el('feedback').closest('section');
const languageButton = document.createElement('button');
languageButton.type = 'button';
languageButton.textContent = 'English';
feedbackSection.querySelector('h2').after(languageButton);
const feedbackCopy = [
  ['p', 'Found a problem or have a suggestion?'],
  ['summary', 'Send feedback'],
  ['label', 'Category'],
  ['option:first-child', 'Navigation'],
  ['option:last-child', 'Suggestion'],
  ['label:nth-of-type(2)', 'Description'],
  ['.feedback-consent', ' I authorize the use of this feedback for support and product improvement.'],
  ['form p', 'Do not include confidential data. Finish sending in your email app.'],
  ['button[type=submit]', 'Open email to send']
].map(([selector, english]) => {
  const element = feedbackSection.querySelector(selector);
  const node = selector === '.feedback-consent' ? element.lastChild : element.firstChild;
  return [node, node.nodeValue, english];
});
languageButton.addEventListener('click', () => {
  const english = feedbackSection.lang !== 'en';
  feedbackSection.lang = english ? 'en' : 'pt-BR';
  languageButton.textContent = english ? 'Português' : 'English';
  feedbackCopy.forEach(([node, pt, en]) => { node.nodeValue = english ? en : pt; });
});
