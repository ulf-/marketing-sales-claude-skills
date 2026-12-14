---
name: deal-rot-check
description: Reads an open-deals export (CSV) from HubSpot or Salesforce, flags the deals that have quietly died using five checks on fields the CRM fills in itself, gives each flagged deal a next step, and shows the CRM total next to the real total. Use when someone says "deal rot check", "which deals are dead", "check my pipeline export" or drops in a deals CSV.
---

Read my open-deals export (CSV) and tell me which deals have quietly died.

Match columns by meaning, because exports name them differently: deal name, amount, close date, last activity, last contacted, next activity, date entered current stage, and HubSpot's Is Stalled After Timestamp if it's there. In a Salesforce export, use Last Activity, Has Open Activity (false means nothing is booked) and Last Stage Change Date. If a column is missing, skip the check that needs it and say so.

Run five checks on every open deal. A blank date counts as never.
1. Past close: the close date is before today.
2. Silent: last activity is more than 30 days ago.
3. Notes only: last activity is within 30 days, but last contacted is more than 30 days ago.
4. Nothing booked: next activity is blank.
5. Stuck: it entered its current stage more than 60 days ago, or Is Stalled After Timestamp has a value.

3 or more fails = DEAD. 1 or 2 = AT RISK. 0 = HEALTHY.

List every DEAD deal with its amount, the checks it failed, and this next step: email the buyer to ask if it's still a priority, and mark it lost if there's no answer in a week.
List every AT RISK deal with its amount, the checks it failed, and one next step that fixes the worst one.

Then add up the amounts (use code if you can): the CRM total for every open deal, the real total without the DEAD deals, and what share of the CRM total is dead.

Use today's date unless I give you another one. The 30-day and 60-day lines are starting points: if your deals usually take longer than a quarter to close, raise them.
