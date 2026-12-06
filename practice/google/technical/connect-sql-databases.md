# What is the best way to connect SQL databases?

## The answer in one breath

The question has three meanings (joining tables, connecting apps to a database, connecting databases to each other), so I'd say which I'm answering: mainly the second and third, since that's where products break. My answer: don't let every app server open connections freely; put a connection pool and a pooler in front of the database, send writes to one primary and reads to replicas, and keep data that's joined together in the same database. The hard problem is that connections are scarce and expensive, and the runner-up is replica lag, which shows users stale data right after they change something. The forward angle is AI agents as database clients, which makes permissions the main design decision.

---

## 1. How I'm reading the question

| Reading | Short answer |
|---|---|
| **Joining tables** (connecting data inside one database) | Use a join on indexed keys. Joins inside one database are fast and correct; that's what SQL is for. |
| **Connecting apps to a database** | Connection pooling plus a pooler. Main focus below. |
| **Connecting databases to each other** | Replication for copies of the same data; change streams or a warehouse (like BigQuery) for combining data across services. |

The user action I'll trace: Dev, a customer, opens "My orders" on a shopping site. That page needs his orders from the database.

---

## 2. The boxes it passes through

```
App server --> Connection pool --> Pooler / proxy --> Primary DB (writes)
(runs the      (keeps a few        (multiplexes          |
 page logic)    open connections)   thousands of          | replicates its change log
                                    clients onto ~100)    v
                                                      Read replicas (reads)
```

| Box | What it does, plainly |
|---|---|
| **App server** | Runs the code for the page and needs to send a query. |
| **Connection pool (in the app)** | Keeps a few connections open and lends one out per request, instead of opening a new one each time. |
| **Pooler** | A shared layer (PgBouncer is the standard one for Postgres) that funnels thousands of app connections onto a much smaller number of real database connections. |
| **Primary database** | The one copy that accepts writes. One writer keeps the data consistent. |
| **Read replicas** | Copies that replay the primary's change log and serve reads. Most products read far more than they write, so this is how you scale. |

---

## 3. The one hard problem: connections are scarce

Opening a database connection isn't free. It takes a network handshake, encryption setup, and authentication, and in Postgres each connection gets its own server process using several megabytes of memory. Postgres ships with a default limit of 100 connections.

Do the math: 200 app servers opening 20 connections each is 4,000 connections. The database spends its memory juggling connections instead of answering queries, and falls over exactly when traffic peaks. Serverless makes it worse: Cloud Run can scale from 10 instances to hundreds within minutes, each wanting its own connections.

**The fix:**
- **Pool in the app** so each server reuses a handful of connections.
- **Add a pooler in the middle** so thousands of clients share about 100 real connections. In "transaction mode," a client only holds a real connection for the length of one transaction.
- **Size the pool deliberately.** Too small and requests queue in the app; too big and the database thrashes. A good starting point is a few connections per CPU core on the database, then tune with load tests.

**The second hard problem: replica lag.** Dev changes his shipping address, and the next page reads from a replica that is half a second behind. He sees his old address and thinks the save failed. The fix is "read your own writes": after a user writes, route that user's reads to the primary for a few seconds, or pass a marker so the app only uses a replica that has caught up.

---

## 4. Connecting databases across services

Once a company splits into microservices with their own databases, you can't join across them: orders live in one, customers in another. The options:

1. **Call the other service's API** and stitch the results in code. Fine for a few records, slow for reports.
2. **Stream changes into a warehouse.** Change data capture (for example, Google's Datastream into BigQuery) copies every change as it happens, so analysts can join everything in one place without touching production.
3. **Don't split what belongs together.** My rule: if two tables are joined on almost every request, they belong in the same database. Split by how data is used, not by the org chart.

For data that outgrows one machine, the choice is sharding (split rows across many databases yourself, painful) or a database built to scale out while keeping SQL and strong consistency, which is what Spanner does.

---

## 5. Trade-offs a PM decides

| Decision | The tension | My call |
|---|---|---|
| Read from replica or primary | Replicas are cheap and scale; primary is always fresh | Replicas by default; primary for the seconds after a user's own write and for anything involving money |
| Sync vs async replication | Sync never loses a write but makes every write slower | Async for most data; sync, or Spanner, for payments and inventory |
| One database or one per service | Shared is simple and joinable; separate lets teams ship independently | Start shared, split only when a team is truly blocked |

---

## 6. Why it matters to the product

A large share of "the site is slow" and "the site is down" incidents trace back to the data layer: a missing index, a connection storm, a replica that fell behind. Users never see the database, but they feel every one of these. And it's a real business for Google: Cloud SQL, AlloyDB, and Spanner are products inside Google Cloud, which grew 103% to $30.7B in Q3 2026, and every AI app built on Cloud still needs a database underneath.

---

## 7. Wild card: AI agents as database clients

Gemini already lets people query BigQuery and AlloyDB in plain language, and Google ships an open-source MCP Toolbox for Databases so agents can call databases as tools. Agents are a new kind of client: they open connections in bursts, write queries nobody reviewed, and can scan a whole table by accident.

How I'd design for it: give agents their own pool with hard limits, read-only roles by default, query cost and row caps, and a curated layer of approved views and metrics so the model asks for "weekly revenue" instead of guessing joins. The PM decision is the permission boundary: what an agent may read, and whether it can ever write. I'd start read-only on views, and log every query for review.

---

## Likely follow-ups

- **When would you pick Spanner over Cloud SQL?** When data has to stay strongly consistent across regions, or outgrows one machine, like a global inventory or ledger. Otherwise Cloud SQL or AlloyDB is simpler and cheaper.
- **How do you know the pool is the bottleneck?** Requests are waiting to get a connection while the database CPU is low. If the database CPU is pegged instead, it's the queries, not the pool.

## Connect to my shipped work

As an engineer on Microsoft's Enterprise Ordering Center, partner order search ran SQL stored procedures live against the database on every query, which was slow at scale. I moved search onto an Azure Search index with caching, so those reads stopped hitting the live database, and response time dropped 80%. That's the same principle as read replicas: keep heavy reads off the database that does the important writes.
