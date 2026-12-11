<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>My Python Programs</title>
<link href="https://fonts.googleapis.com/css2?family=Bricolage+Grotesque:wght@600;800&family=JetBrains+Mono:wght@400;600&display=swap" rel="stylesheet">
<style>
:root{--bg:#f4f7fb;--card:#fff;--ink:#14213d;--mute:#5b6784;--line:#d5dcea;--acc:#2f5bea;--hi:#ffe14d;--code:#101828;--codeink:#e6edf7;box-sizing:border-box;padding-top:env(safe-area-inset-top,0px);padding-bottom:env(safe-area-inset-bottom,0px)}
@media (prefers-color-scheme:dark){:root:not([data-theme=light]){--bg:#0e1424;--card:#171f35;--ink:#e8edf8;--mute:#95a1bf;--line:#2a3555;--acc:#7c9bff;--hi:#8a7400;--code:#080c18}}
:root[data-theme=dark]{--bg:#0e1424;--card:#171f35;--ink:#e8edf8;--mute:#95a1bf;--line:#2a3555;--acc:#7c9bff;--hi:#8a7400;--code:#080c18}
html{scroll-padding-top:env(safe-area-inset-top,0px)}
*{box-sizing:border-box}
body{margin:0;background:var(--bg);color:var(--ink);font:16px/1.6 system-ui,-apple-system,Segoe UI,sans-serif;background-image:radial-gradient(700px 450px at 90% -5%,rgba(124,92,255,.25),transparent),radial-gradient(550px 420px at -5% 25%,rgba(255,122,89,.18),transparent),radial-gradient(600px 400px at 70% 100%,rgba(18,184,148,.14),transparent);background-attachment:fixed}
body::before{content:"";position:fixed;inset:0 0 auto;height:env(safe-area-inset-top,0px);background:var(--bg);z-index:10}
h1,h2,h3{font-family:'Bricolage Grotesque',system-ui,sans-serif;line-height:1.15;margin:0 0 .5em}
code,pre,.mono{font-family:'JetBrains Mono',ui-monospace,Consolas,monospace}
header{position:sticky;top:env(safe-area-inset-top,0px);z-index:5;background:color-mix(in srgb,var(--card) 82%,transparent);backdrop-filter:blur(10px);border-bottom:1px solid var(--line);display:flex;gap:6px;align-items:center;padding:10px 16px;flex-wrap:wrap;transition:padding .25s,box-shadow .25s}
header.sm{padding:5px 16px;box-shadow:0 6px 20px rgba(20,33,61,.14)}
.logo{font:800 20px 'Bricolage Grotesque',sans-serif;margin-right:auto;cursor:pointer;background:linear-gradient(transparent 62%,rgba(255,200,40,.7) 62%)}
nav button,.tbtn{font:inherit;background:none;border:0;color:var(--ink);padding:6px 12px;cursor:pointer;border-radius:6px}
nav button.on{background:linear-gradient(135deg,#5b5bf0,#9b5cff);color:#fff}
button:focus-visible,input:focus-visible{outline:3px solid var(--acc);outline-offset:2px}
main{max-width:920px;margin:0 auto;padding:28px 16px 60px}
.hero{display:grid;grid-template-columns:1.1fr .9fr;gap:34px;align-items:center;padding:36px 0 10px}
@media(max-width:760px){.hero{grid-template-columns:1fr}}
.hero h1{font-size:clamp(34px,7vw,60px);font-weight:800;max-width:14ch}
.hero p{max-width:60ch;color:var(--mute);font-size:18px}
.mark{background:linear-gradient(transparent 58%,rgba(255,122,89,.55) 58%)}
.cta{display:flex;gap:12px;flex-wrap:wrap;margin:22px 0}
.big{font:600 16px 'Bricolage Grotesque',sans-serif;border:0;box-shadow:0 6px 18px rgba(91,91,240,.25);border-radius:12px;background:var(--card);color:var(--ink);padding:12px 20px;cursor:pointer;transition:transform .15s}
.big:hover{transform:translateY(-2px)}
.big.p{background:linear-gradient(135deg,#5b5bf0,#9b5cff);color:#fff}
.big:not(.p){box-shadow:0 6px 18px rgba(0,0,0,.1)}
.stats{display:flex;gap:8px;flex-wrap:wrap}
.stats span{font-size:13px;background:var(--card);border:1px solid var(--line);padding:4px 12px;border-radius:999px;color:var(--mute)}
.facts{display:grid;grid-template-columns:repeat(auto-fit,minmax(240px,1fr));gap:16px;margin-top:26px}
.box{background:var(--card);border:1px solid var(--line);border-radius:14px;padding:16px 18px;box-shadow:0 4px 14px rgba(20,33,61,.07);transition:transform .15s,box-shadow .15s}
.box:hover{transform:translateY(-3px);box-shadow:0 10px 24px rgba(20,33,61,.14)}
.box h3{font-size:18px}.box p{margin:0;color:var(--mute)}
.search{width:100%;font:inherit;padding:14px 18px;border:1px solid var(--line);border-radius:14px;box-shadow:0 6px 18px rgba(20,33,61,.08);background:var(--card);color:var(--ink);margin:6px 0 16px}
.list{display:grid;gap:10px}
.item{display:flex;gap:12px;align-items:center;background:var(--card);border:1px solid var(--line);border-radius:12px;box-shadow:0 3px 10px rgba(20,33,61,.06);padding:12px 14px;cursor:pointer;text-align:left;font:inherit;color:var(--ink);width:100%;transition:transform .15s,box-shadow .15s}
.item:hover{transform:translateX(4px);box-shadow:0 8px 20px rgba(20,33,61,.14);border-color:var(--ink)}
.item .q{font:600 14px 'JetBrains Mono',monospace;background:var(--c);color:#fff;padding:4px 9px;border-radius:8px;text-align:center;min-width:42px}
.qq{background:var(--c);color:#fff;padding:2px 12px;border-radius:10px;font:600 .6em 'JetBrains Mono',monospace;vertical-align:middle;margin-right:8px}
.tag{font-size:12px;color:var(--mute);margin-left:auto;text-align:right}
.tabs{display:flex;gap:8px;flex-wrap:wrap;margin:14px 0 18px}
.tabs button{font:inherit;border:1px solid var(--line);border-radius:999px;background:var(--card);color:var(--ink);padding:8px 16px;cursor:pointer}
.tabs button.on{background:linear-gradient(135deg,#5b5bf0,#9b5cff);color:#fff;border-color:transparent}
.win{background:var(--code);border-radius:14px;box-shadow:0 20px 50px rgba(60,50,160,.35);overflow:hidden;border:1px solid rgba(255,255,255,.08)}
.win .bar{display:flex;gap:7px;align-items:center;padding:11px 16px;background:rgba(255,255,255,.06)}
.win .bar i{width:11px;height:11px;border-radius:50%;background:#ff5f56}
.win .bar i:nth-child(2){background:#ffbd2e}.win .bar i:nth-child(3){background:#27c93f}
.win .bar b{margin-left:8px;font:400 12px 'JetBrains Mono',monospace;color:#8a96b4}
.copy-btn{margin-left:auto;font:600 12px 'JetBrains Mono',monospace;background:rgba(255,255,255,.1);color:#e6edf7;border:1px solid rgba(255,255,255,.15);padding:4px 10px;border-radius:6px;cursor:pointer;transition:background .15s}
.copy-btn:hover{background:rgba(255,255,255,.2)}
pre{background:var(--code);color:var(--codeink);padding:16px 20px;margin:0;overflow-x:auto;font-size:14.5px;line-height:1.65;tab-size:4}
.k{color:#c792ea}.s{color:#c3e88d}.n{color:#f78c6c}.c{color:#7f8aa3;font-style:italic}.fn{color:#82aaff}
.scroll{overflow-x:auto}
table{border-collapse:collapse;width:100%;background:var(--card)}
th,td{border:1px solid var(--line);padding:10px 12px;text-align:left;vertical-align:top;font-size:15px}
th{background:#5b5bf0;color:#fff}
.ipo-flow{display:flex;align-items:stretch;gap:12px;margin:12px 0;flex-wrap:wrap}
.ipo-step{flex:1;min-width:190px;padding:12px 14px;border-left:4px solid var(--acc);background:color-mix(in srgb,var(--card) 75%,transparent);border-radius:0 10px 10px 0}
.ipo-step:nth-of-type(2){border-left-color:#ff7a59}
.ipo-step:nth-of-type(3){border-left-color:#12b886}
.ipo-step .lbl{font:700 13px 'JetBrains Mono',monospace;text-transform:uppercase;letter-spacing:.04em;color:var(--acc);margin-bottom:4px;display:block}
.ipo-step:nth-of-type(2) .lbl{color:#ff7a59}
.ipo-step:nth-of-type(3) .lbl{color:#12b886}
.ipo-step p{margin:0;font-size:15.5px;color:var(--ink)}
.ipo-arrow{display:flex;align-items:center;justify-content:center;font:800 22px 'JetBrains Mono',monospace;color:var(--mute);padding:0 2px;user-select:none}
@media(max-width:680px){.ipo-flow{flex-direction:column;gap:6px}.ipo-arrow{transform:rotate(90deg);padding:2px 0}}
ol{padding-left:22px}li{margin:6px 0}
.tip{background:var(--hi);color:#14213d;padding:10px 14px;border-radius:8px;margin-top:14px}
.back{margin-bottom:6px}.muted{color:var(--mute)}
footer{text-align:center;color:var(--mute);padding:20px 16px 40px;font-size:14px}
#bar{position:fixed;left:0;top:env(safe-area-inset-top,0px);height:4px;width:100%;transform-origin:0 50%;transform:scaleX(var(--p,0));background:linear-gradient(90deg,#5b5bf0,#ff7a59,#12b886);z-index:20}
.rv{opacity:0;transform:translateY(34px) scale(.98);transition:opacity .7s ease,transform .7s cubic-bezier(.2,.7,.2,1)}
.rv.in{opacity:1;transform:none}
.hero .win{transform:translateY(calc(var(--py,0)*1px)) rotate(calc(var(--rot,0)*1deg));will-change:transform}
.path{position:relative;margin:18px 0 10px;padding-left:50px}
.path::before{content:"";position:absolute;left:15px;top:0;bottom:0;width:4px;border-radius:4px;background:var(--line)}
.path .fill{position:absolute;left:15px;top:0;width:4px;border-radius:4px;background:linear-gradient(#5b5bf0,#ff7a59);height:0}
.step{position:relative;padding:2px 0 34px;opacity:.4;transition:opacity .4s}
.step.on{opacity:1}
.step b{position:absolute;left:-50px;top:0;width:34px;height:34px;border-radius:50%;background:var(--card);border:3px solid var(--line);display:grid;place-items:center;font:700 14px 'JetBrains Mono',monospace;transition:all .4s}
.step.on b{background:linear-gradient(135deg,#5b5bf0,#9b5cff);border-color:transparent;color:#fff;transform:scale(1.12)}
.step h3{margin:0 0 2px}.step p{margin:0;color:var(--mute);max-width:55ch}
@media(prefers-reduced-motion:reduce){.step,.step b,header{transition:none}}
.flip{display:grid;grid-template-columns:repeat(22,1fr);gap:2px;max-width:860px;margin:0 auto 24px;padding:clamp(6px,1.6vw,16px);background:#0d1222;border:1px solid rgba(255,255,255,.08);border-radius:16px;box-shadow:0 24px 60px rgba(20,20,80,.35)}
.fc{position:relative;aspect-ratio:3/5;perspective:140px;overflow:hidden;border-radius:3px;border:1px solid #05070f}
.fc::after{content:"";position:absolute;left:0;right:0;top:50%;height:1px;background:rgba(0,0,0,.65);z-index:5}
.h{position:absolute;left:0;right:0;height:calc(50% - .5px);overflow:hidden;color:#fff;backface-visibility:hidden}
.h.t{top:0;background:#27315a;border-radius:3px 3px 0 0;transform-origin:50% 100%}
.h.b{bottom:0;background:#202949;border-radius:0 0 3px 3px;transform-origin:50% 0}
.h.f{background:#2d3868;z-index:2}.h.g{z-index:2}
.h i{position:absolute;left:0;right:0;height:200%;display:flex;align-items:center;justify-content:center;font:700 clamp(7px,2.2vw,24px)/1 'JetBrains Mono',ui-monospace,monospace;font-style:normal;color:inherit;user-select:none}
.h.t i{top:0}.h.b i{bottom:0}
.f,.g{visibility:hidden}.on .f,.on .g{visibility:visible}
</style></head><body>
<div id="bar"></div><header><span class="logo" onclick="go('home')">My Python Programs</span>
<nav><button data-v="home">Home</button><button data-v="syllabus">Syllabus questions</button><button data-v="projects">Projects</button></nav></header>
<main id="app"></main><footer>Built with Python practice and curiosity 🐍</footer>
<script>
const PROGRAMS=[
{id:"Q1",title:"Area of circle and triangle",tags:"math area circle triangle radius height pi",
code:`import math
radius = float(input("Enter radius of circle: "))
area_of_circle = math.pi * (radius ** 2)
print(f"Area of circle : {round(area_of_circle, 2)}")

length, height = map(float, input("Enter base and height of triangle with space: ").split())
area_of_triangle = 0.5 * length * height
print(f"Area of triangle : {area_of_triangle}")`,
ipo:{i:"radius of circle, then base (length) and height of triangle",p:"circle area = π × r²; triangle area = 0.5 × base × height",o:"both areas (circle rounded to 2 decimals)"},
algo:["Start","Read the radius","Compute area = π × radius × radius","Print the circle area rounded to 2 decimals","Read base (length) and height","Compute area = 0.5 × length × height","Print the triangle area","Stop"],
dry:{inp:"radius = 3, length = 4, height = 5",rows:[["radius = 3.0","radius holds 3.0"],["area_of_circle = π × 3²","3.14159 × 9 = 28.27431"],["print round(…, 2)","Area of circle : 28.27"],["length = 4.0, height = 5.0","two values read from one line"],["area_of_triangle = 0.5 × 4.0 × 5.0","10.0"],["print","Area of triangle : 10.0"]]},
exp:"input() always gives text, so float() turns it into a number. math.pi is the value of π. ** is the power operator, so radius ** 2 means radius squared. map(float, ...split()) splits the line at spaces and converts each piece to a number, which lets you read two values in one line. round(x, 2) keeps two decimal places.",
tip:""},
{id:"Q2",title:"Swap two variables",tags:"swap variables temp xor addition",
code:`a, b = map(int, input("Enter two integers with space: ").split())
print(f"a = {a} , b = {b}")
print("-------After swap-------")
a, b = b, a
print(f"a = {a} , b = {b}")

# method 2: temporary variable
temp = a
a = b
b = temp
print(f"a = {a} , b = {b}")

# method 3a: addition and subtraction
a = a + b
b = a - b
a = a - b
print(f"a = {a} , b = {b}")

# method 3b: XOR
a = a ^ b
b = a ^ b
a = a ^ b
print(f"a = {a} , b = {b}")`,
ipo:{i:"two integers a and b",p:"exchange their values using 4 different methods",o:"a and b after each swap"},
algo:["Start","Read a and b","Method 1: use tuple swap a, b = b, a","Method 2: temp = a, a = b, b = temp","Method 3: a = a + b, b = a - b, a = a - b","Method 4: a = a ^ b, b = a ^ b, a = a ^ b","Print a and b after each method","Stop"],
dry:{inp:"a = 5, b = 9",rows:[["a, b = b, a","a = 9, b = 5"],["temp = a; a = b; b = temp","temp = 9, a = 5, b = 9"],["a = a + b","a = 14"],["b = a - b","b = 14 - 9 = 5"],["a = a - b","a = 14 - 5 = 9"],["XOR steps","a = 9^5 = 12, b = 12^5 = 9, a = 12^9 = 5"]]},
exp:"Swapping means two variables trade values. Python can do it in one line with a, b = b, a. The temp method works like pouring juice between glasses using a third glass. The addition trick stores the sum in a, then subtracts to recover each original value. XOR (^) compares bits: x ^ y ^ y gives back x, so three XORs swap the values without extra memory.",
tip:"Each method swaps again, so a and b flip back and forth."},
{id:"Q3",title:"Generate a random number",tags:"random randint limits range",
code:`import random
start = int(input("Enter lower limit: "))
end = int(input("Enter upper limit: "))
num = random.randint(start, end)
print(num)`,
ipo:{i:"lower limit and upper limit",p:"pick a random whole number in the inclusive range [start, end]",o:"the random number"},
algo:["Start","Import the random module","Read start and end","Ask random.randint(start, end) for a number between them","Print it","Stop"],
dry:{inp:"start = 1, end = 10",rows:[["start = 1, end = 10","limits stored"],["randint(1, 10)","can return any integer from 1 to 10"],["num = 7 (example)","random, changes each run"],["print(num)","7"]]},
exp:"random.randint(a, b) returns a whole number from a to b, and both ends are included. Because the number is random, your output differs every run.",
tip:""},
{id:"Q4",title:"Convert km to miles",tags:"conversion kilometers miles distance",
code:`km = float(input("Enter distance in kilometers: "))
miles = km * 0.621371
print(f"{km}km = {miles}miles")`,
ipo:{i:"distance in kilometers",p:"miles = km × 0.621371",o:"distance in miles"},
algo:["Start","Read km","Multiply km by 0.621371 to get miles","Print km and miles","Stop"],
dry:{inp:"km = 10",rows:[["km = 10.0","value stored"],["miles = 10.0 × 0.621371","6.21371"],["print","10.0km = 6.21371miles"]]},
exp:"One kilometer is about 0.621371 miles, so multiplying converts the unit. float() lets users type decimals like 2.5. The f-string puts variable values inside the printed text.",tip:""},
{id:"Q5",title:"Maximum of two numbers",tags:"maximum greater compare if elif else",
code:`num1 = float(input("Enter first number: "))
num2 = float(input("Enter second number: "))
if num1 > num2:
    print(f"{num1} is greater than {num2}")
elif num2 > num1:
    print(f"{num2} is greater than {num1}")
else:
    print("Both are equal")`,
ipo:{i:"two numbers",p:"compare them with > ",o:"which is greater, or that they are equal"},
algo:["Start","Read num1 and num2","If num1 > num2, print num1 is greater","Else if num2 > num1, print num2 is greater","Else print both are equal","Stop"],
dry:{inp:"num1 = 8, num2 = 12",rows:[["num1 > num2 ?","8.0 > 12.0 is False, skip"],["num2 > num1 ?","12.0 > 8.0 is True"],["print","12.0 is greater than 8.0"],["else block","skipped"]]},
exp:"if / elif / else checks conditions from top to bottom and runs only the first one that is true. The else block catches the leftover case: the numbers are equal.",tip:""},
{id:"Q6",title:"Check even or odd",tags:"even odd modulus remainder zero",
code:`num = int(input("Enter any number: "))

if num % 2 == 0 and num != 0:
    print("The number is even")
elif num == 0:
    print("The number is zero")
else:
    print("The number is odd")`,
ipo:{i:"one integer",p:"find the remainder when divided by 2 (num % 2)",o:"even, odd or zero"},
algo:["Start","Read num","If num % 2 is 0 and num is not 0, print even","Else if num is 0, print zero","Else print odd","Stop"],
dry:{inp:"num = 7",rows:[["7 % 2","remainder 1"],["1 == 0 ?","False, so not even"],["num == 0 ?","False"],["else runs","The number is odd"]]},
exp:"% gives the remainder. Even numbers leave remainder 0 when divided by 2; odd numbers leave 1. Your program treats 0 separately, which is a nice extra touch. Negative numbers work too, for example -4 % 2 is 0.",tip:""},
{id:"Q7",title:"Positive, negative or zero",tags:"positive negative zero sign compare",
code:`num = float(input("Enter the number: "))
if num > 0:
    print("The number is positive")
elif num < 0:
    print("The number is negative")
else:
    print("The number is zero")`,
ipo:{i:"one number",p:"compare it with 0",o:"positive, negative or zero"},
algo:["Start","Read num","If num > 0 print positive","Else if num < 0 print negative","Else print zero","Stop"],
dry:{inp:"num = -3",rows:[["num = -3.0","stored"],["num > 0 ?","False"],["num < 0 ?","True"],["print","The number is negative"]]},
exp:"Every number is above 0, below 0 or exactly 0, so three branches cover all cases.",tip:""},
{id:"Q8",title:"Minimum desks required",tags:"desks ceil math students classroom",
problem:"Each desk seats two students. Given the students in three classes, print the smallest total number of desks.",
code:`import math
class1_students = int(input("Enter strength of class1: "))
class2_students = int(input("Enter strength of class2: "))
class3_students = int(input("Enter strength of class3: "))

desk1 = math.ceil(class1_students / 2)
desk2 = math.ceil(class2_students / 2)
desk3 = math.ceil(class3_students / 2)

total_desks = desk1 + desk2 + desk3
print(f"Minimum desks needed = {total_desks}")`,
ipo:{i:"number of students in 3 classes",p:"desks per class = students ÷ 2 rounded up; add the three",o:"total desks"},
algo:["Start","Read the students in class 1, 2 and 3","For each class compute desks = ceil(students / 2)","Add the three desk counts","Print the total","Stop"],
dry:{inp:"20, 21, 22 students",rows:[["20 / 2 = 10.0","ceil gives 10"],["21 / 2 = 10.5","ceil gives 11"],["22 / 2 = 11.0","ceil gives 11"],["10 + 11 + 11","32"],["print","Minimum desks needed = 32"]]},
exp:"Dividing by 2 gives how many full desks you need, but an odd student still needs a desk. math.ceil rounds up to the next whole number, so 10.5 becomes 11. Rounding each class separately matters, because classes cannot share a desk.",tip:""},
{id:"Q9",title:"Angle of the hour hand",tags:"clock angle hour minute second degrees",
problem:"H hours, M minutes and S seconds have passed since midnight (0 ≤ H < 12). Find the angle of the hour hand.",
code:`h = int(input("Enter Hours (0-11): "))
m = int(input("Enter minutes (0-59): "))
s = int(input("Enter seconds (0-59): "))

angle = 30 * h + 0.5 * m + s / 120
print(f"Hour hand angle: {angle} degrees")`,
ipo:{i:"hours, minutes, seconds",p:"angle = 30·h + 0.5·m + s/120",o:"hour hand angle in degrees"},
algo:["Start","Read h, m and s","Compute 30 × h (degrees from full hours)","Add 0.5 × m (hand moves as minutes pass)","Add s / 120 (hand moves as seconds pass)","Print the angle","Stop"],
dry:{inp:"h = 3, m = 30, s = 0",rows:[["30 × 3","90"],["0.5 × 30","15"],["0 / 120","0"],["90 + 15 + 0","105.0"],["print","Hour hand angle: 105.0 degrees"]]},
exp:"A clock circle is 360°, and 12 hours share it, so one hour is 30°. In one hour (60 minutes) the hand moves 30°, so each minute adds 0.5°. In one minute (60 seconds) it moves 0.5°, so each second adds 0.5 ÷ 60 = 1/120°.",tip:""},
{id:"Q10",title:"Fourth vertex of a rectangle",tags:"rectangle vertex coordinates xor geometry",
problem:"Three vertices of an axis-parallel rectangle are given. Find the fourth.",
code:`x1, y1 = map(int, input("Enter x1, y1: ").split())
x2, y2 = map(int, input("Enter x2, y2: ").split())
x3, y3 = map(int, input("Enter x3, y3: ").split())

x4 = x1 ^ x2 ^ x3
y4 = y1 ^ y2 ^ y3
print(f"Fourth vertex: ({x4}, {y4})")`,
ipo:{i:"three points (x, y)",p:"x4 = x1 ^ x2 ^ x3 and y4 = y1 ^ y2 ^ y3",o:"coordinates of the fourth point"},
algo:["Start","Read three points","In a rectangle each x value appears exactly twice, and so does each y value","XOR of all three x values cancels the pair and leaves the missing x","Do the same for y","Print (x4, y4)","Stop"],
dry:{inp:"(1, 4), (1, 6), (7, 4)",rows:[["x4 = 1 ^ 1 ^ 7","1 ^ 1 = 0, then 0 ^ 7 = 7"],["y4 = 4 ^ 6 ^ 4","4 ^ 4 = 0, then 0 ^ 6 = 6"],["print","Fourth vertex: (7, 6)"]]},
exp:"Sides are parallel to the axes, so the four corners use only two different x values and two different y values, and each appears twice. Three given points show one of those values only once. XOR cancels equal pairs (a ^ a = 0), so what is left is the missing value.",tip:""},
{id:"Q11",title:"Find the lost card",tags:"cards sum missing loop arithmetic",
problem:"There was a set of cards with numbers from 1 to N. One of the cards is now lost. Given N, followed by N - 1 integers representing the remaining cards, find and print the number on the lost card.",
code:`n = int(input("Enter total number of cards: "))
expected_sum = n * (n + 1) // 2
actual_sum = 0
for _ in range(n - 1):
    card = int(input("Enter remaining card: "))
    actual_sum += card

print(f"Lost card number : {expected_sum - actual_sum}")`,
ipo:{i:"total cards N, followed by N - 1 card numbers",p:"compute expected_sum = N(N+1)//2, sum the remaining cards, and subtract",o:"the missing card number"},
algo:["Start","Read total number of cards n","Compute expected_sum = n × (n + 1) // 2","Set actual_sum = 0","Loop n - 1 times to read each remaining card and add it to actual_sum","Subtract actual_sum from expected_sum and print the result","Stop"],
dry:{inp:"n = 5, cards = 1, 2, 4, 5",rows:[["expected_sum = 5 × 6 // 2","15"],["Loop 1: card = 1","actual_sum = 1"],["Loop 2: card = 2","actual_sum = 3"],["Loop 3: card = 4","actual_sum = 7"],["Loop 4: card = 5","actual_sum = 12"],["15 - 12","Lost card number : 3"]]},
exp:"The sum of all whole numbers from 1 to N follows the formula N × (N + 1) // 2. Using // gives integer division so there is no decimal point. By adding up the N - 1 cards you still have and subtracting from the full total, the difference must be the single missing card.",tip:""},
{id:"Q12",title:"Maximum of three numbers",tags:"maximum three compare if elif else",
problem:"Program to find maximum of three numbers.",
code:`a = float(input("Enter first number: "))
b = float(input("Enter second number: "))
c = float(input("Enter third number: "))

if a >= b and a >= c:
    largest = a
elif b >= a and b >= c:
    largest = b
else:
    largest = c

print(f"Maximum of three numbers is {largest}")`,
ipo:{i:"three numbers a, b, and c",p:"compare each number against the other two using >= and and",o:"the largest number"},
algo:["Start","Read a, b, and c","If a >= b and a >= c, set largest = a","Else if b >= a and b >= c, set largest = b","Else set largest = c","Print largest","Stop"],
dry:{inp:"a = 14, b = 27, c = 19",rows:[["14 >= 27 and 14 >= 19 ?","False, skip"],["27 >= 14 and 27 >= 19 ?","True, largest = 27.0"],["else block","skipped"],["print","Maximum of three numbers is 27.0"]]},
exp:"The logical 'and' operator requires both comparisons to be True at the same time. Using >= instead of > ensures the program still works smoothly if two or all three numbers are tied for the highest value.",tip:""},
{id:"Q13",title:"Check if a leap year",tags:"leap year calendar modulo divisible",
problem:"Check whether a given year is a leap year.",
code:`y = int(input("Enter year: "))
is_leap_year = False
if (y % 4 == 0 and y % 100 != 0) or y % 400 == 0:
    is_leap_year = True

if is_leap_year:
    print("It's a leap year")
else:
    print("Not a leap year")`,
ipo:{i:"a year y",p:"check divisibility by 4 (excluding centuries not divisible by 400)",o:"whether the year is a leap year or not"},
algo:["Start","Read year y","Set is_leap_year = False","If (y % 4 == 0 and y % 100 != 0) or (y % 400 == 0), set is_leap_year = True","If is_leap_year is True print leap year, else print not a leap year","Stop"],
dry:{inp:"y = 2000",rows:[["2000 % 4 == 0 and 2000 % 100 != 0","True and False -> False"],["2000 % 400 == 0","True"],["False or True","True, is_leap_year = True"],["print","It's a leap year"]]},
exp:"A year is a leap year if it is divisible by 4, EXCEPT century years like 1900 which are not leap years unless they are also divisible by 400 (like 2000). In Python, 'and' has higher priority than 'or', so the condition evaluates cleanly.",tip:""},
{id:"Q14",title:"Check if date is valid",tags:"date valid calendar leap month day",
problem:"Program to check if a date (day, month, year) is valid.",
code:`d = int(input("Enter day: "))
m = int(input("Enter month: "))
y = int(input("Enter year: "))
is_leap = (y % 4 == 0 and y % 100 != 0) or (y % 400 == 0)
if y < 1 or m < 1 or m > 12:
    valid = False
else:
    if m in (1, 3, 5, 7, 8, 10, 12):
        max_d = 31
    elif m in (4, 6, 9, 11):
        max_d = 30
    else:
        max_d = 29 if is_leap else 28
    valid = (1 <= d <= max_d)
print("Valid Date" if valid else "Invalid Date")`,
ipo:{i:"day d, month m, and year y",p:"validate year and month range, find max days in that month (accounting for leap year in Feb), and check if d is within 1..max_d",o:"Valid Date or Invalid Date"},
algo:["Start","Read d, m, and y","Determine if y is a leap year","If y < 1 or m < 1 or m > 12, set valid = False","Else set max_d to 31 for 31-day months, 30 for 30-day months, or 29/28 for February","Check if 1 <= d <= max_d","Print Valid Date if valid is True, otherwise Invalid Date","Stop"],
dry:{inp:"d = 29, m = 2, y = 2024",rows:[["is_leap for 2024","True"],["y < 1 or m < 1 or m > 12","False, enter else"],["m in (1,3,...) or (4,6,...)","False, enter February else"],["max_d = 29 if True else 28","max_d = 29"],["valid = (1 <= 29 <= 29)","True"],["print","Valid Date"]]},
exp:"The 'in' operator checks if month m matches any value inside the tuple. A conditional expression (29 if is_leap else 28) picks February's length in a single line, and chained comparison (1 <= d <= max_d) verifies the day cleanly.",tip:""},
{id:"Q15",title:"Roots of a quadratic equation",tags:"quadratic roots discriminant math sqrt complex",
problem:"Program to find the roots of a quadratic equation ax² + bx + c = 0.",
code:`import math

a = float(input("Enter coefficient a: "))
b = float(input("Enter coefficient b: "))
c = float(input("Enter coefficient c: "))

D = b ** 2 - 4 * a * c
if D > 0:
    r1 = (-b + math.sqrt(D)) / (2 * a)
    r2 = (-b - math.sqrt(D)) / (2 * a)
    print(f"Real and distinct roots: {r1}, {r2}")
elif D == 0:
    r = -b / (2 * a)
    print(f"Real and equal roots: {r}, {r}")
else:
    real = -b / (2 * a)
    imag = math.sqrt(-D) / (2 * a)
    print(f"Complex roots: {real}+{imag}j and {real}-{imag}j")`,
ipo:{i:"coefficients a, b, and c",p:"compute discriminant D = b² - 4ac, then apply the quadratic formula based on whether D > 0, D == 0, or D < 0",o:"the two roots (real or complex)"},
algo:["Start","Read coefficients a, b, and c","Compute D = b² - 4ac","If D > 0, compute two distinct real roots using math.sqrt(D)","Else if D == 0, compute one repeated real root -b / (2a)","Else compute real part -b / (2a) and imaginary part sqrt(-D) / (2a)","Print the roots","Stop"],
dry:{inp:"a = 1, b = -5, c = 6",rows:[["D = (-5)² - 4(1)(6)","25 - 24 = 1.0"],["D > 0 ?","True"],["r1 = (5 + 1.0) / 2","3.0"],["r2 = (5 - 1.0) / 2","2.0"],["print","Real and distinct roots: 3.0, 2.0"]]},
exp:"The discriminant D tells you what kind of roots exist before taking a square root. When D is negative, math.sqrt(D) would fail on a negative number, so the else branch negates D (-D makes it positive) and formats the imaginary unit 'j' separately.",tip:""},
{id:"Q16",title:"Delete characters at index divisible by 3",tags:"string index loop modulo slice characters",
problem:"Given a string, delete from it all the characters whose indices are divisible by 3.",
code:`text = input("Enter a string: ")
result = ""
for i in range(len(text)):
    if i % 3 != 0:
        result += text[i]
print(result)`,
ipo:{i:"a string entered by the user",p:"loop through every index i and keep only characters where i % 3 != 0",o:"the filtered string without characters at indices 0, 3, 6, ..."},
algo:["Start","Read input into text and create an empty string result","Loop index i from 0 to len(text) - 1","If i % 3 != 0, append text[i] to result","Print result","Stop"],
dry:{inp:"text = 'Python'",rows:[["i = 0 ('P')","0 % 3 == 0 -> skipped"],["i = 1 ('y')","1 % 3 != 0 -> result = 'y'"],["i = 2 ('t')","2 % 3 != 0 -> result = 'yt'"],["i = 3 ('h')","3 % 3 == 0 -> skipped"],["i = 4 ('o'), 5 ('n')","kept -> result = 'yton'"]]},
exp:"range(len(text)) generates every index from 0 up to the last character. Because 0 is divisible by 3 (0 % 3 == 0), checking i % 3 != 0 removes index 0, 3, 6, and so on. Also, naming the variable 'text' instead of 'str' avoids shadowing Python's built-in str() type.",tip:""},
{id:"Q17",title:"Widest fragment of equal elements",tags:"sequence while loop streak maximum count",
problem:"Given a sequence of integer numbers ending with 0, determine the length of the widest fragment where all the elements are equal to each other.",
code:`prev = int(input("Enter number: "))
if prev == 0:
    max_len = 0
else:
    cur_len = 1
    max_len = 1
    while True:
        num = int(input("Enter number: "))
        if num == 0:
            break
        if num == prev:
            cur_len += 1
        else:
            cur_len = 1
        if cur_len > max_len:
            max_len = cur_len
        prev = num

print(max_len)`,
ipo:{i:"a sequence of integers terminated by 0",p:"track current streak cur_len whenever num == prev, reset to 1 when different, and update max_len",o:"length of the longest consecutive streak of equal numbers"},
algo:["Start","Read the first integer into prev","If prev == 0, set max_len = 0","Else set cur_len = 1, max_len = 1 and loop: read num, break if num == 0","If num == prev increment cur_len, else reset cur_len = 1","Update max_len if cur_len > max_len, and set prev = num","Print max_len","Stop"],
dry:{inp:"1, 7, 7, 9, 1, 0",rows:[["prev = 1","cur_len = 1, max_len = 1"],["num = 7 (7 != 1)","cur_len = 1, max_len = 1, prev = 7"],["num = 7 (7 == 7)","cur_len = 2, max_len = 2, prev = 7"],["num = 9 (9 != 7)","cur_len = 1, max_len = 2, prev = 9"],["num = 1 (1 != 9)","cur_len = 1, max_len = 2, prev = 1"],["num = 0","break loop, prints 2"]]},
exp:"A 'while True' loop keeps reading inputs until it hits the sentinel value 0 and exits via 'break'. Keeping print(max_len) outside the if/else block ensures it also prints 0 when the very first number entered is 0.",tip:""},
{id:"Q18",title:"Bowling pins vs standing pins",tags:"bowling pins list range simulation loop",
problem:"Given N pins and K balls rolled, followed by K pairs (l, r) showing the start and stop pins knocked down by each ball, print N characters where 'I' is standing and '.' is knocked down.",
code:`N, K = map(int, input("Enter N and K: ").split())
pins = ["I"] * N

for _ in range(K):
    l, r = map(int, input("Enter l and r: ").split())
    for i in range(l - 1, r):
        pins[i] = "."

print("".join(pins))`,
ipo:{i:"N pins, K rolls, and K pairs of (l, r) pin ranges",p:"initialize a list of N 'I's, then replace indices l-1 through r-1 with '.' for each roll",o:"a string of N characters showing standing ('I') and fallen ('.') pins"},
algo:["Start","Read N and K","Create a list pins containing 'I' repeated N times","Repeat K times: read l and r, and loop i from l - 1 to r - 1 setting pins[i] = '.'","Join the list into a single string with ''.join(pins) and print it","Stop"],
dry:{inp:"N = 10, K = 3; rolls: (8, 10), (2, 5), (3, 6)",rows:[["pins = ['I'] * 10","10 standing pins: IIIIIIIIII"],["Roll (8, 10): indices 7..9","IIIIIII..."],["Roll (2, 5): indices 1..4","I....II..."],["Roll (3, 6): indices 2..5","I.....I..."],["''.join(pins)","I.....I..."]]},
exp:"['I'] * N quickly creates a list of N standing pins. Because humans count pins starting at 1 while Python lists start at 0, range(l - 1, r) converts 1-based inclusive positions (l to r) into 0-based indices. Finally, ''.join(pins) glues the list items together without spaces.",tip:""},
{id:"Q19",title:"Seconds elapsed between two timestamps",tags:"time timestamps hours minutes seconds difference",
problem:"A timestamp is three numbers: hours, minutes, and seconds. Given two timestamps where the first occurred before the second, calculate how many seconds elapsed between them.",
code:`h1 = int(input("T1 hours: "))
m1 = int(input("T1 minutes: "))
s1 = int(input("T1 seconds: "))

h2 = int(input("T2 hours: "))
m2 = int(input("T2 minutes: "))
s2 = int(input("T2 seconds: "))

t1 = h1 * 3600 + m1 * 60 + s1
t2 = h2 * 3600 + m2 * 60 + s2
print(f"Seconds between timestamps: {t2 - t1}")`,
ipo:{i:"hours, minutes, and seconds for two timestamps (h1, m1, s1 and h2, m2, s2)",p:"convert both timestamps into total seconds since midnight and subtract t1 from t2",o:"elapsed seconds between the two timestamps"},
algo:["Start","Read h1, m1, s1 for the first timestamp","Read h2, m2, s2 for the second timestamp","Convert the first timestamp to total seconds: t1 = h1 × 3600 + m1 × 60 + s1","Convert the second timestamp to total seconds: t2 = h2 × 3600 + m2 × 60 + s2","Compute and print t2 - t1","Stop"],
dry:{inp:"T1 = 1:10:20, T2 = 2:15:30",rows:[["t1 = 1 × 3600 + 10 × 60 + 20","3600 + 600 + 20 = 4220"],["t2 = 2 × 3600 + 15 × 60 + 30","7200 + 900 + 30 = 8130"],["t2 - t1 = 8130 - 4220","3910"],["print","Seconds between timestamps: 3910"]]},
exp:"Instead of subtracting hours, minutes, and seconds separately (which requires borrowing when seconds or minutes are smaller in the second timestamp), converting each timestamp into total seconds (1 hour = 3600 seconds, 1 minute = 60 seconds) turns the problem into a single simple subtraction.",tip:""},
{id:"Q20",title:"Display first n natural numbers",tags:"numbers loop range sequence display",
problem:"Program to display first n numbers.",
code:`n = int(input("Enter n: "))
for i in range(1, n + 1):
    print(i, end=" ")`,
ipo:{i:"an integer n",p:"iterate from 1 up to n using range(1, n + 1)",o:"numbers 1 through n printed on a single line"},
algo:["Start","Read n","Loop i from 1 to n","Print i followed by a space","Stop"],
dry:{inp:"n = 5",rows:[["i = 1","prints 1 "],["i = 2","prints 2 "],["i = 3","prints 3 "],["i = 4","prints 4 "],["i = 5","prints 5 (final: 1 2 3 4 5)"]]},
exp:"range(1, n + 1) starts at 1 and stops right before n + 1, so n itself is included. Setting end=' ' in print() keeps all outputs on the same line separated by spaces instead of jumping to a new line each time.",tip:""},
{id:"Q21",title:"Find factorial of a number",tags:"factorial loop product multiply math",
problem:"Program to calculate factorial of a number.",
code:`num = int(input("Enter number to find factorial: "))
fact = 1
for i in range(1, num + 1):
    fact = fact * i
print(f"Factorial of {num} = {fact}")`,
ipo:{i:"a non-negative integer num",p:"multiply fact by each integer from 1 to num",o:"factorial of num"},
algo:["Start","Read num and set fact = 1","Loop i from 1 to num","Update fact = fact × i","Print fact","Stop"],
dry:{inp:"num = 4",rows:[["fact = 1","initial value"],["i = 1","fact = 1 × 1 = 1"],["i = 2","fact = 1 × 2 = 2"],["i = 3","fact = 2 × 3 = 6"],["i = 4","fact = 6 × 4 = 24"],["print","Factorial of 4 = 24"]]},
exp:"Factorial (written n!) is the product of all positive integers up to n. Starting fact at 1 is crucial because multiplying by 0 would make the answer always 0, and starting at 1 also automatically handles 0! = 1 since the loop runs zero times.",tip:""},
{id:"Q22",title:"Display numbers in reverse order",tags:"reverse countdown range step loop",
problem:"Program to display numbers in the reverse order.",
code:`num = int(input("Enter a number: "))
for i in range(num, 0, -1):
    print(i, end=" ")`,
ipo:{i:"a positive integer num",p:"count backwards from num down to 1 using a step of -1",o:"numbers from num to 1 on a single line"},
algo:["Start","Read num","Loop i from num down to 1 with step -1","Print i followed by a space","Stop"],
dry:{inp:"num = 4",rows:[["i = 4","prints 4 "],["i = 3","prints 3 "],["i = 2","prints 2 "],["i = 1","prints 1 (stops before 0)"]]},
exp:"range(start, stop, step) accepts a third argument for the step size. Using -1 makes it count down, and setting stop to 0 ensures 1 is the final number printed because range() never includes the stop value.",tip:""},
{id:"Q23",title:"Check if a number is prime",tags:"prime composite divisor loop break modulo",
problem:"Program to check if a number is prime.",
code:`n = int(input("Enter a number: "))
if n <= 1:
    print("Not a prime")
else:
    is_prime = True
    for i in range(2, n):
        if n % i == 0:
            is_prime = False
            break
    if is_prime:
        print("Prime number")
    else:
        print("Not a prime")`,
ipo:{i:"an integer n",p:"reject numbers <= 1, then test divisibility for every integer from 2 to n - 1",o:"Prime number or Not a prime"},
algo:["Start","Read n","If n <= 1, print Not a prime","Else set is_prime = True and loop i from 2 to n - 1","If n % i == 0, set is_prime = False and break out of the loop","If is_prime is True print Prime number, else print Not a prime","Stop"],
dry:{inp:"n = 9",rows:[["9 <= 1 ?","False, enter else"],["i = 2: 9 % 2 == 0 ?","False (remainder 1)"],["i = 3: 9 % 3 == 0 ?","True -> is_prime = False, break"],["if is_prime ?","False -> prints Not a prime"]]},
exp:"A prime number has exactly two positive divisors: 1 and itself (so 1 and negative numbers are not prime). Testing divisors from 2 to n - 1 looks for any factor; as soon as one divides evenly, 'break' stops the loop early since we already know it is not prime.",tip:""},
{id:"Q24",title:"Sum and average of n numbers",tags:"sum average list loop append",
problem:"Program to calculate sum and average of n numbers.",
code:`n = int(input("Enter n: "))
num_list = []
total = 0
for i in range(1, n + 1):
    num = int(input(f"Enter number {i}: "))
    num_list.append(num)
for x in num_list:
    total += x
avg = total / n
print(f"Sum : {total}, Average : {avg}")`,
ipo:{i:"count n, followed by n integers",p:"store numbers in a list, add them together into total, and divide by n to get avg",o:"the sum and average"},
algo:["Start","Read n, initialize an empty list num_list and total = 0","Loop n times to read each number and append it to num_list","Loop through num_list and add each element to total","Calculate avg = total / n and print total and avg","Stop"],
dry:{inp:"n = 4; numbers: 10, 20, 30, 40",rows:[["Loop 1..4","num_list = [10, 20, 30, 40]"],["Sum loop","total = 10 + 20 + 30 + 40 = 100"],["avg = 100 / 4","25.0"],["print","Sum : 100, Average : 25.0"]]},
exp:"append() adds each entered number to the end of num_list, and the second loop iterates directly over the stored items to total them up. Dividing by n (instead of a fixed number) works for any list length.",tip:""},
{id:"Q25",title:"First n multiples of a number",tags:"multiples multiplication table loop range",
problem:"Program to display first n multiples of a number.",
code:`num = int(input("Enter the number: "))
n = int(input("Enter how many multiples: "))
for i in range(1, n + 1):
    print(num * i, end=" ")`,
ipo:{i:"a base number num and count n",p:"multiply num by each integer i from 1 to n",o:"the first n multiples of num"},
algo:["Start","Read num and n","Loop i from 1 to n","Print num × i followed by a space","Stop"],
dry:{inp:"num = 4, n = 5",rows:[["i = 1","4 × 1 = 4"],["i = 2","4 × 2 = 8"],["i = 3","4 × 3 = 12"],["i = 4","4 × 4 = 16"],["i = 5","4 × 5 = 20 (output: 4 8 12 16 20)"]]},
exp:"The first n multiples of any number are simply num × 1, num × 2, up to num × n. A single for loop handles the entire multiplication table cleanly.",tip:""},
{id:"Q26",title:"Fibonacci series",tags:"fibonacci sequence series loop addition",
problem:"Program to display first n Fibonacci numbers.",
code:`n = int(input("Enter how many terms: "))
a, b = 0, 1
for _ in range(n):
    print(a, end=" ")
    a, b = b, a + b`,
ipo:{i:"an integer n",p:"print current term a, then shift (a, b) to (b, a + b) for n iterations",o:"first n Fibonacci numbers starting from 0"},
algo:["Start","Read n and initialize a = 0, b = 1","Loop n times","Print a followed by a space","Update a, b = b, a + b","Stop"],
dry:{inp:"n = 6",rows:[["Iter 1","prints 0, a=1, b=1"],["Iter 2","prints 1, a=1, b=2"],["Iter 3","prints 1, a=2, b=3"],["Iter 4","prints 2, a=3, b=5"],["Iter 5","prints 3, a=5, b=8"],["Iter 6","prints 5 (output: 0 1 1 2 3 5)"]]},
exp:"In a Fibonacci sequence, each term is the sum of the two terms before it. Using tuple assignment a, b = b, a + b updates both variables simultaneously without needing a third temporary variable.",tip:""},
{id:"Q27",title:"Sum of digits of a number",tags:"digits sum string loop integer conversion",
problem:"Program to find the sum of digits of a number.",
code:`num = input("Enter number to calculate sum of digits: ")
total = 0
for ch in num:
    total += int(ch)
print("Sum of digits:", total)`,
ipo:{i:"a number entered as text",p:"iterate through each character in the string, convert to int, and add to total",o:"sum of all digits"},
algo:["Start","Read num as a string and set total = 0","Loop through each character ch in num","Convert ch to integer and add it to total","Print total","Stop"],
dry:{inp:"num = '472'",rows:[["ch = '4'","total = 0 + 4 = 4"],["ch = '7'","total = 4 + 7 = 11"],["ch = '2'","total = 11 + 2 = 13"],["print","Sum of digits: 13"]]},
exp:"Keeping input() as a string lets a for loop step through each digit one character at a time. Converting each digit with int(ch) lets you add them numerically.",tip:""},
{id:"Q28",title:"Create and view elements of a list",tags:"list split loop elements array",
problem:"Program to create and view elements of a list.",
code:`my_list = input("Enter list elements separated by space: ").split()
print("Complete List:", my_list)
print("Individual Elements:")
for item in my_list:
    print(item)`,
ipo:{i:"space-separated values from the user",p:"split the input string into a list and iterate over each item",o:"the complete list, followed by each element on its own line"},
algo:["Start","Read a line of text and split it by spaces into my_list","Print my_list","Loop through each item in my_list and print it","Stop"],
dry:{inp:"apple banana cherry",rows:[["input().split()","my_list = ['apple', 'banana', 'cherry']"],["print Complete List","['apple', 'banana', 'cherry']"],["item = 'apple'","prints apple"],["item = 'banana'","prints banana"],["item = 'cherry'","prints cherry"]]},
exp:"Calling .split() with no arguments breaks a string wherever spaces appear and returns a Python list (enclosed in square brackets []). A for loop can then visit each item directly without needing index numbers.",tip:""},
{id:"Q29",title:"Create and view elements in a tuple",tags:"tuple split immutable loop elements",
problem:"Program to create and view elements of a tuple.",
code:`my_tuple = tuple(input("Enter tuple elements separated by space: ").split())
print("Tuple:", my_tuple)
for item in my_tuple:
    print(item)`,
ipo:{i:"space-separated values from the user",p:"split input into a list, convert it into a tuple, and loop through each item",o:"the complete tuple, followed by each element on its own line"},
algo:["Start","Read space-separated input, split it, and convert it with tuple()","Print my_tuple","Loop through each item in my_tuple and print it","Stop"],
dry:{inp:"10 20 30",rows:[["tuple(...split())","my_tuple = ('10', '20', '30')"],["print Tuple","('10', '20', '30')"],["item = '10'","prints 10"],["item = '20'","prints 20"],["item = '30'","prints 30"]]},
exp:"A tuple (shown with parentheses ()) is just like a list, except it is immutable—once created, its elements cannot be added, removed, or changed. Wrapping .split() inside tuple() converts the resulting list into a tuple.",tip:""},
{id:"Q30",title:"Access list index and values",tags:"list enumerate index value loop",
problem:"Program to access List Index and Values.",
code:`lst = input("Enter list elements: ").split()
for idx, val in enumerate(lst):
    print(f"Index {idx} -> Value: {val}")`,
ipo:{i:"space-separated elements for a list",p:"use enumerate() to pair each index with its corresponding item while looping",o:"each index and value printed line by line"},
algo:["Start","Read space-separated elements and split them into lst","Loop over enumerate(lst) to unpack idx and val","Print Index idx -> Value: val","Stop"],
dry:{inp:"red green blue",rows:[["lst = input().split()","['red', 'green', 'blue']"],["idx = 0, val = 'red'","Index 0 -> Value: red"],["idx = 1, val = 'green'","Index 1 -> Value: green"],["idx = 2, val = 'blue'","Index 2 -> Value: blue"]]},
exp:"enumerate(lst) wraps a list so that every step in a for loop yields two values at once: the 0-based index (idx) and the item at that position (val). It is cleaner and less error-prone than manually tracking a counter or indexing with lst[i].",tip:""},
{id:"Q31",title:"Add (concatenate) two lists",tags:"list concatenate join plus operator",
problem:"Program to add two Lists.",
code:`list1 = list(map(int, input("First list: ").split()))
list2 = list(map(int, input("Second list: ").split()))

added_list = list1 + list2
print(added_list)`,
ipo:{i:"two lines of space-separated integers (list1 and list2)",p:"combine both lists into one using the + operator",o:"the combined list"},
algo:["Start","Read and convert integers into list1","Read and convert integers into list2","Concatenate them with added_list = list1 + list2","Print added_list","Stop"],
dry:{inp:"list1 = 1 2 3, list2 = 4 5",rows:[["list1","[1, 2, 3]"],["list2","[4, 5]"],["added_list = list1 + list2","[1, 2, 3, 4, 5]"],["print","[1, 2, 3, 4, 5]"]]},
exp:"When used on two lists, the + operator does not add numbers element-by-element—it concatenates (joins) the second list onto the end of the first list to produce a brand-new list.",tip:""},
{id:"Q32",title:"Check if a list is empty or not",tags:"list empty truthiness boolean check",
problem:"Program to check if a List is Empty or Not.",
code:`raw = input("Enter elements (or press Enter for empty list): ").split()
if not raw:
    print("The list is Empty.")
else:
    print("The list is Not Empty:", raw)`,
ipo:{i:"a line of space-separated elements (or blank input)",p:"split input into a list and test its truthiness with if not raw",o:"whether the list is empty or not (along with its contents)"},
algo:["Start","Read input and split it into raw","If not raw (i.e., len(raw) == 0), print The list is Empty.","Else print The list is Not Empty along with raw","Stop"],
dry:{inp:"(user presses Enter with empty input)",rows:[["''.split()","raw = []"],["not raw","not False -> True"],["print","The list is Empty."]]},
exp:"In Python, an empty list [] evaluates to False in an if-statement, while any list with at least one item evaluates to True. Writing 'if not raw:' is the standard Pythonic way to check whether a sequence is empty.",tip:""},
{id:"Q33",title:"Find the largest number in a list",tags:"list maximum largest loop compare",
problem:"Program to Find the Largest Number in a List.",
code:`nums = list(map(float, input("Enter numbers separated by space: ").split()))
if not nums:
    print("List is empty.")
else:
    largest = nums[0]
    for x in nums:
        if x > largest:
            largest = x
    print(f"Largest number in list: {largest}")`,
ipo:{i:"a list of numbers separated by spaces",p:"assume the first element is largest, then update largest whenever a bigger element is found",o:"the largest number in the list"},
algo:["Start","Read numbers into list nums","If nums is empty print a message; else set largest = nums[0]","Loop through each number x in nums","If x > largest, update largest = x","Print largest","Stop"],
dry:{inp:"nums = 4.5 12 3 9.2",rows:[["largest = nums[0]","4.5"],["x = 4.5 (4.5 > 4.5 ?)","False"],["x = 12.0 (12.0 > 4.5 ?)","True -> largest = 12.0"],["x = 3.0, 9.2","False (both <= 12.0)"],["print","Largest number in list: 12.0"]]},
exp:"Initializing largest to nums[0] instead of 0 ensures the code works even if all numbers in the list are negative (for example, [-10, -3, -25] returns -3 instead of wrongly returning 0).",tip:""},
{id:"Q34",title:"Find the second largest number in a list",tags:"list second largest set sorted unique",
problem:"Program to Find the Second Largest Number in a List.",
code:`nums = list(map(float, input("Enter numbers: ").split()))
unique_sorted = sorted(set(nums))
if len(unique_sorted) < 2:
    print("Need at least two distinct numbers.")
else:
    print(f"Second largest number: {unique_sorted[-2]}")`,
ipo:{i:"a list of numbers separated by spaces",p:"remove duplicates with set(), sort in ascending order with sorted(), and pick index -2",o:"the second largest distinct number (or a warning if fewer than 2 exist)"},
algo:["Start","Read numbers into nums","Convert nums to a set to remove duplicates and sort it into unique_sorted","If len(unique_sorted) < 2, print Need at least two distinct numbers.","Else print unique_sorted[-2]","Stop"],
dry:{inp:"nums = 10 25 25 8 19",rows:[["set(nums)","{8.0, 10.0, 19.0, 25.0}"],["sorted(...)","[8.0, 10.0, 19.0, 25.0]"],["len(unique_sorted) < 2 ?","4 < 2 is False"],["unique_sorted[-2]","19.0 (Second largest number: 19.0)"]]},
exp:"Converting to a set() first is crucial when the highest number appears more than once (like [10, 25, 25]): without set(), sorting would give [10, 25, 25] and index -2 would wrongly pick 25 instead of 10. Negative index -2 accesses the second item from the end.",tip:""},
{id:"Q35",title:"Separate even and odd numbers into two lists",tags:"list even odd filter append modulo",
problem:"Program to Put Even and Odd elements in a List into Two Different Lists.",
code:`nums = list(map(int, input("Enter integers: ").split()))
evens = []
odds = []
for x in nums:
    if x % 2 == 0:
        evens.append(x)
    else:
        odds.append(x)
print("Even elements:", evens)
print("Odd elements:", odds)`,
ipo:{i:"a list of space-separated integers",p:"test each integer with x % 2 == 0 and append it to either evens or odds",o:"two separate lists containing even and odd integers"},
algo:["Start","Read integers into nums and create empty lists evens and odds","Loop through each integer x in nums","If x % 2 == 0, append x to evens; else append x to odds","Print evens and odds","Stop"],
dry:{inp:"nums = 3 8 11 4 6",rows:[["x = 3 (3 % 2 == 1)","odds = [3]"],["x = 8 (8 % 2 == 0)","evens = [8]"],["x = 11 (11 % 2 == 1)","odds = [3, 11]"],["x = 4, 6","evens = [8, 4, 6]"],["print","Even: [8, 4, 6], Odd: [3, 11]"]]},
exp:"Using two empty accumulator lists (evens and odds) lets you partition a single list in one pass while preserving the original order in which the numbers appeared.",tip:""},
{id:"Q36",title:"Perfect squares with digit sum under 10",tags:"perfect square range digits sum filter",
problem:"Program to Find all Numbers in a Range which are Perfect Squares and Sum of all Digits in the Number is Less than 10.",
code:`start = int(input("Enter lower range: "))
end = int(input("Enter upper range: "))

result = []
for n in range(start, end + 1):
    if n >= 0 and int(n ** 0.5) ** 2 == n:
        if sum(int(d) for d in str(n)) < 10:
            result.append(n)
print("Numbers:", result)`,
ipo:{i:"lower and upper integers (start and end)",p:"check every number n in the range for two conditions: n is a perfect square and the sum of its digits is < 10",o:"list of matching numbers"},
algo:["Start","Read start and end, and create an empty list result","Loop n from start to end","Check if n >= 0 and int(n ** 0.5) ** 2 == n","If so, convert n to a string, sum its digits, and if the sum < 10 append n to result","Print result","Stop"],
dry:{inp:"start = 1, end = 50",rows:[["n = 1, 4, 9","squares with digit sums 1, 4, 9 (< 10) -> kept"],["n = 16","square (4²), digit sum 1+6 = 7 (< 10) -> kept"],["n = 25","square (5²), digit sum 2+5 = 7 (< 10) -> kept"],["n = 36","square (6²), digit sum 3+6 = 9 (< 10) -> kept"],["n = 49","square (7²), digit sum 4+9 = 13 (not < 10) -> skipped"],["print","Numbers: [1, 4, 9, 16, 25, 36]"]]},
exp:"n ** 0.5 computes the square root of n. Truncating it to an integer with int() and squaring it back checks whether n had an exact whole-number square root. Inside the second if, sum(int(d) for d in str(n)) is a generator expression that converts each digit character back to an integer and adds them up in one line.",tip:""},
{id:"Q37",title:"Generate random numbers into a list",tags:"random list randint append loop",
problem:"Program to Generate Random Numbers from 1 to 20 and Append Them to the List.",
code:`import random
n = int(input("How many random numbers to generate? "))
rand_list = []

for _ in range(n):
    rand_list.append(random.randint(1, 20))
print("Generated Random List:", rand_list)`,
ipo:{i:"count n of random numbers to generate",p:"repeat n times, generating a random integer between 1 and 20 and appending it to rand_list",o:"list of n random integers"},
algo:["Start","Import random, read count n, and create an empty list rand_list","Loop n times using _ as a throwaway variable","Append random.randint(1, 20) to rand_list","Print rand_list","Stop"],
dry:{inp:"n = 4",rows:[["Iteration 1","rand_list = [14] (example)"],["Iteration 2","rand_list = [14, 3]"],["Iteration 3","rand_list = [14, 3, 19]"],["Iteration 4","rand_list = [14, 3, 19, 8]"],["print","Generated Random List: [14, 3, 19, 8]"]]},
exp:"Using an underscore (_) as the loop variable is a Python convention indicating that you only care about repeating the loop body n times and do not need the loop counter itself.",tip:""},
{id:"Q38",title:"Remove duplicate items from a list",tags:"list duplicates unique set sorted loop",
problem:"Program to Remove the Duplicate Items from a List.",
code:`num_list = [1, 1, 2, 2, 3, 4, 5, 2, 5, 4, 3, 5, 5, 7, 8, 4, 1, 2, 3, 3]
unique = []
repeat = []
for i in num_list:
    if i not in unique:
        unique.append(i)
    elif i not in repeat:
        repeat.append(i)

print("Unique:", unique)
print("Repeated:", repeat)

# method 2
unique2 = sorted(set(num_list))
print("Sorted unique:", unique2)`,
ipo:{i:"a list num_list containing duplicate integers",p:"Method 1 builds unique and repeat lists while preserving order; Method 2 converts to a set and sorts it",o:"unique elements (and repeated elements) printed via both methods"},
algo:["Start","Initialize num_list and empty lists unique and repeat","Method 1: loop through each item i in num_list","If i is not in unique, append it to unique; elif i is not in repeat, append it to repeat","Print unique and repeat","Method 2: convert num_list to a set and sort it into unique2, then print unique2","Stop"],
dry:{inp:"num_list = [1, 1, 2, 2, 3, 4, 5, ...]",rows:[["i = 1 (first)","unique = [1]"],["i = 1 (second)","already in unique -> repeat = [1]"],["After full loop","unique = [1, 2, 3, 4, 5, 7, 8]"],["repeat","[1, 2, 3, 4, 5]"],["Method 2: sorted(set(num_list))","[1, 2, 3, 4, 5, 7, 8]"]]},
exp:"Method 1 preserves the exact order in which items first appeared by checking 'if i not in unique:' before appending. Method 2 is a fast one-liner using set()—since sets automatically discard duplicates—wrapped in sorted() to return an ordered list.",tip:""}
];
const PROJECTS=[
{title:"Your first project goes here",desc:"Add a block to the PROJECTS list at the top of the script: a title, a short description and its code. It will show up on this page.",tech:"Python"}
];
const $=s=>document.querySelector(s),app=$("#app");
const COL=["#5b5bf0","#ff7a59","#12b886","#e64980","#f59f00","#15aabf","#9b5cff","#40c057","#fa5252","#4c6ef5"];
function cleanCode(c){
 const lines=c.replace(/^\s*#Q\d+\).*$/gm,"").split("\n").map(l=>l.replace(/\s+$/,"")).filter(l=>l.trim()!=="");
 const indents=lines.map(l=>l.match(/^ */)[0].length);
 const min=indents.length?Math.min(...indents):0;
 return lines.map(l=>l.slice(min)).join("\n");
}
function copyCode(btn){
 const p=PROGRAMS.find(x=>x.id===cur);if(!p)return;
 navigator.clipboard.writeText(cleanCode(p.code)).then(()=>{btn.textContent="Copied!";setTimeout(()=>btn.textContent="Copy",1500)});
}
const esc=t=>String(t).replace(/[&<>]/g,c=>({"&":"&amp;","<":"&lt;",">":"&gt;"}[c]));
const KW=new Set(["import","from","if","elif","else","for","in","and","or","not","def","return","while","break","True","False"]);
const FN=new Set(["print","input","int","float","map","round","range","split","ceil","randint","sqrt","len","join","tuple","append","enumerate","sorted","set","list","str","sum"]);
function hl(src){
 return src.replace(/#.*$|"""[\s\S]*?"""|'''[\s\S]*?'''|f?"(?:\\.|[^"\\])*"|f?'(?:\\.|[^'\\])*'|\b[A-Za-z_]\w*\b|\b\d+(?:\.\d+)?\b/gm,tok=>{
  const e=esc(tok);
  if(tok[0]==="#")return'<span class="c">'+e+'</span>';
  if(tok[0]==='"'||tok[0]==="'"||(tok[0]==="f"&&(tok[1]==='"'||tok[1]==="'")))return'<span class="s">'+e+'</span>';
  if(KW.has(tok))return'<span class="k">'+e+'</span>';
  if(FN.has(tok))return'<span class="fn">'+e+'</span>';
  if(/^\d/.test(tok))return'<span class="n">'+e+'</span>';
  return e;
 });
}
let view="home",q="",cur=null,tab="code";
function go(v,id){view=v;cur=id||null;tab="code";render();scrollTo(0,0)}
document.querySelectorAll("nav button").forEach(b=>b.onclick=()=>go(b.dataset.v));
function render(){
 document.querySelectorAll("nav button").forEach(b=>b.classList.toggle("on",b.dataset.v===(view==="detail"?"syllabus":view)));
 if(view==="home")home();else if(view==="syllabus")syllabus();else if(view==="projects")projects();else detail();
}
function home(){app.innerHTML=`<div class="flip" id="flip" role="img" aria-label="A board that flips between welcome messages"></div><section class="hero"><div><h1>Learn Python <span class="mark">one program at a time</span></h1>
<p>Welcome! This site holds my Python programs. Every program comes with its code, an IPO flow, an algorithm, a dry run and a simple explanation for beginners.</p>
<div class="cta"><button class="big p" onclick="go('syllabus')">Syllabus questions</button><button class="big" onclick="go('projects')">Projects</button></div><div class="stats"><span>${PROGRAMS.length} programs</span><span>Dry runs</span><span>Beginner friendly</span></div></div><div class="win"><div class="bar"><i></i><i></i><i></i><b>hello.py</b></div><pre><code><span class="k">for</span> i <span class="k">in</span> <span class="fn">range</span>(<span class="n">3</span>):
    <span class="fn">print</span>(<span class="s">f"Hello, Python {i}"</span>)

<span class="c"># output</span>
Hello, Python 0
Hello, Python 1
Hello, Python 2</code></pre></div></section>
<h2>About Python</h2><div class="facts">
<div class="box"><h3>🐍 What is Python?</h3><p>A free, beginner-friendly programming language. Its code reads almost like English, so you can focus on solving problems.</p></div>
<div class="box"><h3>🚀 What can you build?</h3><p>Websites, games, data analysis, automation scripts, apps with AI, and much more.</p></div>
<div class="box"><h3>✨ Why start here?</h3><p>Short syntax, no semicolons, and indentation shows structure. You can run a program with a few lines.</p></div>
<div class="box"><h3>🧭 How to use this site</h3><p>Pick a question or search by topic. Open the tabs in order: Code, IPO, Algorithm, Dry run, Explanation.</p></div></div>
<h2 style="margin-top:30px">What is IPO?</h2>
<div class="ipo-flow">
  <div class="ipo-step"><span class="lbl">📥 Input</span><p>The data the program asks for.</p></div>
  <div class="ipo-arrow">➔</div>
  <div class="ipo-step"><span class="lbl">⚙️ Process</span><p>The steps that work on the data.</p></div>
  <div class="ipo-arrow">➔</div>
  <div class="ipo-step"><span class="lbl">📤 Output</span><p>The result shown to the user.</p></div>
</div>
<h2 style="margin-top:44px">How every program is explained</h2><div class="path" id="path"><div class="fill" id="fill"></div><div class="step"><b>1</b><h3>Code</h3><p>Read the program and run it yourself.</p></div><div class="step"><b>2</b><h3>IPO</h3><p>Spot the input, the process and the output.</p></div><div class="step"><b>3</b><h3>Algorithm</h3><p>Follow the steps in plain English.</p></div><div class="step"><b>4</b><h3>Dry run</h3><p>Trace sample values line by line.</p></div><div class="step"><b>5</b><h3>Explanation</h3><p>Learn why it works, in simple words.</p></div></div>`}
function syllabus(){app.innerHTML=`<h1>Syllabus questions</h1><p class="muted">Search by name, topic or question number, like “list”, “duplicate” or “Q38”.</p>
<input class="search" id="s" type="search" placeholder="Search programs" value="${esc(q)}" aria-label="Search programs"><div class="list" id="l"></div>`;
 const s=$("#s");s.oninput=()=>{q=s.value;list()};list();}
function list(){const t=q.trim().toLowerCase();
 const r=PROGRAMS.filter(p=>(p.id+" "+p.title+" "+p.tags).toLowerCase().includes(t));
 $("#l").innerHTML=r.length?r.map(p=>`<button class="item" style="--c:${COL[PROGRAMS.indexOf(p)%COL.length]}" onclick="go('detail','${p.id}')"><span class="q">${p.id}</span><span>${esc(p.title)}</span><span class="tag">${esc(p.tags.split(" ").slice(0,3).join(", "))}</span></button>`).join(""):`<p class="muted">No program matches “${esc(q)}”. Try a shorter word like “area” or “list”.</p>`}
function projects(){app.innerHTML=`<h1>Projects</h1><div class="facts">`+PROJECTS.map(p=>`<div class="box"><h3>${esc(p.title)}</h3><p>${esc(p.desc)}</p><p class="mono" style="margin-top:10px;font-size:13px">${esc(p.tech)}</p></div>`).join("")+`</div>`}
function detail(){const p=PROGRAMS.find(x=>x.id===cur);
 const T=[["code","Code"],["ipo","IPO"],["algo","Algorithm"],["dry","Dry run"],["exp","Explanation"]];
 let b="";
 if(tab==="code")b=(p.problem?`<p class="muted">${esc(p.problem)}</p>`:"")+`<div class="win"><div class="bar"><i></i><i></i><i></i><b>${p.id}.py</b><button class="copy-btn" onclick="copyCode(this)">Copy</button></div><pre><code>${hl(cleanCode(p.code))}</code></pre></div>`;
 if(tab==="ipo")b=`<div class="ipo-flow"><div class="ipo-step"><span class="lbl">📥 Input</span><p>${esc(p.ipo.i)}</p></div><div class="ipo-arrow">➔</div><div class="ipo-step"><span class="lbl">⚙️ Process</span><p>${esc(p.ipo.p)}</p></div><div class="ipo-arrow">➔</div><div class="ipo-step"><span class="lbl">📤 Output</span><p>${esc(p.ipo.o)}</p></div></div>`;
 if(tab==="algo")b=`<ol>${p.algo.map(a=>`<li>${esc(a)}</li>`).join("")}</ol>`;
 if(tab==="dry")b=`<p>Sample input: <strong>${esc(p.dry.inp)}</strong></p><div class="scroll"><table><tr><th>Step</th><th>What happens</th></tr>${p.dry.rows.map(r=>`<tr><td class="mono">${esc(r[0])}</td><td>${esc(r[1])}</td></tr>`).join("")}</table></div>`;
 if(tab==="exp")b=`<p style="max-width:68ch">${esc(p.exp)}</p>`+(p.tip?`<div class="tip">${esc(p.tip)}</div>`:"");
 app.innerHTML=`<button class="tbtn back" onclick="go('syllabus')">← All questions</button><h1><span class="qq" style="--c:${COL[PROGRAMS.indexOf(p)%COL.length]}">${p.id}</span> ${esc(p.title)}</h1>
<div class="tabs" role="tablist">${T.map(t=>`<button role="tab" class="${tab===t[0]?"on":""}" onclick="tab='${t[0]}';detail()">${t[1]}</button>`).join("")}</div>${b}`;}
const rm=matchMedia("(prefers-reduced-motion:reduce)").matches;
const io=new IntersectionObserver(es=>es.forEach(e=>{if(!e.isIntersecting)return;const t=e.target;t.classList.add("in");io.unobserve(t);setTimeout(()=>{t.classList.remove("rv","in");t.style.transitionDelay=""},1500)}),{threshold:.12});
function reveal(){if(rm)return;app.querySelectorAll(".box,.item,.hero>div,.win,h2,table,li,.search,.ipo-flow").forEach(e=>{if(e.classList.contains("rv")||e.parentElement.closest(".rv"))return;const i=[...e.parentElement.children].indexOf(e);e.style.transitionDelay=Math.min(i,8)*70+"ms";e.classList.add("rv");io.observe(e)})}
const bar=$("#bar"),hd=document.querySelector("header");
function onScroll(){const y=scrollY,h=document.documentElement.scrollHeight-innerHeight;bar.style.setProperty("--p",h>0?y/h:0);hd.classList.toggle("sm",y>40);
 if(!rm){const w=app.querySelector(".hero .win");if(w){w.style.setProperty("--py",y*-.12);w.style.setProperty("--rot",-Math.min(y/60,6))}}
 const pa=$("#path");if(pa){const r=pa.getBoundingClientRect(),p=Math.max(0,Math.min(1,(innerHeight*.65-r.top)/r.height));$("#fill").style.height=p*100+"%";pa.querySelectorAll(".step").forEach(s=>s.classList.toggle("on",s.getBoundingClientRect().top<innerHeight*.65))}}
addEventListener("scroll",onScroll,{passive:true});addEventListener("resize",onScroll);
const FC=` ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789!@#$()-+&=;:'"%,./?°`;
const ACC=[["#dc2626","#b91c1c","#fff"],["#f97316","#ea580c","#fff"],["#facc15","#eab308","#171717"],["#16a34a","#15803d","#fff"],["#2563eb","#1d4ed8","#fff"],["#7c3aed","#6d28d9","#fff"],["#fff","#f5f5f5","#171717"]];
const MSG=[["WELCOME TO","MY PYTHON PROGRAMS"],["LEARN ONE PROGRAM","AT A TIME"],["INPUT","PROCESS","OUTPUT"],["DRY RUN IT.","UNDERSTAND IT."],["Q1 TO Q38","SOLVED STEP BY STEP"]];
let cells=[],bt=null,bi=0;
function initBoard(){clearInterval(bt);cells.forEach(k=>k.t.forEach(clearTimeout));cells=[];const el=$("#flip");if(!el)return;
 for(let r=0;r<6;r++)for(let c=0;c<22;c++){const d=document.createElement("div");d.className="fc";d.innerHTML='<div class="h t"><i></i></div><div class="h b"><i></i></div><div class="h t f"><i></i></div><div class="h b g"><i></i></div>';el.appendChild(d);cells.push({d,r,c,cur:" ",acc:null,t:[]})}
 bi=0;show(MSG[0]);bt=setInterval(()=>show(MSG[bi=(bi+1)%MSG.length]),6000)}
function show(L){const g=Array(132).fill(" "),s=Math.floor((6-L.length)/2);L.forEach((ln,i)=>{const o=Math.floor((22-ln.length)/2);[...ln].forEach((ch,j)=>g[(s+i)*22+o+j]=ch)});cells.forEach((k,n)=>flipTo(k,g[n]))}
function flipTo(k,t){k.t.forEach(clearTimeout);k.t=[];t=FC.includes(t.toUpperCase())?t.toUpperCase():" ";if(t===k.cur)return;if(rm){put(k,t,null,0);return}
 const n=t===" "?8+(Math.random()*8|0):25+(Math.random()*15|0);
 const step=i=>{const last=i===n,ch=last?t:FC[1+(Math.random()*(FC.length-1)|0)],a=last||Math.random()>.2?null:ACC[Math.random()*7|0];put(k,ch,a,1);if(!last)k.t.push(setTimeout(()=>step(i+1),55))};
 k.t.push(setTimeout(()=>step(1),k.c*30+k.r*20))}
function put(k,ch,a,anim){const d=k.d,q=d.querySelectorAll("i"),pa=k.acc,[ts,bs,tf,bf]=d.children,nw=ch===" "?"\u00a0":ch,pv=k.cur===" "?"\u00a0":k.cur;
 q[0].textContent=q[1].textContent=q[3].textContent=nw;q[2].textContent=pv;
 ts.style.background=a?a[0]:"";bs.style.background=bf.style.background=a?a[1]:"";ts.style.color=bs.style.color=bf.style.color=a?a[2]:"";
 tf.style.background=pa?pa[0]:"";tf.style.color=pa?pa[2]:"";k.cur=ch;k.acc=a;
 if(!anim)return;d.classList.add("on");tf.getAnimations().forEach(x=>x.cancel());bf.getAnimations().forEach(x=>x.cancel());
 tf.animate([{transform:"rotateX(0)"},{transform:"rotateX(-100deg)"}],{duration:350,easing:"cubic-bezier(.55,.055,.675,.19)",fill:"forwards"});
 bf.animate([{transform:"rotateX(90deg)"},{transform:"rotateX(0)"}],{duration:300,delay:175,easing:"cubic-bezier(.33,1.55,.64,1)",fill:"both"})}
new MutationObserver(()=>{reveal();onScroll();initBoard()}).observe(app,{childList:true});
render();
</script></body></html>