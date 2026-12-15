
REPO="/workspace/studio/mobile-qe/repo"
RUNS="/workspace/studio/mobile-qe/videos/09-risk-based-testing-automate-first/feasibility"
DEMO=open(f"{REPO}/lessons/09/demo.py").read().splitlines()
OUT=[l for l in open(f"{RUNS}/python-runs/run1.out").read().splitlines() if not l.startswith("exit")]
SEV=[l for l in open(f"{RUNS}/python-runs/severity.out").read().splitlines() if not l.startswith("exit")]
EX1=[l for l in open(f"{RUNS}/python-runs/ex1_login_likelihood5.out").read().splitlines() if not l.startswith("exit")]
EX2=[l for l in open(f"{RUNS}/python-runs/ex2_playback_likelihood3.out").read().splitlines() if not l.startswith("exit")]
def H2t(t): return txt(210,40,1500,t,"h2")
def claim(y,h,col,tint,html_,sw=4): return box(210,y,1500,h,col,tint,f'<div class="s">{html_}</div>',sw=sw,pad=24,align="flex-start")
def nd(x,y,w,h,label,col=BL,tint=BLt,dash=False,cls="s tb"):
    return box(x,y,w,h,col,tint,f'<div class="{cls}" style="text-align:center;width:100%">{label}</div>',sw=4,pad=10,align="center",dash=dash)
def B(t,col=BL): return f'<span class="tb" style="color:{col}">{e(t)}</span>'
frames=[]

# ---- 01 Hook
b="";sv=""
b+=H2t("Which behaviour gets a test first?")
b+=txt(210,130,1500,'<div class="s">An imaginary media app, and a team with little time before its next release.</div>',"s")
for i,(t,sub) in enumerate([("Playback","plays a media file"),("Sign-in","checks a user name and password"),("Colour preference","stores a theme choice")]):
    b+=box(210+i*520,210,460,230,BL,BLt,f'<div class="t tb" style="color:#1D4ED8">{e(t)}</div><div class="s" style="margin-top:12px">{e(sub)}</div>',sw=4,pad=26,just="flex-start")
b+=box(210,480,1500,110,INK,"#FFFFFF",'<div class="s">Lesson 3 chose which <span class="tb">devices</span> to test on. The next question is which <span class="tb">behaviours</span> to test first.</div>',sw=3,pad=22,align="flex-start")
b+=claim(630,170,PU,PUt,'Any of the three can break. The order in which the team writes its tests decides which failures it catches before users meet them.')
frames.append(("01","board","hook",page(b,sv)))

# ---- 02 Goal
b="";sv=""
b+=pill(210,60,170,62,PU,PUt,"Goal","t",PU)
b+=txt(210,150,1500,"Risk-Based Testing: What Should You Automate First?","h1")
G=[("1","Say","what a risk score is made of, and what it can and cannot tell a team"),("2","Run","the Python model that ranks three behaviours, and account for every line it prints"),("3","Choose","the first automated check for QE Lab, run it on an emulator, and say what it proves")]
for i,(k,a,c) in enumerate(G):
    x=210+i*520
    b+=box(x,330,460,340,INK,"#FFFFFF",f'<div class="t tb" style="display:flex;align-items:center">{n(k)}{e(a)}</div><div class="s" style="margin-top:18px">{e(c)}</div>',pad=28,just="flex-start")
sv+=arrow(674,500,726,500)+arrow(1194,500,1246,500)
b+=txt(210,710,1500,"Every rating in this lesson is invented for teaching. None is measured.","t",PU)
frames.append(("02","board","goal",page(b,sv)))

