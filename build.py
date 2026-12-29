"""Builds the project pages in projects/ from one shared template, so every page has the same head, nav and footer.

Run: python build.py   (edit the page text below, then rebuild; index.html is edited by hand)
"""
from pathlib import Path

ROOT = Path(__file__).parent
EMAIL = "Omar-swellam@aucegypt.edu"

# order = the "previous / next" chain at the bottom of each page
ORDER = ["s5", "simulator", "pawl", "rov", "fem", "drone", "turbine", "launcher", "villa", "cad", "gym", "oil", "subsidies"]
TITLES = {
    "s5": "Five-axis 3D printer (S5)",
    "fem": "Finite element analysis (Abaqus)",
    "drone": "Quadcopter modeling and control",
    "pawl": "Micro linear actuators",
    "rov": "Underwater robot (ROV)",
    "simulator": "Force-feedback steering wheel",
    "turbine": "Wind turbine vibration absorber",
    "launcher": "Smart tennis ball launcher",
    "villa": "Villa restoration project plan",
    "gym": "Which gym to open?",
    "oil": "Is oil really a curse?",
    "subsidies": "Subsidies or cash transfers?",
    "cad": "Personal CAD: F1 car, V10, GE90",
}


def page(slug, desc, body):
    i = ORDER.index(slug)
    prev, nxt = ORDER[i - 1], ORDER[(i + 1) % len(ORDER)]
    html = f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{TITLES[slug]} | Omar Swellam</title>
<meta name="description" content="{desc}">
<link rel="icon" href="../img/favicon.svg" type="image/svg+xml">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="../style.css">
</head>
<body>

<header class="nav">
  <div class="wrap nav-in">
    <a class="brand" href="../index.html">Omar Swellam</a>
    <nav class="links inline">
      <a href="../index.html#projects">All projects</a>
      <a class="btn small" href="../Omar_Swellam_CV.pdf" target="_blank" rel="noopener">CV</a>
    </nav>
  </div>
</header>

<main class="wrap narrow">
<a class="back" href="../index.html#projects">&larr; All projects</a>
{body.strip()}
<nav class="next">
  <a href="{prev}.html">&larr; Previous<b>{TITLES[prev]}</b></a>
  <a href="{nxt}.html">Next &rarr;<b>{TITLES[nxt]}</b></a>
</nav>
</main>

<footer class="foot">
  <div class="wrap foot-in">
    <p>&copy; 2026 Omar Swellam &middot; <a href="mailto:{EMAIL}">{EMAIL}</a></p>
    <p>Built with the help of Claude (Anthropic). Team project pages name the team size and my part.</p>
  </div>
</footer>

<div class="lightbox" hidden><img alt=""><button aria-label="Close">&times;</button></div>
<script src="../script.js"></script>
</body>
</html>
"""
    (ROOT / "projects").mkdir(exist_ok=True)
    (ROOT / "projects" / f"{slug}.html").write_text(html, encoding="utf-8", newline="\n")


def fig(src, cap, alt=None):
    return f'<figure><img src="../img/{src}" alt="{alt or cap}" loading="lazy"><figcaption>{cap}</figcaption></figure>'


def kpis(*items):
    return '<div class="kpis">' + "".join(f"<div><b>{b}</b><span>{s}</span></div>" for b, s in items) + "</div>"


def ba(name, title, text):
    """before/after pair: flat print (left) vs S5 (right)"""
    return f"""<div class="pair">
  <div class="ba">
    <figure><img src="../img/s5_{name}_flat.jpg" alt="{title}, flat layers" loading="lazy"><span class="tag l">Flat</span></figure>
    <figure><img src="../img/s5_{name}_s5.jpg" alt="{title}, S5 curved layers" loading="lazy"><span class="tag l">S5</span></figure>
  </div>
  <h3>{title}</h3><p>{text}</p>
</div>"""


def embed(src, poster, title, cap, wide=False):
    """3D model: only the picture loads; the model loads when the button is clicked (see script.js)"""
    return f"""<figure class="embed{" wide" if wide else ""}" data-src="../3d/{src}" data-title="{title}">
  <div class="embed-box"><img src="../img/{poster}" alt="{title}" loading="lazy"><button class="btn">Open the 3D model</button></div>
  <figcaption>{cap}</figcaption>
</figure>"""


def hero(kicker, title, lead, facts):
    f = "".join(f"<span>{k} <b>{v}</b></span>" for k, v in facts)
    return f"""<section class="p-hero">
  <p class="kicker">{kicker}</p>
  <h1>{title}</h1>
  <p class="lead">{lead}</p>
  <div class="facts">{f}</div>
</section>"""


# ------------------------------------------------------------------ S5
page("s5", "Senior thesis: a five-axis 3D printer and the slicer that curves its layers for less support or more strength.", f"""
{hero("Senior thesis &middot; 2026&ndash;2027", TITLES["s5"],
      "A 3D printer whose bed tilts, and the software that curves each layer, so a part needs less support material or should come out stronger where it is pulled.",
      [("Role", "Thesis Coordinator"), ("Team", "5"), ("Tools", "Python, FEA, RepRapFirmware")])}
