# ---- new humanoids & defense/drone cards (exec'd from build_data.py; uses add, S, art, W) ----
def src(label,url): return {"label":label,"url":url}
HT="https://"

# ================= HUMANOIDS =================
add(id="leonardo-knight",name="Leonardo's Mechanical Knight",shortName="Leonardo's Knight",maker="Leonardo da Vinci",country="Italy",flag="🇮🇹",year=1495,categories=["humanoid","research"],tier="Mythic",
 tagline="A knight of pulleys and cables, drawn five centuries before the word 'robot'",
 description="In the late 1400s, while working for the Duke of Milan, Leonardo sketched an armoured humanoid automaton whose body was meant to mimic human movements through a web of pulleys and cables. No complete drawing survives, and no one knows if the prototype he may have built around 1495 ever worked. Modern engineers pieced his scattered notes together and built working versions.",
 stats=[S("Designed","Late 15th century"),S("Patron","Ludovico Sforza, Duke of Milan"),S("Status","Design, possible prototype ≈1495","no complete drawings survive"),S("Notes rediscovered","1950s","Carlo Pedretti")],
 facts=["The design is mostly a system of pulleys that mimic human movements; Leonardo's anatomy studies (Codex Huygens) may have informed it.","Roboticist Mark Rosheim worked with Carlo Pedretti from 1993 to turn the fragmentary sketches into a CAD reconstruction; the BBC filmed his reconstruction in 2002.","The da Vinci Surgical System is believed to have been named in homage to Leonardo's work on anatomy and automation."],
 image=art("humanoid",38),
 sources=[src("Wikipedia: Leonardo's robot",W+"Leonardo%27s_robot")])

add(id="elektro",name="Elektro",maker="Westinghouse Electric Corporation",country="United States",flag="🇺🇸",year=1939,categories=["humanoid"],tier="Legendary",
 tagline="The seven-foot smoker who talked up the 1939 World's Fair",
 description="Elektro stood seven feet tall on a skeleton of steel gears, cams and motors. At the 1939 New York World's Fair he walked on voice command, rattled off around 700 words from a 78-rpm record player, blew up balloons and puffed cigarettes, and crowds came to meet him. A robot dog named Sparko joined him in 1940.",
 stats=[S("Height","7 ft (2.1 m)"),S("Weight","265 lb (120 kg)"),S("Vocabulary","≈700 words","78-rpm record player"),S("Built","1937 – 1938","Mansfield, Ohio")],
 facts=["Built by J.M. Barnett, Jack Weeks Sr., Harold Gorsuch and other Westinghouse engineers in Mansfield, Ohio.","Sparko, a robot dog that could bark, sit and beg, joined Elektro at the fair in 1940.","Elektro appeared as 'Thinko' in the 1960 film Sex Kittens Go to College; his head was later given to retiring engineer Harold Gorsuch."],
 image=art("humanoid",24),
 sources=[src("Wikipedia: Elektro",W+"Elektro")])

add(id="wabot1",name="WABOT-1",maker="Waseda University",country="Japan",flag="🇯🇵",year=1973,categories=["humanoid","research"],tier="Mythic",
 tagline="The first full-scale humanoid, and it spoke Japanese",
 description="Professor Ichiro Kato's team at Waseda University finished WABOT-1 in 1973 and gave the world its first full-scale anthropomorphic robot. It walked on two legs, gripped and carried objects in tactile-sensing hands, judged distances with artificial eyes and ears, and held a conversation in Japanese. Its builders rated its mental ability about that of a child of one and a half.",
 stats=[S("Completed","1973","project began 1970"),S("Hands / legs","WAM-4 / WL-5"),S("Walking","Static walking","hydraulic, large feet"),S("Language","Japanese conversation")],
 facts=["It combined a limb-control system, a vision system and a conversation system.","Waseda's own history calls it the first full-scale anthropomorphic robot developed in the world.","WABOT-1 is on display in the lobby of Building 63 on Waseda's Nishi-Waseda campus in Tokyo."],
 image=art("humanoid",200),
 sources=[src("Waseda Humanoid Institute: WABOT",HT+"www.humanoid.waseda.ac.jp/booklet/kato_2.html"),src("Waseda University: The Robots of Waseda",HT+"www.waseda.jp/top/en/news/88080")])

