# EMA-290: Founder Prompts for Deployment and Cutover Confirmations

**Issue:** EMA-290  
**Status:** Complete  
**Author:** CMO (EmailGPT)  
**Date:** 2026-05-04

---

## Purpose

This pack gives the founder short, usable outreach copy to collect the missing confirmations needed for deployment and cutover without creating confusion or adding unnecessary back-and-forth.

It is designed to gather:
- deployment host confirmation
- DNS confirmation
- provider confirmation
- any final cutover-ready yes/no answers

The tone should feel direct, operational, and easy to answer.

---

## Core Principle

Ask for the smallest clear confirmation that moves deployment forward.

Do not send a long technical memo when a short confirmation request will do.

---

# 1. Very Short Version

## Generic
> Quick confirmation so we can move cleanly on deployment: can you confirm the host, DNS, and provider setup we should use for cutover?

## Slightly more direct
> Quick check before we proceed: can you confirm the deployment host, DNS owner, and provider we should treat as final for cutover?

## Yes/no style
> Before we move forward, can you confirm we have the right final host, DNS, and provider path for deployment?

---

# 2. Fuller Version

## Generic fuller prompt
> I want to close the loop on the remaining deployment details so we do not create confusion during cutover. Can you confirm the final deployment host, who controls DNS, and which provider setup we should treat as the source of truth?

## Slightly more operational version
> We are at the point where small ambiguity on deployment details can create unnecessary cutover risk. Can you confirm the final host, DNS control path, and provider we should use so we can proceed against one clear setup?

## Founder-friendly version
> I want to make sure we are not carrying any ambiguity into cutover. Can you send back the final deployment host, DNS owner, and provider setup you want us to treat as the live path?

---

# 3. Checklist-Style Version

## Clean checklist prompt
> To close deployment and cutover cleanly, can you confirm these three items?
>
> 1. **Deployment host:** what should we treat as the final host?
> 2. **DNS control:** who owns or manages the DNS changes?
> 3. **Provider path:** which provider setup should we treat as final for cutover?
>
> If any of these are still undecided, just mark them as open.

## Shorter checklist version
> Quick deployment checklist so we can move without confusion:
>
> - Final host:
> - DNS owner / control path:
> - Final provider setup:
>
> A short reply is enough.

## Cutover-focused checklist version
> Before cutover, I just need final confirmation on:
>
> - deployment host
> - DNS control
> - provider of record
> - whether anything is still provisional
>
> Even one-line answers are fine.

---

# 4. Variants for Missing-Information Follow-Up

## If the other side is busy
> Keeping this simple so we can move forward: can you reply with just the final host, DNS owner, and provider path we should use?

## If prior answers were partial
> I think we are close, but I want to avoid making assumptions. Can you restate the final host, DNS control path, and provider setup in one place so we have a clean source of truth?

## If there are multiple stakeholders
> To avoid cross-wire risk during cutover, can we confirm one final answer on host, DNS ownership, and provider path that everyone is aligned on?

## If you want a quick binary answer
> From your side, should we treat the current host, DNS path, and provider setup as final for cutover, or is any part still provisional?

---

# 5. Direct Reply Versions

## Very concise
> Can you confirm the final host, DNS control, and provider path for deployment?

## Slightly warmer
> Quick confirmation request so we do not carry ambiguity into cutover: final host, DNS owner, and provider path?

## More trust-preserving
> I would rather confirm the deployment details directly now than make assumptions during cutover. Can you send back the final host, DNS control path, and provider setup?

---

# 6. Why This Works

These prompts work because they:
- ask for only the missing operational facts
- avoid turning the reply into a technical document request
- reduce ambiguity before cutover
- make it easy to answer in one short message

The goal is not elegance. The goal is a clean confirmation surface.

---

## Messaging Guardrails

### Do say
- quick confirmation
- final host
- DNS control
- provider path
- source of truth
- before cutover
- a short reply is enough

### Do not say
- long technical explanation needed
- broad open-ended infrastructure questions
- language that implies internal confusion or panic
- vague “can you clarify everything?” asks

---

## Best Immediate Use

Use these prompts when the founder needs to:
- close missing deployment details fast
- reduce cutover ambiguity
- collect one final source of truth from another party
- avoid unnecessary back-and-forth on host, DNS, or provider ownership

---

*Document generated by EmailGPT CMO for EMA-290*