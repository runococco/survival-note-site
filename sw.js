// サバイバルノート service worker
// ページ本体は毎回ネットから最新を取り（オフライン時だけキャッシュ）、
// 名前にハッシュが付いた画像 img/xxxxxxxxxxxx.webp は中身が変わらないのでキャッシュから即表示する。
// 画像の通信が一瞬失敗しても出なくならないよう、失敗時は少し待って最大2回取り直す。
// 画像は ?r=1 などの付いた再試行URLでも、?なしのURLでキャッシュする。
var C="sn-v1";
self.addEventListener("install",function(){self.skipWaiting()});
self.addEventListener("activate",function(e){e.waitUntil(caches.keys().then(function(ks){return Promise.all(ks.filter(function(k){return k!=C}).map(function(k){return caches.delete(k)}))}).then(function(){return self.clients.claim()}))});
function put(req,res){if(res&&res.ok&&res.type=="basic"){var c=res.clone();caches.open(C).then(function(x){return x.put(req,c)}).catch(function(){})}return res}
function wait(ms){return new Promise(function(ok){setTimeout(ok,ms)})}
function bad(res){return !res||res.status>=500||res.status==408||res.status==429}
function fetchImg(u,n){return fetch(u,{cache:n?"reload":"default"}).then(function(res){if(n<2&&bad(res))return wait(600*(n+1)).then(function(){return fetchImg(u,n+1)});return res},function(err){if(n<2)return wait(600*(n+1)).then(function(){return fetchImg(u,n+1)});throw err})}
self.addEventListener("fetch",function(e){var r=e.request;if(r.method!="GET")return;var u=new URL(r.url);if(u.origin!=location.origin)return;
if(r.mode=="navigate"){e.respondWith(fetch(r).then(function(res){return put(r,res)}).catch(function(){return caches.match(r,{ignoreSearch:true}).then(function(m){return m||caches.match("./")})}));return}
if(!/\/img\//.test(u.pathname))return;
var k=u.origin+u.pathname;
if(/\/img\/[0-9a-f]{12}\.webp$/.test(u.pathname)){e.respondWith(caches.match(k).then(function(m){return m||fetchImg(k,0).then(function(res){return put(k,res)})}));return}
e.respondWith(caches.match(k).then(function(m){var f=fetchImg(k,0).then(function(res){return put(k,res)});if(m){f.catch(function(){});return m}return f}))
});