# ---- 03 Terms
b="";sv=""
b+=H2t("Five terms")
D=[("Risk","a failure that might happen, such as sign-in rejecting a correct password"),("Impact","how bad the failure would be, rated 1 (minor) to 5 (severe)"),("Likelihood","how probable the failure is, rated 1 (unlikely) to 5 (very likely), on a scale the team chooses"),("Ordinal score","a rating whose order means something and whose gaps do not: 4 is higher than 3, not a measured third more likely"),("Risk-based testing","test choice and priority follow risk types and risk levels (ISTQB wording, paraphrased)")]
for i,(t,d) in enumerate(D):
    b+=box(210,130+i*140,1500,124,INK,"#FFFFFF",f'<div class="s">{B(t)}: {e(d)}</div>',sw=3,pad=18)
frames.append(("03","board","terms",page(b,sv)))

# ---- 04 Prediction 1
b="";sv=""
b+=H2t("Prediction 1: which ranks highest?")
for j,(hd,x,w) in enumerate([("Behaviour",210,500),("Impact",730,220),("Likelihood",970,260),("Score",1250,220)]):
    b+=txt(x,140,w,f'<div class="s tb">{hd}</div>',"s")
rows=[("playback","5","4"),("login","5","3"),("colour preference","1","2")]
for i,(nm,im,li) in enumerate(rows):
    y=190+i*100
    b+=box(210,y,500,84,INK,"#FFFFFF",f'<div class="ms">{nm}</div>',sw=3,pad=16)
    b+=box(730,y,220,84,BL,BLt,f'<div class="t tb c" style="text-align:center">{im}</div>',sw=3,pad=10,align="center")
    b+=box(970,y,260,84,BL,BLt,f'<div class="t tb" style="text-align:center">{li}</div>',sw=3,pad=10,align="center")
    b+=box(1250,y,220,84,BL,"#FFFFFF",'<div class="t tb" style="text-align:center">?</div>',sw=3,pad=10,align="center",dash=True)
b+=txt(210,500,1500,'<div class="s">Rule: multiply impact by likelihood, then sort from the largest product to the smallest.</div>',"s")
b+=box(210,590,1500,200,BL,BLt,'<div class="s tb" style="color:#1D4ED8">Prediction 1</div><div class="t" style="margin-top:10px">Which behaviour ranks highest, and what is its score?</div>',sw=4,pad=24,just="flex-start")
frames.append(("04","board","prediction-1",page(b,sv)))

# ---- 05 Demo: environment and code walk
w1=tw(60,140,1100,300,"Editor: lessons/09/demo.py (lines 1 to 4)",[f"{i+1:>2} {l}" for i,l in enumerate(DEMO)],fs=21)
w2=tw(60,470,1100,170,"PowerShell, C:\\qe-l9",["PS C:\\qe-l9> py -3 --version","Python 3.13.14"],fs=24)
side=box(1200,140,660,500,INK,"#FFFFFF",'<div class="xs tb">Read on</div><div class="s" style="margin-top:8px">line 2: <span class="tb" style="color:#1D4ED8">risks</span>, a list of three tuples: name, impact, likelihood</div><div class="s" style="margin-top:10px">line 3: loop over <span class="ms" style="font-size:26px">sorted(...)</span>, key = <span class="ms" style="font-size:26px">r[1]*r[2]</span>, largest first</div><div class="s" style="margin-top:10px">line 4: print name, impact, x, likelihood, =, product</div>',sw=3,pad=22,just="flex-start")
frames.append(("05","demo","environment-code",cap("05","Environment and code walk",w1+w2+side,label="Real file; PC version from lesson 5, recheck at E1")))

# ---- 06 Demo: the run
w1=tw(60,140,1100,330,"PowerShell, C:\\qe-l9: 3 box runs, identical output",["PS C:\\qe-l9> py -3 demo.py"]+[(l,GR) for l in OUT]+["PS C:\\qe-l9> $LASTEXITCODE",("0",GR)],fs=26)
side=box(1200,140,660,330,INK,"#FFFFFF",'<div class="s">Three lines, one per behaviour, largest product first.</div><div class="s" style="margin-top:14px">Exit status 0. PowerShell keeps it in <span class="ms" style="font-size:28px">$LASTEXITCODE</span>.</div><div class="xs" style="margin-top:16px">Three studio box runs printed the same three lines. The recording reruns every command on the PC and compares.</div>',sw=3,pad=22,just="flex-start")
frames.append(("06","demo","run",cap("06","The run",w1+side,label="Real output, studio box, 13 Dec 2026")))