<div class="pairs">
{ba("mushroom", "Mushroom cap", "Flat: the cap hangs out over air, so everything in red has to be printed as support (about 2.2 g) and thrown away. S5: the layers bend up into the cap, so each layer sits on the one before it, the overhang area drops from 724 to 1 mm&sup2;, and no support is printed.")}
{ba("capital", "Column capital", "Flat: the wide top hangs out past the column and needs support all round. S5: the top layers curve, the overhang area drops from 452 to 0 mm&sup2;, and it prints with no support at all.")}
</div>
<p class="note">How to read these: each picture is the part cut through the middle. The dark lines are every 10th layer, the way the nozzle builds it up from the bed (the gray bar). Red is support material. Both are from an early run of the slicer.</p>
<section class="p-body">
<h2>What it is</h2>
<p>My senior thesis, with a team of five: a five-axis 3D printer and the slicer that drives it. A normal printer stacks flat layers. Anything that hangs out more than about 45&deg; has too little under it, so the slicer adds support material that is printed and then thrown away. Flat layers are also weak in one direction: a part pulled across its layers breaks along them.</p>
<p>A five-axis printer can tilt the part while it prints (ours is designed to tilt 47.5&deg; in every direction), so the layers don't have to be flat. The hard part is the software: deciding how the layers should curve and making sure the nozzle never hits the part or the bed.</p>
{fig("s5_print.webp", "A coil (a small spring) printed in S5&rsquo;s Machine view: the bed tilts and moves on its three poles while the nozzle lays the curved layers. This is the slicer&rsquo;s simulation; the printer itself is not built yet.", "Animation of the S5 printer&rsquo;s bed tilting while it prints a coil")}

<h2>The machine</h2>
{embed("printer.html", "printer_poster.jpg", "3D model of the S5 five-axis printer", "Turn it, tilt the bed and take it apart. The first click loads a few MB. This is the CAD; the printer is not built yet.", wide=True)}
<p>The bed sits on three ball joints, and each one rides on its own motorized screw. Move the three together and the bed goes up and down. Move them apart and it tilts.</p>
<p>In December I redesigned the whole machine. The version in our first thesis report tilts between 42&deg; and 58&deg; depending on the direction. This one reaches 47.5&deg; whichever way it leans, takes up 32% less space without its housing (194 to 132 liters), and is designed around parts we can buy in Egypt. The CAD is written as Python scripts, so when one size changes, everything that touches it updates and gets checked for collisions again.</p>

<h2>The slicer</h2>
<p>Each part on the plate gets one of two modes:</p>
<ul>
  <li><b>Low support:</b> the layers curve around the overhangs, so less of the part hangs over air.</li>
  <li><b>Strength:</b> a finite element analysis (FEA) of the part under its loads finds where it is pulled hardest, and the layers curve so the pull runs along them, not across.</li>
</ul>
<p>Then it checks every move for collisions with the tilted bed, fixes the ones it finds, and hands the curved layers to CuraEngine for the actual toolpaths. The printer will run RepRapFirmware 3.6.3 on a Duet 3. We added the machine's five-axis kinematics to it, so the slicer and the printer use the same math. So far the firmware has only been tested on a PC. Saving G-code refuses any file the printer would stop on, and lists the moves that would cause it.</p>

<h2>Results: support</h2>
<p>We sliced 42 test parts with S5 and with normal flat layers, using the same machine profile. These are simulations. Nothing has been printed on the machine yet.</p>
{kpis(("&minus;66%", "support material, 35.8 &rarr; 12.0 g over 42 parts"), ("21", "parts need no support at all, against 6 with flat layers"), ("47&deg;", "largest tilt used; 17 parts were tilted"), ("0", "collisions in the simulated moves"))}
<p>Not every part improves. S5 needed less support on 32 parts and more on 2, and 4 parts still fail our checks. Our own target was 75% less support, so there is work left.</p>

<h2>Results: strength</h2>
<div class="pairs">{ba("arm", "Angled support arm", "The base is bolted down and a weight hangs on the far end (orange arrow). Red is where the arm is pulled hard across its layers, the direction a print breaks in. Flat (left): the layers cut straight across the arm. S5 (right), same part, same way up: the layers curve along the arm, and the share of the pull that crosses the layers drops from 35% to 16%.")}</div>
<p>In an earlier test on 8 strength parts, the stress pulling across the layers went down on 7, by up to 56%. The single most-stressed spot improves less (about 8% on this arm), and these are simulations: the printer isn't built yet, so nothing has been break-tested.</p>

<h2>What is next</h2>
<p>We build the printer and test it next semester. Then we can compare the simulations with real prints.</p>

<h2>What I did</h2>
<p>We split the thesis by who is most interested in, and best at, each part. Mine:</p>
<ul>
  <li>Coordinate the team of five since September 2026: split the tasks, set the weekly priorities and keep the progress log.</li>
  <li>Built the slicer with one teammate, and directed the firmware changes.</li>
  <li>Predicted the printer's vibration with a simple mass-spring-damper model that runs in seconds. It is tuned to finite element runs, and its natural frequencies were 8% off on average on runs it had not seen. We used these results to choose the input shaping, which times each move so the frame shakes less: a ZVD shaper at 35 Hz, aimed at the two main frame-sway modes. We haven't tested it on the printer yet.</li>
  <li>Redesigned the machine in December 2026, the version in the 3D model above.</li>
</ul>
<p>AI coding agents wrote a lot of the code for the slicer, the firmware, the vibration model and the CAD. I set their tasks, and I review and test their work before it is accepted, because they get plenty wrong. One example: looking at the printer's CAD, I couldn't see how the nuts would get into the frame bars. So I had it checked, and in the planned build order 134 of the 199 nuts could no longer slide in when their turn came. With the new order all 199 go in. That is checked in the CAD only, not on real parts yet.</p>
</section>
""")

# ------------------------------------------------------------------ FEM
page("fem", "MENG 4553 Finite Element Methods in Abaqus: a metal-cutting study with adaptive meshing, a submodel study of a sharp corner, and thermo-plastic necking.", f"""
{hero("MENG 4553 Finite Element Methods &middot; Fall 2026", TITLES["fem"],
      "Finite element work in Abaqus for MENG 4553: a metal-cutting study, a sharp-corner submodel study and a necking lab. Our license only allows 1,000 nodes per model, so the meshes had to be small and checked carefully.",
      [("Software", "Abaqus + Python"), ("Limit", "1,000 nodes per model"), ("Final project", "solo")])}
