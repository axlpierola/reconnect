import json, os, re, boto3

MODEL_ID = os.environ.get("MODEL_ID", "us.anthropic.claude-haiku-4-5-20251001-v1:0")
br = boto3.client("bedrock-runtime")

A = [
 (1,"Priya Nair","CTO","Lumen Health","GenAI, healthcare, RAG","Find GenAI partners, hire ML engineers"),
 (2,"Marcus Webb","VP Engineering","Stackforge","Platform eng, Kubernetes, FinOps","Cut cloud costs, meet SREs"),
 (3,"Sofia Alvarez","ML Engineer","Cobalt Robotics","MLOps, SageMaker, edge","Find a new role in GenAI"),
 (4,"Dev Patel","Founder","Quillbase","Agents, developer tools","Seed investors, design partners"),
 (5,"Hannah Berg","Partner","Northwind Ventures","Seed investing, AI infra","Source GenAI startups"),
 (6,"Kenji Mori","Principal SA","Cloudwave Partners","Migrations, AWS Partner program","Co-sell with startups"),
 (7,"Amara Okafor","Head of Security","Fintrex","Zero trust, IAM, AI safety","Secure LLM apps, find vendors"),
 (8,"Lucas Meyer","Data Architect","Rheinbank","Data lakes, governance","Learn GenAI for regulated industries"),
 (9,"Emily Zhang","Product Manager","Streamly","Personalization, recsys","Meet ML engineers, share ideas"),
 (10,"Omar Haddad","CEO","Vectorly","Vector DBs, search","Find enterprise customers and partners"),
 (11,"Grace Liu","Staff Engineer","Orbitkit","Serverless, event-driven","Swap serverless war stories"),
 (12,"Tomas Novak","Recruiter","TalentGraph AI","Hiring ML, AI talent","Meet ML engineers and CTOs"),
 (13,"Isabel Costa","Founder","AgroSense","IoT, computer vision, sustainability","Find GenAI partners and funding"),
 (14,"Noah Kim","DevRel","Pulsar Cloud","Bedrock, agents, open source","Meet builders, collect feedback"),
 (15,"Fatima Rahman","Director of AI","MediCore","Healthcare AI, compliance","Find GenAI vendors and ML hires"),
]
ATT = {a[0]: dict(id=a[0],name=a[1],role=a[2],company=a[3],interests=a[4],goals=a[5]) for a in A}
S = [
 (1,"GenAI Builders Meetup","Tue 9:00 AM","Venetian, Level 2 Hall B"),
 (2,"Agents on Bedrock Workshop","Tue 1:00 PM","Caesars Forum, Room 112"),
 (3,"Startup Founders Mixer","Tue 6:00 PM","MGM Grand, Rooftop"),
 (4,"Scaling MLOps Chalk Talk","Wed 10:00 AM","Venetian, Room 305"),
 (5,"Securing LLM Applications","Wed 1:30 PM","Mandalay Bay, Room 204"),
 (6,"AWS Partner Summit Networking","Wed 4:00 PM","Wynn, Salon 3"),
 (7,"Serverless Deep Dive","Thu 9:30 AM","Venetian, Room 410"),
 (8,"Data Governance for Regulated Industries","Thu 11:00 AM","Caesars Forum, Room 220"),
 (9,"Hiring in AI: Talent Roundtable","Thu 2:00 PM","MGM Grand, Room 101"),
 (10,"Closing Happy Hour","Thu 5:30 PM","Venetian Expo, Bar 7"),
]
SES = {s[0]: dict(id=s[0],title=s[1],time=s[2],venue=s[3]) for s in S}

SYSTEM = ("You are re:Connect, a networking matchmaker for AWS re:Invent. Given the user's goals, the attendee list and the session list, "
 "pick the 3 best attendees to meet. Respond with ONLY JSON: "
 '{"matches":[{"attendee_id":int,"why":"1-2 sentences","session_id":int,"intro":"short friendly 2-sentence intro message from the user"}]}. '
 "Use only ids from the data. Pick the session where meeting is most plausible.")