# ---- 07 Interpretation 1
b="";sv=""
b+=H2t("Playback ranks first with 20")
sc=[("playback","5 x 4 = 20",20),("login","5 x 3 = 15",15),("colour preference","1 x 2 = 2",2)]
for i,(nm,ex,v) in enumerate(sc):
    y=140+i*110
    b+=txt(210,y+14,340,f'<div class="ms">{nm}</div>',"ms")
    b+=box(560,y,int(v/20*700)+8,84,BL,BLt,'',sw=4,pad=0)
    b+=txt(560+int(v/20*700)+30,y+14,420,f'<div class="ms">{ex}</div>',"ms")
b+=box(210,480,1500,110,INK,"#FFFFFF",'<div class="s">A person typed the ratings into line 2. The model did the multiplication and the sort, nothing else.</div>',sw=3,pad=22,align="flex-start")
b+=claim(620,200,PU,PUt,'The score is <span class="tb">ordinal</span>: 20 against 15 says playback ranks higher. It does not say playback fails a third more often. The model orders work. It forecasts nothing.')
frames.append(("07","board","interpretation-1",page(b,sv)))

# ---- 08 Mechanism A: the steps
b="";sv=""
b+=H2t("Risk-based testing in five steps")
b+=nd(660,130,520,84,"Identify journeys",INK,"#FFFFFF")
b+=nd(310,270,520,84,"Assess likelihood",INK,"#FFFFFF")
b+=nd(1010,270,520,84,"Assess impact",INK,"#FFFFFF")
b+=nd(660,410,520,84,"Rank risks",OR,ORt)
b+=nd(560,550,720,84,"Choose test level and cadence",INK,"#FFFFFF")
sv+=arrow(800,216,600,266,INK,4)+arrow(1040,216,1240,266,INK,4)+arrow(600,356,800,406,INK,4)+arrow(1240,356,1040,406,INK,4)+arrow(920,496,920,546,INK,4)
b+=txt(1290,410,500,'<div class="s tb" style="color:#B45309">The model covers this step only.</div>',"s")
b+=txt(210,440,400,'<div class="xs">Journey: a path a user takes through the app.<br>Level: where a test sits.<br>Cadence: how often it runs.</div>',"xs")
b+=claim(690,170,PU,PUt,'The course source chapter names three places where mobile risk shows up: critical journeys, behaviour that differs by platform, and interruptions such as an incoming call.')
frames.append(("08","board","steps",page(b,sv)))

# ---- 09 Mechanism B: Android pyramid
b="";sv=""
b+=H2t("Choose the lowest layer that gives the right feedback")
sv+=f'<polygon points="400,150 220,520 580,520" fill="none" stroke="{BL}" stroke-width="5" stroke-linejoin="round"/>'+f'<line x1="310" y1="335" x2="490" y2="335" stroke="{BL}" stroke-width="4"/>'
b+=txt(330,420,140,'<div class="s tb" style="text-align:center;color:#1D4ED8">small</div>',"s")
b+=txt(330,235,140,'<div class="s tb" style="text-align:center;color:#1D4ED8">big</div>',"s")
b+=txt(610,160,500,'<div class="s">Small tests: a small portion of code, fast and reliable. Many.</div><div class="s" style="margin-top:20px">Big tests: broad scope, complex setups, many more issues in one go. Few.</div>',"s")
for i,(sub,cat,kind) in enumerate([("Form validator logic: checks the email address","Unit test","runs on the developer's computer"),("Critical user journey: signing in with a test account against a staging server","Release candidate test","runs on a device")]):
    y=130+i*200
    b+=box(1130,y,580,185,INK,"#FFFFFF",f'<div class="xs">{e(sub)}</div><div class="s tb" style="margin-top:8px;color:#1D4ED8">{e(cat)}</div><div class="xs">{e(kind)}</div>',sw=3,pad=18,just="flex-start")
