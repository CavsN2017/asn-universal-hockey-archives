#!/usr/bin/env python3
"""Convert a Statis Pro Game Desk schema-3 export into ASN Universal Game Record v1.
Usage: python convert_gamedesk_export.py game.json > universal-game.json
The converter does NOT make a game canonical. Review status must be set separately after KEEPER approval.
"""
import json,sys,uuid
p=sys.argv[1]
g=json.load(open(p,encoding='utf-8'))
out={
 "universalGameId":"PENDING-"+str(uuid.uuid4()),"status":"test-noncanonical","sourceGameId":g.get("id"),"scheduleGameId":g.get("scheduleGameId"),
 "engine":{"id":"statis-pro-hockey","name":g.get("engine","Statis Pro Hockey")},"league":g["league"],"season":g["season"],"date":g["date"],
 "classification":"pre-reset" if g.get("countsInStandings") is False else "official","countsInStandings":g.get("countsInStandings",True),
 "finalMethod":g.get("finalMethod","Regulation"),"awayTeam":g["awayTeam"],"homeTeam":g["homeTeam"],"awayScore":g["awayScore"],"homeScore":g["homeScore"],
 "regulationPeriods":g.get("regulationPeriods",3),"periodSeconds":g.get("periodSeconds",1200),"lineScore":g.get("lineScore",{}),"teamStats":g.get("teamStats",{}),
 "scoring":g.get("scoring",[]),"penalties":g.get("penalties",[]),"faceoffs":g.get("faceoffs",[]),"players":g.get("players",{}),"goalies":g.get("goalies",{}),
 "asPlayedPersonnel":g.get("asPlayedPersonnel"),
 "statProvenance":{"team":{"SOG":"native","SV":"derived","PIM":"native","PP_OPP":"native","PP_G":"native","FOW":"native","FOL":"native"},"skater":{"GP":"derived","G":"native","A":"native","PTS":"derived","SOG":"native","PIM":"native","FOW":"native","FOL":"native"},"goalie":{"GP":"derived","GS":"derived","W":"derived","L":"derived","T":"derived","OTL":"derived","SA":"native","SV":"derived","GA":"native","SVP":"derived","GAA":"derived","SO":"derived"}},
 "extensions":{"statisPro":{"eventTimeBasis":g.get("eventTimeBasis"),"statDefinition":g.get("statDefinition"),"onTargetByTeam":{t:s.get("onTarget",0) for t,s in g.get("teamStats",{}).items()}}}
}
json.dump(out,sys.stdout,indent=2);print()
