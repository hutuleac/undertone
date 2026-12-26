def T(id, tags, color, badge, status, title, lead, bullets, quote=None, cite=None, watch=None):
    return dict(id=id, tags=tags, color=color, badge=badge, status=status, title=title, lead=lead, bullets=bullets,
                quote={"text": quote, "cite": cite} if quote else None, watch=watch, names=None)


def R(kind, name, by, note):
    return {"kind": kind, "name": name, "by": by, "note": note}


CLAIMS, RELATIONS, LEADS, OTHER_NEWS, GLOSSARY, PLAYBOOK, HOT_TAKES, REFERENCES = [], [], [], [], [], [], [], []
C = "— Raymond Jones"
RJ = "Raymond Jones"
META = {"title": "Give Me 54 Minutes, I'll Give You 200+ Hours of System Design Knowledge", "channel": "Raymond Jones",
        "speakers": "Raymond Jones (software engineer at Walmart, interview coach)", "date": "2026-11-27",
        "video_url": "https://www.youtube.com/watch?v=ViFC4lhO55c",
        "thread_line": "5 threads · system design interview basics · SQL vs NoSQL and ACID · LSM trees vs B-trees · failure handling · JSON, gRPC and message queues",
        "category": "dev", "region": ""}
SNAPSHOT = [
    "A beginner's walk through chapters 1 to 4 of Martin Kleppmann's data systems book, aimed at **system design interviews**.",
    "Nearly every interview starts from the same drawing: user, API, server, database. Raymond Jones puts that at about 90% of the round.",
    "The follow-up questions are mostly about failure: what breaks, and how the system keeps working.",
    "Choose SQL when you need many joins or strong consistency, such as banking or tickets. Otherwise he defaults to NoSQL.",
    "Write-heavy load favors LSM trees (Cassandra). Read-heavy load favors B-trees (PostgreSQL, SQLite).",
    "JSON is the default for sending data. Binary formats cut the size by more than half.",
]
THEMES = [
    T("one-diagram", ["dev-workflow", "career"], "green", "Framework", "THE INTERVIEW IN ONE DRAWING",
      "Every system design interview starts with the same four boxes",
      "User, API, server, database. Raymond Jones says drawing and explaining that flow is about 90% of the interview.",
      ["Facebook, Uber, a bank or LeetCode all look the same at the start. For a feed you need **two endpoints**: one to post, one to read.",
       "Level two adds a load balancer that spreads users over many servers.",
       "Level three scales the database with partitions, shards and read replicas. After that come caches, queues such as Kafka and search such as Elasticsearch.",
       "About ten practice problems teach the patterns behind most questions.",
       "One computer always hits a limit on memory and processor. Many computers remove the ceiling but have to be coordinated.",
       "Expect three kinds of follow-up: what if this fails, what else could you build, and how does this part work?"],
      "system design is just about data", C,
      "He sells interview coaching, and the 90% is his own impression from the interviews he has seen."),
    T("failure", ["dev-workflow", "software"], "green", "Best practice", "RELIABLE, SCALABLE, MAINTAINABLE",
      "Software fails in three ways: hardware, bugs and people",
      "Good design assumes something will break. Staging, gradual rollouts and fast rollbacks keep one mistake from taking everything down.",
      ["Hardware: disks crash, power fails and cables get unplugged. Kleppmann's book even mentions **sharks** biting undersea cables.",
       "Bugs: write tests, isolate components and send out logs and metrics so you can see trouble early.",
       "People: a typo in a configuration should be caught in staging, a small copy of production. He now adds AI hallucinations to the list.",
       "Release to 5% of users, then 10%, 20% and up, and keep a one-button way back.",
       "His real-world case is the recent halt of flights across the United States, which he puts down to a missing safeguard.",
       "Maintainable means new engineers, and now AI agents, can work in the code without a struggle."],
      "software doesn't just magically work", C),
    T("sql-nosql", ["software", "dev-workflow"], "amber", "Rule of thumb", "CHOOSING A DATABASE",
      "SQL for joins and strict consistency, NoSQL for most of the rest",
      "Jones decides by three things: how many joins, how complex the data and how strong the consistency must be.",
      ["Document stores such as MongoDB, Firebase and DynamoDB keep a whole profile together as JSON, which is simple and scales well.",
       "That breaks down when data is shared. If Anna has 100 friends, a relational table stores her name **once** instead of copying it 100 times.",
       "Banks, inventory, and plane or movie tickets need transactions, because two people may act at the same moment.",
       "His ATM case: two people see $1,500, one withdraws $200, and the other then tries to take the full $1,500. A weak setup lets it through.",
       "ACID in short: all or nothing, never an impossible balance, no stepping on other transactions, and saved for good.",
       "An index uses extra space to find rows faster by one column, such as email."],
      "I think for everything else, just go NoSQL", C,
      "The NoSQL default is his preference. He also says an AI agent may pick the wrong database when it lacks this context."),
    T("storage-engines", ["software"], "green", "Explained", "LSM TREES VS B-TREES",
      "Pick the storage engine by load: LSM trees write fast, B-trees read fast",
      "Cassandra uses LSM trees, PostgreSQL and SQLite use B-trees. Whether you mostly read or mostly write decides.",
      ["Start with a text file: adding a line is instant, finding one means scanning everything.",
       "A hash of positions finds one key at once, but it must fit in memory and can't answer ranges such as Jessica to Robert.",
       "**LSM tree:** writes go to a sorted table in memory (the memtable), then get flushed to sorted files (SSTables) that never change and are merged in the background.",
       "**B-tree:** sorted pages that split when full. Each key exists once, so reads and range scans are quick, at the cost of half-empty pages.",
       "Both keep a write-ahead log, so a server that crashes can replay it and recover.",
       "For measurements over time, such as servers, satellites or Waymo cars, use a time series database like InfluxDB or Druid.",
       "For questions such as how many people in Nebraska have over $500, use a column-based database. Elasticsearch flips the index: from a word to its documents."],
      "is it a read-heavy application or a write-heavy application", C,
      "He says he isn't sure of some details here. In Kleppmann's book B-tree pages live on disk, not only in memory as he suggests, and column storage is about how data is laid out, not about saved answers."),
    T("encoding", ["software", "dev-workflow"], "green", "Explained", "MOVING DATA BETWEEN SERVICES",
      "JSON is the default; binary formats cut the size by more than half",
      "The same record takes about 81 bytes in JSON and 33 in Protocol Buffers or Avro. Speed needs decide whether that is worth the trouble.",
      ["Encoding lets a Python program send data that a Java program can read.",
       "Old and new versions always run side by side for a while, so new code has to handle old data: **backward compatibility**.",
       "Public APIs usually send JSON over HTTP. Internal services can use gRPC, which sends binary; he imagines trading firms rely on it.",
       "A message queue holds data when the receiver is down or overloaded, which plain REST and gRPC calls don't do by themselves.",
       "Services can also share data simply by writing to and reading from one database.",
       "JSON's limits: numbers above 2^53 lose precision in JavaScript, and images need Base64. CSV trips over commas and has no schema, and he is glad XML is fading."],
      "there are different routes of actually sending data", C),
]
TAKEAWAYS = [
    {"icon": "✏️", "tag": "Interviews", "title": "Draw user, API, server and database for ten different products until it is automatic"},
    {"icon": "💥", "tag": "Reliability", "title": "For each box in your diagram, prepare one sentence on what happens when it fails"},
    {"icon": "⚖️", "tag": "Databases", "title": "Ask whether the load is mostly reads or writes before you name a database"},
    {"icon": "🚦", "tag": "Releases", "title": "Ship to a small share of users first, with a rollback you have already tested"},
    {"icon": "📖", "tag": "Learning", "title": "Use this as a map, then read the first four chapters of the book for the exact details"},
]
HOT_TAKES = [
    {"take": "I think for everything else, just go NoSQL. It's cleaner, it scales.", "cite": C, "theme": "sql-nosql", "why": "many engineers default to SQL"},
    {"take": "I feel like XML is like slowly being moved out and thank God because it is a complete mess.", "cite": C, "theme": "encoding", "why": "dismissal"},
]
REFERENCES = [
    R("book", "Designing Data-Intensive Applications (Martin Kleppmann)", RJ, "The book behind the video; he names only the author. The first read took him 50 hours, then he read it again for notes."),
    R("tool", "Cassandra", RJ, "Example of a database built on LSM trees."),
    R("tool", "PostgreSQL and SQLite", RJ, "Examples of databases built on B-trees."),
    R("tool", "Elasticsearch", RJ, "Full-text search through an inverted index."),
    R("tool", "Kafka", RJ, "Message queue used in most larger designs."),
]
PLAYBOOK = [
    {"name": "Run a system design interview", "when": "in the interview",
     "steps": ["Draw user, API, server and database.", "Name the endpoints the product needs.", "Pick the database by joins, consistency and read or write load.",
               "Add a load balancer and more servers for scale.", "Add replicas, shards, cache and queues only where the load asks for them.",
               "Walk through what happens when each part fails."]},
    {"name": "Release safely", "when": "every deploy",
     "steps": ["Test in staging.", "Release to 5% of users.", "Watch the metrics, then widen step by step.", "Roll back at once if something looks wrong."]},
]
GLOSSARY = [
    {"term": "Load balancer", "def": "Spreads incoming requests over several servers."},
    {"term": "ACID", "def": "Atomicity, consistency, isolation and durability: the promises a database makes about transactions."},
    {"term": "Write-ahead log", "def": "An append-only record of changes that a database replays after a crash."},
    {"term": "Compaction", "def": "Merging sorted files in the background and keeping only the newest values."},
    {"term": "Inverted index", "def": "A list that goes from each word to the documents containing it."},
    {"term": "gRPC", "def": "A way for services to call each other with compact binary messages."},
]