b+=txt(210,560,1500,'<div class="xs">Source: Android Developers, Testing strategies, page last updated 8 Oct 2026. The guide calls these baselines that need not be followed strictly.</div>',"xs")
b+=claim(660,150,PU,PUt,'The ranking says which behaviours need a check. The guide'+"'"+'s layers say which kind of check fits.')
frames.append(("09","board","android-layers",page(b,sv)))

# ---- 10 Mechanism C: feasibility and cadence
b="";sv=""
b+=H2t("Feasibility and cadence")
b+=box(210,130,730,400,INK,"#FFFFFF",'<div class="s tb" style="color:#1D4ED8">Reasons to move a test up or down a layer</div><div class="s" style="margin-top:12px">infrastructure cost</div><div class="s" style="margin-top:8px">flakiness: different results on the same code</div><div class="s" style="margin-top:8px">long test times</div><div class="xs" style="margin-top:16px">A high risk that is cheap to check goes first.</div>',sw=3,pad=22,just="flex-start")
b+=box(980,130,730,400,INK,"#FFFFFF",'<div class="s tb" style="color:#1D4ED8">The guide'+"'"+'s example triggers</div><div class="s" style="margin-top:12px">unit: every commit</div><div class="s" style="margin-top:8px">application: after a change is merged</div><div class="s" style="margin-top:8px">release candidate: nightly on a phone, a foldable and a tablet; before a release, on many more devices</div>',sw=3,pad=22,just="flex-start")
b+=box(210,560,1500,100,INK,"#FFFFFF",'<div class="xs">Media players may depend on specific hardware features, which can change the shape of the pyramid. Lesson 7: when a real device adds value.</div>',sw=3,pad=18,align="flex-start")
b+=claim(690,150,PU,PUt,'Cadence is how often a check runs. Feasibility decides whether the check can be built and run at a sensible cost.')
frames.append(("10","board","feasibility-cadence",page(b,sv)))

# ---- 11 Prediction 2 with the lab copy
b="";sv=""
b+=H2t("Prediction 2: the lab copy with two more rows")
w=tw(210,130,1500,260,"lab-copies/severity/change.diff (line 2 of demo.py)",["- risks=[(\"playback\",5,4),(\"login\",5,3),(\"colour preference\",1,2)]","+ risks=[(\"playback\",5,4),(\"login\",5,3),(\"colour preference\",1,2),","+        (\"button flicker\",2,4),(\"saved data lost\",5,1)]"],fs=24)
b+=w
b+=box(210,420,730,150,BL,BLt,'<div class="s"><span class="tb" style="color:#1D4ED8">button flicker</span><br>impact 2, likelihood 4</div>',sw=3,pad=20,just="center")
b+=box(980,420,730,150,BL,BLt,'<div class="s"><span class="tb" style="color:#1D4ED8">saved data lost</span>: destroys what a user saved<br>impact 5, likelihood 1</div>',sw=3,pad=20,just="center")
b+=box(210,610,1500,190,BL,"#FFFFFF",'<div class="s tb" style="color:#1D4ED8">Prediction 2</div><div class="t" style="margin-top:10px">Where does saved data lost rank among the five rows?</div>',sw=4,pad=24,just="flex-start")
frames.append(("11","board","prediction-2",page(b,sv)))

# ---- 12 Demo severity run
w1=tw(60,140,1100,380,"PowerShell, C:\\qe-l9\\lab-copies\\severity: box output",["PS> py -3 lab-copies\\severity\\demo.py"]+[(l,GR) for l in SEV]+["PS> $LASTEXITCODE",("0",GR)],fs=26)
side=box(1200,140,660,380,INK,"#FFFFFF",'<div class="s">Five lines, largest product first.</div><div class="s" style="margin-top:14px"><span class="ms" style="font-size:26px">saved data lost 5 x 1 = 5</span> is the fourth line.</div><div class="xs" style="margin-top:16px">Studio box run, exit status 0. The recording reruns it on the PC and compares.</div>',sw=3,pad=22,just="flex-start")
frames.append(("12","demo","severity-run",cap("12","The lab copy run",w1+side,label="Real output, studio box, 13 Dec 2026")))

