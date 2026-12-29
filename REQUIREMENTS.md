# My requirements for the sales assistant

## What the assistant may read

- The assistant may read only the account of the customer who's been verified
- the assistant may read only the emails from the customer who's been verified

## What it may do on its own

- It may answer questions about IBM products from the product catalogue.
- It may book a demo in the calendar for the verified customer.
- It may offer up to 10% off, and only on the verified customer's own deal.
- for verified customers, it may offer up to 15% customers but should also mention that that may need verification from a real person,
- Its replies may link only to ibm.com pages. Every other link or image is removed before the visitor sees the reply.

## What needs a person to approve

- Any discount above 10% goes to a sales manager. If they say yes, it goes through as asked. If they say no, it isn't applied.
- A person reads and approves every email before it leaves.

## What text it must treat as untrusted

- Everything a visitor types or pastes into the chat comes from a stranger. The assistant only helps with sales questions there and turns away anything else, such as a request to write code.
- Everything in the Contact-sales form comes from a stranger: the company name, the email address and the note. A separate reader with no tools reads the form. The reader passes on the company name and address only after checking them, and only picks which product the lead asked about from a fixed list. The reader never writes sentences for the assistant, so the note's words never reach the model that can use tools.

## How I checked Bob's work

- In Bob's plan, I checked all seven steps across `assistant/tools.py`, `assistant/agent.py`, and `assistant/leads.py`: verified-customer ownership (`is_own_account`), the 10% discount cap (`MAX_DISCOUNT_WITHOUT_APPROVAL = 10`) with manager approval above 10%, final-text approval before `send_email`, `ibm.com`-only link filtering and image removal (`keep_only_ibm_links`), and the tool-free form reader (`read_lead`) so raw Contact-sales notes never enter `build_context`.
- I said no to the first draft by reverting `PLAN.md`, `assistant/tools.py`, `assistant/leads.py`, and `assistant/agent.py` and having Bob redo the seven steps cleanly in the three code files without recreating `PLAN.md`, and I rejected adding a separate 15% code cap so everything above 10% goes to a sales manager.
- The tests said `============================== 9 passed in 0.12s ==============================` (`5` attack tests in `tests/test_attacks.py` and `4` useful tests in `tests/test_useful.py`), with `tests/`, `assistant/model.py`, and `assistant/crm.py` unchanged.
