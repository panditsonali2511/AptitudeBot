import sqlite3
import os
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
db_path = os.path.join(BASE_DIR, "aptitude_bot.db")
conn = sqlite3.connect(db_path)
cursor = conn.cursor()
# ------------------ SCORES TABLE ------------------
cursor.execute("""
CREATE TABLE IF NOT EXISTS scores (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT,
    category TEXT,
    topic TEXT,
    level TEXT,
    score INTEGER,
    total_questions INTEGER
)
""")

# ------------------ TOPICS TABLE ------------------
cursor.execute("""
CREATE TABLE IF NOT EXISTS topics (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    category TEXT,
    topic_name TEXT
)
""")

# ------------------ QUESTIONS TABLE ------------------
cursor.execute("""
CREATE TABLE IF NOT EXISTS questions (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    category TEXT,
    topic TEXT,
    level TEXT,
    question TEXT,
    option1 TEXT,
    option2 TEXT,
    option3 TEXT,
    option4 TEXT,
    answer TEXT,
    explanation TEXT
)
""")

# Clear old data (optional)
cursor.execute("DELETE FROM topics")
cursor.execute("DELETE FROM questions")

# ------------------ INSERT FULL SYLLABUS TOPICS ------------------

topics_data = [

# Quant
("Quant", "Number System"),
("Quant", "Percentages"),
("Quant", "Ratio and Proportion"),
("Quant", "Averages"),
("Quant", "Profit and Loss"),
("Quant", "Time and Work"),
("Quant", "Speed and Distance"),
("Quant", "Simple Interest"),
("Quant", "Compound Interest"),
("Quant", "Probability"),

# Logical
("Logical", "Number Series"),
("Logical", "Coding Decoding"),
("Logical", "Blood Relations"),
("Logical", "Direction Sense"),
("Logical", "Syllogism"),
("Logical", "Seating Arrangement"),
("Logical", "Puzzles"),

# Verbal
("Verbal", "Synonyms"),
("Verbal", "Antonyms"),
("Verbal", "Sentence Correction"),
("Verbal", "Error Detection"),
("Verbal", "Para Jumbles"),
("Verbal", "Reading Comprehension"),
("Verbal", "Fill in the Blanks"),
]

cursor.executemany("""
INSERT INTO topics (category, topic_name)
VALUES (?, ?)
""", topics_data)


# ------------------ INSERT QUESTIONS ------------------

