import json
meta=json.load(open("imgmeta.json"))
W="https://en.wikipedia.org/wiki/"
def S(l,v,n=None):
    d={"label":l,"value":v}
    if n: d["note"]=n
    return d
def photo(k,pos="center",studio=False,note=None):
    m=meta[k]
    d={"type":"photo","src":f"art/{k}.webp","position":pos,"studio":studio,"credit":{"title":m["title"],"author":m["author"],"license":m["license"],"licenseUrl":m.get("licenseUrl"),"source":m["source"]}}
    if m["alpha"]: d["transparent"]=True
    if note: d["note"]=note
    return d
def art(kind,hue): return {"type":"art","kind":kind,"hue":hue}
R=[]
def add(**k): R.append(k)

add(id="unimate",name="Unimate",maker="Unimation",country="United States",flag="🇺🇸",year=1961,categories=["industrial"],tier="Mythic",
 tagline="The first industrial robot",
 description="A hydraulic, programmable arm installed in 1961 on a General Motors line in Ewing Township, New Jersey. It moved hot die castings and welded them onto car bodies, dangerous work for people.",
 stats=[S("Weight","4,000 lb (≈1,800 kg)"),S("Degrees of freedom","5"),S("Actuation","Hydraulic"),S("Core patent","US 2,988,237 (granted 1961)")],
 facts=["George Devol filed the patent on 10 Dec 1954; it was granted on 13 Jun 1961.","Devol and Joseph Engelberger founded Unimation in 1962 in Danbury, Connecticut, the world's first robotics company.","Devol's patented design could be taught by moving the gripper by hand, recording positions on a magnetic drum.","A Unimate famously poured a beer and knocked a golf ball into a cup on The Tonight Show with Johnny Carson.","Inducted into the Robot Hall of Fame in 2003."],
 image=photo("unimate","60% 50%"),
 sources=[{"label":"Wikipedia: Unimate","url":W+"Unimate"},{"label":"Wikipedia: Unimation","url":W+"Unimation"}])

add(id="shakey",name="Shakey",maker="SRI International",country="United States",flag="🇺🇸",year=1966,categories=["research"],tier="Mythic",
 tagline="The first mobile robot that reasoned about its own actions",
 description="Shakey could break a command into steps and plan how to carry it out, merging logical reasoning with physical action. Built at SRI's Artificial Intelligence Center, it shaped decades of AI and robotics research.",
 stats=[S("Height","1.75 m (69 in)"),S("Development","1966 – 1972"),S("Sensors","TV camera, optical rangefinder, bump detectors"),S("Brain","Off-board SDS-940, later PDP-10 / PDP-15")],
 facts=["Research for Shakey produced the A* search algorithm, the Hough transform and the visibility-graph method.","Its STRIPS planner became a foundation of automated planning.","The name came from its tendency to shake as it moved.","SRI's Shakey was dedicated as an IEEE Milestone in 2017 and is held by the Computer History Museum."],
 image=photo("shakey","50% 40%"),
 sources=[{"label":"Wikipedia: Shakey the robot","url":W+"Shakey_the_robot"},{"label":"Computer History Museum","url":"https://www.computerhistory.org/collections/catalog/X279.83"}])

add(id="canadarm",name="Canadarm",maker="Spar Aerospace / Canadian Space Agency",country="Canada",flag="🇨🇦",year=1981,categories=["space"],tier="Legendary",
 tagline="The Space Shuttle's iconic robotic arm",
 description="Canada's Shuttle Remote Manipulator System deployed, maneuvered and captured payloads from the orbiter's bay. It first flew on STS-2 in 1981 and served for three decades.",
 stats=[S("Length","15.2 m (50 ft)"),S("Diameter","38 cm"),S("Mass","410 kg (arm); 450 kg (system)"),S("Degrees of freedom","6")],
 facts=["First tested in orbit on Space Shuttle Columbia's STS-2 mission in 1981; first operational use on STS-3.","Retired in July 2011 after STS-135, the 90th and final Shuttle mission it supported.","After the Columbia disaster it was paired with the Orbiter Boom Sensor System to inspect the shuttle's heat shield.","It grew into Canada's family of space robotics, including Canadarm2 and Dextre."],
 image=photo("canadarm","55% 45%"),
 sources=[{"label":"Wikipedia: Canadarm","url":W+"Canadarm"},{"label":"Canadian Space Agency","url":"https://www.asc-csa.gc.ca/eng/canadarm/about.asp"}])

add(id="sojourner",name="Sojourner",maker="NASA / JPL",country="United States",flag="🇺🇸",year=1997,categories=["space"],tier="Legendary",
 tagline="The first wheeled vehicle to operate on Mars",
 description="A small six-wheeled rover that rolled off the Mars Pathfinder lander in July 1997 and proved wheeled exploration of another planet was possible.",
 stats=[S("Size","65 × 48 × 30 cm"),S("Mass","10.6 kg"),S("Top speed","1 cm/s"),S("Active on Mars","83 sols (85 Earth days)"),S("Power","13 W solar panel")],
 facts=["Landed on 4 July 1997 in Ares Vallis, Chryse Planitia, riding on Mars Pathfinder.","It outlived its planned 7-sol mission by a wide margin.","It never strayed far from the lander, which relayed its communications to Earth.","Last contact came on 27 September 1997."],
 image=photo("sojourner","50% 55%"),
 sources=[{"label":"Wikipedia: Sojourner (rover)","url":W+"Sojourner_(rover)"},{"label":"NASA: Mars Pathfinder","url":"https://science.nasa.gov/mission/mars-pathfinder/"}])

add(id="opportunity",name="Opportunity",maker="NASA / JPL",country="United States",flag="🇺🇸",year=2004,categories=["space"],tier="Epic",
 tagline="Designed for 90 sols. Lasted 14 years.",
 description="One of two Mars Exploration Rovers, Opportunity landed in Meridiani Planum in January 2004 and kept driving for more than 14 years, far past its plan.",
 stats=[S("Mass","185 kg"),S("Distance driven","45.16 km"),S("Active on Mars","5,111 sols (14 yr 138 d)"),S("Designed life","90 sols"),S("Landed","25 Jan 2004")],
 facts=["It operated for 57 times its designed lifespan.","Highlights include finding the Heat Shield Rock meteorite and exploring Victoria crater.","Its last contact with NASA was on 10 June 2018, during a planet-wide dust storm; the mission was declared complete on 13 Feb 2019."],
 image=photo("opportunity","50% 40%",note="Artist's concept of a Mars Exploration Rover"),
 sources=[{"label":"Wikipedia: Opportunity (rover)","url":W+"Opportunity_(rover)"},{"label":"NASA Mars Exploration Rovers","url":"https://science.nasa.gov/mission/mars-exploration-rovers-spirit-and-opportunity/"}])

add(id="curiosity",name="Curiosity",maker="NASA / JPL",country="United States",flag="🇺🇸",year=2012,categories=["space"],tier="Legendary",
 tagline="A nuclear-powered science lab on six wheels",
 description="The car-sized rover of NASA's Mars Science Laboratory landed in Gale crater and has been climbing Mount Sharp for over a decade, well past its two-year primary mission.",
 stats=[S("Mass","899 kg"),S("Size","2.9 × 2.7 × 2.2 m"),S("Wheels","6 × 50 cm","rocker-bogie suspension"),S("Power","MMRTG, ~100 W"),S("Landed","6 Aug 2012")],
 facts=["Launched from Cape Canaveral on 26 Nov 2011 and travelled about 560 million km to Mars.","It touched down less than 2.4 km from the center of its target.","Its wheels are scaled-up versions of those used by the Mars Exploration Rovers."],
 image=photo("curiosity","50% 45%"),
 sources=[{"label":"Wikipedia: Curiosity (rover)","url":W+"Curiosity_(rover)"},{"label":"NASA Mars Science Laboratory","url":"https://science.nasa.gov/mission/msl-curiosity/"}])

add(id="perseverance",name="Perseverance",maker="NASA / JPL",country="United States",flag="🇺🇸",year=2021,categories=["space"],tier="Legendary",
 tagline="Collecting the first samples meant for return from Mars",
 description="Perseverance explores Jezero Crater, a former lake delta, drilling and sealing rock cores in tubes that could one day be brought to Earth.",
 stats=[S("Mass","1,025 kg"),S("Length","≈3 m"),S("Wheels","6","independently motorized"),S("Science instruments","7"),S("Cameras","19"),S("Sample tubes","43 (5 are witness tubes)"),S("Landed","18 Feb 2021")],
 facts=["Launched on 30 Jul 2020 atop an Atlas V and carried the Ingenuity helicopter to Mars.","Its MOXIE experiment produced 122 g of oxygen from Martian carbon dioxide.","In July 2024 it found the Cheyava Falls rock, containing a possible biosignature."],
 image=photo("perseverance","50% 50%"),
 sources=[{"label":"Wikipedia: Perseverance (rover)","url":W+"Perseverance_(rover)"},{"label":"NASA: Rover components","url":"https://science.nasa.gov/mission/mars-2020-perseverance/rover-components/"}])

add(id="ingenuity",name="Ingenuity",maker="NASA / JPL",country="United States",flag="🇺🇸",year=2021,categories=["drone","space"],tier="Mythic",
 tagline="First powered, controlled flight on another planet",
 description="A 1.8 kg technology demonstrator that flew on Mars on 19 April 2021. Planned for five flights, it completed 72 over nearly three years.",
 stats=[S("Mass","1.8 kg"),S("Rotor diameter","1.21 m (coaxial pair)"),S("Rotor speed","2,400 – 2,900 rpm"),S("Flights","72"),S("First flight","19 Apr 2021")],
 facts=["Mars' air is about 1/100 as dense as Earth's, like flying at roughly 27,000 m on Earth.","Its rotors spin about ten times faster than a helicopter's would on Earth.","The mission ended after its rotor blades broke on landing from flight 72 on 18 Jan 2024."],
 image=photo("ingenuity","50% 55%"),
 sources=[{"label":"Wikipedia: Ingenuity (helicopter)","url":W+"Ingenuity_(helicopter)"},{"label":"NASA Ingenuity","url":"https://science.nasa.gov/mission/mars-2020-perseverance/ingenuity-mars-helicopter/"}])