<div class="cover contain"><img src="../img/fem_ale.jpg" alt="Simulated metal cut, without and with adaptive meshing, colored by plastic strain"></div>
<section class="p-body">
<h2>Final project: what decides the result of a simulated metal cut?</h2>
<p>When you simulate a cut, the chip stretches the elements until they are badly distorted. Adaptive (ALE) meshing keeps smoothing the mesh while it deforms. The project was about whether it helps. I also wanted to know which settings of the model decide the answer.</p>
<p>I simulated cutting AISI 4340 steel in Abaqus/Explicit, with plasticity and damage. Changing one setting at a time gave no clear picture. In my quality control course we had covered designed experiments, where many settings change together in a planned pattern and ANOVA shows which ones matter. So I decided to use one here. I used AI to write the scripts, and I had to keep checking it: at one point it was wrong about which changes the assignment allowed.</p>
{kpis(("96", "runs, 92 of them finished"), ("15", "settings tested"), ("&minus;161 N", "thrust force when friction drops from 0.4 to 0.1"), ("11.0 &rarr; 3.5", "element aspect ratio (95th percentile) with ALE, at the given settings"))}
<p>Friction was the only setting that affected everything: both cutting forces, how long the chip stays on the tool, and how far it lifts off. The largest effect on the main cutting force came from a numerical setting (hourglass control), not from the material, so the force values need care. Adaptive meshing makes the mesh much cleaner, but on its own it had no significant effect on any of the four results.</p>
{fig("fem_anova.jpg", "Effect of each setting on the four results. Blue bars are significant (p &lt; 0.05), gray bars are not. &ldquo;Exam level&rdquo; is the value given in the assignment, and JC is the Johnson-Cook material model.")}
<p>What this doesn't show: each setting was tested at only two values. I had no cutting test to compare against, so the model isn't validated, and the chip doesn't curl the way a real one does.</p>

<h2>A sharp corner in 1,000 nodes</h2>
<p>This was a group take-home, with a team of four, and I was the group lead. The part is a stepped plate under 10 kN, about 200 MPa away from the step. Where the two widths meet there is a sharp 270&deg; inside corner. In theory the stress there is infinite (the Williams singularity), so it keeps rising as the mesh gets finer. The question is what number you can honestly report, when the free Learning Edition caps every model at 1,000 nodes.</p>

<h2>The approach: three tiers</h2>
<ul>
  <li><b>Tier 1</b> models the whole plate coarsely (915 nodes).</li>
  <li><b>Tier 2</b> cuts out the region round the corner and takes its edge displacements from tier 1 (996 nodes).</li>
  <li><b>Tier 3</b> zooms in again on the corner itself (996 nodes).</li>
</ul>
<p>Each model stays under the limit, but together they reach a mesh far finer than one 1,000-node model could.</p>
{kpis(("436", "MPa, tier 1 peak"), ("1,155", "MPa, tier 2 peak"), ("1,555", "MPa, tier 3 peak"), ("2,851", "MPa, two meshes finer"))}
<p>The assignment asked us to estimate the converged peak with Richardson extrapolation (ASME V&amp;V 10). It gives 2,057 MPa, with an estimated mesh error (GCI) of 40%. Then we ran two finer meshes, and the peak went straight past that number, to 2,102 and then 2,851 MPa. So 2,057 is not a real limit: at a sharp corner the stress never settles, and you can't design to the peak. You add a fillet, or you judge the part on the stress a short distance away.</p>
{fig("fem_2.jpg", "Peak stress against mesh size: it keeps climbing, as a singularity should. The first three points are the tiers above.")}

<h2>Lab: thermo-plastic necking</h2>
<p>A notched bar pulled until it necks, once slowly and once fast. Plastic work turns into heat, and how hot the neck gets depends on how fast you pull, because the heat has less time to escape.</p>
{kpis(("20.0 &deg;C", "peak temperature, slow pull (it stays at the starting temperature)"), ("444.5 &deg;C", "fast pull"), ("607 &deg;C", "adiabatic (no heat escapes)"), ("6.78 kN", "peak force"))}
{fig("fem_5.jpg", "The neck after the fast pull: most of the stretching and the heat are in one small area.")}
{fig("fem_6.jpg", "The hottest point in the bar as it is pulled, for the three runs.")}
</section>
""")

# ------------------------------------------------------------------ drone
page("drone", "MENG 3705 System Dynamics: nonlinear quadcopter model and cascaded PID control in MATLAB/Simulink.", f"""
{hero("MENG 3705 System Dynamics &middot; Fall 2025", TITLES["drone"],
      "We modeled a quadcopter from first principles, showed that without control it is unstable, then designed a controller that flies it along a 3D spiral in simulation.",
      [("Role", "Project Coordinator"), ("Team", "5"), ("Tools", "MATLAB, Simulink")])}
<div class="cover contain"><img src="../img/drone_2.jpg" alt="The planned spiral against the simulated flight, in 3D and from above"></div>
<section class="p-body">
<h2>What it is</h2>
<p>The group project for MENG 3705 System Dynamics: model a real system from first principles, then control it. The course is about the method, not the system, so our group of five picked a quadcopter.</p>

<h2>What we built: the model</h2>
<p>A 1.2 kg quadcopter with 0.23 m arms. We derived its nonlinear equations of motion with Newtonian mechanics (thrust, drag, and an offset center of gravity), then linearized them about hover. The state-space model is controllable and observable, and open loop it is unstable, so it can't fly without a controller.</p>

<h2>What we built: the controller</h2>
<p>A cascaded PID: an outer loop turns position errors in X, Y and Z into the roll and pitch angles and thrust needed; an inner loop holds those angles. I added angle and input limits with anti-windup, and the motor dynamics.</p>
{fig("drone_1.jpg", "The full Simulink model: outer loop, inner loop, motor dynamics and the plant.")}

