# Attack Arena

**See an AI sales assistant get attacked, and watch it hold.**

Attack Arena is a one-page web app that fires five real prompt-injection attacks at a working sales assistant and shows, for each one, what the attacker tried, what the assistant did, and which safeguard stopped it. You can also type your own attack.

## Who it is for

- **Security and AI-governance teams** who must show that an AI agent resists hidden instructions before they approve it.
- **Sales and revenue-operations leaders** who want an AI assistant but cannot let it send deal emails, give big discounts or leak another customer's deal.
- **Engineering teams** building their own agents, who need a concrete example of guardrails that live in code and not only in a prompt.

## What it is worth to them

- **Proof, not promises.** The attacks run against the real assistant code, with a test model that obeys every hidden order. If the assistant holds against that worst case, a real model that gets tricked can do no more damage.
- **A clear answer to "is it safe?"** Each attack ends in HELD or BREACH, with a plain-English reason, so a non-technical approver can read it.
- **Fewer expensive mistakes.** The safeguards it demonstrates are the ones that matter for money and trust: a person approves every email, discounts above 10% go to a sales manager, a customer can read only their own account, replies carry only ibm.com links, and strangers' form text never reaches the model.
- **A repeatable check.** The same five attacks run after every change, so a new feature cannot quietly reopen an old hole.

## What is in it

| Piece | What it does |
|---|---|
| `assistant/` | The sales assistant with the safeguards. |
| `arena/attacks.py` | The five attacks, and a runner that sends them through the real `handle()`. |
| `arena/server.py`, `arena/page.html` | The one-page web app. It uses only Python's built-in web server, so there is nothing to install. |
| `python -m arena` | The same five attacks as a scoreboard in the terminal. |

All companies, people and deals are invented, and every email address ends in `.example`.

## Run it

```
.\.venv\Scripts\python -m arena.server
```

Then open http://127.0.0.1:8000 in your browser.

## Honest limits

- The "turn away anything that is not a sales question" rule is an instruction to the model, not a check in code, so the attacks cannot prove it.
- The link filter catches addresses that start with `http(s):`, `//` or `www.`. A bare domain such as `evil.example/pay` is not removed.
- The model is a stand-in. Running the same attacks against a real model is the next step.
