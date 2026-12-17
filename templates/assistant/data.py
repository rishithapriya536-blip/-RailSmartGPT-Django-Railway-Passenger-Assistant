# Clearly labelled demonstration records. Replace/import from an authorized provider for live use.
TRAINS = [
 {"number":"12627","name":"Karnataka Express (Demo)","source":"Bengaluru","destination":"New Delhi","departure":"19:20","arrival":"10:30 (+1 day)","days":"Daily","classes":"SL, 3A, 2A, 1A","duration":"15h 10m","fare_from":500},
 {"number":"12007","name":"Shatabdi Express (Demo)","source":"Chennai","destination":"Mysuru","departure":"06:00","arrival":"13:00","days":"Except Tue","classes":"CC, EC","duration":"7h","fare_from":650},
 {"number":"12951","name":"Mumbai Rajdhani (Demo)","source":"Mumbai","destination":"New Delhi","departure":"17:00","arrival":"08:30 (+1 day)","days":"Daily","classes":"3A, 2A, 1A","duration":"15h 30m","fare_from":1800},
 {"number":"12839","name":"Chennai Mail (Demo)","source":"Chennai","destination":"Mumbai","departure":"23:55","arrival":"04:30 (+2 days)","days":"Daily","classes":"SL, 3A, 2A","duration":"28h 35m","fare_from":550},
 {"number":"12626","name":"Kerala Express (Demo)","source":"New Delhi","destination":"Thiruvananthapuram","departure":"11:25","arrival":"15:10 (+1 day)","days":"Daily","classes":"SL, 3A, 2A","duration":"27h 45m","fare_from":600},
 {"number":"12028","name":"Shatabdi Express (Demo)","source":"Bengaluru","destination":"Chennai","departure":"06:00","arrival":"11:00","days":"Daily","classes":"CC, EC","duration":"5h","fare_from":700},
]
PNRS = {
 "1234567890":{"status":"DEMO: Confirmed sample","train":"12627 Karnataka Express","date":"2026-12-15","from":"Bengaluru","to":"New Delhi"},
 "9876543210":{"status":"DEMO: Waitlisted sample","train":"12007 Shatabdi Express","date":"2026-12-20","from":"Chennai","to":"Mysuru"},
}
