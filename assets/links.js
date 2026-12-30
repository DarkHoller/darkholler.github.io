/* For scan pages. A link to a story whose page has not been moved into the site yet
   is pointed at its private preview instead, so nothing leads to a missing page.
   Once every story in assets/stories.js says live:true, this file does nothing. */
(function(){
  if (!window.STORIES) return;
  var byFile = {};
  window.STORIES.forEach(function(s){ byFile[s.file] = s; });
  document.querySelectorAll("a[href]").forEach(function(a){
    var s = byFile[a.getAttribute("href")];
    if (s && !s.live && s.preview) a.href = s.preview;
  });
})();
