// Private-site gate: everything except the legal pages needs the shared password.
// The password is NOT in the code: set SITE_PASSWORD in Vercel -> Settings -> Environment Variables.
export const config = {
  matcher: ["/((?!terms\\.html|privacy\\.html|copyright\\.html|contact\\.html|api/contact|legal\\.css|gate-bg\\.jpg|favicon\\.ico|manifest\\.webmanifest|icon-192\\.png|icon-512\\.png|apple-touch-icon\\.png|sw\\.js).*)"],
};

const enc = new TextEncoder();
const hex = (buf) => [...new Uint8Array(buf)].map((b) => b.toString(16).padStart(2, "0")).join("");
async function token(pw) {
  const key = await crypto.subtle.importKey("raw", enc.encode(pw), { name: "HMAC", hash: "SHA-256" }, false, ["sign"]);
  return hex(await crypto.subtle.sign("HMAC", key, enc.encode("ufc-roster-private-gate-v1")));
}
const same = (a, b) => { if (a.length !== b.length) return false; let d = 0; for (let i = 0; i < a.length; i++) d |= a.charCodeAt(i) ^ b.charCodeAt(i); return d === 0; };
const page = (msg, status = 200) =>
  new Response(
    `<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex,nofollow"><title>Private</title>
<link href="https://fonts.googleapis.com/css2?family=Cinzel:wght@700;800&display=swap" rel="stylesheet"><style>*{box-sizing:border-box}html,body{height:100%}
body{margin:0;background:#09080b;color:#f7f1e5;font-family:system-ui,-apple-system,Segoe UI,Roboto,sans-serif;overflow:hidden}
.bg{position:fixed;inset:0;background:url(/gate-bg.jpg) center 30%/cover no-repeat;animation:z 24s ease-out both}@keyframes z{from{transform:scale(1.09)}to{transform:none}}
.bg:after{content:"";position:absolute;inset:0;background:linear-gradient(90deg,rgba(9,8,11,.1) 0%,rgba(9,8,11,.35) 45%,rgba(9,8,11,.95) 100%),linear-gradient(180deg,rgba(9,8,11,.35),rgba(9,8,11,.6))}
.wrap{position:relative;height:100%;display:flex;align-items:center;justify-content:flex-end;padding:0 6vw}
form{--c:18px;position:relative;isolation:isolate;width:min(380px,90vw);padding:34px 28px 24px;text-align:center;background:linear-gradient(155deg,#fff2cc,rgba(233,200,125,.3) 26%,rgba(233,200,125,.16) 70%,#e9c87d);animation:u 1s cubic-bezier(.16,1,.3,1) both}@keyframes u{from{opacity:0;transform:translateY(40px)}to{opacity:1;transform:none}}
form,form:before{clip-path:polygon(var(--c) 0,calc(100% - var(--c)) 0,100% var(--c),100% calc(100% - var(--c)),calc(100% - var(--c)) 100%,var(--c) 100%,0 calc(100% - var(--c)),0 var(--c))}
form:before{content:"";--c:17.4px;position:absolute;inset:1px;z-index:-1;background:radial-gradient(120% 220px at 50% 0,rgba(233,200,125,.2),transparent 70%),#131016}
h1{font:800 25px/1.15 Cinzel,"Times New Roman",serif;margin:0 0 8px;letter-spacing:.05em;text-transform:uppercase;color:#e9c87d;background:linear-gradient(180deg,#fff2cc 6%,#e9c87d 46%,#946829 64%,#fff2cc 96%);-webkit-background-clip:text;background-clip:text;-webkit-text-fill-color:transparent}p{margin:0 0 18px;font-size:14px;color:#c9beab}
input{width:100%;padding:14px;border-radius:0;border:1px solid #6e5b3b;background:#0d0b10;color:#fff;font-size:16px;margin-bottom:12px;outline:0;transition:border-color .2s,box-shadow .2s}input:focus{border-color:#e9c87d;box-shadow:0 0 0 4px rgba(233,200,125,.15)}
button{width:100%;padding:14px;border:0;background:linear-gradient(100deg,#946829,#e9c87d 26%,#fff2cc 46%,#e9c87d 62%,#946829 84%,#e9c87d);color:#1c1304;font-size:16px;font-weight:800;letter-spacing:.06em;cursor:pointer;clip-path:polygon(9px 0,calc(100% - 9px) 0,100% 9px,100% calc(100% - 9px),calc(100% - 9px) 100%,9px 100%,0 calc(100% - 9px),0 9px)}
button:hover{filter:brightness(1.1)}button:active{transform:scale(.98)}.e{color:#ff9a90;font-size:14px;margin-bottom:12px}a{color:#e9c87d;font-size:12px}
.cr{position:fixed;left:10px;bottom:6px;font-size:10px;color:#ffffffaa;text-shadow:0 1px 3px #000}
@media(max-width:700px){.bg{bottom:auto;height:62vh;background-position:center 20%}.bg:after{background:linear-gradient(180deg,rgba(9,8,11,.15) 40%,#09080b 100%)}
.wrap{align-items:flex-end;justify-content:center;padding:0 0 5vh}}@media(prefers-reduced-motion:reduce){*{animation:none!important}}</style></head><body><div class="bg"></div><div class="wrap">
<form method="POST" action="/__login"><h1>Private site</h1><p>Enter the password to continue.</p>${msg ? `<div class="e">${msg}</div>` : ""}
<input type="password" name="pw" placeholder="Password" autocomplete="current-password" autofocus required><button>Enter</button>
<p style="margin-top:14px">Don't have the password? Ask Aviv</p>
<p style="margin-top:6px"><a href="/terms.html">Terms</a> · <a href="/privacy.html">Privacy</a> · <a href="/copyright.html">Copyright</a> · <a href="/contact.html">Contact</a></p></form></div>
<div class="cr"><a href="/copyright.html" style="color:#ffffffaa;font-size:10px">Photo: U.S. Army, public domain</a></div></body></html>`,
    { status, headers: { "content-type": "text/html; charset=utf-8", "cache-control": "no-store", "x-robots-tag": "noindex, nofollow" } }
  );

export default async function middleware(request) {
  const pw = process.env.SITE_PASSWORD;
  if (!pw) return page("Site password is not set yet.", 503); // fail closed
  const url = new URL(request.url);
  const want = await token(pw);

  if (url.pathname === "/__login" && request.method === "POST") {
    let given = "";
    try { given = String((await request.formData()).get("pw") || ""); } catch {}
    if (given && same(await token(given), want)) {
      return new Response(null, {
        status: 303,
        headers: { location: "/", "set-cookie": `gate=${want}; Path=/; Max-Age=2592000; HttpOnly; Secure; SameSite=Lax`, "cache-control": "no-store" },
      });
    }
    await new Promise((r) => setTimeout(r, 1500)); // slows down password guessing
    return page("Wrong password.", 401);
  }

  const m = (request.headers.get("cookie") || "").match(/(?:^|;\s*)gate=([0-9a-f]+)/);
  if (m && same(m[1], want)) return new Response(null, { headers: { "x-middleware-next": "1" } });
  return page("");
}
