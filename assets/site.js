/* Writes the menu and the footer onto every page, so the menu is changed in ONE place: the list just below.
   A page inside a folder (like tales/) loads this file with data-base="../" so the links still work. */
(function(){
  var MENU = [
    ["inside.html",         "Inside"],
    ["pepperoni-roll.html", "Pepperoni Roll Museum"],
    ["go.html",             "Drive tour"],
    ["listen.html",         "Podcast"],
    ["stories.html",        "Stories"],
    ["about.html",          "About Us"],
    ["visit.html",          "Plan a visit", "cta"]
  ];
  var me = document.currentScript;
  var base = (me && me.dataset.base) || "";
  var here = location.pathname.split("/").pop() || "index.html";

  var top = document.createElement("header");
  top.className = "top";
  var w = document.createElement("div"); w.className = "wrap";
  var logo = document.createElement("a"); logo.className = "logo"; logo.href = base + "index.html"; logo.textContent = "Dark Holler";
  var nav = document.createElement("nav"); nav.className = "menu"; nav.setAttribute("aria-label", "Main");
  MENU.forEach(function(m){
    var a = document.createElement("a"); a.href = base + m[0]; a.textContent = m[1];
    if (here === m[0] && !base) a.setAttribute("aria-current", "page");
    if (m[2]) a.className = m[2];
    nav.append(a);
  });
  w.append(logo, nav); top.append(w);
  document.body.prepend(top);

  var prm = document.body.classList.contains("prm");
  var f = document.createElement("footer");
  f.innerHTML =
    '<div class="wrap"><div class="cols">' +
      (prm
        ? '<div><b>West Virginia Pepperoni Roll Museum</b>705 Main Street, Oak Hill, West Virginia<br>Come back hungry.</div>'
        : '<div><b>Dark Holler</b>705 Main Street, Oak Hill, West Virginia<br>There\'s always more to the story.</div>') +
      '<div><a href="' + base + 'shop.html">Gift shop</a><br>' +
           '<a href="' + base + 'play.html">Play Coal Country</a><br>' +
           '<a href="' + base + 'artists.html">The artists</a><br>' +
           '<a href="' + base + 'tell-us.html">Were you there? Tell us</a></div>' +
    '</div></div>';
  document.body.append(f);
})();