add(id="honda-p3",name="Honda P3",maker="Honda",country="Japan",flag="🇯🇵",year=1997,categories=["humanoid"],tier="Legendary",
 tagline="The self-contained walker that became ASIMO's ancestor",
 description="Honda spent a decade quietly teaching a machine to balance on two legs. P2 (December 1996) was the first self-regulating, wireless two-legged walker; P3 followed in September 1997 as a fully independent bipedal humanoid, five feet four and a hefty 287 pounds. Both paved the road to ASIMO.",
 stats=[S("Height","5 ft 4 in (1.63 m)"),S("Weight","287 lb (130 kg)"),S("P2 unveiled","Dec 1996"),S("P3 unveiled","Sep 1997")],
 facts=["The P series ran from 1993 to 2000, preceded by the secret E series and followed by ASIMO.","Honda engineers made their first two-legged robot walk in 1986 to establish stable walking technology, including steps and slopes.","P1 (1993) was kept secret until P2 was announced in 1996."],
 image=art("humanoid",350),
 sources=[src("Wikipedia: Honda P series",W+"Honda_P_series")])

add(id="hrp4c",name="HRP-4C 'Miim'",shortName="HRP-4C",maker="AIST",country="Japan",flag="🇯🇵",year=2009,categories=["humanoid","research"],tier="Epic",
 tagline="A humanoid fashion-model that can sing and dance",
 description="AIST's HRP-4C was built with the face and proportions of an average young Japanese woman. Thirty motors move her body and eight more shape her expressions. In 2009 she debuted in public; she has sung with the Vocaloid synthesizer and danced alongside human performers.",
 stats=[S("Height","158 cm (5 ft 2 in)"),S("Weight","43 kg (95 lb)","with battery"),S("Motors","30 body + 8 face"),S("First public demo","16 Mar 2009")],
 facts=["Nicknamed Miim, she sang and danced with human performers at the Digital Content Expo.","A 2011 upgrade showed noticeably more human-like walking.","She can sing using the Vocaloid vocal synthesizer."],
 image=art("humanoid",320),
 sources=[src("Wikipedia: HRP-4C",W+"HRP-4C")])

add(id="icub",name="iCub",maker="Istituto Italiano di Tecnologia",country="Italy",flag="🇮🇹",year=2004,categories=["humanoid","research"],tier="Epic",
 tagline="The open-source robot child built to learn like a toddler",
 description="About a metre tall and sized like a 3.5-year-old, iCub was designed by a European consortium and built in Genoa to study how minds develop through a body. Its designs are open source, and a lively community of researchers around the world teaches it to crawl, grasp and learn.",
 stats=[S("Height","≈1 m","size of a 3.5-year-old"),S("Project start","1 Sep 2004"),S("Funding","€8.5 million","European Commission"),S("License","Open source")],
 facts=["Designed by the RobotCub Consortium of European universities; built by the Italian Institute of Technology in Genoa.","Later revisions added smaller, more dexterous hands and lighter legs that permit walking rather than only crawling.","It was built to test how a small child's body and senses shape cognitive learning."],
 image=art("humanoid",160),
 sources=[src("Wikipedia: iCub",W+"ICub")])

add(id="rollin-justin",name="Rollin' Justin",maker="DLR",country="Germany",flag="🇩🇪",year=2009,categories=["humanoid","research"],tier="Epic",
 tagline="The catcher: a two-armed DLR robot that snags flying objects",
 description="Rollin' Justin is a wheeled, two-armed humanoid from the German Aerospace Center's (DLR) robotics institute. It can lift items from the floor, reach shelves about two metres up and, to the tech world's delight, catch objects thrown at it. Its successor, Agile Justin, learned to throw.",
 stats=[S("Introduced","2009"),S("Arms","2"),S("Reach","≈2 m high"),S("Control","Autonomous or telepresence")],
 facts=["Developed at the DLR Institute of Robotics and Mechatronics in Wessling, Germany.","It first made headlines by catching flying objects.","DLR later built Agile Justin, which can also throw objects."],
 image=art("humanoid",210),
 sources=[src("Wikipedia: Justin (robot)",W+"Justin_(robot)")])

add(id="tiangong-ultra",name="Tiangong Ultra",maker="Beijing Humanoid Robot Innovation Center",country="China",flag="🇨🇳",year=2025,categories=["humanoid"],tier="Epic",
 tagline="Winner of the world's first humanoid half marathon",
 description="On 19 April 2025, humanoids lined up in Beijing's Yizhuang district to race 21 kilometres alongside people. Tiangong Ultra, a tall, light-footed runner from the Beijing Humanoid Robot Innovation Center, crossed the line first in 2 hours 40 minutes 42 seconds.",
 stats=[S("Race time","2 h 40 min 42 s"),S("Course","21.0975 km","half marathon"),S("Height","≈1.8 m"),S("Weight","≈55 kg")],
 facts=["Held on 19 April 2025 in Beijing Yizhuang; it is described as the world's first humanoid-robot half marathon.","The center's general manager said the race showed only a small part of Tiangong's abilities."],
 image=art("humanoid",190),
 sources=[src("Beijing government: Half Marathon",HT+"english.beijing.gov.cn/latest/news/202504/t20250421_4070140.html"),src("TechNode",HT+"technode.com/2025/04/21/beijing-hosts-worlds-first-half-marathon-for-humanoid-robots-tiangong-ultra-wins-in-two-hours-40-minutes/")])

