// Hands the sign-up code to the site's own sign-up form.
// This path is behind the site password (middleware.js), so only people who know the
// password can get the code, and the database refuses new accounts without it.
// The code lives only in the SIGNUP_CODE environment variable, never in the repo.
export default function handler(req, res) {
  res.setHeader("Cache-Control", "no-store");
  const c = process.env.SIGNUP_CODE;
  if (!c) return res.status(503).json({ error: "Sign-ups are closed." });
  res.status(200).json({ c });
}