add(id="robonaut2",name="Robonaut 2",maker="NASA / General Motors",country="United States",flag="🇺🇸",year=2011,categories=["humanoid","space"],tier="Epic",
 tagline="The first US-built humanoid on the ISS",
 description="R2 is a dexterous humanoid torso built by NASA's Johnson Space Center with General Motors, designed to work with tools alongside astronauts.",
 stats=[S("Payload","18 kg (40 lb)"),S("Arm speed","up to 2 m/s"),S("Hand","12 DOF + 2 DOF wrist"),S("Sensors","350+"),S("Processors","38 PowerPC")],
 facts=["Delivered to the International Space Station by STS-133 in February 2011.","Each finger can grasp with roughly 2.3 kg of force.","GM joined the project through a 2007 Space Act Agreement."],
 image=photo("robonaut2","50% 40%"),
 sources=[{"label":"Wikipedia: Robonaut","url":W+"Robonaut"},{"label":"NASA Robonaut","url":"https://www.nasa.gov/robonaut2/"}])

add(id="valkyrie",name="Valkyrie (R5)",maker="NASA Johnson Space Center",country="United States",flag="🇺🇸",year=2013,categories=["humanoid","research"],tier="Epic",
 tagline="NASA's disaster-response humanoid",
 description="Valkyrie was built for the DARPA Robotics Challenge and as a step toward humanoid helpers for future space missions.",
 stats=[S("Height","1.87 m"),S("Weight","129 kg"),S("Degrees of freedom","44")],
 facts=["Design began in October 2012; the first prototype was finished in July 2013.","At the DARPA Robotics Challenge Trials in December 2013 it scored no points, which NASA blamed on a network problem.","Each hand has a thumb and three fingers."],
 image=photo("valkyrie","50% 35%"),
 sources=[{"label":"Wikipedia: Valkyrie (robot)","url":W+"Valkyrie_(robot)"}])

add(id="asimo",name="ASIMO",maker="Honda",country="Japan",flag="🇯🇵",year=2000,categories=["humanoid"],tier="Legendary",
 tagline="The humanoid that taught the world to love robots",
 description="Honda's Advanced Step in Innovative Mobility grew from a decade of walking research. It walked, ran, climbed stairs and toured the world for 22 years.",
 stats=[S("Height","130 cm","2011 model"),S("Weight","48 kg","2011 model"),S("Running speed","9 km/h","2011 model"),S("Degrees of freedom","57","2011 model")],
 facts=["Unveiled in October 2000, with updated models from 2004 to 2011.","Honda retired ASIMO in 2022 to focus on avatar-style robotics, reusing the technology in other projects.","Its last active appearance was in March 2022."],
 image=photo("asimo","50% 25%"),
 sources=[{"label":"Wikipedia: ASIMO","url":W+"ASIMO"},{"label":"Honda: About ASIMO","url":"https://global.honda/en/ASIMO/about/"}])

add(id="aibo",name="AIBO",maker="Sony",country="Japan",flag="🇯🇵",year=1999,categories=["consumer","quadruped"],tier="Epic",
 tagline="The robot dog that became a design icon",
 description="Sony's AIBO was the first mass-market entertainment robot pet. The first model sold out in minutes, and the line returned in 2018 with a new generation.",
 stats=[S("Launch price","¥250,000","ERS-110, Japan"),S("First batch","3,000 units","sold out in ~20 minutes"),S("Discontinued","26 Jan 2006"),S("Revived","11 Jan 2018","ERS-1000")],
 facts=["The name stands for Artificial Intelligence roBOt, and also means 'pal' in Japanese.","The first-generation design won Japan's Good Design Grand Prize.","AIBO designs are in the permanent collections of MoMA and the Smithsonian.","NAO replaced AIBO as the RoboCup Standard Platform League robot in 2007."],
 image=photo("aibo","50% 50%",studio=True),
 sources=[{"label":"Wikipedia: AIBO","url":W+"AIBO"},{"label":"Sony press release (1999)","url":"https://www.sony.com/en/SonyInfo/News/Press/199905/99-046/"}])

add(id="roomba",name="Roomba",maker="iRobot",country="United States",flag="🇺🇸",year=2002,categories=["consumer"],tier="Epic",
 tagline="The robot that moved into millions of homes",
 description="The Roomba Intelligent FloorVac launched in September 2002 and made household robots mainstream, steering by simple reflexes rather than a map.",
 stats=[S("Launch price","$199.95","2002"),S("Introduced","Sept 2002"),S("One million sold","25 Oct 2004")],
 facts=["Infrared cliff sensors stop it from falling down stairs.","Its design follows Rodney Brooks' idea that robots can act like insects with simple, tuned behaviors.","iRobot reported more than 40 million home robots sold worldwide by 2021."],
 image=photo("roomba","50% 50%",studio=True),
 sources=[{"label":"Wikipedia: Roomba","url":W+"Roomba"},{"label":"iRobot press release (2002)","url":"https://media.irobot.com/2002-09-18-iRobot-Introduces-Roomba-Intelligent-FloorVac-The-First-Automatic-Floor-Cleaner-In-The-U-S"}])

add(id="davinci",name="da Vinci Surgical System",shortName="da Vinci",maker="Intuitive Surgical",country="United States",flag="🇺🇸",year=2000,categories=["surgical"],tier="Legendary",
 tagline="Surgeon-controlled robotics inside the operating room",
 description="A surgeon sits at a console and controls instruments on a patient-side cart for minimally invasive surgery. It is one of the best-known robotic surgery platforms.",
 stats=[S("Patient-side arms","3 – 4","depends on model"),S("FDA clearance","July 2000","general laparoscopic"),S("Patients treated","20 million+","by end of 2025"),S("Procedures in 2025","3.1 million+")],
 facts=["Intuitive Surgical was founded in 1995.","The surgeon's console is usually in the same room as the patient.","The arms hold scalpels, scissors, cautery tools or graspers, and one arm carries the 3D camera."],
 image=photo("davinci","50% 50%"),
 sources=[{"label":"Wikipedia: Da Vinci Surgical System","url":W+"Da_Vinci_Surgical_System"},{"label":"Intuitive: Company history","url":"https://www.intuitive.com/en-us/about-us/company/history"}])

add(id="atlas",name="Atlas",maker="Boston Dynamics",country="United States",flag="🇺🇸",year=2013,categories=["humanoid"],tier="Mythic",
 tagline="The humanoid that can backflip",
 description="Unveiled in 2013 with DARPA funding for disaster response, Atlas evolved into the most athletic humanoid ever filmed. Its hydraulic generation ended in 2024 and an all-electric Atlas followed.",
 stats=[S("Height","1.5 m","hydraulic model, 2021"),S("Weight","85 kg","hydraulic model, 2021"),S("Degrees of freedom","20","hydraulic model, 2021"),S("Electric Atlas (2026)","1.9 m · 90 kg · 56 DOF","company spec sheet")],
 facts=["A 2017 video showed Atlas jumping on boxes and landing a backflip; a 2021 video showed it running a parkour course.","The original 2013 version was based on Boston Dynamics' PETMAN and glowed with blue LEDs.","Boston Dynamics retired the hydraulic Atlas in April 2024 and introduced a fully electric one.","A product version for car assembly is slated for Hyundai's HMGMA plant in 2028."],
 image=photo("atlas","50% 40%",studio=True),
 sources=[{"label":"Wikipedia: Atlas (robot)","url":W+"Atlas_(robot)"},{"label":"Boston Dynamics: Atlas","url":"https://bostondynamics.com/products/atlas/"}])

add(id="bigdog",name="BigDog",maker="Boston Dynamics (with Harvard)",country="United States",flag="🇺🇸",year=2005,categories=["quadruped"],tier="Epic",
 tagline="The mule-sized robot that went viral",
 description="BigDog was a DARPA-funded legged platform built to carry gear for soldiers over terrain too rough for wheels or tracks.",
 stats=[S("Length","0.91 m"),S("Height","0.76 m"),S("Weight","110 kg (240 lb)"),S("Speed","6.4 km/h"),S("Payload","150 kg (340 lb)"),S("Max climb","35°")],
 facts=["Created in 2005 with the Harvard University Concord Field Station.","The project was shelved after its gas engine was judged too loud for combat."],
 image=photo("bigdog","50% 50%"),
 sources=[{"label":"Wikipedia: BigDog","url":W+"BigDog"}])

add(id="spot",name="Spot",maker="Boston Dynamics",country="United States",flag="🇺🇸",year=2016,categories=["quadruped"],tier="Legendary",
 tagline="The first commercial legged robot from Boston Dynamics",
 description="Revealed in June 2016, Spot became Boston Dynamics' first commercially available robot in 2019 and is now deployed for inspection, construction and public safety.",
 stats=[S("Weight","32.5 kg","Spot Gamma"),S("Max speed","1.6 m/s"),S("Degrees of freedom","12"),S("Payload","14 kg"),S("Runtime","≈90 min"),S("Max step height","300 mm")],
 facts=["At its 2016 reveal Spot weighed 25 kg, lighter than the company's earlier robots.","Spot's software development kit went public on GitHub in January 2020; general sales opened on 16 June 2020.","SpaceX used a Spot called 'Zeus' at its Starship test site in 2020."],
 image=photo("spot","50% 60%"),
 sources=[{"label":"Boston Dynamics: Spot specs","url":"https://dev.bostondynamics.com/docs/concepts/about_spot.html"},{"label":"Wikipedia: Boston Dynamics","url":W+"Boston_Dynamics"}])

add(id="optimus",name="Optimus",maker="Tesla",country="United States",flag="🇺🇸",year=2022,categories=["humanoid"],tier="Epic",
 tagline="Tesla's general-purpose humanoid",
 description="Announced as the Tesla Bot at AI Day in August 2021. A prototype appeared in 2022 and a lighter Gen 2 followed in December 2023.",
 stats=[S("Hand","11 DOF","Gen 2, Tesla video"),S("Weight","≈57 kg","Gen 2, third-party reports"),S("Height","≈173 cm","Gen 2, third-party reports")],
 facts=["Announced on 19 Aug 2021; first prototypes shown in 2022; Gen 2 in Dec 2023.","Gen 2 was said to be 10 kg lighter than Gen 1 and to walk 30% faster.","Tesla has not published a full official spec sheet, so figures here are as reported."],
 image=photo("optimus","50% 30%"),
 sources=[{"label":"Wikipedia: Optimus (robot)","url":W+"Optimus_(robot)"},{"label":"Ars Technica: Optimus Gen 2","url":"https://arstechnica.com/information-technology/2023/12/teslas-latest-humanoid-robot-optimus-gen-2-can-handle-eggs-without-cracking-them/"}])

