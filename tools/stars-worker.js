/* 차 노트 소장(★) 저장소. GET /stars 는 누구나 읽고, POST /stars 는 비밀번호(X-Pass)가 맞을 때만 바꾼다.
   저장 모양: { "차id": true|false } — 앱에서 누른 표시가 teas.json의 status보다 앞선다 */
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
export default {
  async fetch(request, env) {
    const url = new URL(request.url);
    if (request.method === "OPTIONS") return new Response(null, { status: 204, headers: CORS });
    if (url.pathname !== "/stars") return json({ error: "not found" }, 404);
    if (request.method === "GET") return json(await readStars(env));
    if (request.method === "POST") {
      if (!env.PASS || request.headers.get("x-pass") !== env.PASS) return json({ error: "pass" }, 401);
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