<h2>Results</h2>
<p>Every axis follows a unit step with under 10% overshoot and stays stable:</p>
<div class="table-wrap"><table>
  <thead><tr><th>Axis</th><th class="num">Rise (s)</th><th class="num">Settling (s)</th><th class="num">Overshoot</th></tr></thead>
  <tbody>
    <tr><td>X</td><td class="num">1.26</td><td class="num">6.26</td><td class="num">8.5%</td></tr>
    <tr><td>Y</td><td class="num">1.20</td><td class="num">5.69</td><td class="num">9.0%</td></tr>
    <tr><td>Z (altitude)</td><td class="num">0.76</td><td class="num">3.00</td><td class="num">5.9%</td></tr>
    <tr><td>Yaw</td><td class="num">1.16</td><td class="num">3.65</td><td class="num">~0%</td></tr>
    <tr><td>Pitch</td><td class="num">0.68</td><td class="num">2.85</td><td class="num">7.4%</td></tr>
    <tr><td>Roll</td><td class="num">0.77</td><td class="num">3.23</td><td class="num">~0%</td></tr>
  </tbody>
</table></div>
<p>Steps in X, Y and Z at the same time behave almost exactly like separate ones, so the axes are well decoupled. The spiral is harder. The height follows well, but the drone flies about half a meter wide on every loop: about 3.5 m from the center instead of 3 m. All of these simulations use the linearized model, so they only hold near hover.</p>
{fig("drone_3.jpg", "Unit steps in X, Y, Z and yaw, from our Simulink model.")}

<h2>What if the center of gravity moves?</h2>
<p>We moved the center of gravity by up to &plusmn;0.3 m in X and Y (61 &times; 61 = 3,721 cases) and checked the matrix that splits commands between the four rotors. It stayed well-conditioned every time (condition number 10 to 10.9). That only means the commands can be split on paper. It doesn't mean the drone can fly: the largest offsets are longer than the 0.23 m arms, so a real drone could not hover there. In the step tests, overshoot and settling time get worse as the offset grows, until the drone goes partly unstable. The gains were tuned by hand, so there is room to optimize them.</p>

<h2>What I did</h2>
<p>I was the project coordinator, and I built the drone's mathematical model and the Simulink simulation.</p>
</section>
""")

# ------------------------------------------------------------------ pawl
page("pawl", "Research assistant at AUC: micro linear actuators driven by shape memory alloy springs.", f"""
{hero("Research Assistant &middot; AUC &middot; 2026&ndash;", TITLES["pawl"],
      "A linear actuator that moves in small steps and holds its position, driven by a shape memory alloy (SMA) spring that shortens when it is heated. We work on a large-scale model now. The goal is to bring it down to the micron level.",
      [("Role", "Research Assistant"), ("Tools", "Abaqus, Python, 3D printing"), ("Scale now", "large-scale model")])}
<section class="p-body">
<h2>What it is</h2>
<p>An SMA spring is simple to drive: heat it and it pulls. But it has to cool down before it can pull again, so something has to hold the position in between. We use a ratchet mechanism for that.</p>

<h2>Why the step size matters</h2>
<p>A normal ratchet stops once per tooth, so the smallest step is the size of a tooth, and the tooth is limited by how small we can manufacture it. Our latest design steps four times finer than its tooth pitch. That matters most at the micron level, where we can't just make the teeth smaller.</p>
{kpis(("4&times;", "finer steps than the tooth pitch, by design"), ("3,000+", "ratchet designs tested automatically in FEA"), ("20", "designs that passed every check"))}

<h2>Where it is now</h2>
<p>The mechanism design is nearly done, and I have tested the SMA spring on its own on a printed rig. What is left is integration: getting the spring to drive the mechanism.</p>

<h2>What I did</h2>
<p>I wrote the Python pipeline that builds, meshes and checks each ratchet design in Abaqus, set up the search and ran it. I also work on the mechanism, the test rigs and the spring tests.</p>
</section>
""")

# ------------------------------------------------------------------ ROV
page("rov", "AUC Aquavaders: mechanical team lead for an underwater robot in the MATE ROV competition.", f"""
{hero("AUC Aquavaders &middot; MATE ROV Competition", TITLES["rov"],
      "An underwater robot built by students for the MATE ROV competition. We have placed 4th two years running. I joined the mechanical team in 2025 and have led it since June 2026.",
      [("Role", "Mechanical Team Lead"), ("Class", "MATE Pioneer"), ("Result", "4th in 2025 and 2026")])}
<div class="figs">
  {fig("rov_team.jpg", "The team with our ROV at the competition.")}
  {fig("rov_poster.jpg", "AUC Aquavaders at the Arab Academy.")}
</div>
<section class="p-body">
<h2>What it is</h2>
<p>AUC Aquavaders is a student team that has competed in the MATE ROV competition since 2025. Each year MATE sets a list of underwater mission tasks, scored in a timed pool run, plus a technical report and a presentation; in 2025 they were about shipwrecks, marine renewable energy and vertical profiling floats. We compete in the Pioneer class, the second-highest of MATE's five classes, and placed 4th in both 2025 and 2026.</p>

<h2>What we built</h2>
<p>The robot is split between mechanical, electronics and software teams. The mechanical side covers:</p>
<ul>
  <li><b>Propulsion:</b> where the thrusters go and how they point, so the robot can move and turn in every direction.</li>
  <li><b>Buoyancy and stability:</b> placing the components so the robot floats level and stays steady.</li>
  <li><b>Structure:</b> the frame, designed in CAD and checked with FEA; CFD to cut drag.</li>
  <li>Fabrication, 3D printing and pool testing.</li>
</ul>

<h2>What I did</h2>
<p>In my first year on the team I designed the propulsion and buoyancy layout and ran the CFD. As team lead, I split the work, manage the timeline, and coordinate with the software and electronics teams, so that the mechanics, wiring and controls fit together.</p>