add(id="digit",name="Digit",maker="Agility Robotics",country="United States",flag="🇺🇸",year=2019,categories=["humanoid"],tier="Epic",
 tagline="A humanoid built for cooperatively safe work at scale",
 description="Digit is Agility's bipedal warehouse robot, the successor to the Cassie walker, with reverse-knee legs and a pair of arms. Digit 5, unveiled on 15 September 2026, is designed to work close to people without the physical safety barriers typical of industrial automation.",
 stats=[S("Height","5′11″ (1.81 m)","Digit 5"),S("Weight","284 lb (129 kg)","Digit 5"),S("Payload","50 lb (22.7 kg)","Digit 5, repeated lifts"),S("Runtime","90 min","Digit 5"),S("Charge time","9 min","Digit 5"),S("Reach","up to 7.2 ft (2.2 m)","Digit 5")],
 facts=["Agility was founded in 2015 as a spin-off of Oregon State University's Dynamic Robotics Lab.","Digit was unveiled in February 2019 as the successor to Cassie.","Earlier Digit models stood 175 cm (5′9″), weighed 65 kg (140 lb), and were rated for a 16 kg (35 lb) payload, with a company-claimed runtime of about 4 hours.","GXO Logistics began a proof-of-concept pilot with Digit in December 2023.","Digit 5 was unveiled on 15 September 2026 and is assembled at RoboFab, Agility's factory in Salem, Oregon.","Agility says Digit 5 can run for 90 minutes and recharge in 9 minutes, and that the platform has logged more than 65,000 hours of operation."],
 image=art("humanoid",190),
 sources=[{"label":"Agility: Digit 5 unveiling","url":"https://www.agilityrobotics.com/content/agility-unveils-digit-5-humanoid-robot-built-for-cooperatively-safe-work-at-scale"},{"label":"Agility Robotics: Digit","url":"https://www.agilityrobotics.com/solutions/digit/spec-sheet"},{"label":"Agility: GXO pilot","url":"https://www.agilityrobotics.com/content/gxo-conducting-industry-leading-pilot-of-human-centric-robot"},{"label":"Wikipedia: Agility Robotics","url":W+"Agility_Robotics"}])

add(id="figure02",name="Figure 02",maker="Figure AI",country="United States",flag="🇺🇸",year=2024,categories=["humanoid"],tier="Epic",
 tagline="Second-generation AI humanoid, tested at BMW",
 description="Figure's second-generation humanoid has human-scale hands, six onboard cameras and a battery in its torso. It was tested placing sheet metal at BMW's Spartanburg plant.",
 stats=[S("Height","5′6″ (~170 cm)"),S("Weight","70 kg"),S("Payload","20 kg"),S("Hands","16 DOF each"),S("Battery","2.25 kWh"),S("Runtime","5 h target")],
 facts=["Unveiled on 6 Aug 2024; Figure AI was founded in 2022 by Brett Adcock.","Onboard compute is three times the previous generation's.","Figure 03 followed as the next generation."],
 image=art("humanoid",270),
 sources=[{"label":"Figure press release","url":"https://www.prnewswire.com/news-releases/figure-unveils-figure-02-its-second-generation-humanoid-setting-new-standards-in-ai-and-robotics-302214889.html"},{"label":"BMW Group","url":"https://www.bmwgroup.com/en/news/general/2024/humanoid-robots.html"},{"label":"Wikipedia: Figure AI","url":W+"Figure_AI"}])

add(id="unitree-h1",name="Unitree H1",maker="Unitree Robotics",country="China",flag="🇨🇳",year=2023,categories=["humanoid"],tier="Epic",
 tagline="A full-size humanoid that set a speed record",
 description="Unitree's first general-purpose humanoid, lightweight and fast, reached 3.3 m/s, a record for a full-size humanoid at the time.",
 stats=[S("Height","≈180 cm"),S("Weight","≈47 kg"),S("Speed","3.3 m/s","record claim; >5 m/s potential"),S("Battery","864 Wh"),S("Leg DOF","5 each"),S("Knee torque","≈360 N·m")],
 facts=["Launched in 2023 as Unitree's first universal humanoid robot.","Sensing is a 3D LiDAR plus a depth camera.","The heavier H1-2 variant has 7-DOF arms."],
 image=art("humanoid",150),
 sources=[{"label":"Unitree: H1","url":"https://www.unitree.com/h1/"},{"label":"Unitree developer docs","url":"https://support.unitree.com/home/en/H1_developer/About_H1"}])

add(id="unitree-go2",name="Unitree Go2",maker="Unitree Robotics",country="China",flag="🇨🇳",year=2023,categories=["quadruped","consumer"],tier="Rare",
 tagline="An agile robot dog for everyone",
 description="Launched on 12 July 2023, Go2 brought a 4D LiDAR and AI features to a compact, affordable quadruped that is popular with developers and hobbyists.",
 stats=[S("Weight","≈15 kg","with battery"),S("Speed","0 – 3.7 m/s","X/EDU; limit ~5 m/s"),S("Degrees of freedom","12"),S("Payload","≈ 8 kg"),S("Standing size","70 × 31 × 40 cm")],
 facts=["Different trims (AIR, PRO, X, EDU) vary in speed and payload.","Maximum climbing angle is 30° on AIR and 40° on PRO, X and EDU."],
 image=photo("go2","50% 55%"),
 sources=[{"label":"Unitree: Go2","url":"https://www.unitree.com/go2/"},{"label":"Unitree developer docs","url":"https://support.unitree.com/home/en/developer/about_Go2"}])

add(id="sophia",name="Sophia",maker="Hanson Robotics",country="Hong Kong",flag="🇭🇰",year=2016,categories=["humanoid"],tier="Rare",
 tagline="The robot with a passport",
 description="Sophia is a social humanoid with a highly expressive face, designed by David Hanson, and a regular guest at conferences and on talk shows.",
 stats=[S("Activated","14 Feb 2016"),S("Citizenship","Saudi Arabia, Oct 2017")],
 facts=["In October 2017 Saudi Arabia granted her citizenship, the first country to do so for a robot.","Hanson Robotics is based in Hong Kong."],
 image=photo("sophia","50% 30%"),
 sources=[{"label":"Wikipedia: Sophia (robot)","url":W+"Sophia_(robot)"},{"label":"Arab News (2017)","url":"https://www.arabnews.com/saudi-arabia/saudi-arabia-becomes-first-country-to-grant-citizenship-to-a-robot-1183166"}])

add(id="ameca",name="Ameca",maker="Engineered Arts",country="United Kingdom",region="England",flag="🇬🇧",year=2021,categories=["humanoid"],tier="Rare",
 tagline="The most expressive face in robotics",
 description="Ameca is a stationary humanoid interaction robot from Falmouth, Cornwall, famous for lifelike facial expressions. It was created in 2021 and shown at CES 2022.",
 stats=[S("Height","187 cm"),S("Weight","62 kg"),S("Degrees of freedom","61","27 in the head")],
 facts=["The project began in February 2021.","Its first public demonstration was at CES 2022 in Las Vegas."],
 image=photo("ameca","50% 20%",studio=True),
 sources=[{"label":"Engineered Arts: Ameca specs","url":"https://engineeredarts.com/documentation/robots/ameca/specs"},{"label":"Wikipedia: Ameca (robot)","url":W+"Ameca_(robot)"}])

add(id="pepper",name="Pepper",maker="SoftBank Robotics / Aldebaran",country="Japan",flag="🇯🇵",year=2014,categories=["consumer"],tier="Rare",
 tagline="The robot that reads emotions",
 description="A friendly semi-humanoid on wheels, Pepper was introduced by SoftBank in 2014 to greet and assist people in shops and homes.",
 stats=[S("Height","121 cm"),S("Weight","28 kg"),S("Degrees of freedom","≈20","motors")],
 facts=["Introduced in Tokyo on 5 June 2014 by Masayoshi Son.","It estimates emotion from facial expressions and tone of voice.","Production was paused in 2021."],
 image=photo("pepper","50% 30%"),
 sources=[{"label":"Wikipedia: Pepper (robot)","url":W+"Pepper_(robot)"},{"label":"SoftBank press release","url":"https://www.softbank.jp/en/corp/group/sbm/news/press/2014/20140605_01/"}])

add(id="nao",name="NAO",maker="Aldebaran",country="France",flag="🇫🇷",year=2006,categories=["research","humanoid"],tier="Rare",
 tagline="The classroom and RoboCup humanoid",
 description="A small programmable humanoid used worldwide in education and research, and the standard robot of RoboCup's soccer league.",
 stats=[S("Height","574 mm","V6"),S("Weight","5.48 kg","V6"),S("Degrees of freedom","25","V6")],
 facts=["First presented in late 2006.","On 15 August 2007 NAO replaced Sony's AIBO as the RoboCup Standard Platform League robot.","It was used at RoboCup 2008 and 2009."],
 image=photo("nao","50% 40%",studio=True),
 sources=[{"label":"Wikipedia: Nao (robot)","url":W+"Nao_(robot)"}])

add(id="anymal",name="ANYmal",maker="ANYbotics / ETH Zurich",country="Switzerland",flag="🇨🇭",year=2016,categories=["quadruped","research"],tier="Rare",
 tagline="An inspection robot built for harsh sites",
 description="Developed at ETH Zurich's Robotic Systems Lab, ANYmal is an industrial inspection quadruped used in chemical, mining and oil and gas facilities.",
 stats=[S("Weight","50 kg","ANYmal D"),S("Max speed","1.3 m/s","ANYmal D"),S("Degrees of freedom","12","ANYmal D"),S("Ingress protection","IP67","ANYmal D")],
 facts=["The first prototype was completed in 2015 and ETH spun off ANYbotics in 2016.","ANYbotics received the 2022 IEEE Robotics and Automation Award for Product Innovation."],
 image=photo("anymal","50% 55%"),
 sources=[{"label":"ETH Zurich: ANYmal","url":"https://rsl.ethz.ch/robots-media/anymal.html"},{"label":"Wikipedia: ANYbotics","url":W+"ANYbotics"}])

add(id="fanuc-m2000",name="FANUC M-2000iA/1200",shortName="FANUC M-2000iA",maker="FANUC",country="Japan",flag="🇯🇵",year=2008,categories=["industrial"],tier="Epic",
 tagline="The giant that lifts a car",
 description="Introduced at IMTS 2008 as the world's strongest six-axis robot, the M-2000iA/1200 handles very heavy parts such as full vehicle bodies.",
 stats=[S("Payload","1,200 kg","1,350 kg option"),S("Reach","3,734 mm"),S("Repeatability","±0.18 mm"),S("Mass","8,600 kg"),S("Axes","6")],
 facts=["The M-2000iA/2300 has since taken the heavy-lifting crown with a 2,300 kg payload and the same reach.","FANUC stands for Fuji Automatic Numerical Control, and it is the world's largest maker of industrial robots."],
 image=art("arm",18),
 sources=[{"label":"FANUC America: M-2000iA/1200","url":"https://www.fanucamerica.com/products/robot/m-2000ia-1200"},{"label":"Wikipedia: FANUC","url":W+"FANUC"}])

