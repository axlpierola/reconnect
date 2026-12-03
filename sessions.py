# Real AWS re:Invent 2026 sessions and events (Las Vegas, Nov 30 - Dec 4, 2026). Times are PT.
# Compiled from public agendas. Where the time or room is not published, use "See AWS Events app".
# (id, code, title, time, venue, kind)
APP = "See AWS Events app"
_RAW = [
 # Keynotes
 ("", "Developer Keynote", "Mon Nov 30, 7:30-8:45 PM", "The Venetian", "keynote"),
 ("KEY002", "CEO Keynote with Matt Garman", "Tue Dec 1, 8:30-10:30 AM", "The Venetian", "keynote"),
 ("KEY003", "Data & AI Keynote with Swami Sivasubramanian", "Wed Dec 2, 8:30-10:00 AM", "The Venetian", "keynote"),
 ("", "Partner Keynote", "Wed Dec 2, 3:00-4:00 PM", "The Venetian", "keynote"),
 ("KEY005", "Technical Innovations Keynote", "Thu Dec 3, 8:30-10:00 AM", "The Venetian", "keynote"),
 # Security
 ("SEC302", "Security governance for AI workloads", "Mon Nov 30, 10:00 AM", "Wynn", "session L300"),
 ("SEC328", "AI guardrails without slowing teams down", "Tue Dec 1, 11:30 AM", APP, "session L300"),
 ("SEC323", "Workshop: ransomware recovery", "Tue Dec 1, 3:30 PM", APP, "workshop L300"),
 ("SEC303", "Network security for agentic workloads", "Wed Dec 2, 10:00 AM", APP, "session L300"),
 ("SEC003", "The Old Security Playbook Is Dead (Amy Herzog, AWS CISO)", "Thu Dec 3, 1:00-2:00 PM", "Wynn, Bandol 1", "main stage"),
 ("SEC207", "Balancing trust and agility: payment cryptography in the cloud with Capital One", "Thu Dec 3, 2:30-2:50 PM", "Wynn", "session L200"),
 ("", "Security Focus Day (advanced workshops and security cohort activities)", "Thu Dec 3, 8:00 AM-5:30 PM", "Wynn", "themed day"),
 # AI, data, industry (times not published in the compiled agenda)
 ("AIM204", "The AWS AI stack end to end", "Check app", APP, "session L200"),
 ("AIM212", "Agents in production with AgentCore (Nasdaq case)", "Check app", APP, "session L200"),
 ("AIM216", "AI that reads documents (invoices, contracts, deeds) with Amazon Textract", "Check app", APP, "session L200"),
 ("AIM319", "How to measure the ROI of AI", "Check app", APP, "session L300"),
 ("AIM363", "Governed data products for AI", "Check app", APP, "session L300"),
 ("AIM369", "Agents that run business processes", "Check app", APP, "session L300"),
 ("AIM391", "John Deere: continuous AI governance", "Check app", APP, "session L300"),
 ("HMC303", "Where to run AI: Region, Local Zones or AI Factories", "Check app", APP, "session L300"),
 ("IND3331", "Agentic supply chains: Coca-Cola Andina, Nordstrom, Mondelez", "Check app", APP, "session L300"),
 # Official AWS activities
 ("WOC103", "Women of the Cloud Networking Reception", "Mon Nov 30, 3:00-5:00 PM", "Wynn / Encore", "networking"),
 ("AWS009", "Expo Welcome Reception", "Mon Nov 30, 4:00-7:00 PM", "Venetian Expo", "networking"),
 ("ACT053", "AWS re:Invent 5K Race", "Tue Dec 1, 6:30-8:30 AM", "Allegiant Stadium", "activity"),
 ("", "Cloud Financial Management kiosk with FinOps Foundation (AWS Village)", "Tue Dec 1, 4:30-6:00 PM", "Venetian Expo", "expo"),
 ("", "Networking Receptions with peers and AWS Partners", "Tue Dec 1, 6:00-8:00 PM", "Caesars Palace, The Venetian", "networking"),
 ("ACT001", "Trivia Night with Jeff Barr", "Tue Dec 1, 7:00-9:00 PM", "TAP Sports Bar, MGM Grand", "activity"),
 ("AWS010", "Happy Hour in Expo", "Wed Dec 2, 4:30-6:00 PM", "Venetian Expo", "networking"),
 ("ACT159", "Building Together Reception", "Wed Dec 2, 6:00-8:00 PM", "Tableau, Wynn", "networking"),
 ("ACT017", "In This Together Networking Reception (AWS & Deloitte)", "Wed Dec 2, 6:00-8:00 PM", "Madame Tussauds, Venetian", "networking"),
 ("", "Networking Receptions with peers and AWS Partners", "Wed Dec 2, 6:00-8:00 PM", "Caesars Palace, The Venetian, Wynn/Encore", "networking"),
 ("ACT066", "re:Play party (shuttles from 6:15 PM)", "Thu Dec 3, 6:30-10:30 PM", "Allegiant Stadium", "party"),
 ("", "AWS for Industries Pavilion (booth 111)", "Tue-Thu, Expo hours (Tue/Wed 10 AM-6 PM, Thu 10 AM-4 PM)", "Venetian Expo", "expo"),
 # Third-party events (public listing: conferenceparties.com/reinvent2026)
 ("", "ProsperOps & Flexera FinOps Leaders Dinner", "Sun Nov 29, 5:30-8:00 PM", "Delmonico, Venetian", "partner event"),
 ("", "Stripe Day Party", "Mon Nov 30, 8:00 AM-2:00 PM", "Mon Ami Gabi, Paris", "partner event"),
 ("", "nOps & AWS: From AI Spend to Business Value", "Mon Nov 30, 6:00-8:30 PM", "SW Steakhouse, Wynn", "partner event"),
 ("", "Thoughtworks Exec Breakfast: ROI of Agentic Engineering", "Tue Dec 1, 8:00-10:00 AM", "The Westin", "partner event"),
 ("", "Arrow: Race to Revenue", "Tue Dec 1, 6:00-9:00 PM", "F1 Arcade, Caesars Palace", "partner event"),
 ("", "Devoteam, AWS & Wiz Executive Reception", "Tue Dec 1, 8:00-10:00 PM", "Brasserie B, Caesars Palace", "partner event"),
 ("", "Datadog Public Sector Breakfast", "Wed Dec 2, 7:00-8:25 AM", "Bazaar Meat, Palazzo", "partner event"),
 ("", "G2 & Tackle.io at Sphere", "Wed Dec 2, 4:00-6:30 PM", "Sphere", "partner event"),
 ("", "WorkSpan Night Cap (co-sell / ACE)", "Wed Dec 2, 9:00 PM-12:00 AM", "Rockhouse, Venetian", "partner event"),
 ("", "PCAN.cloud AWS PALs Brunch", "Thu Dec 3, 9:00-11:00 AM", "Near the Venetian", "partner event"),
 ("", "Elastic & AWS SPARK Partners Lunch", "Thu Dec 3, 12:00-1:30 PM", "CUT, Venetian", "partner event"),
]
SESSIONS = [dict(id=i + 1, code=c, title=t, time=tm, venue=v, kind=k) for i, (c, t, tm, v, k) in enumerate(_RAW)]
