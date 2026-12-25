(function(){
  var root=document.documentElement;
  var toc=document.getElementById('toc');
  var mobile=matchMedia('(max-width:850px)');
  var requested=window.thRequestedLanguage||'zh';
  function setLang(lang){
    if(lang!=='zh'&&lang!=='en')lang='zh';
    root.lang=lang==='zh'?'zh-Hans':'en';
    try{localStorage.setItem('transferhub_lang',lang)}catch(e){}
    document.querySelectorAll('.langs a').forEach(function(a){
      a.setAttribute('aria-current',a.dataset.lang===lang?'page':'false');
    });
    var title=document.querySelector('h1 .i18n-'+lang);
    if(title)document.title='TransferHub · '+title.textContent+' | VisualBuild';
  }
  function responsive(){toc.open=!mobile.matches;}
  setLang(requested);
  responsive();
  if(mobile.addEventListener)mobile.addEventListener('change',responsive);
  else if(mobile.addListener)mobile.addListener(responsive);
  document.querySelectorAll('.langs a').forEach(function(a){
    a.addEventListener('click',function(e){
      e.preventDefault();
      var lang=a.dataset.lang;
      try{localStorage.setItem('transferhub_lang',lang)}catch(x){}
      location.href='?lang='+lang+location.hash;
    });
  });
  document.querySelectorAll('.sidebar nav a').forEach(function(a){
    a.addEventListener('click',function(){if(mobile.matches)toc.open=false;});
  });
  if('IntersectionObserver'in window){
    var io=new IntersectionObserver(function(entries){
      entries.forEach(function(entry){
        if(entry.isIntersecting){
          document.querySelectorAll('.sidebar nav a').forEach(function(a){
            a.classList.toggle('active',a.hash==='#'+entry.target.id);
          });
        }
      });
    },{rootMargin:'-15% 0px -72% 0px'});
    document.querySelectorAll('main section').forEach(function(s){io.observe(s);});
  }
  document.querySelectorAll('.faq-search').forEach(function(input){
    input.addEventListener('input',function(){
      var q=input.value.trim().toLowerCase(),n=0,box=input.parentElement;
      box.querySelectorAll('.faq details').forEach(function(d){
        var hit=!q||d.textContent.toLowerCase().indexOf(q)>=0;
        d.hidden=!hit;
        if(hit)n++;
        if(q&&hit)d.open=true;
      });
      var empty=box.querySelector('.faq-empty');
      if(empty)empty.hidden=n!==0;
    });
  });
})();