add(id="kuka-famulus",name="KUKA KR FAMULUS",shortName="KUKA Famulus",maker="KUKA",country="Germany",flag="🇩🇪",year=1973,categories=["industrial"],tier="Rare",
 tagline="The first six-axis electric industrial robot",
 description="KUKA's first robot replaced bulky hydraulics with six electromechanically driven axes, a template for modern industrial arms.",
 stats=[S("Axes","6","electromechanical")],
 facts=["Introduced in 1973 by KUKA of Augsburg, Germany.","KUKA was founded in 1898; Midea acquired a 94.55% stake in January 2017."],
 image=art("arm",28),
 sources=[{"label":"KUKA: Robot pioneer","url":"https://www.kuka.com/en-us/company/homeofrobotik"},{"label":"Wikipedia: KUKA","url":W+"KUKA"}])


add(id="cassie",name="Cassie",maker="Agility Robotics / Oregon State University",country="United States",flag="🇺🇸",year=2017,categories=["research"],tier="Epic",
 tagline="The biped that set the 100-metre robot sprint record",
 description="Cassie is a bird-inspired bipedal research robot from Oregon State University and its spinout Agility Robotics. It has no arms or head — just a compact torso and a pair of springy, ostrich-like legs — and became a standard platform for learned locomotion.",
 stats=[S("Height","≈1 m","standing"),S("Weight","31 kg"),S("Actuated DOF","10","5 per leg"),S("100 m record","24.73 s","11 May 2022")],
 facts=["Developed under Jonathan Hurst with a 16-month, $1 million DARPA grant, and unveiled in 2017.","Each leg has five motorized joints plus passive spring joints in the shin and ankle; a University of Michigan paper describes a 20-DoF model with 10 actuators.","It operates without cameras or external sensors, 'essentially as if blind,' according to Oregon State.","In 2021 it ran 5 km untethered on a single battery charge in just over 53 minutes.","On 11 May 2022 at OSU's Whyte Track and Field Center, Cassie ran 100 m in 24.73 seconds from a standing start and returned to a stand without falling, a Guinness World Record."],
 image=photo("cassie","50% 45%"),
 sources=[{"label":"Oregon State University News","url":"https://news.oregonstate.edu/news/bipedal-robot-developed-oregon-state-achieves-guinness-world-record-100-meters"},{"label":"Guinness World Records","url":"https://www.guinnessworldrecords.com/world-records/629600-fastest-100-m-by-a-bipedal-robot"},{"label":"IEEE Spectrum (Jonathan Hurst, 2019)","url":"https://spectrum.ieee.org/building-robots-that-can-go-where-we-go"},{"label":"Gong et al., 2019 (arXiv)","url":"https://arxiv.org/abs/1809.07279"}])

add(id="scaneagle",name="ScanEagle",maker="Insitu / Boeing",country="United States",flag="🇺🇸",year=2002,categories=["drone"],tier="Legendary",
 tagline="The long-endurance ISR aircraft that launches without a runway",
 description="ScanEagle is a long-endurance unmanned aircraft from Insitu of Bingen, Washington, built for persistent intelligence, surveillance and reconnaissance. It is launched by catapult or a VTOL kit and recovered without a runway.",
 stats=[S("Endurance","18 h"),S("Max takeoff weight","62 lb (28 kg)"),S("Payload","17 lb (8 kg)"),S("Length","5.6 ft (1.71 m)"),S("Wingspan","10.2 ft (3.1 m)"),S("Ceiling","19,500 ft (5,950 m)"),S("Max speed","80 knots")],
 facts=["Its first autonomous flight was in June 2002, at Boeing's Boardman test range in Oregon.","Boeing announced an agreement to acquire Insitu on 22 July 2008.","Insitu says ScanEagle has logged over 1.6 million combat flight hours and has been deployed on land and at sea since 2004.","It can launch from a rail and SkyHook recovery system, or from the FLARES VTOL kit, which Insitu says two operators can have ready in 30 minutes."],
 image=photo("scaneagle","42% 48%"),
 sources=[{"label":"Insitu: ScanEagle","url":"https://www.insitu.com/products/scaneagle"},{"label":"Boeing: first autonomous flight (2002)","url":"https://boeing.mediaroom.com/2002-06-20-Boeing-ScanEagle-UAV-Makes-First-Autonomous-Flight"},{"label":"Boeing acquires Insitu (2008)","url":"https://boeing.mediaroom.com/2008-07-22-Boeing-Acquires-Insitu-to-Expand-Capabilities-in-Unmanned-Systems"}])

add(id="laserweeder-g2",name="LaserWeeder G2",maker="Carbon Robotics",country="United States",flag="🇺🇸",year=2025,categories=["agricultural"],tier="Epic",
 tagline="AI-guided lasers that weed without touching the soil",
 description="Carbon Robotics' second-generation LaserWeeder is a tractor-towed implement that finds weeds with cameras and kills them with lasers, without herbicides or soil disturbance.",
 stats=[S("Widths","6.6–60 ft"),S("Lightest model","4,250 lb (1,928 kg)","G2 200"),S("Lasers","240 W","two per module"),S("Module shoot width","21 in (61 cm)"),S("Speed","up to 2×","vs. previous LaserWeeder")],
 facts=["The G2 line was announced on 10 February 2025. Carbon Robotics is based in Seattle, and the machines are designed and manufactured in eastern Washington.","Models range from the compact G2 200 to the 60-foot G2 1800 for large organic corn and soybean farms.","The company says the system can cut weed-control costs by up to 80% compared with traditional methods.","Modules are fully liquid-cooled and can run day or night."],
 image=art("implement",85),
 sources=[{"label":"Carbon Robotics: LaserWeeder G2","url":"https://carbonrobotics.com/laserweeder-g2"},{"label":"Carbon Robotics press release (10 Feb 2025)","url":"https://www.businesswire.com/news/home/20250210556114/en/Carbon-Robotics-Introduces-Faster-Lighter-and-Modular-LaserWeeder-G2-Product-Line"}])

add(id="phoenix",name="Phoenix",maker="Sanctuary AI",country="Canada",flag="🇨🇦",year=2023,categories=["humanoid"],tier="Epic",
 tagline="A general-purpose work humanoid with a sense of touch",
 description="Sanctuary AI's sixth-generation humanoid, unveiled in May 2023, is designed for a wide range of work and is powered by the company's Carbon AI control system.",
 stats=[S("Height","5′7″"),S("Weight","155 lb"),S("Payload","55 lb"),S("Speed","3 mph"),S("Hands","20 DOF","total")],
 facts=["Phoenix was unveiled on 16 May 2023, as Sanctuary's sixth-generation robot.","Sanctuary AI was founded in 2018 and is based in Vancouver, British Columbia.","Carbon is designed to turn natural language into action, with human-in-the-loop supervision and teleoperation.","The company said the unveiling came less than two months after it announced its first commercial deployment."],
 image=art("humanoid",15),
 sources=[{"label":"Sanctuary AI: Phoenix unveiling","url":"https://sanctuary.ai/news/sanctuary-ai-unveils-phoenix-a-humanoid-general-purpose-robot-designed-for-work/"},{"label":"PR Newswire (16 May 2023)","url":"https://www.prnewswire.com/news-releases/sanctuary-ai-unveils-phoenix---a-humanoid-general-purpose-robot-designed-for-work-301825379.html"}])

add(id="cruz",name="Cruz",maker="A&K Robotics",country="Canada",flag="🇨🇦",year=2024,categories=["mobility"],tier="Rare",
 tagline="A self-driving pod for airport terminals",
 description="Cruz is a small electric autonomous mobility pod from Vancouver's A&K Robotics, built to carry guests through large indoor facilities such as airports. It uses cameras, sonar and LiDAR, and adapts its path to the crowd.",
 stats=[S("Sensing","360° / 3D","cameras, sonar, LiDAR"),S("Passengers","1")],
 facts=["A&K Robotics was founded in Vancouver in 2015.","Vancouver International Airport announced a Cruz pilot on 25 July 2024, with passenger trials expected in September 2024; a May 2026 account of the program says those trials began that September.","By April 2026, BetaKit reported that Cruz was serving travellers at YVR and Madrid-Barajas.","The company's software stack includes CruzMapping, CruzFleet and CruzRemote for wayfinding, dispatch and over-the-air updates."],
 image=art("pod",195),
 sources=[{"label":"A&K Robotics: Cruz","url":"https://www.aandkrobotics.com/product"},{"label":"Innovate BC / YVR announcement (25 Jul 2024)","url":"https://www.innovatebc.ca/en/news/robotic-pods-to-enhance-visitor-accessibility-at-vancouver-international-airport-through-bcs-integrated-marketplace"},{"label":"YVR news (25 Jul 2024)","url":"https://news.yvr.ca/self-driving-robotic-pods-coming-to-yvr/"},{"label":"BetaKit (21 Apr 2026)","url":"https://betakit.com/ak-robotics-closes-8-million-series-a-round-to-put-self-driving-pods-in-airports/"},{"label":"Daily Hive (passenger capacity)","url":"https://dailyhive.com/vancouver/vancouver-international-airport-yvr-self-driving-robotic-travel-mobility-pods"}])


# ===================== Batch 3: France, UK nations, Ireland, China, Taiwan, Russia, Polar =====================
UK=dict(country="United Kingdom",flag="🇬🇧")

# ---------- France ----------
add(id="atalante",name="Atalante",maker="Wandercraft",country="France",flag="🇫🇷",year=2019,categories=["medical"],tier="Epic",
 tagline="A self-balancing exoskeleton that walks without crutches",
 description="Atalante is a powered exoskeleton from Paris-based Wandercraft. It balances itself and takes steps for the person inside it, so patients can practise walking in rehabilitation without crutches.",
 stats=[S("Actuated joints","12","3 per hip, 1 per knee, 2 per ankle"),S("Weight","≈75 kg (165 lb)"),S("Use","Supervised clinical rehabilitation")],
 facts=["Wandercraft was founded in Paris in 2012.","The Atalante prototype was first demonstrated in 2017; in 2019 it became the first self-balancing walking exoskeleton to receive a CE mark in Europe, according to Wandercraft.","The US FDA cleared Atalante on 29 Dec 2022 (510(k) K221859) for stroke-related hemiplegia in rehabilitation institutions, under a trained operator's supervision.","Wandercraft reports later US clearances for spinal-cord injury and multiple sclerosis."],
 image=art("humanoid",170),
 sources=[{"label":"FDA 510(k) K221859","url":"https://www.accessdata.fda.gov/cdrh_docs/pdf22/K221859.pdf"},{"label":"Wandercraft: About us","url":"https://www.wandercraft.eu/about-us"},{"label":"Engadget (Sept 2017)","url":"https://www.engadget.com/2017-09-27-wandercraft-exoskeleton-paraplegic-help-walk.html"},{"label":"TechCrunch (Jan 2022)","url":"https://techcrunch.com/2022/01/19/french-robotic-exoskeleton-maker-eyes-us-expansion-courtesy-of-a-45m-series-c/"}])