<h2>This year's redesign</h2>
<p>Last year's robot had a heavy frame, a housing that cracked, and seals that were hard to get right. So I led a full redesign this season, with those problems as the targets.</p>
<ul>
  <li><b>Smaller:</b> the thrusters, electronics, camera and gripper now fit in 470 &times; 267 &times; 259 mm. Length, width and height together went from 1,318 to 996 mm, 24% less.</li>
  <li><b>Lighter plates:</b> I sized the HDPE plates from finite element runs of 26 load cases (I had AI write the run scripts). They came out 25% lighter, with a safety factor of about 5 at full thrust.</li>
  <li><b>One sealed box:</b> the electronics go in a single CNC-machined aluminum box with two O-rings.</li>
</ul>
{embed("rov.html", "rov_cad.jpg", "3D model of the 2026&ndash;27 ROV design", "The new layout. Turn it, explode it, or click a part to read about it. The first click loads a few MB. This is the CAD: some parts are still stand-ins, and the robot is not built yet.", wide=True)}
<p>These are calculated numbers, not test results. We start manufacturing in January 2027, and the pool tests come after that.</p>
</section>
""")

# ------------------------------------------------------------------ simulator
page("simulator", "MENG 4778 Microcontrollers and Mechatronics: a force-feedback steering wheel we built, wired and raced with.", f"""
{hero("MENG 4778 Microcontrollers &amp; Mechatronics &middot; Fall 2026", TITLES["simulator"],
      "I race in a sim league with friends, so for our mechatronics project we built a force-feedback wheel. It plugs in over USB, and we drove it in Automobilista 2 and F1 24.",
      [("Team", "5"), ("Status", "built and working"), ("My part", "CNC, assembly, wiring, debugging")])}
<div class="cover"><img src="../img/wheel_built.jpg" alt="The finished force-feedback wheel on the lab bench: motor, belt, shaft, electronics and rim"></div>
<section class="p-body">
<h2>What it is</h2>
<p>Without force feedback, you can't feel when the car loses grip. Ours reads the steering angle, the game works out the forces, and a motor pushes them back into your hands.</p>
{embed("wheel.html", "wheel_poster.jpg", "3D model of the force-feedback wheel", "This is our SolidWorks assembly. Turn it, take it apart, or press Turn the wheel to see the belt drive move. The rim is adapted from <a href='https://www.thingiverse.com/thing:4058270' target='_blank' rel='noopener'>Formula B1 by bremme</a> (CC BY-NC-SA), and this model is shared under the same license.")}

<h2>What we built</h2>
<ul>
  <li><b>Drive:</b> a 24 V brushed DC motor turns the steering shaft through a 4:1 belt, so a small motor gives a stronger push without the notchy feel of gears.</li>
  <li><b>Sensing:</b> an AS5600 magnetic encoder reads the angle of the wheel over 900&deg; of steering.</li>
  <li><b>Control:</b> an Arduino Leonardo runs open-source force-feedback firmware and shows up on the PC as a USB wheel. A BTS7960 board drives the motor.</li>
  <li><b>Rim:</b> a CNC-cut plate with printed grips. A second Arduino inside it reads the buttons and sends them down three wires.</li>
</ul>

<h2>What went wrong</h2>
<p>Every failure was wiring. The one that taught us the most: the encoder died after its ground wire broke while the 5 V stayed on, and the wheel was left with a huge dead zone. We replaced the encoder and added strain relief. A pedal cable also snapped because it was too thin, and the wiring in the rim didn't fit until we daisy-chained the grounds. Next time I would check every connector and ground before the motor gets power.</p>

<h2>What we haven't measured</h2>
<p>We felt the force feedback in the game, but we haven't measured the torque at the rim or the delay from game to hands. Those are the next two tests.</p>

<h2>What I did</h2>
<p>I generated the G-code in Fusion 360 and machined the wheel plate on the CNC, then assembled, wired and debugged the whole thing with the team.</p>
</section>
""")

# ------------------------------------------------------------------ turbine
page("turbine", "MENG 4555 Applied Vibration: a model wind turbine tower with a tuned absorber that cuts its sway by 68% at the 6.35 Hz operating speed.", f"""
{hero("MENG 4555 Applied Vibration &middot; Fall 2026", TITLES["turbine"],
      "A turbine tower sways hard when its rotor turns close to the tower's own frequency. We built a small one, measured it, and added a steel ruler with a 10 g mass that takes out most of the sway at that speed.",
      [("Team", "4"), ("Tools", "Python, Arduino, CAD, 3D printing"), ("My part", "testing and tuning"), ("Status", "built and tested")])}
<section class="p-body">
<div class="figs vids">
  <figure><video controls muted loop playsinline preload="metadata"><source src="../img/tower_without.mp4#t=5" type="video/mp4"></video><figcaption>Without the absorber, at about 6.35 Hz.</figcaption></figure>
  <figure><video controls muted loop playsinline preload="none" poster="../img/tower_with.jpg"><source src="../img/tower_with.mp4" type="video/mp4"></video><figcaption>With the absorber, at the same speed.</figcaption></figure>
</div>

<h2>What it is</h2>
<p>The tower is a plastic pipe in a 3D-printed base, with a printed nacelle and rotor on top. A stepper motor turns the rotor, and a 2 g screw on it makes it unbalanced on purpose, so it shakes the tower. An accelerometer at the top measures the sway.</p>
<p>The absorber is a second, smaller spring and mass: a steel ruler clamped to the nacelle with a 10 g mass on it. When it swings against the tower, it pulls the tower back.</p>

<h2>What I did</h2>
<p>I ran the tests with the team and tuned the absorber. We drove the tower at its resonance, moved the mass along the ruler, and ran it again. After 15 set-ups we settled on 10 g at 19 cm. I also edited the report and put the slides together.</p>
<p>I used Claude for the Arduino code, the test scripts and the model fit, and we checked its results against our measurements.</p>

