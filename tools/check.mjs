// Run with Node 24. Use the pinned, unmodified upstream SearchBox.tsx.
import { readFileSync } from 'node:fs';
import { createHash } from 'node:crypto';
import { stripTypeScriptTypes } from 'node:module';
import { strict as assert } from 'node:assert';

const src = readFileSync(process.argv[2], 'utf8').replaceAll('\r\n','\n').trimEnd()+'\n';
assert.equal(createHash('sha256').update(src).digest('hex'),
  '7a3e79edd38d3ce5a191d54958aa9e564e83045b7fa40053e628d4f4c7b117d1');
const lines = (a,b) => src.split('\n').slice(a-1,b).join('\n');
// Keep the upstream logic intact. Replace React hooks, transport and location.
const code = [lines(13,47), lines(106,157), lines(171,248)].join('\n');
const create = new Function('client','useCallback','window','onSearch', stripTypeScriptTypes(`function init(){
  const maxResults=10, minSearchLength=2, enableAutocomplete=true;
  const searchPageUrl='/search', autocompleteDelay=300, searchTimeoutRef={current:null};
  let keyword='', searchResults=[], showing=true, showResults=false, busy=false;
  const setKeyword=x=>keyword=x, setSearchResults=x=>searchResults=x,
    setShowing=x=>showing=x, setShowResults=x=>showResults=x, setIsSearching=x=>busy=x;
  ${code}
  return {performSearch,handleInputChange,handleKeyDown,handleResultSelect,handleFocus,
    state:()=>({keyword,searchResults,showing,showResults,busy,href:window.location.href})};
}
`).concat("\nreturn init()"));
const fresh = (search,client={}) => create(client,fn=>fn,{location:{origin:'https://shop.example'}},search);
const sleep = ms => new Promise(resolve=>setTimeout(resolve,ms));
const report = (id, data) => console.log(id,JSON.stringify(data));
const calls=[];
let s=fresh(async q=>{calls.push(q);return Array.from({length:12},(_,id)=>({id,title:q+id}))});
for(const q of ['','v','va','vase','  ','☕']){
  calls.length=0;
  await s.performSearch(q);
  report('threshold',{q,calls,count:s.state().searchResults.length,visible:s.state().showResults});
}
calls.length=0;
for(const q of ['va','vas','vase'])s.handleInputChange(q);
await sleep(400);
report('debounce',calls);
s.handleKeyDown({key:'Escape'});
report('escape',[s.state().showing,s.state().showResults]);
for(const q of ['coffee cup','thermos -black','A&B','C++','কাপ','100%','cup#1','']){
  s=fresh(async()=>[]);
  s.handleInputChange(q);
  s.handleKeyDown({key:'Enter'});
  report('enter',{q,url:s.state().href,roundTrip:new URL(s.state().href).searchParams.get('keyword')===q});
}
for(const item of [{title:'Vase',url:'/vase'},{title:'A & B'}]){
  s=fresh(); s.handleResultSelect(item); report('select',s.state());
}
for(const reply of [{data:{products:{items:[]}}},{error:{message:'Offline'}},
  {data:{products:{items:[{productId:1,name:'Cup',price:{regular:{text:'$15'},special:{text:'$12'}}}]}}}]){
  s=fresh(null,{query:(_,args)=>({toPromise:async()=>{report('filters',args.filters);return reply}})});
  await s.performSearch('cup'); report('response',{reply,state:s.state()});
}
for(const current of ['cup','v']){
  let release;
  s=fresh(q=>q==='vase'?new Promise(resolve=>release=resolve):Promise.resolve([{title:'Cup'}]));
  s.handleInputChange('vase');
  await sleep(370);
  s.handleInputChange(current);
  await sleep(370);
  report('before delayed vase',s.state());
  release([{title:'Vase'}]);
  await sleep(0);
  report('after delayed vase',s.state());
}
