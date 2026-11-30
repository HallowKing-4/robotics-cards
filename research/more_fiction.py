# ================= FICTION / LEGENDS (explicitly fictional) =================
TF="Hasbro / Takara Tomy (Transformers franchise)"
def fic(id,name,tagline,description,stats,facts,variant,hue,sources,short=None):
    d=dict(id=id,name=name,maker=TF,country="Cybertron (fictional)",flag="🛸",year=1984,categories=["fiction"],tier="Legend",fictional=True,
     tagline=tagline,description=description,stats=stats,facts=facts,
     image={"type":"art","kind":"mech","hue":hue,"variant":variant},sources=sources)
    if short: d["shortName"]=short
    add(**d)
TFS=[src("Wikipedia: The Transformers (TV series)",W+"The_Transformers_(TV_series)")]
fic("optimus-prime","Optimus Prime","Fictional: the truck-driving leader with the Matrix of Leadership",
 "FICTIONAL. Optimus Prime is the noble supreme commander of the Autobots in their war against the Decepticons. In the toy line and cartoon he transforms into a cab-over semi truck, and he carries the Matrix of Leadership in his chest. He first appeared in 1984. This card's art is original, not official Hasbro artwork.",
 [S("Status","FICTIONAL","character, not a real robot"),S("Faction","Autobot","leader"),S("Vehicle mode","Semi truck","said to be based on a 1980 Freightliner FL86"),S("Voice (1980s)","Peter Cullen","English")],
 ["Based on 'Battle Convoy', a transforming truck from Takara's Diaclone line; Hasbro bought the licences after the 1983 Tokyo Toy Show.","Known as Convoy in Japan; his trailer converts to a combat deck holding a scout robot named Roller.","In The Transformers: The Movie (1986) he is killed in a final fight with Megatron and passes on the Matrix."],
 "prime",215,[src("Wikipedia: Optimus Prime",W+"Optimus_Prime")]+TFS)
fic("bumblebee","Bumblebee","Fictional: the little yellow scout who became everyone's friend",
 "FICTIONAL. A small, brave Autobot scout and reconnaissance officer, Bumblebee (also called Goldbug and B-127) turns into a yellow Volkswagen Beetle in the original toys and cartoon, and a Chevrolet Camaro in the live-action films. On Earth he becomes best friends with the boy Spike Witwicky. This card's art is original.",
 [S("Status","FICTIONAL","character, not a real robot"),S("Faction","Autobot","scout"),S("Vehicle mode","VW Beetle","Camaro in films"),S("Voice (1980s)","Dan Gilvezan","English")],
 ["One of the first Transformers toys released in the US, an Autobot 'Mini-Car'.","With Wheeljack he is one of the first two Transformers to appear on screen.","Volkswagen did not allow a Beetle in the live-action film, so he became a Chevrolet Camaro."],
 "bee",48,[src("Wikipedia: Bumblebee (Transformers)",W+"Bumblebee_(Transformers)")]+TFS)
fic("starscream","Starscream","Fictional: the Decepticon jet who always wants Megatron's job",
 "FICTIONAL. A treacherous, boastful air commander and second-in-command of the Decepticons, Starscream spends nearly every episode plotting to overthrow Megatron. He transforms into a jet fighter (an F-22 Raptor in the films). The toy began as a 1983 Diaclone 'Jet Robo'. This card's art is original.",
 [S("Status","FICTIONAL","character, not a real robot"),S("Faction","Decepticon","second-in-command"),S("Vehicle mode","Fighter jet","F-22 Raptor in films"),S("Voice (1980s)","Christopher Collins","English")],
 ["His toy first appeared in the 1983 Diaclone catalog as one of two colorations of 'Jet Robo'.","In the Beast Wars series his ghost appears in a far-future timeline.","In Marvel's comics he led a criminal organisation before joining Megatron."],
 "jet",350,[src("Wikipedia: Starscream",W+"Starscream")]+TFS)
fic("soundwave","Soundwave","Fictional: the Decepticon spymaster who turns into a tape deck",
 "FICTIONAL. Megatron's loyal communications officer, Soundwave transforms into a cassette deck and keeps miniature cassette 'minions' in his chest. His toy stayed on sale through 1986, longer than most 1984 toys. This card's art is original.",
 [S("Status","FICTIONAL","character, not a real robot"),S("Faction","Decepticon","communications officer"),S("Vehicle mode","Cassette deck","Mercedes SLS AMG in Dark of the Moon"),S("Voice (1980s)","Frank Welker","English")],
 ["His toy was Takara's 'Cassette Man' Microchange figure, imported by Hasbro in 1984.","His head design served as the basis for the Decepticon faction logo.","He returned in Transformers: Dark of the Moon with his minion Laserbeak."],
 "tape",270,[src("Wikipedia: Soundwave (Transformers)",W+"Soundwave_(Transformers)")]+TFS)
fic("megatron","Megatron","Fictional: the tyrant who started life as a toy pistol",
 "FICTIONAL. Megatron is the tyrannical leader of the Decepticons and archenemy of Optimus Prime. His original 1984 toy folded into a detailed Walther P38 handgun with a scope and silencer, but US toy laws later forced Hasbro to change that, and he has since turned into tanks and aircraft. This card's art is original.",
 [S("Status","FICTIONAL","character, not a real robot"),S("Faction","Decepticon","leader"),S("Original alt-mode","Walther P38 pistol","1984 toy"),S("Voice (1980s)","Frank Welker","English")],
 ["The original Microchange toy was modelled on the gun from The Man from U.N.C.L.E.","Since the 1980s, US toy laws led Hasbro to change his alternate mode.","Voiced by Frank Welker in the 1980s cartoon and film."],
 "mega",285,[src("Wikipedia: Megatron",W+"Megatron")]+TFS)
fic("ratchet","Ratchet","Fictional: the Autobots' chief medical officer",
 "FICTIONAL. Ratchet is the Autobots' Chief Medical Officer: irreverent, party-loving, and quick to fix whatever is broken. He transforms into a white ambulance (the 1984 toy is a retool of Takara's Diaclone Onebox Ambulance) and often ends up on the front line. This card's art is original.",
 [S("Status","FICTIONAL","character, not a real robot"),S("Faction","Autobot","chief medical officer"),S("Vehicle mode","Ambulance","Nissan Cherry Vanette-based toy"),S("Voice (1980s)","Don Messick","English")],
 ["The 1984 US toy was a retool of Takara's Diaclone Car Robot No. 4 Onebox Ambulance Type.","The toy was designed to be piloted: it has a seat where its head would be, and a face sticker.","In the 1980s cartoon he served as Chief Medical Officer aboard the Ark."],
 "medic",140,[src("Transformers Wiki: Ratchet (G1)","https://tfwiki.net/wiki/Ratchet_(G1)"),src("Transformers Wiki: Ratchet toy","https://tfwiki.net/wiki/Ratchet_(G1)/toys"),src("Wikipedia: Don Messick",W+"Don_Messick")]+TFS)
