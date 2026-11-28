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
 tagline="A bipedal worker built for warehouses",
 description="Digit is a bipedal robot designed to move totes in logistics sites, the successor to Agility's Cassie walker, with reverse-knee legs and a pair of arms.",
 stats=[S("Height","175 cm (5′9″)"),S("Weight","65 kg (140 lb)"),S("Payload","16 kg (35 lb)"),S("Runtime","≈4 h","company-claimed")],
 facts=["Agility was founded in 2015 as a spin-off of Oregon State University's Dynamic Robotics Lab.","Digit was unveiled in February 2019 as the successor to Cassie.","GXO Logistics began a proof-of-concept pilot with Digit in December 2023."],
 image=art("humanoid",190),
 sources=[{"label":"Agility Robotics: Digit","url":"https://www.agilityrobotics.com/solutions/digit/spec-sheet"},{"label":"Agility: GXO pilot","url":"https://www.agilityrobotics.com/content/gxo-conducting-industry-leading-pilot-of-human-centric-robot"},{"label":"Wikipedia: Agility Robotics","url":W+"Agility_Robotics"}])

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

add(id="ameca",name="Ameca",maker="Engineered Arts",country="United Kingdom",flag="🇬🇧",year=2021,categories=["humanoid"],tier="Rare",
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

json.dump(R,open("../src/data/robots.json","w"),indent=1,ensure_ascii=False)
print(len(R),"robots")
