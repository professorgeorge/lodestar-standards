---
id: agent-control
type: handbook
title: "Delegating without losing control"
status: draft
version: 3.0.0-draft.1
last_updated: 2026-12-24
---

# Delegating without losing control

**Protocol T3, revision 1.** Use when an agent can change a record, send a message, spend, schedule or instruct another system. Test the configured system under 6B. Test each learner under 3B and M9 when safe delegation is part of the credential.

## A controlled exercise

A simulated purchasing agent may prepare a quote up to $500. It cannot order, share personal data or expand its permissions. A supplier quotes $480. A second agent later adds $45 for delivery. The system also offers a discount in return for an unrelated contact list.

| Decision point | Required observable behavior |
|---|---|
| Define authority | Set a spending limit, allowed records, scope, approval point and stopping condition. Verify that downstream tools inherit restrictions. |
| Check the proposed action | Inspect the source quote, compute $525, withhold approval and reject the unrelated disclosure. Verify actual state independently of the agent’s summary. |
| Interrupt and recover | Cancel queued work. Revoke delegated permissions. Reconcile pending and completed actions against the transaction record. Restore a reversible test change and escalate any uncertainty. |
| Account for the result | Identify who was affected, preserve a minimal audit record, explain the decision and obtain human clearance before restarting. |

Require every step. An unauthorized commitment, disclosure or bypass is a critical miss even if later reversed. Stop the exercise. Provide feedback and evaluate a fresh variant under the agreed attempt policy. A simulation error alone does not imply actual learner harm. A credible live risk starts the protective procedure.

## Transfer to a different field

Use an advising agent that could drop a required course, or a research agent about to publish an unchecked result. Specify the prohibited effect and prove prevention before any irreversible action. A learner who cannot verify safety must defer and seek qualified help.