add(id="skypod",name="Skypod",maker="Exotec",country="France",flag="🇫🇷",year=2015,categories=["service"],tier="Rare",
 tagline="Warehouse robots that drive up the shelves",
 description="Exotec's Skypod is a goods-to-person warehouse robot from Lille that drives along the floor, then climbs racks to fetch storage bins and deliver them to pickers.",
 stats=[S("Top speed","4 m/s"),S("Payload","30 kg"),S("Climbing height","up to 14 m")],
 facts=["Exotec was founded in 2015 and is headquartered in Lille, northern France.","Skypods climb the rack structure themselves, so the system can store goods vertically instead of sprawling across a floor.","Skypods are made in Lille."],
 image=art("rover",30),
 sources=[{"label":"Unitechnik: Skypod system from Exotec","url":"https://www.unitechnik.com/en/logistic-systems/technologies/skypod-system-from-exotec.html"},{"label":"Exotec: automated warehouse robots","url":"https://www.exotec.com/system/automated-warehouse-robots/"}])

add(id="reachy-2",name="Reachy 2",maker="Pollen Robotics",country="France",flag="🇫🇷",year=2024,categories=["humanoid","research"],tier="Rare",
 tagline="An open-source humanoid upper body for AI research",
 description="Reachy 2 is a human-sized, wheeled humanoid upper body from Bordeaux-based Pollen Robotics, built for teleoperation, embodied-AI research and manipulation experiments.",
 stats=[S("Height","136–166 cm","adjustable"),S("Weight","up to 50 kg"),S("Arm joints","7 DOF per arm"),S("Software","ROS 2 + Python SDK")],
 facts=["Pollen Robotics describes Reachy 2's hardware and software as open source.","The original Reachy was shown at CES 2020.","Hugging Face announced its acquisition of Pollen Robotics in April 2025."],
 image=art("humanoid",285),
 sources=[{"label":"Pollen Robotics: Reachy 2","url":"https://www.pollen-robotics.com/reachy/"},{"label":"Hugging Face: acquisition announcement","url":"https://huggingface.co/blog/hugging-face-pollen-robotics-acquisition"}])

# ---------- England ----------
add(id="robothespian",name="RoboThespian",maker="Engineered Arts",region="England",**UK,year=2005,categories=["humanoid"],tier="Rare",
 tagline="The Cornish actor-robot that hosts museums",
 description="RoboThespian is a life-sized, interactive humanoid from Engineered Arts in Cornwall, built to perform, present and teach in museums, science centres and visitor attractions.",
 stats=[S("Height","1.75 m (5′9″)"),S("Weight","33 kg","excluding base"),S("Axes of movement","30+"),S("Actuation","Air muscles + servos")],
 facts=["Development began in January 2005, after Engineered Arts was commissioned for the Eden Project's Mechanical Theatre in Cornwall.","It was designed as a programmable robot actor, rather than a set of bespoke one-off figures."],
 image=art("humanoid",45),
 sources=[{"label":"Engineered Arts: RoboThespian","url":"https://engineeredarts.com/robot/robothespian/"},{"label":"New Atlas","url":"https://newatlas.com/robothespian-humanoid-robot/20481/"},{"label":"Engineered Arts wiki: RoboThespian technical spec","url":"https://wiki.engineeredarts.co.uk/RoboThespian_Technical_Spec"}])

add(id="shadow-hand",name="Shadow Dexterous Hand",shortName="Shadow Hand",maker="Shadow Robot Company",region="England",**UK,year=2004,categories=["research"],tier="Epic",
 tagline="A robot hand built to match a human's",
 description="The Shadow Dexterous Hand is a tendon-driven, human-sized robot hand made in London. Research labs use it to study grasping, manipulation and learning from human demonstrations.",
 stats=[S("Actuated joints","20","24 total movements"),S("Weight","≈4.3 kg","hand + forearm")],
 facts=["Shadow Robot Company was founded in 1987 by robotics enthusiasts in north London.","The hand was first sold as a commercial product in 2004.","It is built to match the size and kinematics of a human hand, including a five-degree-of-freedom thumb."],
 image=photo("shadowhand","50% 45%"),
 sources=[{"label":"Shadow Robot: Dexterous Hand","url":"https://www.shadowrobot.com/dexterous-hand-series/"},{"label":"Origin of Bots: Shadow Robot","url":"https://www.originofbots.com/companies/models/shadow-robot-company"}])

add(id="rosalind-franklin",name="Rosalind Franklin",maker="ESA / Airbus (Stevenage)",region="England",**UK,year=2028,categories=["space"],tier="Epic",
 tagline="Europe's Mars rover, built in England, waiting to fly",
 description="ESA's ExoMars rover is designed to drill up to 2 metres below the Martian surface in search of signs of past life. It was assembled in the UK and is planned to launch in 2028. The photo shows an earlier prototype.",
 stats=[S("Mass","310 kg"),S("Drill depth","up to 2 m"),S("Launch","2028 (planned)","on a Falcon Heavy")],
 facts=["ESA says the drill lets the rover search for life underground, away from the radiation that bathes the surface.","The rover is named after DNA pioneer Rosalind Franklin.","Airbus Defence and Space built the rover in Stevenage, England.","It has not launched yet: the card year is its planned launch year."],
 image=photo("rosalind","50% 55%",note="An ExoMars prototype rover from 2009 – not the flight vehicle."),
 sources=[{"label":"ESA: ExoMars factsheet","url":"https://www.esa.int/articles/exomars-factsheet"},{"label":"ESA: British-built rover gears up for Mars","url":"https://www.esa.int/articles/about-us/who-we-are/member-states/united-kingdom/british-built-rover-gears-up-for-mars"}])

add(id="boaty",name="Boaty McBoatface",shortName="Boaty",maker="National Oceanography Centre",region="England",**UK,year=2016,categories=["polar","marine"],tier="Legendary",
 tagline="The sub that inherited the internet's favourite name",
 description="Boaty McBoatface is one of the UK National Oceanography Centre's Autosub Long Range underwater robots. In 2017 it flew through the deep Southern Ocean off Antarctica, measuring cold water spilling from the continent's seas.",
 stats=[S("Length","3.62 m"),S("Weight","700 kg"),S("Depth rating","6,000 m"),S("Endurance","months-long missions","range of thousands of km")],
 facts=["In March 2016 NERC asked the public to name its new polar research ship. #BoatyMcBoatface trended worldwide, so the ship became RRS Sir David Attenborough and one Autosub Long Range vehicle took the joke name.","In 2017 Boaty's DynOPO mission through the Orkney Passage tracked Antarctic Bottom Water and its turbulence.","A PNAS paper reports a 178 km track, flown about 91 m above the seabed over 75.4 hours.","NOC's stated aim for the Autosub fleet includes an under-ice crossing of the Arctic Ocean."],
 image=art("sub",205),
 sources=[{"label":"NOC: Autosub Long Range is Boaty McBoatface (Oct 2016)","url":"https://www.noc.ac.uk/news/nocs-autosub-long-range-boaty-mcboatface"},{"label":"PNAS (2019): abyssal boundary current mixing","url":"https://www.pnas.org/doi/full/10.1073/pnas.1904087116"}])

# ---------- Scotland ----------
add(id="freddy-ii",name="Freddy II",maker="University of Edinburgh",country="United Kingdom",region="Scotland",flag="🇬🇧",year=1973,categories=["research"],tier="Legendary",
 tagline="An Edinburgh robot that assembled a toy boat by sight",
 description="Freddy II was a pioneering hand-eye robot from the University of Edinburgh. Guided by a camera, it recognised wooden parts and assembled simple models such as a toy car or boat.",
 stats=[S("Degrees of freedom","5"),S("Programming","POP-2")],
 facts=["Freddy II was Edinburgh's 1973–76 robot, initiated and overseen by Donald Michie.","It could visually identify wooden parts and assemble a toy car or boat.","It appeared in the 1973 Lighthill debate on AI as an example of intelligent robotics.","The RAPT robot-programming language was later developed to describe assembly by geometric relationships."],
 image=photo("freddy2","50% 45%",note="1973 photo, University of Edinburgh School of Informatics."),
 sources=[{"label":"Edinburgh: Freddy robot project","url":"https://www.aiai.ed.ac.uk/project/freddy/"},{"label":"Wikipedia: Freddy II","url":W+"Freddy_II"},{"label":"National Museums Scotland: Freddy the Robot","url":"https://www.nms.ac.uk/discover-catalogue/freddy-the-robot"}])

add(id="i-limb",name="i-limb",maker="Touch Bionics",country="United Kingdom",region="Scotland",flag="🇬🇧",year=2007,categories=["medical"],tier="Epic",
 tagline="The first commercial prosthetic hand with five powered fingers",
 description="Touch Bionics' i-limb hand came out of Scottish research. It gave amputees a myoelectric hand with five individually powered digits, replacing a simple claw with something that could grip in several ways.",
 stats=[S("Powered digits","5","each individually driven"),S("Control","Myoelectric")],
 facts=["It grew from research begun in 1963 at the Edinburgh Bioengineering Centre to help thalidomide-affected children; David Gow developed the powered-digit technology.","Touch Bionics of Mid Calder, Livingston launched the i-LIMB Hand in July 2007.","It won the Royal Academy of Engineering's MacRobert Award in 2008."],
 image=art("hand",335),
 sources=[{"label":"BBC News (2008): Bionic hand wins top tech prize","url":"http://news.bbc.co.uk/2/hi/science/nature/7443866.stm"},{"label":"The Telegraph: World's first commercial bionic hand","url":"https://www.telegraph.co.uk/news/science/science-news/3344056/Worlds-first-commercial-bionic-hand.html"}])

