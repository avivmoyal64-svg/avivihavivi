// Contact form endpoint. The contact page is public (legal requirement), so it posts here
// instead of talking to the database directly; the database key never appears on public pages.
const SUPA_URL = "https://tttzzoohurwuruhqijrx.supabase.co";
const SUPA_KEY = process.env.SUPA_PUBLIC_KEY || "sb_publishable_mFCCHVqj-8jMKUkoqo3apQ_ij-ekiQ3";
const TOPICS = ["General", "Privacy request", "Copyright / takedown", "Bug report"];

export default async function handler(req, res) {
  if (req.method !== "POST") { res.setHeader("allow", "POST"); return res.status(405).json({ ok: false }); }
  let b = req.body;
  if (typeof b === "string") { try { b = JSON.parse(b); } catch { b = {}; } }
  b = b || {};
  if (b.h) return res.status(200).json({ ok: true });            // honeypot field filled: pretend it worked
  const message = String(b.message || "").trim().slice(0, 2000);
  const email = String(b.email || "").trim().slice(0, 200) || null;
  const topic = TOPICS.includes(b.topic) ? b.topic : "General";
  if (message.length < 2) return res.status(400).json({ ok: false, error: "Message is empty." });
  if (email && !/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(email)) return res.status(400).json({ ok: false, error: "That email doesn't look right." });
  const r = await fetch(SUPA_URL + "/rest/v1/contact_messages", {
    method: "POST",
    headers: { apikey: SUPA_KEY, authorization: "Bearer " + SUPA_KEY, "content-type": "application/json", prefer: "return=minimal" },
    body: JSON.stringify({ email, topic, message }),
  });
  if (!r.ok) return res.status(502).json({ ok: false, error: "Could not send. Please try again later." });
  return res.status(200).json({ ok: true });
}