def ask(goals):
    prompt = f"ATTENDEES:\n{json.dumps(list(ATT.values()))}\n\nSESSIONS:\n{json.dumps(list(SES.values()))}\n\nMY GOALS:\n{goals}"
    r = br.converse(modelId=MODEL_ID, system=[{"text": SYSTEM}],
        messages=[{"role":"user","content":[{"text":prompt}]}],
        inferenceConfig={"maxTokens":1500,"temperature":0.3})
    txt = r["output"]["message"]["content"][0]["text"]
    data = json.loads(re.search(r"\{.*\}", txt, re.S).group(0))
    out = []
    for m in data["matches"][:3]:
        out.append({"attendee": ATT[int(m["attendee_id"])], "why": m["why"],
                    "session": SES[int(m["session_id"])], "intro": m["intro"]})
    return out

def resp(code, body, ctype="application/json"):
    return {"statusCode": code, "headers": {"Content-Type": ctype}, "body": body}

def lambda_handler(event, context):
    http = event.get("requestContext", {}).get("http", {})
    method, path = http.get("method"), event.get("rawPath", "/")
    if method == "POST" and path == "/chat":
        try:
            body = json.loads(event.get("body") or "{}")
            goals = (body.get("goals") or "").strip()[:1000]
            if not goals:
                return resp(400, json.dumps({"error": "Please enter your goals"}))
            return resp(200, json.dumps({"matches": ask(goals)}))
        except Exception as e:
            print("ERR", repr(e))
            return resp(500, json.dumps({"error": "Something went wrong, try again"}))
    if method == "GET":
        return resp(200, HTML, "text/html; charset=utf-8")
    return resp(404, json.dumps({"error": "not found"}))

HTML = """<!doctype html><html><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>re:Connect</title><style>
*{box-sizing:border-box}body{margin:0;font-family:system-ui,sans-serif;background:#0b0f19;color:#e6e9f0}
.w{max-width:860px;margin:0 auto;padding:32px 16px}h1{margin:0;font-size:34px}h1 span{color:#ff9900}
p.s{color:#8b93a7;margin:6px 0 20px}textarea{width:100%;height:100px;background:#141a2a;color:#e6e9f0;border:1px solid #2a3350;border-radius:10px;padding:12px;font-size:15px}
button{margin-top:10px;background:#ff9900;color:#111;border:0;border-radius:8px;padding:12px 22px;font-weight:700;font-size:15px;cursor:pointer}
button:disabled{opacity:.5}.c{background:#141a2a;border:1px solid #2a3350;border-radius:12px;padding:18px;margin-top:16px}
.c h3{margin:0}.c .r{color:#8b93a7;font-size:14px;margin-bottom:10px}.t{color:#ff9900;font-size:12px;text-transform:uppercase;letter-spacing:.06em;margin-top:12px}
.i{background:#0b0f19;border-left:3px solid #ff9900;padding:10px;border-radius:6px;margin-top:6px;font-style:italic}
.e{color:#ff6b6b;margin-top:16px}
</style></head><body><div class="w"><h1>re:<span>Connect</span></h1>
<p class="s">AI networking helper for re:Invent. Tell me your goals, I'll tell you who to meet.</p>
<textarea id="g" placeholder="e.g. Startup CTO looking for GenAI partners and to hire ML engineers"></textarea>
<button id="b" onclick="go()">Find my top 3 matches</button><div id="o"></div></div>
<script>
const esc=s=>String(s).replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
async function go(){const b=document.getElementById('b'),o=document.getElementById('o');
b.disabled=true;b.textContent='Matching...';o.innerHTML='';
try{const r=await fetch('/chat',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({goals:document.getElementById('g').value})});
const d=await r.json();if(!r.ok)throw new Error(d.error);
o.innerHTML=d.matches.map(m=>`<div class="c"><h3>${esc(m.attendee.name)}</h3>
<div class="r">${esc(m.attendee.role)} · ${esc(m.attendee.company)}</div>
<div class="t">Why meet</div><div>${esc(m.why)}</div>
<div class="t">Find them at</div><div>${esc(m.session.title)} · ${esc(m.session.time)} · ${esc(m.session.venue)}</div>
<div class="t">Intro message</div><div class="i">${esc(m.intro)}</div></div>`).join('')}
catch(e){o.innerHTML='<div class="e">'+esc(e.message)+'</div>'}
b.disabled=false;b.textContent='Find my top 3 matches'}
</script></body></html>"""