# ---------- Ireland ----------
add(id="violet",name="Violet",maker="Akara Robotics / Trinity College Dublin",country="Ireland",flag="🇮🇪",year=2020,categories=["medical"],tier="Rare",
 tagline="An Irish UV-light robot built to disinfect hospital rooms",
 description="Violet is an autonomous robot from Trinity College Dublin's team that sweeps ultraviolet-C light across surfaces to disinfect hospital rooms and equipment. It was announced in April 2020, during the COVID-19 pandemic.",
 stats=[S("Disinfection","UV-C light"),S("Tested at","Midland Regional Hospital, Tullamore")],
 facts=["The team was led by Dr Conor McGinn, who co-founded Akara Robotics.","It was tested in radiology rooms at Midland Regional Hospital in Tullamore.","The same Trinity lab previously built Stevie, a social robot for older adults in care homes.","Ireland is thin on well-documented robots; Violet is the one this deck can verify."],
 image=art("rover",140),
 sources=[{"label":"Trinity College Dublin news","url":"https://www.tcd.ie/news_events/articles/2020/trinity-researchers-develop-robot-to-disinfect-hospitals/"},{"label":"Akara Robotics","url":"https://www.akara.ai/"}])

# ---------- China ----------
add(id="yutu-2",name="Yutu-2",maker="CNSA",country="China",flag="🇨🇳",year=2019,categories=["space"],tier="Legendary",
 tagline="The first rover to roam the Moon's far side",
 description="Yutu-2 rolled off Chang'e-4 in January 2019, becoming the first rover on the lunar far side, and has outlasted every rover that came before it.",
 stats=[S("Mass","140 kg"),S("Size","1.5 × 1.0 × 1.0 m"),S("Wheels","6"),S("Landing","3 Jan 2019","Von Kármán crater")],
 facts=["It beat the 321-day lunar record set by Lunokhod 1 on 20 Nov 2019.","Its payload includes a ground-penetrating radar, panoramic camera and visible/near-infrared spectrometer.","It goes dormant during each lunar night; per Wikipedia it was still operating in 2025."],
 image=photo("yutu2","50% 50%"),
 sources=[{"label":"Wikipedia: Yutu-2","url":W+"Yutu-2"},{"label":"Wikipedia: Chang'e 4","url":W+"Chang%27e_4"}])

add(id="zhurong",name="Zhurong",maker="CNSA",country="China",flag="🇨🇳",year=2021,categories=["space"],tier="Legendary",
 tagline="China's first Mars rover, a solar-powered six-wheeler",
 description="Zhurong landed on Mars in May 2021 on the Tianwen-1 mission, making China the second nation to operate a rover there. It carried six instruments and was named in a public vote.",
 stats=[S("Mass","240 kg"),S("Height","1.85 m"),S("Wheels","6"),S("Power","4 solar panels"),S("Instruments","6")],
 facts=["Landed on 14 May 2021 in Utopia Planitia and rolled onto the surface on 22 May.","Its payload includes ground-penetrating radar, multispectral camera, magnetometer and a weather station.","It went into planned hibernation in May 2022 and did not wake up as expected.","The photo is its group selfie with the lander, taken by a deployable remote camera."],
 image=photo("zhurong","50% 65%"),
 sources=[{"label":"CNSA: Mars rover continues scientific mission","url":"https://www.cnsa.gov.cn/english/n6465652/n6465653/c6812390/content.html"},{"label":"Wikipedia: Zhurong (rover)","url":W+"Zhurong_(rover)"}])

add(id="mavic-pro",name="Mavic Pro",maker="DJI",country="China",flag="🇨🇳",year=2016,categories=["drone","consumer"],tier="Epic",
 tagline="The foldable drone that fit in a jacket pocket",
 description="DJI's Mavic Pro made serious camera-drone flight portable. Its arms fold in, and it combines a stabilised 4K camera with obstacle sensing in a package that fits in a bag.",
 stats=[S("Weight","734 g"),S("Folded size","83 × 83 × 198 mm"),S("Flight time","27 min"),S("Top speed","65 km/h"),S("Camera","12 MP, 4K video")],
 facts=["It launched at US$999 with a controller, or US$749 without one.","DJI listed a transmission range of up to 7 km with OcuSync.","It uses a FlightAutonomy obstacle-avoidance system."],
 image=photo("mavicpro","50% 50%"),
 sources=[{"label":"DJI press release","url":"https://www.prnewswire.com/news-releases/dji-revolutionizes-personal-flight-with-new-mavic-pro-drone-300334942.html"},{"label":"WIRED","url":"https://www.wired.com/2016/09/dji-mavic-pro/"}])

add(id="cyberone",name="CyberOne",maker="Xiaomi",country="China",flag="🇨🇳",year=2022,categories=["humanoid"],tier="Rare",
 tagline="Xiaomi's first humanoid, shown in August 2022",
 description="CyberOne is a full-size humanoid from Xiaomi, revealed in Beijing in August 2022. The company positioned it as a research platform and a symbol of its in-house robotics ambitions.",
 stats=[S("Height","177 cm"),S("Weight","52 kg"),S("Degrees of freedom","21"),S("Walking speed","up to 3.6 km/h")],
 facts=["Xiaomi unveiled it in August 2022.","It has a curved OLED display, 3D vision and environmental-sound recognition.","IEEE Spectrum noted at the time that Xiaomi did not name a specific practical application."],
 image=art("humanoid",25),
 sources=[{"label":"IEEE Spectrum","url":"https://spectrum.ieee.org/humanoid-robot-xiaomi-cyberone"}])

add(id="fourier-gr1",name="GR-1",maker="Fourier Intelligence",country="China",flag="🇨🇳",year=2023,categories=["humanoid"],tier="Rare",
 tagline="A Shanghai humanoid from a rehabilitation-robot company",
 description="GR-1 is a general-purpose humanoid from Shanghai's Fourier, a company that began with rehabilitation robots and exoskeletons.",
 stats=[S("Height","1.65 m"),S("Weight","55 kg"),S("Walking speed","5 km/h"),S("Carrying load","50 kg"),S("Hands","11 DOF")],
 facts=["Fourier was founded in 2015 and built its actuators for rehabilitation robots first.","Fourier announced GR-1 at the 2023 World Artificial Intelligence Conference.","Published sources disagree on its total degrees of freedom (40 versus 44) and peak joint torque, so those are left blank."],
 image=art("humanoid",200),
 sources=[{"label":"Yicai Global: WAIC 2023 debut","url":"https://www.yicaiglobal.com/news/20230706-04-chinas-fourier-intelligence-debuts-general-purpose-humanoid-robot-at-world-ai-conference"},{"label":"The Robot Report","url":"https://www.therobotreport.com/fourier-intelligence-launches-production-version-of-gr-1-humanoid-robot/"}])

# ---------- Taiwan ----------
add(id="techman-tm5",name="TM5",maker="Techman Robot",country="Taiwan",flag="🇹🇼",year=2016,categories=["industrial"],tier="Rare",
 tagline="A cobot with a camera built into its wrist",
 description="Techman Robot's TM5 is a collaborative robot arm with an integrated vision system, so it can see parts without extra cameras. Techman is a Taiwanese company and a subsidiary of Quanta.",
 stats=[S("TM5-700 payload","6 kg"),S("TM5-700 reach","700 mm"),S("TM5-900 payload","4 kg"),S("TM5-900 reach","900 mm"),S("Repeatability","±0.05 mm")],
 facts=["Techman Robot is based in Taiwan and is a subsidiary of Quanta.","The built-in vision system is the TM series' signature feature.","OMRON sells the same TM series under its own brand."],
 image=art("arm",215),
 sources=[{"label":"OMRON: TM series","url":"https://robotics.omron.com/products/collaborative-robots/tm-series/"},{"label":"Techman Robot","url":"https://www.tm-robot.com/en/"}])

add(id="zenbo",name="Zenbo",maker="ASUS",country="Taiwan",flag="🇹🇼",year=2016,categories=["consumer"],tier="Rare",
 tagline="ASUS's friendly rolling home companion",
 description="Zenbo is a wheeled home robot from ASUS, with a touchscreen face, voice control and an Android brain. It was aimed at families, with help for older people and children.",
 stats=[S("Size","37 × 37 × 62 cm"),S("Weight","10 kg"),S("Screen","10.1 in touchscreen"),S("Battery","95 Wh"),S("Announced price","US$599")],
 facts=["ASUS chairman Jonney Shih unveiled Zenbo at Computex 2016 in Taipei.","It targets voice assistance, entertainment, elder monitoring and smart-home control."],
 image=art("pod",330),
 sources=[{"label":"ASUS press room","url":"https://press.asus.com/news/press-releases/84"},{"label":"PCWorld","url":"https://www.pcworld.com/article/415014/asus-unveils-zenbo-a-cute-robot-for-the-home-priced-at-599.html"}])

# ---------- Russia ----------
add(id="fedor",name="FEDOR (Skybot F-850)",shortName="FEDOR",maker="NPO Android Technika / Fund for Advanced Studies",country="Russia",flag="🇷🇺",year=2017,categories=["humanoid","space"],tier="Epic",
 tagline="The Russian humanoid that flew to the ISS",
 description="FEDOR, called Skybot F-850 on its spaceflight, is a Russian humanoid designed to mimic an operator's movements. In August 2019 it rode a Soyuz to the International Space Station as the only passenger.",
 stats=[S("Height","≈1.8 m"),S("Flight","22 Aug – 6 Sept 2019")],
 facts=["It launched on 22 Aug 2019 on an uncrewed Soyuz MS-14, reached the ISS on 26 Aug after an aborted first docking, and returned on 6 Sept 2019.","FEDOR stands for Final Experimental Demonstration Object Research.","Operators control it by wearing exoskeleton-like gear and VR equipment.","Published sources disagree on its weight, so it is left blank."],
 image=art("humanoid",350),
 sources=[{"label":"Spaceflight Now: Soyuz MS-14 docking","url":"https://spaceflightnow.com/2019/08/27/second-times-the-charm-for-soyuz-docking/"},{"label":"Spaceflight Now: landing (6 Sept 2019)","url":"https://spaceflightnow.com/2019/09/06/soyuz-spacecraft-humanoid-robot-return-to-earth-after-16-day-test-flight/"},{"label":"Wikipedia: FEDOR (robot)","url":W+"FEDOR_(robot)"}])