add(id="unitree-g1",name="Unitree G1",maker="Unitree Robotics",country="China",flag="🇨🇳",year=2024,categories=["humanoid","consumer"],tier="Epic",
 tagline="A foldable humanoid that cost less than a used car",
 description="Unitree's G1 shocked the industry in May 2024: a 1.32-metre humanoid with 23 to 43 joints, a price starting at $16,000, and the party trick of folding down to a stow-away 690 mm package. It is built for research and tinkering, with an EDU version for developers.",
 stats=[S("Height","1.32 m","folds to 690×450×300 mm"),S("Weight","≈35 kg"),S("Degrees of freedom","23 – 43","EDU up to 43"),S("Launch price","from $16,000","tax & shipping excluded"),S("Battery","≈2 h","9,000 mAh, quick-release")],
 facts=["Announced on 13 May 2024.","Max joint torque 120 N·m; walking speed over 2 m/s.","Perception: Intel RealSense D435 depth camera and Livox MID-360 3D lidar.","Unitree's own site later listed the base model from US $13.5K."],
 image=art("humanoid",172),
 sources=[src("Unitree: G1",HT+"www.unitree.com/g1/"),src("PR Newswire: G1 launch",HT+"www.prnewswire.com/news-releases/unitree-robotics-introduces-g1-humanoid-agent-ai-avatar-302146198.html"),src("New Atlas",HT+"newatlas.com/robotics/unitree-g1-humanoid-robot-mass-production/")])

add(id="apptronik-apollo",name="Apollo",maker="Apptronik",country="United States",flag="🇺🇸",year=2023,categories=["humanoid","service"],tier="Epic",
 tagline="A human-sized factory hand built to be built by robots",
 description="Apptronik's Apollo is a 5-foot-8, 160-pound humanoid that lifts 55 pounds and runs on swappable batteries rated at four hours each. Linear actuators work like muscle, and a force-control design lets it work safely beside people. Mercedes-Benz, GXO and Jabil have all tried it.",
 stats=[S("Height","5 ft 8 in"),S("Weight","160 lb"),S("Payload","55 lb"),S("Runtime","≈4 h per battery","swappable")],
 facts=["Unveiled on 23 August 2023 in Austin, Texas.","Mercedes-Benz announced a pilot in March 2024 for delivering assembly-kit parts.","Jabil is its manufacturing partner and also tests it in its own factory (Feb 2025).","It can be configured as a walking humanoid, a wheeled torso or a stationary torso."],
 image=art("humanoid",15),
 sources=[src("Apptronik: Apollo unveiled",HT+"apptronik.com/news-collection/apptronik-unveils-apollo"),src("Apptronik + Mercedes-Benz",HT+"apptronik.com/news-collection/apptronik-and-mercedes-benz-enter-commercial-agreement"),src("NASA Spinoff",HT+"spinoff.nasa.gov/Humanoid_Robots_Assist_Assembly_Lines")])

add(id="figure03",name="Figure 03",maker="Figure AI",country="United States",flag="🇺🇸",year=2025,categories=["humanoid","consumer"],tier="Epic",
 tagline="A humanoid that charges by stepping onto a pad",
 description="Figure 03 is designed for the home and for volume: a 5-foot-8, 61 kg electric humanoid with a 2.3 kWh torso battery. It charges wirelessly through coils in its feet, and Figure's in-house BotQ factory was initially rated for up to 12,000 robots a year.",
 stats=[S("Height","5 ft 8 in"),S("Weight","61 kg"),S("Payload","20 kg"),S("Runtime","≈5 h"),S("Top speed","1.2 m/s")],
 facts=["Announced on 9 October 2025.","2.3 kWh battery built into the torso; it charges at up to 2 kW with active cooling.","BotQ, Figure's factory, was initially rated for up to 12,000 robots per year."],
 image=art("humanoid",285),
 sources=[src("Figure: Introducing Figure 03",HT+"www.figure.ai/news/introducing-figure-03"),src("Figure: F.03 battery",HT+"www.figure.ai/news/f-03-battery-development"),src("Figure: Figure 03",HT+"www.figure.ai/figure")])

