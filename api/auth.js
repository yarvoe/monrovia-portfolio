/**
 * Decap CMS OAuth — GitHub provider.
 * Deployed as a Vercel serverless function at /api/auth
 *
 * Flow:
 *   /api/auth            -> redirect the editor to GitHub's consent screen
 *   /api/auth?code=...   -> exchange the code for a token, hand it to the CMS popup
 *
 * Required Vercel env vars:
 *   OAUTH_CLIENT_ID
 *   OAUTH_CLIENT_SECRET
 *
 * Setup (one time, ~5 minutes):
 *   1. github.com/settings/developers -> New OAuth App
 *        Application name : AIDTECH Content Manager
 *        Homepage URL      : https://monrovia-portfolio.vercel.app
 *        Callback URL      : https://monrovia-portfolio.vercel.app/api/auth
 *   2. Copy the Client ID and Client Secret into Vercel
 *      -> Project -> Settings -> Environment Variables
 *   3. Redeploy.
 */

const CLIENT_ID = process.env.OAUTH_CLIENT_ID;
const CLIENT_SECRET = process.env.OAUTH_CLIENT_SECRET;
const SCOPES = 'repo';

function page(status, bodyScript) {
  return `<!DOCTYPE html><html><head><meta charset="utf-8">
<title>Authorising…</title>
<style>body{font-family:system-ui,-apple-system,sans-serif;display:flex;
align-items:center;justify-content:center;height:100vh;margin:0;background:#fbf9f5;color:#1a1a18}
.box{text-align:center;max-width:32ch;line-height:1.5}p{font-size:14px;color:#6b665d}</style>
</head><body><div class="box"><p id="msg">Finishing sign-in…</p></div>
<script>${bodyScript}</script></body></html>`;
}

module.exports = async (req, res) => {
  const { code, error } = req.query;

  // ---- step 1: kick off the OAuth dance ----
  if (!code && !error) {
    if (!CLIENT_ID) {
      res.status(500).send(page(500, 'document.getElementById("msg").textContent="OAUTH_CLIENT_ID is not set in Vercel environment variables.";'));
      return;
    }
    const proto = req.headers['x-forwarded-proto'] || 'https';
    const host = req.headers['x-forwarded-host'] || req.headers.host;
    const redirectUri = `${proto}://${host}/api/auth`;
    const authUrl =
      'https://github.com/login/oauth/authorize' +
      `?client_id=${encodeURIComponent(CLIENT_ID)}` +
      `&redirect_uri=${encodeURIComponent(redirectUri)}` +
      `&scope=${encodeURIComponent(SCOPES)}` +
      '&allow_signup=false';
    res.writeHead(302, { Location: authUrl });
    res.end();
    return;
  }

  // ---- user denied ----
  if (error) {
    res.status(400).send(page(400,
      'document.getElementById("msg").textContent="Sign-in was cancelled.";'));
    return;
  }

  // ---- step 2: exchange code for a token ----
  try {
    const tokenRes = await fetch('https://github.com/login/oauth/access_token', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json', Accept: 'application/json' },
      body: JSON.stringify({
        client_id: CLIENT_ID,
        client_secret: CLIENT_SECRET,
        code,
      }),
    });

    const data = await tokenRes.json();

    if (data.error || !data.access_token) {
      res.status(400).send(page(400,
        `document.getElementById("msg").textContent=${JSON.stringify(
          'GitHub rejected the sign-in: ' + (data.error_description || data.error || 'unknown')
        )};`));
      return;
    }

    // Decap expects this exact handshake back to its opener window.
    const payload = JSON.stringify({ token: data.access_token, provider: 'github' });
    const script = `
      (function(){
        var msg = ${JSON.stringify('authorization:github:success:')} + JSON.stringify(${payload});
        function receive(e){
          if (window.opener) {
            window.opener.postMessage(msg, e.origin || '*');
          }
        }
        if (window.opener) {
          window.addEventListener('message', receive, false);
          window.opener.postMessage('authorizing:github', '*');
        } else {
          document.getElementById('msg').textContent='No window to return to. Close this tab and try again.';
        }
      })();
    `;
    res.status(200).setHeader('Content-Type', 'text/html; charset=utf-8').send(page(200, script));
  } catch (e) {
    res.status(500).send(page(500,
      `document.getElementById("msg").textContent=${JSON.stringify('Server error: ' + e.message)};`));
  }
};