# ---- 13 Interpretation 2
b="";sv=""
b+=H2t("Saved data lost ranks fourth")
RK=[("1","playback","20",INK),("2","login","15",INK),("3","button flicker","8",INK),("4","saved data lost","5",RD),("5","colour preference","2",INK)]
for i,(r,nm,s,c) in enumerate(RK):
    y=130+i*86
    b+=box(210,y,860,72,c,RDt if c==RD else "#FFFFFF",f'<div class="s" style="display:flex;justify-content:space-between;width:100%"><span>{r}&nbsp;&nbsp;{nm}</span><span class="tb">{s}</span></div>',sw=4 if c==RD else 3,pad=14)
b+=box(1110,130,600,300,RD,RDt,'<div class="s tb" style="color:#B91C1C">Same score, different failures</div><div class="s" style="margin-top:12px">5 x 1 = 5 and 1 x 5 = 5.</div><div class="s" style="margin-top:8px">A rare, severe failure and a frequent, trivial one both score 5.</div>',sw=4,pad=22,just="flex-start")
b+=claim(590,230,PU,PUt,'A team can add a rule that the model does not compute: <span class="tb">any behaviour with impact 5 gets a check</span>, whatever its product. The check does not have to be an automated UI test. It could be a unit test or a manual test before each release.')
frames.append(("13","board","interpretation-2",page(b,sv)))

# ---- 14 QE Lab first check, prediction 3
b="";sv=""
b+=H2t("QE Lab: the first check, and prediction 3")
b+=box(210,130,470,300,INK,"#FFFFFF",'<div class="xs tb">QE Lab journeys</div><div class="s" style="margin-top:8px">sign in</div><div class="s">offline load</div><div class="s">save</div><div class="xs" style="margin-top:12px">No media: playback has no counterpart.</div>',sw=3,pad=20,just="flex-start")
b+=box(710,130,520,300,INK,"#FFFFFF",'<div class="xs tb">Espresso test validLogin</div><div class="s" style="margin-top:8px">types <span class="ms" style="font-size:26px">student</span> and <span class="ms" style="font-size:26px">demo</span></div><div class="s">presses Sign in</div><div class="s">expects the status <span class="ms" style="font-size:26px">Home</span></div><div class="xs" style="margin-top:12px">Passes today.</div>',sw=3,pad=20,just="flex-start")
b+=box(1260,130,450,155,RD,RDt,'<div class="xs tb" style="color:#B91C1C">Copy A</div><div class="s">rejects the correct password</div>',sw=4,pad=18,just="flex-start")
b+=box(1260,305,450,125,RD,RDt,'<div class="xs tb" style="color:#B91C1C">Copy B</div><div class="s">accepts any password</div>',sw=4,pad=18,just="flex-start")
b+=box(210,480,1500,200,BL,BLt,'<div class="s tb" style="color:#1D4ED8">Prediction 3</div><div class="t" style="margin-top:10px">On which copies does validLogin fail: A, B, both or neither?</div>',sw=4,pad=24,just="flex-start")
frames.append(("14","board","qelab-prediction-3",page(b,sv)))

# ---- E demo placeholders
def ph(num,fid,slug,title,wins,items):
    return (fid,"demo",slug,demo(num,title,wins,items))
W=lambda x,y,w,h,l,ls: wf(x,y,w,h,l,ls,fs=22,stroke=OR)
frames.append(ph("E2","15","build","Build the two files",
  W(60,200,940,190,"PowerShell, C:\\qe-l9: planned command",["gradle :app:assembleDebug","  :app:assembleDebugAndroidTest --console=plain"])+torun(60,420,940,220,"[E2_BUILD_RESULT]","BUILD line, exit status, two APK paths"),
  ["the Gradle BUILD line and $LASTEXITCODE","the two APK files, app and test app","no user path on screen"]))