add(id="1x-neo",name="NEO",maker="1X Technologies",country="United States",flag="🇺🇸",year=2025,categories=["humanoid","consumer"],tier="Epic",
 tagline="A soft, tendon-driven home humanoid you can pre-order",
 description="NEO is built to live in a house. Its tendon-drive actuators are low-inertia and compliant, so it can be strong yet gentle: it weighs about 30 kg but can lift roughly 70 kg. Preorders opened in October 2025 for $20,000, or $499 a month.",
 stats=[S("Weight","66 lb (≈30 kg)"),S("Lift","154 lb (≈70 kg)"),S("Price","$20,000","or $499/month"),S("Preorders opened","Oct 2025")],
 facts=["Uses 1X's low-inertia 'Tendon Drive' actuation for safer, compliant motion.","Priority 2026 delivery was offered to owners who pre-ordered."],
 image=art("humanoid",330),
 sources=[src("1X: NEO",HT+"www.1x.tech/discover/neo-home-robot"),src("The Robot Report",HT+"www.therobotreport.com/1x-announces-pre-order-launch-neo-humanoid-robot/")])

add(id="liberai-leo",name="LiberAI LEO",shortName="LEO",maker="LiberAI",country="China",flag="🇨🇳",year=2026,categories=["humanoid","service"],tier="Rare",
 tagline="A wheeled humanoid that learns tea-making from human recordings",
 description="LEO is the body for LiberAI's Liber-0 world-action model, introduced in Beijing on 4 November 2026. It pairs a wheeled base with a humanoid upper body: five-fingered hands, slim forearms, 3-DOF wrists and a bending waist, with cameras placed like human eyes and wrists. In demos it folds paper, wipes surfaces and makes bubble tea on its own.",
 stats=[S("Introduced","4 Nov 2026"),S("Base","Wheeled, humanoid upper body"),S("Model","Liber-0","pretrained on 2.2M+ hours of human experience"),S("Price (est.)","$60,000 – $120,000","third-party estimate"),S("Status","Research / demo platform","no sales announced")],
 facts=["LiberAI is a Beijing startup founded in December 2025.","Its LiberSense Glove records first-person and wrist views from people, so skills transfer to LEO's matching cameras.","Specs and price come from a third-party robot database; LiberAI has not published a full spec sheet or shipping date."],
 image=art("humanoid",150),
 sources=[src("OriginOfBots: LiberAI LEO",HT+"www.originofbots.com/robot/liberai-leo-liberai")])

add(id="kawasaki-home-leo",name="Home Leo",maker="Kawasaki Heavy Industries",country="Japan",flag="🇯🇵",year=2026,categories=["quadruped","service","medical"],tier="Rare",
 tagline="A dog-shaped companion that fetches your phone and watches over you",
 description="Kawasaki Heavy Industries unveiled the Home Leo prototype in Tokyo on 6 October 2026. This dog-shaped social robot uses 'physical AI' to chat with older people, recognise its surroundings and act on its own. At the briefing it was asked where the president's phone was, answered 'It's on the table, I'll get it', and brought it over.",
 stats=[S("Status","Prototype","unveiled 6–7 Oct 2026, Tokyo"),S("Target launch","Fiscal 2028"),S("Purpose","Eldercare companion at home"),S("Price","Not announced")],
 facts=["Planned to alert family or care professionals if it notices a fall, a change in health or a fire hazard.","It will learn each user's preferences in food, clothing and housing to hold tailored conversations.","Kawasaki plans to work with health and industry ministries, local governments, care facilities and AI companies."],
 image=art("dog",340),
 sources=[src("The Japan Times (Jiji), 7 Oct 2026",HT+"www.japantimes.co.jp/business/2026/10/07/companies/kawasaki-heavy-industries-dog-robots/")])