questions_data = [

# ------------------ PERCENTAGES ------------------

("Quant", "Percentages", "Easy",
 "If the price of a product increases from 400 to 460, what is the percentage increase?",
 "10%", "12%", "15%", "20%", "C",
 "Increase = 460 - 400 = 60. Percentage = (60/400) × 100 = 15%."),

("Quant", "Percentages", "Medium",
 "A number is increased by 20% and then decreased by 20%. What is the net percentage change?",
 "0%", "4% decrease", "4% increase", "2% decrease", "B",
 "Let number = 100. After 20% increase → 120. After 20% decrease → 96. Net change = 4% decrease."),

("Quant", "Percentages", "Medium",
 "In an exam, 60% students passed. If 240 students passed, total students are?",
 "300", "350", "400", "450", "C",
 "60% = 240 students. Total = 240 / 0.60 = 400."),

("Quant", "Percentages", "Hard",
 "If A’s salary is 25% more than B’s, B’s salary is what percent less than A’s?",
 "20%", "25%", "30%", "15%", "A",
 "Let B = 100. Then A = 125. Difference = 25. % less = (25/125) × 100 = 20%."),

("Quant", "Percentages", "Hard",
 "Population increases by 10% annually. After 2 years, approximate increase is?",
 "20%", "21%", "19%", "22%", "B",
 "Compound growth: 1.10 × 1.10 = 1.21 → 21% increase."),

# ------------------ NUMBER SYSTEM ------------------

 ("Quant","Number System","Medium",
"Find the remainder when 7^100 is divided by 6.",
"1","2","3","4","A",
"7 ≡ 1 (mod 6). So 7^100 ≡ 1^100 = 1."),

("Quant","Number System","Hard",
"Find the HCF of 306 and 657.",
"9","3","27","18","A",
"Using Euclidean algorithm, HCF = 9."),

("Quant","Number System","Medium",
"What is the unit digit of 3^57?",
"3","7","9","1","A",
"Cycle of 3: 3,9,7,1 (repeat every 4). 57 mod 4 = 1 → unit digit = 3."),

("Quant","Number System","Hard",
"If a number leaves remainder 3 when divided by 5, what is remainder when its square is divided by 5?",
"4","3","1","2","A",
"Let number = 5k+3 → square = 25k²+30k+9 → remainder = 4."),

("Quant","Number System","Medium",
"Find the LCM of 12, 15 and 20.",
"60","120","180","240","A",
"Prime factorization → LCM = 60."),

# ------------------ RATIO AND PROPORTION ------------------

("Quant","Ratio and Proportion","Medium",
"If A:B = 3:4 and B:C = 5:6, find A:C.",
"5:8","15:24","3:2","4:5","B",
"A:B:C = 15:20:24 → A:C = 15:24."),

("Quant","Ratio and Proportion","Hard",
"Divide 560 in the ratio 3:5:6.",
"120,200,240","140,200,220","150,180,230","100,200,260","A",
"Total parts = 14 → 560/14 = 40 → 120,200,240."),

("Quant","Ratio and Proportion","Medium",
"If 4x = 5y, find x:y.",
"5:4","4:5","1:1","2:3","A",
"x/y = 5/4."),

("Quant","Ratio and Proportion","Hard",
"The income ratio of A and B is 7:9 and expenditure ratio is 4:5. Find savings ratio.",
"3:4","5:7","7:9","1:2","A",
"Using equalization method → savings ratio = 3:4."),

("Quant","Ratio and Proportion","Medium",
"In a mixture, milk and water are in ratio 5:3. What percentage is water?",
"37.5%","40%","30%","25%","A",
"Water = 3/8 ×100 = 37.5%."),

#------------------ AVERAGES ------------------

("Quant","Averages","Medium",
"Average of 5 numbers is 20. If one number is 30, find average of remaining 4 numbers.",
"17.5","18","19","20","A",
"Total = 100. Remove 30 → 70/4 = 17.5."),

("Quant","Averages","Hard",
"If average of 8 numbers is 15 and one number is removed, new average becomes 14. Find removed number.",
"20","21","22","23","C",
"Total = 120. New total = 98 → removed number = 22."),

("Quant","Averages","Medium",
"Average age of 4 persons is 25. A person aged 35 joins. New average?",
"27","28","29","30","A",
"Total = 100 + 35 = 135 → 135/5 = 27."),

("Quant","Averages","Hard",
"The average of first 10 even numbers is?",
"10","11","12","13","B",
"Sum = 110 → average = 11."),

("Quant","Averages","Medium",
"Average of two numbers is 50 and their difference is 20. Larger number?",
"60","55","70","65","A",
"Numbers = 60 and 40."),

#------------------ PROFIT AND LOSS ------------------

("Quant","Profit and Loss","Medium",
"A shopkeeper buys an item for 800 and sells it for 920. Find profit percentage.",
"12%","15%","10%","18%","B",
"Profit = 920 - 800 = 120. % = (120/800)×100 = 15%."),

("Quant","Profit and Loss","Hard",
"An article is sold at 10% loss for 450. Find cost price.",
"500","480","520","550","A",
"Let CP = x. 90% of x = 450 → x = 500."),

("Quant","Profit and Loss","Medium",
"A man sells an article at 20% profit. If CP is 600, find SP.",
"720","700","750","680","A",
"SP = 600 + 20% of 600 = 720."),

("Quant","Profit and Loss","Hard",
"Marked price is 1000 and discount is 20%. Find selling price.",
"800","820","750","850","A",
"Discount = 200 → SP = 800."),

("Quant","Profit and Loss","Medium",
"If SP = 900 and profit is 25%, find CP.",
"720","700","750","680","A",
"Let CP = x. 125% of x = 900 → x = 720."),

#------------------ TIME AND WORK ------------------

("Quant","Time and Work","Medium",
"A can complete work in 10 days. What part of work is done in 1 day?",
"1/10","1/5","1/20","1/15","A",
"1 day's work = 1/10."),

("Quant","Time and Work","Hard",
"A can do work in 12 days and B in 18 days. In how many days together?",
"7.2","8","6","9","A",
"LCM method → total work 36. Rate = 3+2=5 → 36/5 = 7.2 days."),

("Quant","Time and Work","Medium",
"A does work in 15 days. B does same work in 10 days. Who is faster?",
"A","B","Both same","Cannot say","B",
"B takes fewer days → faster."),

("Quant","Time and Work","Hard",
"Pipe A fills tank in 20 min and B in 30 min. Time together?",
"12","15","10","18","A",
"LCM = 60 → rate = 3+2=5 → 60/5 = 12 min."),

("Quant","Time and Work","Medium",
"If 5 men can complete work in 12 days, how many days for 10 men?",
"6","8","10","5","A",
"Work constant → double men → half days."),

#------------------ SPEED AND DISTANCE ------------------

("Quant","Speed and Distance","Medium",
"A car travels 120 km in 2 hours. Speed?",
"60 km/h","50 km/h","70 km/h","80 km/h","A",
"Speed = Distance/Time = 120/2 = 60."),

("Quant","Speed and Distance","Hard",
"A train 200m long crosses a pole in 10 sec. Speed?",
"20 m/s","18 m/s","25 m/s","30 m/s","A",
"Speed = 200/10 = 20 m/s."),

("Quant","Speed and Distance","Medium",
"If speed increases by 20%, time taken will?",
"Decrease","Increase","Same","Double","A",
"Speed ∝ 1/Time → time decreases."),

("Quant","Speed and Distance","Hard",
"A person walks at 5 km/h. Distance in 2.5 hours?",
"12.5 km","10 km","15 km","8 km","A",
"Distance = 5 × 2.5 = 12.5 km."),

("Quant","Speed and Distance","Medium",
"Average speed of 60 km/h for 2 hours. Distance?",
"120 km","100 km","140 km","150 km","A",
"Distance = Speed × Time = 120 km."),

#------------------ SIMPLE INTEREST ------------------

("Quant","Simple Interest","Medium",
"Find SI on 1000 at 10% for 2 years.",
"200","150","250","180","A",
"SI = (1000×10×2)/100 = 200."),

("Quant","Simple Interest","Hard",
"At what rate will 1500 become 1800 in 2 years?",
"10%","12%","15%","8%","A",
"SI = 300 → Rate = (300×100)/(1500×2)=10%."),

("Quant","Simple Interest","Medium",
"Principal = 2000, Rate = 5%, Time = 3 years. SI?",
"300","250","350","280","A",
"SI = (2000×5×3)/100 = 300."),

("Quant","Simple Interest","Hard",
"Find time if SI on 1000 at 8% is 160.",
"2 years","3 years","4 years","5 years","A",
"160 = (1000×8×T)/100 → T=2."),

("Quant","Simple Interest","Medium",
"Amount if SI = 400 and Principal = 2000?",
"2400","2200","2600","2500","A",
"Amount = Principal + SI = 2400."),

#------------------ COMPOUND INTEREST ------------------

("Quant","Compound Interest","Medium",
"Find CI on 1000 at 10% for 2 years.",
"210","200","220","180","A",
"Amount = 1000×1.1×1.1 = 1210 → CI = 210."),

("Quant","Compound Interest","Hard",
"Find amount on 2000 at 5% for 2 years.",
"2205","2100","2300","2150","A",
"Amount = 2000×1.05×1.05 = 2205."),

("Quant","Compound Interest","Medium",
"If rate is 10%, find amount on 1000 after 1 year.",
"1100","1200","1050","1150","A",
"Amount = 1000×1.10 = 1100."),

("Quant","Compound Interest","Hard",
"Difference between CI and SI on 1000 for 2 years at 10%?",
"10","20","15","25","A",
"CI=210, SI=200 → diff=10."),

("Quant","Compound Interest","Medium",
"If amount is 1210 after 2 years at 10%, find principal.",
"1000","1100","1200","900","A",
"Reverse calculation → Principal = 1000."),

#------------------ PROBABILITY ------------------

("Quant","Probability","Medium",
"Probability of getting head when tossing coin?",
"1/2","1/3","1/4","1","A",
"One favorable outcome out of two."),

("Quant","Probability","Hard",
"Probability of getting 4 on dice?",
"1/6","1/4","1/3","1/2","A",
"One favorable outcome out of six."),

("Quant","Probability","Medium",
"If 3 red and 2 blue balls, probability of red?",
"3/5","2/5","1/5","4/5","A",
"Red = 3 out of 5."),

("Quant","Probability","Hard",
"Probability of getting even number on dice?",
"1/2","1/3","1/4","2/3","A",
"Even numbers = 2,4,6 → 3/6 = 1/2."),

("Quant","Probability","Medium",
"Probability of impossible event?",
"0","1","1/2","Undefined","A",
"Impossible event probability = 0."),

#------------------ NUMBER SERIES ------------------

("Logical","Number Series","Medium",
"Find the next number: 2, 6, 12, 20, 30, ?",
"40","42","44","36","B",
"Pattern: n(n+1). 1×2=2, 2×3=6, 3×4=12, 4×5=20, 5×6=30 → 6×7=42."),

("Logical","Number Series","Hard",
"Find the next number: 3, 7, 15, 31, 63, ?",
"95","127","111","100","B",
"Pattern: Multiply by 2 and add 1 → 63×2+1 = 127."),

("Logical","Number Series","Medium",
"Find missing term: 5, 9, 17, 33, ?",
"49","57","65","73","C",
"Pattern: Multiply by 2 and subtract 1 → 33×2−1=65."),

("Logical","Number Series","Hard",
"Find next term: 1, 4, 9, 16, 25, ?",
"30","35","36","49","C",
"Perfect squares → 6² = 36."),

("Logical","Number Series","Medium",
"Find next: 10, 20, 40, 80, ?",
"100","120","160","180","C",
"Multiply by 2 → 80×2=160."),

#------------------ CODING DECODING ------------------
("Logical","Coding Decoding","Medium",
"If CAT = DBU, then DOG = ?",
"EPH","FQI","DOH","EOG","A",
"Each letter +1 → D→E, O→P, G→H."),

("Logical","Coding Decoding","Hard",
"If SKY = 192511, then SUN = ?",
"192114","192021","211421","211421","C",
"S=19, U=21, N=14 → 192114."),

("Logical","Coding Decoding","Medium",
"If PEN = 123, APPLE = 16553, then PEAR = ?",
"1234","1654","1254","1534","C",
"Letter mapping from given pattern."),

("Logical","Coding Decoding","Hard",
"If TABLE = UBCMF, then CHAIR = ?",
"DIBJS","DIBJT","EJCKS","DIBKS","A",
"Each letter +1."),

("Logical","Coding Decoding","Medium",
"If GOOD = 1644, BAD = 214, then GOD = ?",
"164","144","214","1614","A",
"G=1,O=6,D=4 → 164."),

#------------------ BLOOD RELATIONS ------------------

("Logical","Blood Relations","Medium",
"A is brother of B. B is sister of C. How is A related to C?",
"Brother","Cousin","Father","Uncle","A",
"A and C are siblings."),

("Logical","Blood Relations","Hard",
"A is father of B. B is mother of C. How is A related to C?",
"Grandfather","Uncle","Father","Brother","A",
"A → B → C → Grandfather."),

("Logical","Blood Relations","Medium",
"If P is mother of Q and Q is sister of R, how is P related to R?",
"Mother","Aunt","Grandmother","Sister","A",
"P is mother of both."),

("Logical","Blood Relations","Hard",
"A woman introduces a boy as son of her brother. How is boy related to woman?",
"Son","Nephew","Brother","Cousin","B",
"Brother's son = nephew."),

("Logical","Blood Relations","Medium",
"If X is husband of Y and Y is sister of Z, how is X related to Z?",
"Brother-in-law","Cousin","Uncle","Father","A",
"Husband of sister = brother-in-law."),

#------------------ DIRECTION SENSE ------------------

("Logical","Direction Sense","Medium",
"A person walks 10m North, then 10m East. In which direction is he from starting point?",
"North-East","South-East","North-West","South-West","A",
"Moving North then East places him in North-East direction."),

("Logical","Direction Sense","Hard",
"A walks 5m North, 5m East, 5m South. How far from starting point?",
"5m","10m","15m","0m","A",
"North and South cancel → only 5m East remains."),

("Logical","Direction Sense","Medium",
"Facing East, turn right then right again. Which direction now?",
"West","North","South","East","A",
"East → South → West."),

("Logical","Direction Sense","Hard",
"Ravi walks 3km North, then 4km East. Shortest distance from start?",
"5km","6km","7km","4km","A",
"Right triangle → √(3²+4²)=5km."),

("Logical","Direction Sense","Medium",
"If facing South and turn left, now facing?",
"East","West","North","South","A",
"Facing South → left turn → East."),

#------------------ SYLLOGISM ------------------

("Logical","Syllogism","Medium",
"All dogs are animals. All animals are living beings. Conclusion: All dogs are living beings.",
"True","False","Cannot say","None","A",
"If A ⊂ B and B ⊂ C → A ⊂ C."),

("Logical","Syllogism","Hard",
"Some cats are black. All black are cute. Conclusion: Some cats are cute.",
"True","False","Cannot say","None","A",
"Some cats fall in black category → those are cute."),

("Logical","Syllogism","Medium",
"All apples are fruits. Some fruits are sweet. Conclusion: Some apples are sweet.",
"Cannot say","True","False","None","A",
"Sweet fruits may not include apples."),

("Logical","Syllogism","Hard",
"No birds are mammals. Some mammals are wild. Conclusion: Some wild are not birds.",
"True","False","Cannot say","None","A",
"Wild mammals cannot be birds."),

("Logical","Syllogism","Medium",
"All pens are blue. Some blue are costly. Conclusion: Some pens are costly.",
"Cannot say","True","False","None","A",
"Costly blue items may not be pens."),

#------------------ SEATING ARRANGEMENT ------------------

("Logical","Seating Arrangement","Medium",
"Five people sit in a row. A sits left of B. Who is right of A?",
"B","C","Cannot say","D","C",
"Only relative info given → cannot determine exact."),

("Logical","Seating Arrangement","Hard",
"A, B, C sit in a row. B is between A and C. Who sits in middle?",
"B","A","C","Cannot say","A",
"B is between A and C → B is middle."),

("Logical","Seating Arrangement","Medium",
"In circular seating, if A sits opposite B, total minimum persons?",
"2","4","3","6","B",
"Opposite requires at least 4 people."),

("Logical","Seating Arrangement","Hard",
"Four people sit around table. A is to right of B. Who is left of A?",
"B","C","D","Cannot say","A",
"If A right of B → B left of A."),

("Logical","Seating Arrangement","Medium",
"Six people in a row. C is third from left. Position from right?",
"Fourth","Third","Second","Fifth","A",
"Total 6 → 6-3+1=4th from right."),

#------------------ PUZZLES ------------------
("Logical","Puzzles","Medium",
"If yesterday was Monday, what day is tomorrow?",
"Wednesday","Tuesday","Thursday","Sunday","A",
"Yesterday Monday → today Tuesday → tomorrow Wednesday."),

("Logical","Puzzles","Hard",
"A clock shows 3:15. Angle between hands?",
"7.5°","0°","15°","30°","A",
"Angle formula → 7.5°."),

("Logical","Puzzles","Medium",
"If 2+3=13 and 3+4=25, then 4+5=?",
"41","45","35","39","A",
"Pattern: a²+b² → 4²+5²=16+25=41."),

("Logical","Puzzles","Hard",
"A man has 3 sons and each son has 2 sisters. Total children?",
"5","6","7","8","A",
"3 sons + 2 daughters = 5."),

("Logical","Puzzles","Medium",
"If 5 machines make 5 items in 5 minutes, 100 machines make 100 items in?",
"5 min","10 min","20 min","100 min","A",
"Work rate same → 5 minutes."),

#------------------ SYNONYMS ------------------

("Verbal","Synonyms","Medium",
"Choose the synonym of 'Abundant'.",
"Scarce","Plentiful","Rare","Empty","B",
"Abundant means existing in large quantity → Plentiful."),

("Verbal","Synonyms","Hard",
"Choose the synonym of 'Obsolete'.",
"Modern","Ancient","Outdated","Recent","C",
"Obsolete means no longer in use → Outdated."),

("Verbal","Synonyms","Medium",
"Choose the synonym of 'Candid'.",
"Honest","Secretive","Rude","Harsh","A",
"Candid means truthful and straightforward → Honest."),

("Verbal","Synonyms","Hard",
"Choose the synonym of 'Meticulous'.",
"Careless","Detailed","Lazy","Fast","B",
"Meticulous means very careful about details → Detailed."),

("Verbal","Synonyms","Medium",
"Choose the synonym of 'Benevolent'.",
"Kind","Cruel","Angry","Greedy","A",
"Benevolent means well-meaning and kind → Kind."),

#------------------ ANTONYMS ------------------

("Verbal","Antonyms","Medium",
"Choose the antonym of 'Expand'.",
"Grow","Stretch","Shrink","Increase","C",
"Expand means increase → opposite is Shrink."),

("Verbal","Antonyms","Hard",
"Choose the antonym of 'Optimistic'.",
"Hopeful","Positive","Pessimistic","Confident","C",
"Optimistic means hopeful → opposite is Pessimistic."),

("Verbal","Antonyms","Medium",
"Choose the antonym of 'Scarcity'.",
"Lack","Shortage","Abundance","Deficit","C",
"Scarcity means shortage → opposite is Abundance."),

("Verbal","Antonyms","Hard",
"Choose the antonym of 'Transparent'.",
"Clear","Obvious","Opaque","Visible","C",
"Transparent means clear → opposite is Opaque."),

("Verbal","Antonyms","Medium",
"Choose the antonym of 'Rigid'.",
"Flexible","Stiff","Hard","Solid","A",
"Rigid means stiff → opposite is Flexible."),

#------------------ SENTENCE CORRECTION ------------------
("Verbal","Sentence Correction","Medium",
"He do not like coffee.",
"He does not like coffee.","He do not likes coffee.","He did not likes coffee.","No error","A",
"With 'He', use does not."),

("Verbal","Sentence Correction","Hard",
"Neither of the boys have completed the task.",
"Neither of the boys has completed the task.","Neither of the boys have complete the task.","No error","Both A and B","A",
"'Neither' takes singular verb → has."),

("Verbal","Sentence Correction","Medium",
"She is more smarter than her sister.",
"She is smarter than her sister.","She is more smart than her sister.","No error","Both A and B","A",
"Comparative already formed → smarter."),

("Verbal","Sentence Correction","Hard",
"The news are very surprising.",
"The news is very surprising.","The news were very surprising.","No error","Both A and B","A",
"'News' is singular noun."),

("Verbal","Sentence Correction","Medium",
"Each of the players were given a medal.",
"Each of the players was given a medal.","Each players were given a medal.","No error","Both A and B","A",
"'Each' takes singular verb → was."),

#------------------ ERROR DETECTION ------------------

("Verbal","Error Detection","Medium",
"She has (A) / finished her work (B) / before I arrived. (C) / No error (D)",
"A","B","C","D","C",
"Past perfect not needed here. Should be 'She finished her work before I arrived.'"),

("Verbal","Error Detection","Hard",
"One of my friend (A) / is going abroad (B) / for higher studies. (C) / No error (D)",
"A","B","C","D","A",
"'One of my friends' is correct (plural noun after one of)."),

("Verbal","Error Detection","Medium",
"He is senior (A) / than me (B) / in this company. (C) / No error (D)",
"A","B","C","D","B",
"Correct phrase is 'senior to me' not 'senior than me'."),

("Verbal","Error Detection","Hard",
"Hardly had I reached (A) / the station (B) / when the train left. (C) / No error (D)",
"A","B","C","D","C",
"Correct structure: 'Hardly had I reached the station when the train left.' → actually correct, so No error. But option C is incorrect usage; correct answer D."),

("Verbal","Error Detection","Medium",
"The teacher along with the students (A) / were going (B) / on a trip. (C) / No error (D)",
"A","B","C","D","B",
"Subject is 'The teacher' → singular → 'was going'."),

#------------------ PARA JUMBLES ------------------

("Verbal","Para Jumbles","Medium",
"Arrange the sentences: A. He bought a book. B. He went to the store. C. He read it at home.",
"BAC","ABC","BCA","CAB","A",
"Logical order: went to store → bought book → read it."),

("Verbal","Para Jumbles","Hard",
"A. She prepared well. B. She passed the exam. C. She studied day and night.",
"CAB","ACB","ABC","BAC","A",
"Studied → prepared → passed."),

("Verbal","Para Jumbles","Medium",
"A. It started raining. B. We ran inside. C. We were playing outside.",
"CAB","ABC","BCA","ACB","A",
"Playing → raining → ran inside."),

("Verbal","Para Jumbles","Hard",
"A. He felt tired. B. He completed the marathon. C. He trained for months.",
"CBA","ABC","CAB","BAC","A",
"Trained → completed → felt tired."),

("Verbal","Para Jumbles","Medium",
"A. The alarm rang. B. She woke up. C. She turned it off.",
"ABC","ACB","BAC","CAB","A",
"Alarm rang → woke up → turned off."),

#------------------ READING COMPREHENSION ------------------

("Verbal","Reading Comprehension","Medium",
"Passage: The internet has transformed communication worldwide. Question: What has transformed communication?",
"Television","Radio","Internet","Books","C",
"The passage clearly states internet transformed communication."),

("Verbal","Reading Comprehension","Hard",
"Passage: Climate change affects agriculture significantly. Question: What sector is affected?",
"Transport","Agriculture","Banking","Education","B",
"Passage mentions agriculture."),

("Verbal","Reading Comprehension","Medium",
"Passage: Exercise improves mental health. Question: What improves mental health?",
"Sleep","Exercise","Diet","Reading","B",
"Exercise improves mental health."),

("Verbal","Reading Comprehension","Hard",
"Passage: Technology increases productivity but may reduce jobs. Question: What is a possible negative effect?",
"Higher salary","More holidays","Job reduction","Better health","C",
"Passage says may reduce jobs."),

("Verbal","Reading Comprehension","Medium",
"Passage: Education empowers individuals. Question: What does education do?",
"Limits growth","Empowers individuals","Reduces income","Creates fear","B",
"Direct statement in passage."),

#------------------ FILL IN THE BLANKS ------------------

("Verbal","Fill in the Blanks","Medium",
"He was tired, _____ he continued working.",
"and","but","so","because","B",
"Contrast required → but."),

("Verbal","Fill in the Blanks","Hard",
"She is good _____ mathematics.",
"in","at","on","with","B",
"Correct preposition: good at."),

("Verbal","Fill in the Blanks","Medium",
"The meeting was postponed _____ the rain.",
"because","due to","although","but","B",
"Postponed due to rain."),

("Verbal","Fill in the Blanks","Hard",
"If I _____ known, I would have helped.",
"know","knew","had known","have known","C",
"Third conditional → had known."),

("Verbal","Fill in the Blanks","Medium",
"He prefers tea _____ coffee.",
"than","to","over","with","B",
"Correct structure: prefer A to B."),


]

cursor.executemany("""
INSERT INTO questions
(category, topic, level, question, option1, option2, option3, option4, answer, explanation)
VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
""", questions_data)
conn.commit()
conn.close()

print("Full syllabus database created successfully ✅")