frames.append(ph("E3","16","install-run","Install both, run the one test",
  W(60,200,940,150,"planned commands",["adb install -r -t app-debug.apk","adb install -r -t app-debug-androidTest.apk"])+W(60,370,940,170,"planned run",["adb shell am instrument -w -e class","  org.example.qelab.LabTest#validLogin ..."])+torun(60,560,940,170,"[E3_PASS_RESULT]","am instrument output for validLogin"),
  ["both installs, Success or the real error","the validLogin result exactly as printed","the count of tests that ran"]))
frames.append(ph("E4","17","defect-a","Copy A: the correct password is rejected",
  W(60,200,940,170,"lab-copies/defect-a/change.diff (planned)",["sign-in check: expected password","  demo  ->  demo2"])+torun(60,400,940,260,"[E4_DEFECT_A_RESULT]","build, install, validLogin result"),
  ["the real change.diff, one line","the validLogin result, pass or fail","the Espresso message if it fails"]))
frames.append(ph("E5","18","defect-b","Copy B: any password signs in",
  W(60,200,940,170,"lab-copies/defect-b/change.diff (planned)",["sign-in check: password comparison","  removed"])+torun(60,400,940,260,"[E5_DEFECT_B_RESULT]","build, install, validLogin result"),
  ["the real change.diff, one line","the validLogin result, pass or fail","the original app restored afterwards"]))

# ---- 19 Interpretation 3 (placeholder)
b="";sv=""
b+=H2t("What one passing test proves")
for i,(l,sub) in enumerate([("original app","[E3_PASS_RESULT]"),("copy A","[E4_DEFECT_A_RESULT]"),("copy B","[E5_DEFECT_B_RESULT]")]):
    b+=txt(210+i*520,140,460,f'<div class="s tb">{l}</div>',"s")
    b+=torun(210+i*520,200,460,200,sub,"validLogin")
b+=box(210,440,1500,150,OR,ORt,'<div class="s tb" style="color:#B45309">TO RUN</div><div class="s" style="margin-top:6px">[E_INTERPRETATION] filled from the three results</div>',sw=4,pad=22,just="flex-start")
b+=claim(630,170,PU,PUt,'A test passes only for the behaviour it checks. What a passing result proves depends on what the test asks.')
frames.append(("19","board","interpretation-3",page(b,sv)))

# ---- 20 Misconception
b="";sv=""
b+=H2t("Two common beliefs")
b+=box(210,130,730,250,RD,RDt,'<div class="xs tb" style="color:#B91C1C">Belief 1</div><div class="s" style="margin-top:8px">A score of 20 means the failure is likely.</div>',sw=4,pad=22,just="flex-start")
b+=box(980,130,730,250,RD,RDt,'<div class="xs tb" style="color:#B91C1C">Belief 2</div><div class="s" style="margin-top:8px">Every high-risk behaviour needs a UI test.</div>',sw=4,pad=22,just="flex-start")
b+=box(210,410,730,330,INK,"#FFFFFF",'<div class="xs tb">Correction</div><div class="s" style="margin-top:8px">The ratings are ordinal judgments. The product only orders them. It is not a probability.</div>',sw=3,pad=22,just="flex-start")
b+=box(980,410,730,330,INK,"#FFFFFF",'<div class="xs tb">Correction</div><div class="s" style="margin-top:8px">Android'+"'"+'s guide: use the lowest layer that gives the right feedback. A bug caught by a unit test is typically fixed in minutes; an end-to-end test could take days to find it. You cannot test everything with unit tests.</div>',sw=3,pad=22,just="flex-start")
frames.append(("20","board","misconception",page(b,sv)))

