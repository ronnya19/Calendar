from datetime import datetime, timedelta
from uuid import uuid4

# Simple ICS event builder
def create_ics_event(uid, start_dt, end_dt, summary, description, location):
    return f"""BEGIN:VEVENT
UID:{uid}
DTSTAMP:{datetime.utcnow().strftime('%Y%m%dT%H%M%SZ')}
DTSTART:{start_dt.strftime('%Y%m%dT%H%M%SZ')}
DTEND:{end_dt.strftime('%Y%m%dT%H%M%SZ')}
SUMMARY:{summary}
DESCRIPTION:{description}
LOCATION:{location}
END:VEVENT
"""

# Calendar header
ics_clean = "BEGIN:VCALENDAR\nVERSION:2.0\nPRODID:-//Leeds Cyber Events//EN\n"

# Confirmed events
confirmed_events_clean = [
    {
        "summary": "Leeds Cyber Security Conference",
        "start": datetime(2025, 10, 16, 9, 15),
        "end": datetime(2025, 10, 16, 17, 30),
        "location": "Northern Ballet, Leeds",
        "description": "Talks, exhibitor hall, networking, lunch.\nMore info: leedscybersecurityconference.co.uk"
    },
    {
        "summary": "Cyber Summit Leeds",
        "start": datetime(2025, 11, 12, 9, 0),
        "end": datetime(2025, 11, 12, 17, 0),
        "location": "Leeds Marriott Hotel",
        "description": "High-level talks, live demos, networking.\nMore info: info.aspirets.com/cyber-summit-leeds"
    }
]

# Monthly Cybrewery networking placeholders (Oct–Dec 2025)
for month in range(10, 13):
    confirmed_events_clean.append({
        "summary": "Cybrewery Networking Evening",
        "start": datetime(2025, month, 20, 18, 0),
        "end": datetime(2025, month, 20, 20, 0),
        "location": "Leeds (venue TBC)",
        "description": "Monthly informal cyber meetup.\nDetails: yorcybersec.co.uk/events"
    })

# Apprenticeship application reminders
application_events_clean = [
    ("West Yorkshire Police Apprenticeship Opens", datetime(2026, 9, 1, 9, 0)),
    ("Jet2 Cyber Apprenticeship Opens", datetime(2026, 9, 5, 9, 0)),
    ("Lloyds Cyber Apprentice Opens", datetime(2026, 9, 10, 9, 0)),
    ("Government Security Cyber Apprenticeship Opens", datetime(2026, 9, 15, 9, 0)),
    ("BAE Systems Cyber Apprenticeship Opens", datetime(2026, 9, 20, 9, 0)),
]

for title, start_time in application_events_clean:
    confirmed_events_clean.append({
        "summary": title,
        "start": start_time,
        "end": start_time + timedelta(hours=1),
        "location": "Online",
        "description": "Check company careers page for application details."
    })

# Add events to ICS
for e in confirmed_events_clean:
    ics_clean += create_ics_event(str(uuid4()), e["start"], e["end"], e["summary"], e["description"], e["location"])

# Calendar footer
ics_clean += "END:VCALENDAR"

# Save file to current working directory
ics_clean_path = "leeds_cyber_events_clean.ics"
with open(ics_clean_path, "w", encoding="utf-8") as f:
    f.write(ics_clean)

print(f"ICS calendar file created: {ics_clean_path}")
