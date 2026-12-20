# STRATEGY MEMO: GlobalTech Retail Multi-Lingual Chatbot Upgrade

**To:** GlobalTech Retail Leadership Team  
**From:** Basmala, Junior AI Consultant, NexusGen AI  
**CC:** Marcus Chen, Senior AI Solutions Architect  
**Date:** 12/20/2026  
**Subject:** Transition Strategy for Generative AI Customer Support  

---

## Section 1: Why Generative AI (Compare Generative vs Discriminative)

### Generative vs. Discriminative Models

A discriminative model, such as GlobalTech's current rule-based system, works by
classifying. It looks at a customer's message, matches it to a category or a
pre-written rule, and returns a fixed answer. It can only choose from responses
that were prepared in advance. It cannot create anything new.

A generative model works differently. It learns how language works, so it can
understand a customer's question and write a new, relevant reply in real time.
It does not simply look up a stored answer.

### Limitations of the Current System

GlobalTech's legacy system depends on rules that people write and update by hand.
This creates three problems:

- **Rigid:** If a customer words a question differently from what the rules
  expect, the system fails to respond or gives the wrong answer.
- **Hard to maintain:** The same question can be asked in many ways, and a single
  word can have more than one meaning. Covering every case with rules is not
  realistic.
- **Not scalable:** Every new language needs its own full set of rules, so cost
  and effort grow with each market GlobalTech enters.

### Why Generative AI Is Required for a Multi-Lingual Bot

Generative AI solves these problems. One model can understand and respond in
many languages, so GlobalTech does not need to rebuild the system for each one.
It understands the meaning of a message no matter how it is phrased, keeps track
of the conversation, and can respond calmly and politely to frustrated
customers.

We recognize that generative models carry risks, such as inappropriate or
inaccurate responses. NexusGen AI addresses these risks with the safeguards
described in the next section.


## Section 2: Prompting Strategy (Explain Negative Prompting)

### Addressing Leadership's Concerns

We understand that GlobalTech's leadership is concerned about three main risks
when adopting generative AI:

- **Brand safety:** replies that are unprofessional or harm the company's image.
- **Toxic content:** rude language, or copying the tone of an angry customer.
- **Hallucinations:** invented facts, policies, or promises that do not exist.

### What Is Negative Prompting?

Most prompts tell the model what to do. Negative prompting does the opposite:
it clearly tells the model what it must NOT do. For example:

- Do NOT give legal advice.
- Do NOT promise refunds or admit fault on behalf of GlobalTech.
- Do NOT use slang or offensive language.
- Do NOT invent facts. If unsure, say so and offer a human agent.

As AI models become more capable, clear boundaries become more important.
These rules act as firm limits, so the model stays within the role we define
for it. Each rule also includes a safe alternative, such as apologizing and
offering to connect the customer with a human agent, so the bot remains helpful.

### How This Reduces Risk

Explicit restrictions significantly reduce the chance of unsafe or
off-brand responses and make the bot's behavior more consistent and predictable.
Our prototype demonstrates this: when an angry customer asks how to sue the
company, the bot stays calm, declines to give legal advice, and offers to
escalate the case.

No prompt can eliminate risk completely. For this reason, negative prompting is
one layer of a wider safety approach that also includes testing, ongoing
monitoring, and human review, as described in the next section.


## Section 3: Evaluation Plan (When to use BLEU score vs Human-in-the-loop)

### Evaluation Architecture for Chat

1. **Evaluation Criteria:** Before testing, we define what "good" means. Every
   reply will be judged on four criteria: **accuracy** (the information is
   correct), **relevance** (the reply answers the customer's question),
   **coherence** (the reply is clear and logical), and **efficiency** (the
   reply is direct and solves the problem quickly).

2. **Empirical Testing:** We send a prepared set of test questions to the bot,
   including angry customers and difficult cases. Our team reviews each reply
   by hand against the criteria above.

3. **Statistical Testing and A/B Testing:** We track scores across many replies
   to spot patterns and check for bias, so that no language or customer group
   is treated unfairly. We also run A/B tests: two versions of the bot (for
   example, two different prompts) are shown to different groups of users, and
   we compare which performs better, such as in customer satisfaction and issue
   resolution.

4. **User Feedback:** Real users join the feedback loop. People ask questions in
   ways we do not expect, so their feedback helps us find edge cases our own
   tests missed.

5. **Test and Refine:** We repeat the cycle (test, review, improve the prompts,
   test again) until the bot meets the agreed quality targets and is ready for
   deployment.

### BLEU Score for Translation

BLEU (Bilingual Evaluation Understudy) compares a machine translation with a
human-written reference translation. The more words and phrases they share, the
higher the score. Scores range from 0 to 100, and a higher score means the
translation is closer to the reference.

BLEU fits translation well because each sentence has a known reference. We will
apply it to the sample dataset provided, which contains 20 English sentences,
each with a human French reference and a machine-generated French translation.
This gives us a clear, repeatable baseline for translation quality.

BLEU has limits. It does not recognize synonyms, and it measures matching words,
not meaning. So we will also have bilingual reviewers check a sample of the
translations.

### Human-in-the-Loop (HITL)

Human-in-the-Loop means a person stays part of the process: we collect feedback
on the bot's replies, use it to improve the bot, and ask for feedback again. We
repeat this cycle until results are stable and the bot is ready for deployment.


### Why BLEU Does Not Work for Open-Ended Chat

In customer chat, there is no single correct answer. A good reply can be worded
in many ways, so an excellent answer could still get a low BLEU score. BLEU also
cannot measure what matters most to GlobalTech: helpfulness, accuracy, tone,
and safety. For chat, we need people involved in the evaluation.