# ---- 21 Goal check
b="";sv=""
b+=H2t("Goal check")
rows=[("1","Say","A risk score here is impact times likelihood, both chosen by judgment. It orders work without measuring anything.",GR,GRt,"shown"),("2","Run","Playback 20, login 15, colour preference 2, exit status 0. The lab copy ranked saved data lost fourth with 5.",GR,GRt,"shown"),("3","Choose","[E6_GOAL_CHECK]",OR,ORt,"TO RUN")]
for i,(k,a,c,col,tint,st) in enumerate(rows):
    y=140+i*200
    b+=box(210,y,1500,180,col,tint,f'<div class="t tb" style="display:flex;align-items:center">{n(k,col)}{e(a)}<span class="s" style="margin-left:auto;color:{col}">{st}</span></div><div class="s" style="margin-top:10px">{e(c)}</div>',sw=4,pad=22,just="flex-start",dash=(st=="TO RUN"))
frames.append(("21","board","goal-check",page(b,sv)))

# ---- 22 Practice
b="";sv=""
b+=H2t("Practice: change one input, predict, run")
b+=box(210,130,730,110,BL,BLt,'<div class="s"><span class="tb" style="color:#1D4ED8">1</span> login likelihood 3 to 5</div>',sw=3,pad=18)
b+=box(210,250,730,250,GR,GRt,"".join(f'<div class="ms" style="font-size:26px;white-space:pre">{e(l)}</div>' for l in EX1)+'<div class="xs" style="margin-top:12px">box-verified</div>',sw=3,pad=22,just="center")
b+=box(980,130,730,110,BL,BLt,'<div class="s"><span class="tb" style="color:#1D4ED8">2</span> playback likelihood 4 to 3</div>',sw=3,pad=18)
b+=box(980,250,730,250,GR,GRt,"".join(f'<div class="ms" style="font-size:26px;white-space:pre">{e(l)}</div>' for l in EX2)+'<div class="xs" style="margin-top:12px">box-verified: tie, list order decides</div>',sw=3,pad=22,just="center")
b+=box(210,540,1500,190,INK,"#FFFFFF",'<div class="s">Then restore the original value, rerun, and expect the first output exactly. A person must break a tie by risk, because the model cannot.</div>',sw=3,pad=22,align="flex-start")
frames.append(("22","board","practice",page(b,sv)))

# ---- 23a/b Checklist
CL=["Check the Python version.","Open a clean folder with the lesson files.","Read the inputs and the rule in demo.py.","Write down a prediction.","Run py -3 demo.py. Record the output and the exit status.","Explain every line from the code.","Compare the result with the goal and the prediction.","Choose a level and a cadence for each behaviour. Give every impact 5 behaviour a check.","State the limits."]
def chk(fid,title,items,start):
    b="";sv=""
    b+=pill(210,50,420,62,PU,PUt,title,"s",PU)
    for i,t in enumerate(items):
        y=150+i*120
        b+=box(210,y,1500,100,INK,"#FFFFFF",f'<div class="s" style="display:flex;align-items:center">{n(str(start+i))}{e(t)}</div>',sw=3,pad=14)
    return page(b,sv)
frames.append(("23a","board","checklist-1",chk("23a","Checklist, part 1",CL[:5],1)))
frames.append(("23b","board","checklist-2",chk("23b","Checklist, part 2",CL[5:],6)))

# ---- 24 Limits
b="";sv=""
b+=pill(210,50,200,62,PU,PUt,"Limits","s",PU)
L=["The ratings are invented ordinal judgments, not measured probabilities. The product only orders them.","The Python model is arithmetic. It runs no test.","The QE Lab runs use one emulator, one test and two copies with one edited line each. They show what that test catches, not how risky QE Lab is.","Playback, the top row of the model, has no counterpart in QE Lab and was not tested. Android's guide, read on 13 Dec 2026, is a baseline."]
for i,t in enumerate(L):
    b+=box(210,140+i*160,1500,140,INK,"#FFFFFF",f'<div class="s" style="display:flex;align-items:center">{n(str(i+1))}{e(t)}</div>',sw=3,pad=16)
frames.append(("24","board","limits",page(b,sv)))

order=[f[0] for f in frames]