# ================= DRONES & DEFENSE =================
add(id="mq1-predator",name="MQ-1 Predator",maker="General Atomics",country="United States",flag="🇺🇸",year=1994,categories=["drone","defense"],tier="Legendary",
 tagline="The propeller-driven drone that changed what 'airpower' means",
 description="The Predator first took off in the Mojave Desert in July 1994 and became the best-known remotely piloted aircraft in the world. A Rotax-powered propeller plane, it could fly 400 nautical miles to a target, loiter for around 14 hours and return, beaming back live video to operators far away.",
 stats=[S("First flight","3 Jul 1994","El Mirage, California"),S("Mission radius","≈400 nmi to target"),S("Loiter","≈14 hours"),S("Class","MALE UAS","USAF 'Tier II'")],
 facts=["Launched and recovered by a small team, then handed to a remote mission-control element.","Iraqi insurgents once intercepted its unencrypted video feeds with a $26 piece of Russian software called SkyGrabber."],
 image=art("aircraft",212),
 sources=[src("Wikipedia: MQ-1 Predator",W+"General_Atomics_MQ-1_Predator")])

add(id="mq9-reaper",name="MQ-9 Reaper",maker="General Atomics",country="United States",flag="🇺🇸",year=2001,categories=["drone","defense"],tier="Legendary",
 tagline="Predator's bigger, faster successor, the first 'hunter-killer' drone",
 description="The Reaper (Predator B) is a larger, turboprop-powered cousin of the Predator that can carry about 15 times its ordnance payload and cruise at roughly three times its speed. It is the first hunter-killer UAV designed for long-endurance surveillance, and has been developed into the MQ-9B SkyGuardian and SeaGuardian.",
 stats=[S("Proof-of-concept first flight","2 Feb 2001","Predator B-001"),S("Avg unit cost","≈$34 million","2025 dollars"),S("Payload vs MQ-1","≈15×"),S("Speed vs MQ-1","≈3×")],
 facts=["The MQ-9B SkyGuardian is sold abroad; in 2019 the US State Department approved a $600 million sale of four to Belgium.","Variants named by General Atomics: SkyGuardian (land) and SeaGuardian (maritime)."],
 image=art("aircraft",8),costUsd=34_000_000,
 sources=[src("Wikipedia: MQ-9 Reaper",W+"General_Atomics_MQ-9_Reaper")])

add(id="rq4-global-hawk",name="RQ-4 Global Hawk",maker="Northrop Grumman",country="United States",flag="🇺🇸",year=1998,categories=["drone","defense"],tier="Legendary",
 tagline="A high-altitude eye that circles above the weather",
 description="Global Hawk is a jet-powered, remotely piloted surveillance aircraft built to fly very high and very long, collecting intelligence over huge areas. It took its first flight in 1998 at Edwards Air Force Base and entered service in 2001, but its price tag grew from $10 million to well over $100 million per aircraft.",
 stats=[S("First flight","28 Feb 1998","Edwards AFB"),S("Flyaway cost","$131.4 million","2013"),S("Cost per flight hour","$40,600","2010"),S("Block 20 payload","3,000 lb (1,360 kg)","internal")],
 facts=["The first ten aircraft had a flyaway cost of $10 million each in 1994; by 2001 it was $60.9 million.","In 2008 Northrop Grumman's RQ-4N won a $1.16 billion US Navy contract.","Cost overruns cut the planned buy from 63 aircraft to 45."],
 image=art("aircraft",196),costUsd=131_400_000,
 sources=[src("Wikipedia: RQ-4 Global Hawk",W+"Northrop_Grumman_RQ-4_Global_Hawk")])

add(id="bayraktar-tb2",name="Bayraktar TB2",maker="Baykar",country="Turkey",flag="🇹🇷",year=2014,categories=["drone","defense"],tier="Epic",
 tagline="Turkey's export-hit drone with a million flight hours",
 description="A single-engine, propeller-driven medium-altitude drone from Baykar, the TB2 made its maiden flight in August 2014 and went on to become the world's most produced and exported combat UAV. By December 2024 TB2s had logged a million flight hours worldwide.",
 stats=[S("Maiden flight","Aug 2014"),S("Flight hours","1 million","by Dec 2024"),S("Crew","3","pilot, payload operator, mission commander"),S("Camera","ASELFLIR-500","≈52 kg")],
 facts=["It is described as the first UCAV to perform a barrel roll and autonomous spin recovery.","37 Turkish TB2s flew more than 1,551 hours over the 2023 Turkey–Syria earthquake zone."],
 image=art("aircraft",350),
 sources=[src("Wikipedia: Bayraktar TB2",W+"Baykar_Bayraktar_TB2")])

