// eps-crm-outbox (06/12/2026, demande d'Anthony « fais-le demain ») : envoie depuis contact@elite-prestige-services.fr
// les mails déjà validés par Anthony et mis en file dans eps_crm_outbox (statut « à envoyer », send_after dépassé).
// Ne prend AUCUN destinataire ni texte en entrée : il ne peut envoyer que ce qui est dans la file. Appelé par pg_cron.
import postgres from "https://deno.land/x/postgresjs@v3.4.5/mod.js";
const sql = postgres(Deno.env.get("SUPABASE_DB_URL")!, { prepare: false, max: 1 });
const EPS_FROM = "contact@elite-prestige-services.fr", EPS_NAME = "Elite Prestige Services";
const json = (d: unknown, s = 200) => new Response(JSON.stringify(d), { status: s, headers: { "content-type": "application/json; charset=utf-8" } });
const enc = new TextEncoder();
const b64 = (s: string) => { const b = enc.encode(s); let x = ""; for (let i = 0; i < b.length; i += 0x8000) x += String.fromCharCode(...b.subarray(i, i + 0x8000)); return btoa(x); };
const b64Mime = (s: string) => (b64(s).match(/.{1,76}/g) || []).join("\r\n");
const b64url = (s: string) => b64(s).replace(/\+/g, "-").replace(/\//g, "_").replace(/=+$/, "");
const encHeader = (s: string) => "=?UTF-8?B?" + b64(s.replace(/[\r\n]/g, " ")) + "?=";
function cleanToken(v: string) { const t = v.trim(); const m = t.match(/1\/\/[A-Za-z0-9_\-]+/); return m ? m[0] : t.replace(/^["']|["']$/g, ""); }
async function gmailToken() {
  const a = (Deno.env.get("GMAIL_CLIENT_ID") || "").trim(), b = (Deno.env.get("GMAIL_CLIENT_SECRET") || "").trim(), c = cleanToken(Deno.env.get("GMAIL_REFRESH_TOKEN") || "");
  if (!a || !b || !c) throw new Error("Connexion Gmail non configurée");
  const r = await fetch("https://oauth2.googleapis.com/token", { method: "POST", headers: { "content-type": "application/x-www-form-urlencoded" }, body: new URLSearchParams({ client_id: a, client_secret: b, refresh_token: c, grant_type: "refresh_token" }) });
  const d = await r.json().catch(() => ({}));
  if (!r.ok || !d.access_token) throw new Error("Connexion Google refusée : " + (d.error_description || d.error || r.status));
  return d.access_token as string;
}
Deno.serve(async (req) => {
  if (req.method !== "POST") return json({ error: "POST" }, 405);
  // Verrouille les mails dus (un seul passage les prend).
  const due = await sql`update public.eps_crm_outbox set status = 'en cours' where id in (
      select id from public.eps_crm_outbox where status = 'à envoyer' and send_after <= now() order by send_after limit 20 for update skip locked)
    returning id, contact_id, to_email, subject, body`;
  if (!due.length) return json({ ok: true, sent: 0 });
  let tok: string;
  try { tok = await gmailToken(); } catch (e) {
    await sql`update public.eps_crm_outbox set status = 'à envoyer', last_error = ${String(e)} where id = any(${due.map((d) => d.id)}::uuid[])`;
    return json({ ok: false, error: String(e) });
  }
  let sent = 0;
  for (const m of due) {
    try {
      const mime = [`Date: ${new Date().toUTCString().replace("GMT", "+0000")}`, `From: ${EPS_NAME} <${EPS_FROM}>`, `Reply-To: ${EPS_FROM}`, `To: ${m.to_email}`, `Subject: ${encHeader(m.subject)}`,
        "MIME-Version: 1.0", "Content-Type: text/plain; charset=UTF-8", "Content-Transfer-Encoding: base64", "", b64Mime(m.body), ""].join("\r\n");
      const r = await fetch("https://gmail.googleapis.com/gmail/v1/users/me/messages/send", { method: "POST", headers: { authorization: `Bearer ${tok}`, "content-type": "application/json" }, body: JSON.stringify({ raw: b64url(mime) }) });
      const d = await r.json().catch(() => ({}));
      if (!r.ok || !d.id) throw new Error("Envoi refusé : " + (d?.error?.message || r.status));
      await sql`update public.eps_crm_outbox set status = 'envoyé', sent_at = now(), last_error = null where id = ${m.id}`;
      if (m.contact_id) {
        await sql`insert into public.eps_crm_activities(contact_id, kind, title, details, completed_at) values (${m.contact_id}, 'email', ${"Mail envoyé : " + m.subject}, ${String(m.body).slice(0, 4000)}, now())`;
        await sql`update public.eps_crm_contacts set partner_status = 'contacté' where id = ${m.contact_id} and contact_type = 'partenaire' and partner_status = 'à contacter'`;
      }
      sent++;
      await new Promise((ok) => setTimeout(ok, 4000));
    } catch (e) {
      await sql`update public.eps_crm_outbox set status = 'échec', last_error = ${e instanceof Error ? e.message : String(e)} where id = ${m.id}`;
    }
  }
  return json({ ok: true, sent });
});