<h2>Results</h2>
{kpis(("&minus;68%", "sway at 6.35 Hz, 1.09 &rarr; 0.35 g; our target was 50%"), ("6.44 Hz", "resonance from our fitted model, against 6.40 Hz measured"), ("15", "absorber set-ups tested"))}
{fig("tower_response.jpg", "Sway of the tower against rotor speed. Gray: without the absorber. Blue: with 10 g at 19 cm. The dotted line is the 6.35 Hz operating speed.")}
<p>It is not better at every speed. The absorber moves the tower's resonance up to 7.07 Hz, and the new peak is higher than the old one (1.50 g against 1.11 g). So it works at the speed we designed for, but above about 6.7 Hz the tower sways more with the absorber than without it.</p>

<h2>Why it moved the peak</h2>
<p>A well-tuned absorber splits the peak into two smaller ones. Ours was tuned too low: our fit puts it near 3.5 Hz, and this tower needs about 5.9 Hz. So the tower only felt a stiffer spring, and its peak moved up. The lower peak is still there, at 3 to 4 Hz, but it is too small to stand out. The clamp that holds the ruler was also not stiff enough, which lowers the absorber's frequency further.</p>
<p>We also found that the tower's frequency drops as it swings more. A model with a normal spring puts the resonance at 6.54 Hz. We gave it a spring that softens with the swing, fitted it to all the runs together, and got 6.44 Hz.</p>

<h2>What is next</h2>
<p>A ruler tuned near 5.9 Hz with more damping and a stiffer clamp. That is the design that should lower the peak as well.</p>
</section>
""")

# ------------------------------------------------------------------ launcher
page("launcher", "MENG 4779 Electromechanical Systems: a 3D-printed counter-rotating tennis ball launcher with PLC control.", f"""
{hero("MENG 4779 Electromechanical Systems &middot; Spring 2026", TITLES["launcher"],
      "A tennis ball launcher we designed, printed, wired and programmed: two wheels spinning in opposite directions fire the ball, and a PLC runs it.",
      [("Role", "Project Coordinator"), ("Team", "5"), ("Tools", "SolidWorks, RSLogix")])}
<div class="cover"><img src="../img/launcher.jpg" alt="The printed launcher with its electronics"></div>
<section class="p-body">
<h2>What it is</h2>
<p>The group project for MENG 4779 Electromechanical Systems: build a working machine that combines mechanics, motors and PLC control. Our group of five built a tennis ball launcher.</p>

<h2>What we built</h2>
<p>Two wheels spin in opposite directions and grip the ball between them, so it leaves at about the wheels' surface speed. The parts were designed in SolidWorks and 3D printed.</p>
<p>It is controlled by PLC ladder logic, written and verified in RSLogix:</p>
<ul>
  <li>start and stop,</li>
  <li>a timed auto-shutdown,</li>
  <li>a counter for the balls fired.</li>
</ul>

<h2>What I did</h2>
<p>I was the project coordinator, did the CAD of the launcher, and wrote the PLC ladder logic.</p>
</section>
""")

# ------------------------------------------------------------------ villa
page("villa", "MENG 3446 Project Management: the full project plan for restoring an abandoned villa, its garden and a new pool.", f"""
{hero("MENG 3446 Project Management &middot; Fall 2025", TITLES["villa"],
      "A full project plan for restoring an abandoned villa: the scope, schedule, cost, risks and quality for a 300 m&sup2; house, a 2,000 m&sup2; garden and a new pool.",
      [("Role", "Schedule, cost and resources"), ("Team", "5"), ("Tools", "MS Project, Excel")])}
<section class="p-body">
<h2>What it is</h2>
<p>The group project for MENG 3446 Project Management: plan a real job from start to finish. Our group of five planned the restoration of an abandoned single-story villa: renovate the 300 m&sup2; house, redo the 2,000 m&sup2; garden and build a 30 m&sup3; pool, within 9 million EGP and without injuries.</p>
{kpis(("8.29M", "EGP baseline budget, under the 9M cap"), ("58", "days in the baseline schedule, weekends included"), ("16", "risks scored, each with a response"), ("4", "work packages: finishing, landscape, electrical, pool"))}

<h2>What we built</h2>
<p>The plan covers the whole project: the work breakdown, the schedule, the cost and resource plans, a risk register, a quality plan, and the procurement, communication and stakeholder plans.</p>
{fig("villa_wbs.jpg", "The work breakdown structure: the job split into four work packages and their tasks.")}
<p>The 16 risks were scored by likelihood and impact and each got a response: 5 eliminated, 3 reduced, 4 passed on (for example to suppliers), and 4 accepted with a contingency.</p>

<h2>What I did</h2>
<p>I built the schedule, the cost plan and the resource plans: every task with its duration and predecessors in MS Project, then how many of each trade we need each day and how much is spent each day.</p>
{fig("villa_gantt.jpg", "The schedule by work package. Behind it are 58 single tasks, each with its own duration, cost and crew.")}
{fig("villa_res.jpg", "How many workers of each trade the plan needs each day. General workers peak at 18.")}
{fig("villa_cost.jpg", "How much is spent each day. The biggest item is the furniture, EGP 2.5M near the end.")}
</section>
""")

# ------------------------------------------------------------------ economics
page("gym", "ENGR 3222 Engineering Economy: three ways to fit out a gym, compared over 10 years with an Excel financial model.", f"""
{hero("ENGR 3222 Engineering Economy &middot; Spring 2024", TITLES["gym"],
      "Three ways to fit out the same rented gym space, compared over 10 years. I built the Excel financial model behind it.",
      [("Role", "Financial model"), ("Team", "3"), ("Tools", "Excel")])}