add(id="switchblade",name="Switchblade",maker="AeroVironment",country="United States",flag="🇺🇸",year=2011,categories=["drone","defense"],tier="Epic",
 tagline="A backpack drone that flies, watches, then dives",
 description="Switchblade is a family of man-portable loitering munitions, small enough to fit in a backpack. The original, introduced in 2011, was renamed Switchblade 300 when the much larger, anti-armour Switchblade 600 arrived in 2020.",
 stats=[S("Introduced","2011"),S("Block 10C length","2 ft (610 mm)"),S("Weight (Block 10C)","6 lb (2.7 kg)","with case and launcher"),S("Larger variant","Switchblade 600","unveiled Oct 2020")],
 facts=["More than 4,000 were deployed in Afghanistan from introduction to the end of Operation Enduring Freedom.","In October 2020 AeroVironment and Kratos announced a project for a mothership drone to carry Switchblade 300s."],
 image=art("quad",25),
 sources=[src("Wikipedia: AeroVironment Switchblade",W+"AeroVironment_Switchblade")])

add(id="packbot",name="PackBot",maker="iRobot / Endeavor Robotics",country="United States",flag="🇺🇸",year=2002,categories=["defense","research"],tier="Epic",
 tagline="The tracked robot that searched the rubble at Ground Zero",
 description="PackBot is a tough, tracked robot built to go where people shouldn't. iRobot's engineers sent PackBots into the World Trade Center rubble in 2001; the robots were deployed with US troops from 2002, and more than 2,000 served in Iraq and Afghanistan. In 2011 they were the first to assess the damaged Fukushima nuclear plant.",
 stats=[S("First troop deployment","2002"),S("PackBot 510 speed","5.8 mph (9.3 km/h)"),S("Scout weight","≈18 kg (40 lb)"),S("Units used","2,000+","Iraq & Afghanistan")],
 facts=["Used to search debris at the World Trade Center after 9/11 (2001).","A 2014 FIFA World Cup security deal for 12 host cities totalled $7.2 million.","Endeavor Robotics was formed in 2016 from iRobot's military unit."],
 image=art("tank",100),
 sources=[src("Wikipedia: PackBot",W+"PackBot")])

add(id="talon-robot",name="TALON",maker="Foster-Miller / QinetiQ North America",country="United States",flag="🇺🇸",year=2000,categories=["defense"],tier="Rare",
 tagline="A 100-pound tracked robot for the jobs nobody wants",
 description="TALON is a remotely operated, tracked robot used for reconnaissance and explosive-ordnance disposal. It has been in military service since 2000, starting with clearing munitions in Bosnia, and worked for 45 days at Ground Zero after 9/11 without electronic failure.",
 stats=[S("In service since","2000"),S("Weight","< 100 lb (45 kg)","recon version 60 lb"),S("Operator range","≈1,200 m"),S("Battery","≈8.5 h","normal speed")],
 facts=["The armed SWORDS variant, three units sent to Iraq in August 2007, was the first deployment of gun-carrying robots; the weapons were not authorised for combat and were not used.","It transmits colour, black-and-white, infrared or night-vision video."],
 image=art("tank",50),
 sources=[src("Wikipedia: Foster-Miller TALON",W+"Foster-Miller_TALON")])

add(id="shahed-136",name="Shahed 136 (Geran-2)",shortName="Shahed 136",maker="HESA",country="Iran",flag="🇮🇷",year=2021,categories=["drone","defense"],tier="Rare",
 tagline="A cheap, one-way delta-wing drone that reshaped modern drone warfare",
 description="The Shahed 136 is an Iranian one-way attack drone first shown publicly in December 2021. It is also produced in Russia as the Geran-2. Its estimated range runs from about 1,000 to 2,500 km, depending on the source.",
 stats=[S("Length","3.5 m"),S("Wingspan","2.5 m"),S("Weight","≈200 kg"),S("Warhead (est.)","30 – 50 kg"),S("Range (est.)","970 – 2,500 km","published estimates vary")],
 facts=["First public footage was released in December 2021.","Recovered wreckage has been found carrying SIM cards and 4G modems of the kind used in mobile phones."],
 image=art("aircraft",5),
 sources=[src("Wikipedia: HESA Shahed 136",W+"HESA_Shahed_136")])

add(id="skydio-x10",name="Skydio X10",maker="Skydio",country="United States",flag="🇺🇸",year=2023,categories=["drone","defense"],tier="Rare",
 tagline="A quadcopter that sees in the dark and flies itself around obstacles",
 description="Skydio's X10, introduced in September 2023, is a compact, rugged quadcopter for first responders and military users. It carries 48 MP zoom and 64 MP cameras plus a thermal imager, resists dust and rain (IP55) and flies with Skydio's zero-light autonomy.",
 stats=[S("Introduced","Sep 2023"),S("Weather rating","IP55"),S("Thermal camera","640×512 FLIR Boson+"),S("Control","Radio or 5G cellular")],
 facts=["Produced in India by AeroArc as well as in the United States.","Variants include a low-light version with a 2,800-lumen flashlight."],
 image=art("quad",190),
 sources=[src("Wikipedia: Skydio X10",W+"Skydio_X10")])

