/* Every story on the site, in one list. The library, the room lists and the front page all read from here.

   TO ADD A STORY: copy one line, change the words, and save.
     file    the page's file name. Scan pages sit at the top level (ghost.html). Tales go in the tales folder (tales/my-tale.html).
     room    homestead, woods, tnt, camp, cemetery, mine, or "" for a tale with no room
     label   only when room is "": the small heading on the card. Left out, the card says "A tale".
     kinds   what it is ABOUT. Any of: monsters, ghosts, folklore, coal, crime, places
     badge   what KIND of telling it is. One of: true, legend, tale, belief. Shows as a small tag on the card.
     live    true once the page's file is in the site. Until then the link opens the private preview.
     preview the private preview link (only its owner can open it)
*/
window.ROOMS = [
  {id:"homestead", name:"The Old Homestead"},
  {id:"woods",     name:"The Woods"},
  {id:"tnt",       name:"The TNT Area"},
  {id:"camp",      name:"The Coal-Camp House"},
  {id:"cemetery",  name:"The Cemetery & Still"},
  {id:"mine",      name:"The Coal Mine"}
];
window.KINDS = [
  {id:"monsters", name:"Monsters"},
  {id:"ghosts",   name:"Ghosts"},
  {id:"folklore", name:"Folklore"},
  {id:"coal",     name:"Coal"},
  {id:"crime",    name:"Crime & mystery"},
  {id:"places",   name:"Places"}
];
window.BADGES = {"true":"True", legend:"Legend", tale:"Folk tale", belief:"Old belief"};
(function(){
var P = "https://claude.ai/artifact/";
window.STORIES = [
  // No room: the building and the town
  {file:"hank.html",     title:"The Last Ride", hook:"He made it as far as Oak Hill.", room:"", label:"Oak Hill", kinds:["places"], badge:"true", live:true},
  {file:"skyline.html",  title:"Hank's Last Stop", hook:"The Cadillac pulled in here before dawn.", room:"", label:"Hilltop", kinds:["places"], badge:"true", live:true},
  {file:"mount-hope.html",   title:"The Town That Burned in a Morning", hook:"By noon there were chimneys and not much else.", room:"", label:"Mount Hope", kinds:["places"], badge:"true", live:true},
  {file:"hatfields.html", title:"The Hatfields and McCoys", hook:"It started before the hog. It ended with a hanging.", room:"", label:"Tug Valley", kinds:["crime","places"], badge:"true", live:true},
  {file:"buffalo-creek.html", title:"Buffalo Creek", hook:"The company called it an act of God.", room:"", label:"Logan County", kinds:["coal","places"], badge:"true", live:true},
  {file:"booger-hole.html", title:"Booger Hole", hook:"People went in. Not all of them came out.", room:"", label:"Clay County", kinds:["crime"], badge:"true", live:true},
  {file:"mamie-thurman.html", title:"Mamie Thurman", hook:"Logan has been arguing about who did it for more than ninety years.", room:"", label:"Logan", kinds:["crime","ghosts"], badge:"true", live:true},
  {file:"peddler.html", title:"The Murdered Peddler", hook:"West Virginia's most common ghost carries a pack on his back.", room:"", label:"All over the state", kinds:["ghosts","folklore"], badge:"legend", live:true},
  {file:"fayetteville.html", title:"Two Houses on Maple Avenue", hook:"Everybody says they're haunted. We're still collecting the stories.", room:"", label:"Fayetteville", kinds:["ghosts","places"], badge:"legend", live:true},
  {file:"bridge.html",       title:"The Bridge", hook:"One day a year, people jump off it on purpose.", room:"", label:"New River Gorge", kinds:["places"], badge:"true", live:true},
  {file:"glen-ferris.html",  title:"The Colonel of Glen Ferris", hook:"He has a long beard, and they only ever see the top half of him.", room:"", label:"Glen Ferris", kinds:["ghosts","places"], badge:"legend", live:true},
  {file:"mystery-hole.html", title:"The Mystery Hole", hook:"Gravity's been acting strange here since 1973.", room:"", label:"Ansted", kinds:["places"], badge:"true", live:true},
  {file:"beckley-mine.html", title:"Into the Mine at Beckley", hook:"The men who take you in used to work down there.", room:"", label:"Beckley", kinds:["coal","places"], badge:"true", live:true},
  {file:"pence-springs.html", title:"The Hotel That Became a Prison", hook:"In 1947 the guests stopped checking out.", room:"", label:"Pence Springs", kinds:["ghosts","places"], badge:"true", live:true},
  {file:"moundsville.html",   title:"The West Virginia State Penitentiary", hook:"A court called the cells cruel. It took nine more years to empty them.", room:"", label:"Moundsville", kinds:["ghosts","places"], badge:"true", live:true},
  {file:"lewisburg.html",     title:"The Inn and the Battlefield", hook:"Ask for Room 208. Or don't.", room:"", label:"Lewisburg", kinds:["ghosts","places"], badge:"true", live:true},
  // The Old Homestead
  {file:"ghost.html",    title:"The Greenbrier Ghost", hook:"A murder, a mother, and a ghost who named the killer.", room:"homestead", kinds:["ghosts","crime"], badge:"true", pick:true, live:true, preview:P+"V4QnJvFCBJKxFoo2UJvbnF"},
  {file:"granny.html",   title:"Granny Women & Witch Lore", hook:"Four grannies by name, what they were paid, and who got called a witch.", room:"homestead", kinds:["folklore"], badge:"belief", live:true, preview:P+"WTPgnh3J3eYHTQQAiDhNUj"},
  {file:"jack.html",     title:"Jack Tales & Tailypo", hook:"Tailypo, told in four parts. And who Jack was.", room:"homestead", kinds:["folklore"], badge:"tale", live:true, preview:P+"KUATazMZvNgfLiS9pQJ5SK"},
  {file:"omens.html",    title:"Death Omens", hook:"Fifty warnings. Count the ones that have happened to you.", room:"homestead", kinds:["folklore"], badge:"belief", live:true, preview:P+"8W7m4ouvMKfKJemf5nRqE1"},
  // The Woods
  {file:"flatwoods.html",     title:"The Flatwoods Monster", hook:"They walked up that hill. They ran back down.", room:"woods", kinds:["monsters"], badge:"legend", live:true, preview:P+"J6B8mdf5ftDAy3YdRDbecu"},
  {file:"grafton.html",       title:"The Grafton Monster", hook:"The town tried to forget it. It didn't take.", room:"woods", kinds:["monsters"], badge:"legend", live:true, preview:P+"Vzr39HUx7TWWJcqP9qLkTB"},
  {file:"white-things.html",  title:"The White Things & Sheepsquatch", hook:"Something white has been seen in these woods for a hundred years.", room:"woods", kinds:["monsters"], badge:"legend", live:true, preview:P+"P2wQEfFjvidqX7iqRurT5J"},
  {file:"vegetable-man.html", title:"Vegetable Man", hook:"It said it meant no harm. Then it took his blood.", room:"woods", kinds:["monsters"], badge:"legend", live:true, preview:P+"WKKSnxbSSks5wuNkerSJJd"},
  {file:"ogua.html",          title:"The Ogua", hook:"The river monster that is older than West Virginia.", room:"woods", kinds:["monsters"], badge:"legend", live:true, preview:P+"7GTd6zN1ff2WigCoD7G4vr"},
  {file:"bat-boy.html",       title:"Bat Boy", hook:"Two feet tall, nineteen pounds, and on the front page.", room:"woods", kinds:["monsters"], badge:"legend", live:true, preview:P+"Fs6o8s2zx4KNDoK7VtigT9"},
  {file:"bigfoot.html",       title:"Bigfoot in West Virginia", hook:"What most West Virginia reports agree on.", room:"woods", kinds:["monsters"], badge:"legend", live:true, preview:P+"43JWuw6RV25Jj3UvW4KxiU"},
  {file:"asylum.html",        title:"The Lunatic Asylum", hook:"The log book runs to 125 reasons. See how many are yours.", room:"woods", kinds:["ghosts","places"], badge:"true", live:true, preview:P+"Gs7fjewheAJEdtmuq8Ejvf"},
  {file:"sodder.html",        title:"The Sodder Children", hook:"The Sodders never stopped looking.", room:"woods", kinds:["crime"], badge:"true", live:true, preview:P+"Y4u4uHt2YJoVPkqd7gjFEN"},
  {file:"mad-butcher.html", title:"The Mad Butcher of Fayette County", hook:"Seven men went missing. Nobody was ever charged.", room:"woods", kinds:["crime"], badge:"true", live:true},
  {file:"gorge.html",         title:"Hell with a River Through It", hook:"The gorge kept more than these.", room:"woods", kinds:["coal","places"], badge:"true", live:true, preview:P+"7swwDpR4TKfn5vwPA8Jhy5"},
  {file:"thurmond.html",      title:"Thurmond", hook:"The Captain banned sin. Sin moved across the river.", room:"woods", kinds:["places"], badge:"true", live:true},
  {file:"kaymoor.html",       title:"Kaymoor", hook:"821 steps down. The same 821 back up.", room:"woods", kinds:["coal","places"], badge:"true", live:true},
  {file:"nuttallburg.html",   title:"Henry Ford's Coal Town", hook:"Henry Ford could buy a coal town. He couldn't buy the railroad.", room:"woods", kinds:["coal","places"], badge:"true", live:true},
  {file:"shawnee.html",       title:"Lake Shawnee", hook:"That ground isn't done talking.", room:"woods", kinds:["ghosts","places"], badge:"legend", live:true, preview:P+"AnDnMRtj5z7pViu9HR2qjr"},
  // The TNT Area
  {file:"mothman.html",   title:"Mothman and the Silver Bridge", hook:"He's still got more to tell you.", room:"tnt", kinds:["monsters","places"], badge:"legend", pick:true, live:true, preview:P+"NmEUSSDiTqDr5h4Jz2Ly3U"},
  {file:"mib.html",       title:"Men in Black & Indrid Cold", hook:"This card will not self-destruct. Probably.", room:"tnt", kinds:["monsters"], badge:"legend", live:true, preview:P+"2NdzW9DHXmuBSSEMUfqykb"},
  {file:"barker.html",    title:"Gray Barker", hook:"Open the other drawers.", room:"tnt", kinds:["monsters"], badge:"true", live:true, preview:P+"SgtbMALkUhVgRmyAuiP8tC"},
  {file:"calls.html",     title:"The Calls", hook:"Stay on the line.", room:"tnt", kinds:["monsters"], badge:"legend", live:true, preview:P+"M9JcijugnsZDV6SsVLFjPT"},
  {file:"cornstalk.html", title:"The Curse of Cornstalk", hook:"The history behind the curse.", room:"tnt", kinds:["folklore"], badge:"legend", live:true, preview:P+"Dy6QhM7uqydw8sxDoeLfcF"},
  // The Coal-Camp House
  {file:"scrip.html",       title:"Paid in Scrip", hook:"Put it on your account.", room:"camp", kinds:["coal"], badge:"true", live:true, preview:P+"8Ta6MnvuaWJQrCPqWRbmbX"},
  {file:"brooklyn.html",    title:"What's in a Name?", hook:"Next stop, the rest of the story.", room:"camp", kinds:["coal"], badge:"true", live:true, preview:P+"FSchK1TLJoEyZMnGeGgNhM"},
  {file:"minewars.html",    title:"The Mine Wars and Blair Mountain", hook:"The fight isn't over.", room:"camp", kinds:["coal"], badge:"true", live:true, preview:P+"NYNRiBv67rTJ3LN6fkBhQS"},
  {file:"trapperboys.html", title:"Trapper Boys", hook:"He left his initials on the door.", room:"camp", kinds:["coal"], badge:"true", live:true, preview:P+"4KrKECooqku47mb6XjrrUN"},
  {file:"whipple.html",     title:"The Whipple Company Store", hook:"There's more in the basement.", room:"camp", kinds:["coal","places"], badge:"true", live:true, preview:P+"Lsqb9GgdjmyPe4ryJc1QfS"},
  {file:"hawksnest.html",   title:"Hawks Nest", hook:"The dust hasn't settled.", room:"camp", kinds:["coal","places"], badge:"true", live:true, preview:P+"S4LBv6He5qRTyTKqpQfHUF"},
  // The Cemetery & Still
  {file:"moonshine.html", title:"Moonshine", hook:"There's another jug where that came from.", room:"cemetery", kinds:["folklore"], badge:"true", live:true, preview:P+"EBQvR6Ma54Hmf8SKXwBWzA"},
  {file:"headless.html",  title:"The Headless Man", hook:"Don't look behind you.", room:"cemetery", kinds:["ghosts","folklore"], badge:"legend", live:true, preview:P+"BCuthAFbEJokpdZSUNAqxg"},
  {file:"cemetery.html",  title:"The Family Cemetery", hook:"They've got more to say.", room:"cemetery", kinds:["folklore"], badge:"true", live:true, preview:P+"SQweUA2FmaLZq8mxt3ZNKF"},
  {file:"buried-alive.html", title:"Buried Alive?", hook:"If you wake up in your coffin, pull the cord.", room:"cemetery", kinds:["folklore"], badge:"true", live:true},
  // The Coal Mine
  {file:"mine-shaft.html",           title:"The Hole on 612", hook:"The mine closed in 1957. In 2024 it opened back up.", room:"mine", kinds:["coal","places"], badge:"true", live:true},
  {file:"layland.html",       title:"Waiting at the Mouth of the Mine", hook:"They left more notes.", room:"mine", kinds:["coal","places"], badge:"true", pick:true, live:true, preview:P+"WAVHwmqaYKPYBDrMSWirC2"},
  {file:"tommyknockers.html", title:"Something Else Is Down Here", hook:"The ones who knock, and the ones who stayed.", room:"mine", kinds:["ghosts","coal","folklore"], badge:"legend", live:true, preview:P+"LZPk91ATSLRux67Tygg4XN"},
  {file:"monongah.html",      title:"The Hill of Coal", hook:"The rest of Catterina's story.", room:"mine", kinds:["coal","places"], badge:"true", live:true, preview:P+"7DAeDJ1Z2crq9pF3RV6GJQ"},
  {file:"fire.html",          title:"The Fire Under the Town", hook:"It's still burning.", room:"mine", kinds:["coal"], badge:"true", live:true, preview:P+"2kDE78T96vTgT8RzrEY5cB"},
  {file:"sago.html",          title:"Sago and Upper Big Branch", hook:"Two mines. Forty-one men. Both in our lifetime.", room:"mine", kinds:["coal","places"], badge:"true", live:true},
  {file:"black-lung.html",    title:"Black Lung", hook:"Explosions make the news. This kills more.", room:"mine", kinds:["coal"], badge:"true", live:true},

  // Tales with no scan card go below this line, newest first. Example:
  // {file:"tales/my-tale.html", title:"The Name of the Tale", hook:"One line that makes you want to read it.", room:"", kinds:["tales"], live:true},
  {file:"tales/under-the-hearth.html", title:"Under the Hearth", hook:"What old houses hide in their walls.", room:"", label:"Folk magic", kinds:["folklore"], badge:"belief", live:true},
  {file:"tales/healing-with-words.html", title:"Healing With Words", hook:"Some cures were nothing but a verse.", room:"", label:"Folk magic", kinds:["folklore"], badge:"belief", live:true},
  {file:"tales/the-evil-eye.html", title:"The Evil Eye", hook:"Be careful who admires your baby.", room:"", label:"Folk magic", kinds:["folklore"], badge:"belief", live:true},
];
})();

/* Builds one story card. base is "" at the top level and "../" inside the tales folder. */
window.storyCard = function(s, base){
  var room = window.ROOMS.filter(function(r){return r.id===s.room})[0];
  var a = document.createElement("a");
  a.className = "card";
  a.href = s.live ? (base||"") + s.file : s.preview;
  if (s.room) a.style.setProperty("--rc", "var(--" + s.room + ")");
  var rm = document.createElement("span"); rm.className = "rm"; rm.textContent = room ? room.name : (s.label || "A tale"); a.append(rm);
  var h = document.createElement("h3"); h.textContent = s.title; a.append(h);
  var p = document.createElement("p"); p.textContent = s.hook; a.append(p);
  if (s.badge && window.BADGES[s.badge]){ var bd = document.createElement("span"); bd.className = "chip badge b-" + s.badge; bd.textContent = window.BADGES[s.badge]; a.append(bd); }
  if (!s.live){ var c = document.createElement("span"); c.className = "chip"; c.textContent = "Preview · not moved in yet"; a.append(c); }
  return a;
};