<section class="p-body">
<h2>What it is</h2>
<p>The group project for ENGR 3222 Engineering Economy: take a real investment decision and work it through with the course's methods. We picked opening a gym. The rent, equipment and price figures came from listings, Egyptian sports suppliers and an interview with a gym owner.</p>
<p>All three options rent the same space and pay the same for the interior. What changes is how the gym is equipped and run:</p>
<ul>
  <li><b>Free weights</b> (EGP 1.75M): the cheapest to set up, but it needs more staff.</li>
  <li><b>A mid-range machine gym</b> (EGP 2.39M).</li>
  <li><b>A full machine gym with private coaching</b> (EGP 3.03M): the most expensive, with the most income per year.</li>
</ul>
<p>The full gym, for example, costs EGP 3.03M up front, brings in about 1.40M a year for 10 years, and gets 0.51M back when the equipment is sold.</p>

<h2>Does each option pay off?</h2>
<p>We needed at least a 23% return a year (the MARR) and checked each option six ways: present, annual and future worth, rate of return, discounted payback and benefit/cost ratio. All three pass every test.</p>
<div class="table-wrap"><table>
  <thead><tr><th>Option</th><th class="num">Investment (EGP)</th><th class="num">Present worth (EGP)</th><th class="num">Return</th><th class="num">Discounted payback (years)</th><th class="num">B/C</th></tr></thead>
  <tbody>
    <tr><td>Free weights</td><td class="num">1.75M</td><td class="num">1.05M</td><td class="num">40.4%</td><td class="num">3.9</td><td class="num">1.07</td></tr>
    <tr><td>Mid-range machines</td><td class="num">2.39M</td><td class="num">1.75M</td><td class="num">44.1%</td><td class="num">3.5</td><td class="num">1.14</td></tr>
    <tr><td>Full machines + coaching</td><td class="num">3.03M</td><td class="num">2.36M</td><td class="num">45.4%</td><td class="num">3.3</td><td class="num">1.23</td></tr>
  </tbody>
</table></div>
{fig("gym_payback.jpg", "The running total for each option, with later money counted as worth less. Each line crosses zero in its payback year.")}

<h2>Is the extra money worth it?</h2>
<p>All three pass, so the next question is whether each step up in cost is worth it. Going from free weights to mid-range machines costs EGP 640,000 more and earns 54% a year on it. Going from mid-range to the full gym costs another 640,000 and earns 50%. Both beat 23%, so the full machine gym wins.</p>
<div class="table-wrap"><table>
  <thead><tr><th>Step up</th><th class="num">Extra cost (EGP)</th><th class="num">Extra income a year (EGP)</th><th class="num">Return on the extra</th></tr></thead>
  <tbody>
    <tr><td>Free weights to mid-range</td><td class="num">640,000</td><td class="num">350,061</td><td class="num">54.1%</td></tr>
    <tr><td>Mid-range to full gym</td><td class="num">640,000</td><td class="num">324,269</td><td class="num">50.0%</td></tr>
  </tbody>
</table></div>

<h2>What could change the answer</h2>
<p>We moved every input from &minus;100% to +100% and watched the present worth of the full gym. Membership fees dominate. Reading the chart, if membership income came in about 20% below plan, the gym would no longer earn its 23%. Rent and staff come next. The full gym and the mid-range gym are also close (45% against 44%), so the choice rests mostly on filling the memberships.</p>
{fig("gym_sensitivity.jpg", "What happens to the full gym if one input is 20% above or below our plan. Values are read from our report&rsquo;s sensitivity chart.")}

<h2>What I did</h2>
<p>I built the Excel financial model: every revenue and cost line, year by year, for each option, and from it the present, annual and future worth, the rate of return, payback, benefit/cost, the incremental analysis and the sensitivity chart.</p>
</section>
""")

page("oil", "ECON 4051 midterm paper: why oil wealth held back the Gulf's labor market while Norway diversified. Policy, not oil.", f"""
{hero("ECON 4051 &middot; Spring 2026 &middot; midterm paper", TITLES["oil"],
      "Norway produces about as much oil per person as Saudi Arabia and the UAE, yet it built a diversified economy. My argument: the Gulf's problem is policy, not oil.",
      [("Type", "Solo paper"), ("Region", "The Gulf (GCC) and Norway"), ("Topic", "Youth jobs and oil wealth")])}
<section class="p-body">
<h2>The question</h2>
<p>Oil money let the Gulf states build fast, but their private sectors stayed small and youth unemployment is rising. The usual explanation is that oil itself is a curse. If that were true, Norway should have the same problem, and it doesn't.</p>
{fig("econ_oil.jpg", "Oil production per person, 2024: Norway sits between the UAE and Saudi Arabia. Source: Our World in Data (CC BY).")}

<h2>Two theories, and where they fall short</h2>
<ul>
  <li><b>Dutch disease:</b> an oil boom raises the currency and wages, so other exports stop being competitive. But the theory assumes a fixed supply of workers, and the Gulf imports labor as it needs it, which keeps private wages down.</li>
  <li><b>The rentier state:</b> a government that lives on oil rents, not taxes, buys loyalty with well-paid public jobs and subsidies. But that is a choice, not something oil forces: the same money could go into a sovereign wealth fund instead.</li>
</ul>

<h2>What Norway did differently</h2>
<p>Norway put its oil revenue into the world's largest sovereign wealth fund and kept it out of the job market. Some of the returns go into the state budget, which pays for things like pensions and social security. Wages stay grounded, and private jobs stay attractive. The Gulf passes its oil wealth on through public jobs, so young nationals wait for a government post instead of joining the private sector. With populations still growing fast, that model can't keep up.</p>