add(id="black-hornet",name="Black Hornet Nano",shortName="Black Hornet",maker="Prox Dynamics (now Teledyne FLIR)",country="Norway",flag="🇳🇴",year=2014,categories=["drone","defense"],tier="Epic",
 tagline="A helicopter small enough to hold in one hand",
 description="The Black Hornet is a palm-sized spy helicopter that fits on a soldier's belt. At around 16 cm long and 18 grams, it gives troops a quick peek around a corner or over a wall. A kit contains two, so one charges while the other flies.",
 stats=[S("Size","16 × 2.5 cm"),S("Weight","18 g"),S("Hover time","≈20–25 min"),S("Link range","1.6 km","2014 night-vision version")],
 facts=["Teledyne FLIR bought Prox Dynamics in 2016 for $134 million.","Operators can be trained to fly it in about 20 minutes.","The UK's Brigade Reconnaissance Force used it in Afghanistan."],
 image=art("quad",70),
 sources=[src("Wikipedia: Black Hornet Nano",W+"Teledyne_FLIR_Black_Hornet")])

add(id="x47b",name="X-47B",maker="Northrop Grumman",country="United States",flag="🇺🇸",year=2011,categories=["drone","defense"],tier="Legendary",
 tagline="The tailless drone that learned to work an aircraft carrier",
 description="The X-47B is a tailless, jet-powered demonstrator designed to prove that an unmanned aircraft could operate from a carrier. It first flew in 2011 and, by 2015, was integrated into carrier operations alongside manned aircraft; the test programme was declared complete in May 2015.",
 stats=[S("First flight","2011"),S("Program cost","≈$813 million","Jan 2012 estimate"),S("Initial contract","$635.8 million","2007"),S("Test program ended","May 2015")],
 facts=["Built to be the same size and weight as a projected operational aircraft, with a full-sized weapons bay.","Its predecessor, the X-47A Pegasus, first flew in 2003.","A June 2014 Navy payment of $63 million funded post-demonstration development."],
 image=art("aircraft",226),costUsd=813_000_000,
 sources=[src("Wikipedia: Northrop Grumman X-47B",W+"Northrop_Grumman_X-47B")])

add(id="mq25-stingray",name="MQ-25 Stingray",maker="Boeing",country="United States",flag="🇺🇸",year=2019,categories=["drone","defense"],tier="Epic",
 tagline="A flying gas station for the US Navy's carriers",
 description="The MQ-25 is a carrier-based refuelling drone, chosen in August 2018 so that Navy fighters wouldn't burn their own range tanking each other. It first flew on 19 September 2019, and the Navy hopes it can deliver 15,000 lb of fuel to four to six aircraft at 500 nautical miles.",
 stats=[S("First flight","19 Sep 2019"),S("Dev. contract","$805 million","four aircraft"),S("Fuel goal","15,000 lb","to 4–6 aircraft at 500 nmi"),S("Test squadron","VUQ-10","est. 1 Oct 2022")],
 facts=["The Navy awarded Boeing the contract on 30 August 2018.","The program could expand to $13 billion overall with 72 aircraft.","VUQ-10 was set up at NAS Patuxent River, Maryland."],
 image=art("aircraft",246),costUsd=805_000_000,
 sources=[src("Wikipedia: Boeing MQ-25 Stingray",W+"Boeing_MQ-25_Stingray")])

add(id="sea-hunter",name="Sea Hunter",maker="Leidos / DARPA / US Navy",country="United States",flag="🇺🇸",year=2016,categories=["marine","defense","drone"],tier="Epic",
 tagline="A crewless 132-foot trimaran that can cross an ocean",
 description="Sea Hunter, a 132-foot trimaran, was christened in Portland, Oregon in April 2016 as part of DARPA's submarine-tracking programme. Without any crew it can sail 'transoceanic' distances: 10,000 nautical miles on one fill of fuel. It has no room for people to stay aboard.",
 stats=[S("Length","132 ft (40 m)"),S("Weight","135 tons","incl. 40 tons fuel"),S("Top speed","27 knots"),S("Prototype cost","$20 million"),S("Range","10,000 nmi","at 12 knots")],
 facts=["Christened 7 April 2016 in Portland, Oregon.","Development was handed from DARPA to the Office of Naval Research in early 2018.","Its trimaran hull gives stability without a weighted keel."],
 image=art("vessel",200),costUsd=20_000_000,
 sources=[src("Wikipedia: Sea Hunter",W+"Sea_Hunter")])

