(function(){
  function norm(s){return (s||'').toLowerCase();}
  document.querySelectorAll('input[data-filter]').forEach(function(inp){
    var apply=function(){
      var q=norm(inp.value).split(/\s+/).filter(Boolean);
      var only=document.querySelector('input[data-only="'+inp.getAttribute('data-filter')+'"]');
      var flag=only&&only.checked;
      var shown=0;
      document.querySelectorAll(inp.getAttribute('data-filter')+' tbody tr').forEach(function(tr){
        var t=norm(tr.textContent);
        var ok=q.every(function(w){return t.indexOf(w)>=0;});
        if(ok&&flag){ok=tr.getAttribute('data-flag')==='1';}
        tr.style.display=ok?'':'none';
        if(ok){shown++;}
      });
      var c=document.querySelector('[data-count="'+inp.getAttribute('data-filter')+'"]');
      if(c){c.textContent=shown+' shown';}
    };
    inp.addEventListener('input',apply);
    var only=document.querySelector('input[data-only="'+inp.getAttribute('data-filter')+'"]');
    if(only){only.addEventListener('change',apply);}
    apply();
  });
  document.querySelectorAll('th[data-sort]').forEach(function(th){
    th.addEventListener('click',function(){
      var table=th.closest('table'),tbody=table.tBodies[0];
      var idx=Array.prototype.indexOf.call(th.parentNode.children,th);
      var dir=th.getAttribute('data-dir')==='asc'?'desc':'asc';
      th.setAttribute('data-dir',dir);
      var num=th.getAttribute('data-sort')==='num';
      var rows=Array.prototype.slice.call(tbody.rows);
      rows.sort(function(a,b){
        var x=a.cells[idx].textContent.trim(),y=b.cells[idx].textContent.trim();
        var r=num?(parseFloat(x)||0)-(parseFloat(y)||0):x.localeCompare(y,undefined,{sensitivity:'base'});
        return dir==='asc'?r:-r;
      });
      rows.forEach(function(r){tbody.appendChild(r);});
    });
  });
  var box=document.getElementById('wa-results');
  if(box&&window.WA_INDEX){
    var params=new URLSearchParams(location.search);
    var q=(params.get('q')||'').trim();
    var input=document.getElementById('wa-q');
    if(input){input.value=q;}
    var info=document.getElementById('wa-info');
    if(!q){info.textContent='Type one or more words. Every word must appear in the page.';return;}
    var words=norm(q).split(/\s+/).filter(Boolean);
    var hits=[];
    window.WA_INDEX.forEach(function(p){
      var title=norm(p.t),text=norm(p.x),score=0;
      for(var i=0;i<words.length;i++){
        var w=words[i],inTitle=title.indexOf(w)>=0,pos=text.indexOf(w);
        if(!inTitle&&pos<0){return;}
        score+=(inTitle?50:0);
        var n=0,at=pos;
        while(at>=0&&n<20){n++;at=text.indexOf(w,at+w.length);}
        score+=n;
      }
      hits.push({p:p,score:score,pos:text.indexOf(words[0])});
    });
    hits.sort(function(a,b){return b.score-a.score;});
    info.textContent=hits.length+' page'+(hits.length===1?'':'s')+' match "'+q+'"'+(hits.length>150?' (showing the first 150)':'');
    hits.slice(0,150).forEach(function(h){
      var div=document.createElement('div');div.className='wa-result';
      var a=document.createElement('a');a.href=h.p.u;a.textContent=h.p.t;div.appendChild(a);
      var para=document.createElement('p');
      var start=Math.max(0,(h.pos<0?0:h.pos)-90),snip=h.p.x.substr(start,260);
      var lower=norm(snip),i=0;
      while(i<snip.length){
        var best=-1,len=0;
        words.forEach(function(w){var k=lower.indexOf(w,i);if(k>=0&&(best<0||k<best)){best=k;len=w.length;}});
        if(best<0){para.appendChild(document.createTextNode(snip.substr(i)));break;}
        para.appendChild(document.createTextNode(snip.substring(i,best)));
        var m=document.createElement('mark');m.textContent=snip.substr(best,len);para.appendChild(m);
        i=best+len;
      }
      div.appendChild(para);box.appendChild(div);
    });
  }
})();
