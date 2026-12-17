// EXP-003A: finite, exhaustive deterministic experiment; no LLM calls.
const N=8, SIZE=1<<N;
const parity=x=>{let p=0;while(x){p^=x&1;x>>=1}return p};
const tasks={full:{width:8,answer:x=>x},local:{width:3,answer:x=>(x>>5)&7},parity:{width:1,answer:parity}};
const modes=['none','prefix','task_aware','stale','shuffled','reference'];
function run(){
 const rows=[];
 for(const [task,t] of Object.entries(tasks))for(let b=0;b<=N;b++)for(const mode of modes){
  let correct=0,total=0;
  const bits=mode==='none'?0:mode==='reference'?N:mode==='prefix'?b:Math.min(b,t.width);
  for(let x=0;x<SIZE;x++){
   const expected=t.answer(x);
   const candidates=mode==='shuffled'?SIZE:1;
   for(let y=0;y<candidates;y++){
    let a;
    if(mode==='none')a=0;
    else if(mode==='reference')a=t.answer(x);
    else if(mode==='prefix')a=t.answer(x & ((1<<b)-1));
    else {const s=mode==='stale'?x^255:mode==='shuffled'?y:x;
     a=t.answer(s)&((1<<bits)-1);
    }
    correct+=Number(a===expected);total++;
   }
  }
  rows.push({task,budget_bits:b,mode,transmitted_bits:bits,correct,total,accuracy:correct/total,feasible:bits<=b});
 }
 return rows;
}
function tests(rows){
 const get=(task,b,mode)=>rows.find(r=>r.task===task&&r.budget_bits===b&&r.mode===mode);
 const check=(v,msg)=>{if(!v)throw Error(msg)};
 for(let b=0;b<=8;b++)check(get('full',b,'prefix').accuracy===2**(b-8),'full recovery bound');
 for(const [task,t] of Object.entries(tasks)){
  check(get(task,t.width,'task_aware').accuracy===1,'task sufficient');
  check(get(task,8,'shuffled').accuracy===2**(-t.width),'independent message');
  check(get(task,8,'reference').accuracy===1,'reference');
  check(get(task,0,'task_aware').accuracy===get(task,0,'none').accuracy,'zero budget');
 }
 check(get('local',3,'prefix').accuracy===.125,'local prefix');
 check(get('parity',1,'stale').accuracy===1,'even parity invariant under complement');
 check(get('local',3,'stale').accuracy===0,'stale negative');
 return 'all assertions passed';
}
const rows=run();console.error(tests(rows));console.log(JSON.stringify(rows,null,2));