add(id="orca-xluuv",name="Orca XLUUV",shortName="Orca",maker="Boeing / HII",country="United States",flag="🇺🇸",year=2019,categories=["marine","defense"],tier="Rare",
 tagline="A submarine with no one inside that can stay out for months",
 description="Orca is an extra-large uncrewed undersea vehicle being built by Boeing and Huntington Ingalls for the US Navy. It shares a 51-foot length with Boeing's Echo Voyager, can take a 34-foot payload module and aims for months-long endurance. Its Navy contract began in February 2019.",
 stats=[S("Length","51 ft (16 m)","up to 85 ft with payload module"),S("Max payload module","8 tonnes"),S("Max speed","8 knots"),S("Range","up to 6,500 mi"),S("Contract","$43 million","Feb 2019, four vehicles")],
 facts=["Typical service speed is about 3 knots, which gives the long range quoted.","Based on Boeing's earlier Echo Voyager autonomous vehicle."],
 image=art("sub",230),
 sources=[src("Wikipedia: Orca (AUV)",W+"Orca_(AUV)")])

add(id="uran9",name="Uran-9",maker="JSC 766 UPTK / Kalashnikov Concern",country="Russia",flag="🇷🇺",year=2019,categories=["defense"],tier="Rare",
 tagline="A tracked combat robot that met the realities of war",
 description="Uran-9 is a Russian tracked unmanned combat ground vehicle with a 30 mm autocannon and anti-tank missiles. It entered military service in January 2019 after trials in Syria, where a defence-ministry report said it performed poorly, though an industry source claimed good results.",
 stats=[S("Entered service","Jan 2019"),S("Gun","2A72 30 mm cannon"),S("Missiles","4 ATGMs"),S("First exercise use","Aug 2021")],
 facts=["Used in Vostok 2018 drills and in Zapad-2021 alongside the Nerekhta robot.","Developers said they would extend its range, reaction time and data bandwidth."],
 image=art("tank",5),
 sources=[src("Wikipedia: Uran-9",W+"Uran-9")])

add(id="mq28-ghost-bat",name="MQ-28 Ghost Bat",maker="Boeing Australia",country="Australia",flag="🇦🇺",year=2021,categories=["drone","defense"],tier="Epic",
 tagline="A stealthy 'loyal wingman' built in Australia",
 description="The Ghost Bat is a stealthy, multirole drone designed to fly alongside crewed fighters for the Royal Australian Air Force. Its first test flight was on 27 February 2021 at Woomera; by October 2024 eight Block 1 aircraft had been built and flown for more than 100 hours.",
 stats=[S("First flight","27 Feb 2021","RAAF Woomera"),S("Block 1 built","8","as of Oct 2024"),S("Investment","A$600 million+","Loyal Wingman program"),S("Further funding","≈A$1.4 billion","announced 9 Dec 2025")],
 facts=["Previously known as the Boeing Airpower Teaming System.","The Australian government added A$400 million in Feb 2024 for three Block 2 aircraft."],
 image=art("aircraft",172),
 sources=[src("Wikipedia: Boeing MQ-28 Ghost Bat",W+"Boeing_MQ-28_Ghost_Bat")])

add(id="xq58-valkyrie",name="XQ-58 Valkyrie",maker="Kratos Defense",country="United States",flag="🇺🇸",year=2019,categories=["drone","defense"],tier="Epic",
 tagline="A low-cost stealth wingman launched from a trailer",
 description="Kratos's Valkyrie is an experimental, stealthy 'loyal wingman' drone designed for the US Air Force's Low Cost Attritable Strike Demonstrator programme. It first flew on 5 March 2019 at Yuma Proving Ground. Its goal is to be cheap enough to risk, and it can launch from shipping containers and truck trailers.",
 stats=[S("First flight","5 Mar 2019","Yuma Proving Ground"),S("Target unit cost","≈$4 million","at 50 per year; projection"),S("Variants","3","rail, trolley, runway"),S("Launch","Rail, trolley or runway")],
 facts=["In March 2021 it released a 27 lb Area-I Altius-600 small drone from its internal bay.","Cost is a projection: possibly under $2 million if more than 100 airframes are built per year."],
 image=art("aircraft",300),costUsd=4_000_000,
 sources=[src("Wikipedia: Kratos XQ-58 Valkyrie",W+"Kratos_XQ-58_Valkyrie")])
