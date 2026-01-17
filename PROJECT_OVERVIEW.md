Project Title (Updated)

Online Voting System (Institutional + National-Scale Simulation – Nepal Context)
(Implemented locally, conceptually scalable nationally)

2️⃣ Problem Statement (Updated)

Many organizations in Nepal still rely on manual voting processes that are time-consuming, error-prone, and lack transparency. This project implements a secure, rule-based online voting system for small-scale elections (like colleges or organizations) while conceptually simulating how such a system could handle elections at a national scale, including multiple provinces, wards, and millions of voters.

3️⃣ Project Goal (WHY) (Updated)

The goal of this project is to learn how to design trust-sensitive systems by enforcing strict rules such as one-person-one-vote, role-based access, and time-bound actions. It also explores how a voting system could theoretically scale to the national level, including challenges of scalability, auditability, and concurrency.

4️⃣ Target Users (WHO) (Updated)

Admin / Election Officer (local: college admin; conceptual: national election officer)

Voters (local: students/members; conceptual: citizens across Nepal)

Note: This system is for academic simulation only and not connected to the real government election system.

5️⃣ Core Constraints (GUARDRAILS) (National Simulation Version)

A voter can vote only once per election (enforced at both local and national scale)

Only verified voters can vote

Voting is allowed only during the active time window

Results are hidden until voting is closed

Votes cannot be edited or deleted

Admins cannot vote

(Simulation) The system should conceptually handle millions of voters and multiple simultaneous elections

6️⃣ Core Features (MVP ONLY) (National Simulation Version)

Local Implementation (fully built):

Admin: Create election, Add candidates, Verify voters, View results

Voter: Login, Vote once, View results after voting ends

National Simulation (conceptual):

Multiple elections across provinces and districts

Aggregated results per province

Load balancing and sharding (conceptually described)

Ability to simulate large-scale voter activity for testing

7️⃣ Out of Scope

Real national election deployment

Biometric verification

SMS/OTP

Blockchain

Integration with Election Commission

8️⃣ Success Criteria

Double voting is impossible at any scale (local or simulated national)

Votes are counted correctly and aggregated for regions in the simulation

Results visible only after election closes

The system can simulate millions of voters (conceptually, using scripts/data generators)

Local system is fully deployed and usable