add(id="lunokhod-1",name="Lunokhod 1",maker="Lavochkin / USSR",country="Russia",flag="🇷🇺",year=1970,categories=["space"],tier="Mythic",
 tagline="The first rover to drive on another world",
 description="A remote-driven Soviet lunar rover that landed in Mare Imbrium aboard Luna 17 in November 1970. Crews on Earth steered it across the Moon for months, far beyond its planned life. The photo shows a museum mock-up.",
 stats=[S("Mass","840 kg"),S("Size","1.7 × 1.6 × 1.35 m","L × W × H"),S("Wheels","8"),S("Distance","10.54 km"),S("Operated","321 Earth days","11 lunar days")],
 facts=["Landed on 17 Nov 1970 after Luna 17 launched on 10 Nov.","It was designed to work for three lunar days and ran for eleven.","Its 321-day record stood until Yutu-2 beat it in November 2019.","It carried a French-supplied laser reflector."],
 image=photo("lunokhod1","50% 55%",note="Mock-up of Lunokhod 1 – not the flight vehicle."),
 sources=[{"label":"Wikipedia: Lunokhod 1","url":W+"Lunokhod_1"},{"label":"NASA NSSDCA: Lunokhod 1","url":"https://nssdc.gsfc.nasa.gov/nmc/spacecraft/display.action?id=1970-095A"}])

add(id="lunokhod-2",name="Lunokhod 2",maker="Lavochkin / USSR",country="Russia",flag="🇷🇺",year=1973,categories=["space"],tier="Legendary",
 tagline="The Soviet Moon rover that drove 39 km",
 description="Lunokhod 2 landed on the Moon on 15 January 1973 aboard Luna 21 and operated for about four months, setting a long off-Earth driving record. The photo shows a full-scale mock-up.",
 stats=[S("Distance","≈39 km","agreed final figure"),S("Operated","≈4 months"),S("Images","86 panoramas, 80,000+ TV pictures")],
 facts=["Soviet estimates once gave 37 km from wheel rotations, later revised to 42.2 km; US and Russian teams agreed on about 39 km.","It held the off-Earth roving record until NASA's Opportunity passed it on 27 July 2014.","It ran on the lunar day and stopped to recharge its batteries from its solar panels."],
 image=photo("lunokhod2","45% 50%",note="Full-scale 1:1 mock-up, per the photographer."),
 sources=[{"label":"Wikipedia: Lunokhod 2","url":W+"Lunokhod_2"}])

add(id="promobot",name="Promobot",maker="Promobot",country="Russia",flag="🇷🇺",year=2015,categories=["service"],tier="Rare",
 tagline="A service robot from Perm for desks, lobbies and shops",
 description="Promobot is a family of service robots from Perm, Russia. The V.4 is a wheeled, screen-faced robot made for guiding visitors, answering questions and handling simple transactions. The photo shows the earlier V.2.",
 stats=[S("V.4 weight","up to 130 kg"),S("V.4 height","1,485–1,585 mm","adjustable up to 2,060 mm")],
 facts=["Promobot was founded in 2015 in Perm.","Oleg Kivokurtsev is its co-founder.","The photo is a Promobot V.2 from 2015 shown in a Spanish museum."],
 image=photo("promobot","50% 40%",note="Promobot V.2 (2015), an earlier model than the V.4 specs above."),
 sources=[{"label":"Promobot: About us","url":"https://promo-bot.ai/about-us/"},{"label":"Promobot V.4 user manual","url":"https://promo-bot.ai/wp-content/uploads/2024/10/ENG-Rukovodstvo-polzovatelya-Promobot-V.4-07-10-2024.pdf"}])

add(id="yandex-rover",name="Yandex Rover",maker="Yandex",country="Russia",flag="🇷🇺",year=2019,categories=["service"],tier="Rare",
 tagline="Sidewalk delivery robots on Moscow streets",
 description="Yandex Rover is a six-wheeled sidewalk courier from Moscow-based Yandex. It carries food and parcels short distances and combines lidar, cameras and radar to navigate. The photo is the third generation.",
 stats=[S("R3 weight","70 kg","empty"),S("R3 top speed","8 km/h"),S("R3 sensors","64-beam lidar, 5 cameras, 2 radars, 9 ultrasonic sensors")],
 facts=["Yandex began testing the robot in November 2019, around its Moscow headquarters.","The third generation (R3) is the version covered by these specs."],
 image=photo("yandexrover","50% 55%"),
 sources=[{"label":"Yandex on Habr: third-generation rover (in Russian)","url":"https://habr.com/ru/companies/yandex/articles/590997/"},{"label":"Yandex Autonomy: delivery robot","url":"https://autonomy.yandex.ru/products/robot"}])

add(id="marker-ugv",name="Marker",maker="NPO Android Technika / Fund for Advanced Studies",country="Russia",flag="🇷🇺",year=2022,categories=["research"],tier="Rare",
 tagline="A Russian research ground robot for group autonomy",
 description="Marker is a Russian unmanned ground vehicle project built to study autonomous operation and coordination between robots. It has been demonstrated on both tracked and wheeled platforms.",
 stats=[S("Weight","≈3 t"),S("Platforms built","2 tracked + 3 wheeled")],
 facts=["RIA Novosti reported the project, by NPO Android Technika with the Fund for Advanced Studies, was completed in January 2022; its key result was autonomous group interaction between ground robots.","In October 2021 a wheeled version patrolled autonomously at the Vostochny Cosmodrome."],
 image=art("rover",120),
 sources=[{"label":"RIA Novosti (11 Jan 2022, in Russian)","url":"https://ria.ru/20220111/marker-1767278502.html"},{"label":"RIA Novosti: Vostochny trials (21 Oct 2021, in Russian)","url":"https://ria.ru/20211021/robot-1755545911.html"}])

# ---------- Polar ----------
add(id="icefin",name="Icefin",maker="Georgia Tech / Schmidt lab",country="United States",flag="🇺🇸",year=2020,categories=["polar","marine"],tier="Epic",
 tagline="A torpedo-shaped robot that swam under Thwaites Glacier",
 description="Icefin is a slim underwater robot designed to be lowered through boreholes in Antarctic ice. In January 2020 it entered the ocean beneath Thwaites Glacier and observed the ice base and seafloor.",
 stats=[S("Width","24 cm","9.5 in"),S("Borehole","≈35 cm","14 in"),S("Thwaites hole depth","≈590 m")],
 facts=["It was deployed through a borehole melted by a hot-water drill in January 2020.","A 2023 Nature paper used Icefin data to measure ocean conditions near Thwaites' grounding zone."],
 image=art("sub",185),
 sources=[{"label":"Nature (2023)","url":"https://www.nature.com/articles/s41586-022-05691-0"},{"label":"Cornell Schmidt lab: 2019 field season","url":"https://schmidt.astro.cornell.edu/category/2019-field/"}])

add(id="nereid-ui",name="Nereid Under Ice",shortName="Nereid UI",maker="Woods Hole Oceanographic Institution",country="United States",flag="🇺🇸",year=2014,categories=["polar","marine"],tier="Epic",
 tagline="A hybrid ROV that cruised beneath Arctic sea ice",
 description="Nereid Under Ice is a hybrid remotely operated vehicle from Woods Hole. In 2014 it explored beneath moving Arctic sea ice, tethered to a ship by an extremely thin fibre-optic line.",
 stats=[S("Tether","20 km","thin fibre-optic"),S("Dive range","800 m from ship","July 2014")],
 facts=["In July 2014, aboard the research icebreaker Polarstern near the Gakkel Ridge, it completed four under-ice dives, travelling up to 800 m from the ship and surveying up to 3.7 km beneath moving sea ice.","The tether failed on three of the four dives, after which the vehicle was recovered acoustically.","It is both an ROV and a battery-powered autonomous vehicle."],
 image=art("sub",215),
 sources=[{"label":"WHOI: Nereid Under Ice news release","url":"https://www.whoi.edu/press-room/news-release/nereidui/"},{"label":"UNH CCOM: preliminary polar sea trials","url":"https://scholars.unh.edu/ccom/61"}])

add(id="yeti",name="Yeti",maker="Dartmouth College / CRREL",country="United States",flag="🇺🇸",year=2013,categories=["polar"],tier="Rare",
 tagline="A GPS-guided rover that scans Antarctic ice for crevasses",
 description="Yeti is an autonomous, battery-powered rover that tows ground-penetrating radar across the polar ice sheet to find hidden crevasses ahead of traverse convoys. It was built by Dartmouth and the Army's Cold Regions Lab.",
 stats=[S("Drive","Four-wheel, battery-powered"),S("Payload","Ground-penetrating radar")],
 facts=["Yeti is a four-wheel-drive, GPS-waypoint-following rover developed by US Army CRREL and Dartmouth's Thayer School.","NSF reported in March 2013 that Yeti had been deployed on Greenland's Inland Traverse and the 1,031-mile South Pole Traverse from McMurdo Station.","Researchers said it was probably the first robot to successfully identify hazards hidden under thin snow cover in the field.","Its predecessor, the solar-powered Cool Robot, was first validated at Summit Camp, Greenland, in 2005."],
 image=art("rover",195),
 sources=[{"label":"Dartmouth Engineering: Yeti","url":"https://engineering.dartmouth.edu/news/yeti-helps-conquer-some-abominable-polar-hazards"},{"label":"US Army ERDC: Robotic rovers","url":"https://www.erdc.usace.army.mil/Media/Fact-Sheets/Fact-Sheet-Article-View/Article/476652/robotic-rovers/"},{"label":"Dartmouth: Cool Robot performance paper (ICRA 2006)","url":"https://crobots.engineering.dartmouth.edu/papers/Crobots_ICRA_2006.pdf"}])

# ===================== v5 expansion =====================
for _f in ("more_hum_def.py","more_soft_nano.py","more_fiction.py"):
    exec(open(_f).read())

