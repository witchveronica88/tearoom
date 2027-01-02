/* 차 노트 소장(★) 저장소. GET /stars 는 누구나 읽고, POST /stars 는 비밀번호(X-Pass)가 맞을 때만 바꾼다.
   저장 모양: { "차id": true|false } — 앱에서 누른 표시가 teas.json의 status보다 앞선다
   GET /photo/이름 은 비밀번호가 맞을 때만 나만 보는 사진(KV의 photo:이름, webp)을 준다. 공개할 수 없는 사진이라 저장소에는 두지 않는다 */
const CORS = {
  "Access-Control-Allow-Origin": "*",
  "Access-Control-Allow-Methods": "GET, POST, OPTIONS",
  "Access-Control-Allow-Headers": "content-type, x-pass",
  "Access-Control-Max-Age": "86400",
};
function json(body, status) {
  return new Response(JSON.stringify(body), {
    status: status || 200,
    headers: { ...CORS, "content-type": "application/json; charset=utf-8", "cache-control": "no-store" },
  });
}
async function readStars(env) {
  try { return JSON.parse((await env.STARS.get("stars")) || "{}"); } catch (e) { return {}; }
}
function allowed(request, env) { return Boolean(env.PASS) && request.headers.get("x-pass") === env.PASS; }
async function photo(request, env, name) {
  if (request.method !== "GET") return json({ error: "method" }, 405);
  if (!allowed(request, env)) return json({ error: "pass" }, 401);
  const file = await env.STARS.get("photo:" + name, "arrayBuffer");
  if (!file) return json({ error: "not found" }, 404);
  return new Response(file, { headers: { ...CORS, "content-type": "image/webp", "cache-control": "private, max-age=2592000", "vary": "x-pass" } });
}
export default {
  async fetch(request, env) {
    const url = new URL(request.url);
    if (request.method === "OPTIONS") return new Response(null, { status: 204, headers: CORS });
    const shot = url.pathname.match(/^\/photo\/([a-z0-9-]{1,40})$/);
    if (shot) return photo(request, env, shot[1]);
    if (url.pathname !== "/stars") return json({ error: "not found" }, 404);
    if (request.method === "GET") return json(await readStars(env));
    if (request.method === "POST") {
      if (!allowed(request, env)) return json({ error: "pass" }, 401);
      let body;
      try { body = await request.json(); } catch (e) { return json({ error: "body" }, 400); }
      const id = String(body && body.id);
      if (!/^\d{1,6}$/.test(id) || typeof body.on !== "boolean") return json({ error: "body" }, 400);
      const stars = await readStars(env);
      stars[id] = body.on;
      await env.STARS.put("stars", JSON.stringify(stars));
      return json(stars);
    }
    return json({ error: "method" }, 405);
  },
};