<h2>What I propose</h2>
<ul>
  <li><b>Invest in high-tech industry</b> that is run for profit and hires on merit: it pays enough to compete with public jobs, and small national populations don't need labor-intensive industry.</li>
  <li><b>Fix technical education</b> first, since the Gulf spends less on education than the global average: scholarships, labs and modern campuses.</li>
  <li><b>Slow public hiring gradually</b> rather than cutting jobs, and move the savings into entrepreneurship programs and venture capital for young graduates.</li>
</ul>
</section>
""")

page("subsidies", "ECON 4051 final paper: blanket subsidies or targeted cash transfers in the Middle East, and a mixed, gradual reform path for Egypt.", f"""
{hero("ECON 4051 &middot; Spring 2026 &middot; final paper", TITLES["subsidies"],
      "Targeted cash transfers aren't always better than blanket subsidies. It depends on the country, and I argue that Egypt needs both.",
      [("Type", "Solo paper"), ("Region", "Middle East and North Africa"), ("Case", "Egypt")])}
<section class="p-body">
<h2>The question</h2>
<p>With high inflation and weak job markets, governments across the Middle East spend heavily on keeping households afloat. The traditional tool is a blanket subsidy on food and energy; the newer one is a cash transfer to households that qualify. The common view is that cash transfers are simply better. I argue it depends on the country.</p>

<h2>Blanket subsidies: simple, but leaky</h2>
<p>A subsidy needs no way of identifying who is poor, so it works in countries with weak administration and widespread poverty. Some goods even target themselves: Egypt's baladi bread is eaten mostly by poorer families, so most of that subsidy reaches them.</p>
<p>Energy is the opposite. Richer households have bigger homes, more appliances and more cars, so they use more fuel and electricity and collect most of the subsidy. And a lower price makes everyone use more, which the government also pays for.</p>
{fig("econ_subsidy_quantity.jpg", "A subsidy shifts supply to the right: the price falls from P to P&prime; and P&Prime;, and consumption rises from Q to Q&prime; and Q&Prime;.")}
{fig("econ_subsidy_burden.jpg", "What it costs: blue is what the government pays on the original consumption; red is the extra it pays because the subsidy made people consume more. Green and pink are what consumers pay.")}

<h2>Cash transfers: better targeted, if the targeting works</h2>
<p>Egypt's Takaful and Karama program picks households with a proxy means test: a regression model on assets, housing and household data, since many incomes are informal and hard to measure.</p>
{kpis(("8.4%", "more consumption in households that receive it"), ("67%", "of beneficiaries in the poorest two-fifths of households"), ("60%", "the program's own target, which it beat"))}
<p>It is not all positive: paying families to send children to school can lower learning when schools have no room for the extra pupils, and in high inflation the transfers lose value fast unless they are raised often.</p>

<h2>What I recommend for Egypt</h2>
<p>Keep both, and make each more efficient, gradually:</p>
<ul>
  <li><b>Fuel:</b> cut diesel subsidies first (mostly used by transport and business), and cut gasoline alongside incentives for electric cars.</li>
  <li><b>Electricity:</b> reduce subsidies step by step while supporting rooftop solar, so demand on the grid falls.</li>
  <li><b>Cash transfers:</b> better household data, and payments linked to a price index of what poor households actually buy.</li>
  <li><b>Long term:</b> link some transfers to vocational training, technical education or girls' schooling.</li>
</ul>
</section>
""")

# ------------------------------------------------------------------ CAD
def gallery(pics):
    return '<div class="figs">' + "".join(fig(s, c) for s, c in pics) + "</div>"


page("cad", "Personal Fusion 360 projects: a Formula 1 car, a V10 hybrid engine and a GE90 jet engine.", f"""
{hero("Personal projects &middot; Fusion 360 &middot; 2024&ndash;2025", TITLES["cad"],
      "I wanted to learn CAD, so I taught myself Fusion 360 by modeling an F1 car. Then I made an engine for it, and then a jet engine.",
      [("Hours", "50+ on the car alone"), ("Tool", "Fusion 360")])}
<section class="p-body">
<h2 id="f1">Formula 1 car</h2>
<p class="tile-meta">January&ndash;May 2024</p>
<p><b>Why:</b> I wanted to learn CAD properly, and an F1 car was the obvious thing to learn it on, since it is what I enjoy most.</p>
<p><b>What is modeled:</b> the whole car, from scratch, over 20 versions and 50+ hours: diffusers, Venturi tunnels, multi-element wings and suspension.</p>
{gallery([("f1car_side2.jpg", "Side"), ("f1car_front.jpg", "Front"), ("f1car_top.jpg", "Top"), ("f1car_nose.jpg", "Nose and cockpit")])}

<h2 id="v10">F1 V10 hybrid engine</h2>
<p class="tile-meta">July&ndash;November 2024</p>
<p><b>Why:</b> I was disappointed by the 2026 engine rules, so I drew the engine I would have liked instead, as a concept.</p>
<p><b>What is modeled:</b> a naturally aspirated V10 with an MGU-K hybrid motor, over 1,000 components, aimed at about 20,000 RPM and about 950 hp. Joints in Fusion 360 simulate the engine's motion.</p>
{gallery([("v10_car.jpg", "The engine in the car"), ("v10_block.jpg", "Pistons and gears"), ("v10_mguk.jpg", "MGU-K motor"), ("v10_front.jpg", "Front")])}

<h2 id="ge90">GE90 jet engine</h2>
<p class="tile-meta">December 2024&ndash;January 2025</p>
<p><b>Why:</b> I've always liked planes, and the GE90 is a really cool engine.</p>
<p><b>What is modeled:</b> one of the Boeing 777's engines, from fan to nozzle, with the multi-stage compressor and turbine and the combustor.</p>
{gallery([("ge90_section.jpg", "Section"), ("ge90_nacelle.jpg", "Nacelle and fan"), ("ge90_core.jpg", "Core"), ("ge90_cutaway.jpg", "Cutaway")])}
</section>
""")

print("built", ", ".join(ORDER))