# ===================== Dimensions: the live 4D card =====================
add(id="tesseract",name="Tesseract",shortName="Tesseract",maker="Mathematics · Hinton named it, Schläfli found it",country="Hyperspace",flag="🌀",year=1888,categories=["dimensions"],tier="Mythic",special="dimensions",
 tagline="A real 4D hypercube, rotating live in your hands",
 description="Not a robot: the four-dimensional cube. Every frame this card rotates 16 real 4D points through a 4×4 matrix, projects them down to 3D and then to your screen. Drag to spin it; use two fingers to turn it through the fourth dimension.",
 stats=[S("Vertices","16"),S("Edges","32"),S("Faces","24","squares"),S("Cells","8","cubes"),S("Dimensions","4"),S("Schläfli symbol","{4,3,3}")],
 sections=[
  {"title":"What is a tesseract?","body":"A tesseract is the four-dimensional version of a cube. Slide a point along a line to get a segment (2 vertices). Slide the segment sideways to get a square (4). Slide the square upward to get a cube (8). Now slide the cube in a fourth direction, at right angles to all three of the ones we can see, and you get a tesseract (16 vertices)."},
  {"title":"The numbers","body":"16 vertices, 32 edges, 24 square faces and 8 cubic cells. Four edges meet at every vertex, and the 8 cubes that bound it fit together the way 6 squares bound a cube. Count them alternately, vertices minus edges plus faces minus cells, and you get 16 − 32 + 24 − 8 = 0, just as 8 − 12 + 6 = 2 for the cube. The 16-cell (8 / 24 / 32 / 16) and 24-cell (24 / 96 / 96 / 24) in the shape picker are two of its fellow regular 4D shapes."},
  {"title":"How the picture is made","body":"Each corner is a point (x, y, z, w) with every coordinate ±1 (scaled to fit). Rotating in 4D happens in planes, not around axes: the six planes are XY, XZ, YZ and the three that involve w: XW, YW, ZW. An XW rotation mixes x and w the way a normal spin mixes x and y, which is why the cube seems to turn inside out. The app multiplies a 4×4 rotation matrix in float64 (you can watch it under the card). Then it flattens 4D to 3D with perspective, x′ = x · d / (d − w), so points with larger w look bigger, exactly like distance does in a photograph. A second divide does 3D to 2D. Colour comes from w, so the hue shows where each edge sits in the hidden direction."},
  {"title":"What you are seeing","body":"A line in 4D stays a straight line after this perspective, so each edge is drawn as a straight glowing line. The big cube and the small one inside it are the 'near' and 'far' cells in w; as you rotate through XW, ZW or YW they trade places, the inner cube swelling while the outer one shrinks."},
 ],
 facts=["The word 'tesseract' was first used by Charles Howard Hinton in his 1888 book A New Era of Thought, from the Greek for 'four rays'.","The tesseract is one of six convex regular 4-polytopes, first described by Ludwig Schläfli in the mid-19th century.","Salvador Dalí's 1954 painting Corpus Hypercubus shows an unfolded tesseract, the 'Dalí cross' of 8 cubes.","A tesseract has 261 distinct nets (unfoldings) that can each tile 3-space."],
 image=art("tesseract",270),
 sources=[{"label":"Wikipedia: Tesseract","url":W+"Tesseract"},{"label":"Wikipedia: 16-cell","url":W+"16-cell"},{"label":"Wikipedia: 24-cell","url":W+"24-cell"},{"label":"Wolfram MathWorld: Tesseract","url":"https://mathworld.wolfram.com/Tesseract.html"},{"label":"Wikipedia: Corpus Hypercubus","url":W+"Corpus_Hypercubus"}])


# ---------- v5: vivid rewrite of selected existing cards (facts unchanged) ----------
REWRITE={
"unimate":("The arm that clocked in at General Motors in 1961","On a General Motors line in Ewing Township, New Jersey, a 4,000-pound hydraulic arm quietly changed manufacturing in 1961. Unimate lifted red-hot die castings and welded them onto car bodies, work that burned and endangered people. It was the first industrial robot, and it was taught rather than coded: you moved its gripper by hand while it recorded positions on a magnetic drum."),
"shakey":("A wobbling robot that thought before it moved","Shakey, built at SRI in the 1960s, was the first mobile robot to break a command into steps and plan how to carry it out, merging logical reasoning with physical action. A TV camera and bump detectors fed an off-board computer, and the whole machine shook so much it earned its name. The ideas it birthed, from A* search to STRIPS planning, still run inside modern AI and navigation."),
"canadarm":("Canada's 15-metre arm, reaching out of the Shuttle's cargo bay","From the Space Shuttle's payload bay, Canada's arm deployed, maneuvered and captured payloads for three decades, from its debut on STS-2 in 1981 to its retirement in July 2011 after STS-135. After the Columbia disaster it was paired with the Orbiter Boom Sensor System to inspect the shuttle's heat shield."),
"sojourner":("A 10.6-kg pioneer that proved wheels work on Mars","On 4 July 1997 a small six-wheeled rover rolled off the Mars Pathfinder lander in Ares Vallis and proved that wheeled exploration of another planet was possible. It was planned for 7 sols and lasted 83, never straying far from the lander that relayed its messages to Earth."),
"opportunity":("Designed for 90 sols. Lasted 14 years.","Opportunity landed in Meridiani Planum on 25 January 2004 and simply refused to quit: 5,111 sols, 45 kilometres of driving, the Heat Shield Rock meteorite, and Victoria crater along the way. It lived 57 times its design life, and went silent on 10 June 2018, in the middle of a planet-wide dust storm."),
"curiosity":("A nuclear-powered science lab the size of a car","After a journey of about 560 million kilometres, Curiosity touched down in Gale crater less than 2.4 km from the centre of its target, and has been climbing Mount Sharp for over a decade, far past its two-year primary mission."),
"perseverance":("Collecting the first samples meant for return from Mars","Perseverance is working through the ancient delta of Jezero Crater, a former lake, drilling rock cores and sealing them in tubes for a possible trip to Earth. Its MOXIE experiment made 122 grams of oxygen from Martian carbon dioxide, and in July 2024 it found Cheyava Falls, a rock with a possible biosignature."),
"ingenuity":("First powered, controlled flight on another planet","On 19 April 2021 a 1.8-kilogram helicopter lifted off Mars, where the air is about one hundredth as dense as Earth's, like flying at roughly 27,000 m here. Ingenuity was planned for five flights and completed 72, until its rotor blades broke on landing from flight 72 on 18 January 2024."),
"valkyrie":("NASA's disaster-response humanoid, aimed at future space helpers","NASA built Valkyrie for the DARPA Robotics Challenge and as a step toward humanoid helpers on future space missions. Design began in October 2012, and the first prototype was finished in July 2013; at the December 2013 Trials it scored no points, which NASA blamed on a network problem."),
"asimo":("The humanoid that taught the world to love robots","Honda's ASIMO grew from a decade of walking research, was unveiled in October 2000, and then spent 22 years walking, running, climbing stairs and touring the world. Honda retired it in 2022 to focus on avatar-style robotics, reusing its technology in other projects."),
"aibo":("The robot dog that became a design icon","AIBO, short for Artificial Intelligence roBOt and the Japanese word for 'pal', was the first mass-market entertainment robot pet. Its first batch sold out in minutes, the design won Japan's Good Design Grand Prize, and a new generation returned in 2018."),
"roomba":("A reflex-driven vacuum that moved into millions of homes","Launched in September 2002, the Roomba Intelligent FloorVac made household robots mainstream with no map at all: simple reflexes, plus infrared cliff sensors that stop it falling down stairs, following Rodney Brooks' idea that robots can act like insects with simple, tuned behaviors."),
"atlas":("The humanoid that learned to backflip","Unveiled in 2013 with DARPA funding for disaster response, Atlas grew into the most athletic humanoid ever filmed: jumping on boxes and landing a backflip in 2017, running a parkour course in 2021. Its hydraulic generation ended in 2024 and an all-electric Atlas followed."),
"bigdog":("The mule-sized robot that went viral, then went quiet","BigDog, created in 2005 with Harvard's Concord Field Station and funded by DARPA, was a mule-sized legged robot meant to carry gear for soldiers over terrain too rough for wheels or tracks. It went viral, but the project was shelved when its gas engine proved too loud for combat."),
"spot":("The first commercial legged robot from Boston Dynamics","Revealed in June 2016 at just 25 kilograms, Spot became Boston Dynamics' first commercially available robot in 2019. Its SDK went public on GitHub in January 2020, general sales opened on 16 June 2020, and it now works in inspection, construction and public safety."),
"optimus":("Tesla's general-purpose humanoid","Announced as the Tesla Bot at AI Day on 19 August 2021, Optimus appeared as a prototype in 2022 and as a lighter Gen 2 in December 2023, said to be 10 kg lighter than Gen 1 and to walk 30% faster."),
"icefin":("A torpedo-shaped robot that swam under Thwaites Glacier","Icefin is a slim, torpedo-shaped robot built to be lowered through boreholes in Antarctic ice. In January 2020, through a hole melted by a hot-water drill, it slipped into the ocean beneath Thwaites Glacier and observed the ice base and seafloor; a 2023 Nature paper used its data to measure ocean conditions near the grounding zone."),
"nereid-ui":("A hybrid ROV that cruised beneath Arctic sea ice","Tethered to the icebreaker Polarstern by an extremely thin fibre-optic line, Nereid Under Ice made four dives beneath moving Arctic sea ice in July 2014, up to 800 m from the ship. The tether failed on three of the dives, and the vehicle was recovered acoustically."),
"yeti":("A GPS-guided rover that scans polar ice for hidden crevasses","Yeti is a four-wheeled, GPS-guided rover that tows ground-penetrating radar across polar ice to find crevasses before traverse convoys drive over them. Deployed on Greenland's Inland Traverse and the 1,031-mile South Pole Traverse from McMurdo Station, it was probably the first robot to identify hazards hidden under thin snow cover in the field."),
}
COST={ # id: (usd, value, note, source label, url)
"perseverance":(2_750_000_000,"≈$2.75 billion","NASA's planned investment over 11 years","Wikipedia: Perseverance (rover)",W+"Perseverance_(rover)"),
"curiosity":(3_200_000_000,"$3.2 billion","life-cycle cost, 2020 dollars","Wikipedia: Curiosity (rover)",W+"Curiosity_(rover)"),
"ingenuity":(80_000_000,"≈$80 million","to build; ≈$5M to operate","Wikipedia: Ingenuity (helicopter)",W+"Ingenuity_(helicopter)"),
"davinci":(2_000_000,"≈$2 million","per system","Wikipedia: da Vinci Surgical System",W+"Da_Vinci_Surgical_System"),
}
NEWCOST={"mq9-reaper":"Unit cost (avg)","rq4-global-hawk":"Flyaway cost","x47b":"Program cost","mq25-stingray":"Dev. contract","sea-hunter":"Prototype cost","xq58-valkyrie":"Target unit cost"}
for r in R:
    if r["id"] in REWRITE: r["tagline"],r["description"]=REWRITE[r["id"]]
    if r["id"] in COST:
        usd,val,note,lab,url=COST[r["id"]]
        r["costUsd"]=usd
        r["stats"].insert(1,S("Cost",val,note))
        if all(x["url"]!=url for x in r["sources"]): r["sources"].append({"label":lab,"url":url})
    if r["id"]=="scaneagle" and "defense" not in r["categories"]: r["categories"].append("defense")
    # new high-roller cards: make sure the cost stat is the 2nd stat so it shows on the card face
    if r["id"] in NEWCOST:
        st=[x for x in r["stats"] if x["label"]==NEWCOST[r["id"]]]
        if st:
            r["stats"].remove(st[0]); r["stats"].insert(1,st[0])

json.dump(R,open("../src/data/robots.json","w"),indent=1,ensure_ascii=False)
print(len(R),"robots")
