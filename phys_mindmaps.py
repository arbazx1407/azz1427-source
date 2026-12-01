# -*- coding: utf-8 -*-
"""Azz1427 — Physics mind maps (NCERT Ch 2-8, HY 2026-27 syllabus).

Rendered as a neon "circuit trace" tree, matching the Orbital Command HUD theme
(deliberately different from the Bio/Chem card-grid mind maps).

MINDMAPS[n] = {"sub": one-line summary, "branches": [(heading, "leaf|leaf|leaf"), ...]}
"""

MINDMAPS = {
2: {"sub": "Measurement, SI units, dimensions, errors and significant figures",
    "branches": [
    ("SI base quantities (7)",
     "Length — metre (m)|Mass — kilogram (kg)|Time — second (s)|Electric current — ampere (A)|"
     "Thermodynamic temperature — kelvin (K)|Amount of substance — mole (mol)|Luminous intensity — candela (cd)|"
     "Supplementary: plane angle — radian, solid angle — steradian"),
    ("Common derived units",
     "Force — newton = kg m s\u207b\u00b2|Work / energy — joule = N m|Power — watt = J/s|Pressure — pascal = N/m\u00b2|"
     "Momentum & impulse — kg m/s = N s|Frequency — hertz = s\u207b\u00b9|1 J = 10\u2077 erg|1 N = 10\u2075 dyne"),
    ("Dimensional formulae to memorise",
     "[F] = MLT\u207b\u00b2|[W] = [K] = [U] = ML\u00b2T\u207b\u00b2|[P] = ML\u00b2T\u207b\u00b3|[p] = [stress] = [Y] = ML\u207b\u00b9T\u207b\u00b2|"
     "[G] = M\u207b\u00b9L\u00b3T\u207b\u00b2|[g] = LT\u207b\u00b2|[\u03b7] = ML\u207b\u00b9T\u207b\u00b9|[\u03c3] = MT\u207b\u00b2|[h] = [L] = ML\u00b2T\u207b\u00b9|"
     "Dimensionless: strain, angle, \u03bc, refractive index, relative density"),
    ("Principle of homogeneity",
     "Only quantities with the same dimensions can be added or compared|Every term of a correct equation has the same dimensions|"
     "Arguments of trig, log and exponential functions must be dimensionless|Used to check a relation and to derive one|"
     "Cannot give dimensionless constants (\u03c0, 2)|Cannot resolve a term that is a sum of two different powers"),
    ("Errors in measurement",
     "Absolute error |a_true \u2212 a\u1d62||Mean absolute error \u0394a_mean = \u03a3|\u0394a\u1d62|/n|Relative error = \u0394a_mean / a_mean|"
     "Percentage error = relative error \u00d7 100|Final result written as a_mean \u00b1 \u0394a_mean"),
    ("Combination of errors",
     "Sum or difference: \u0394Z = \u0394A + \u0394B|Product or quotient: \u0394Z/Z = \u0394A/A + \u0394B/B|"
     "Powers Z = A\u1d56B\u1db3: \u0394Z/Z = p\u00b7\u0394A/A + q\u00b7\u0394B/B|Fractional errors always add"),
    ("Significant figures",
     "All non-zero digits are significant|Zeros between non-zero digits are significant|Leading zeros are never significant|"
     "Trailing zeros count only if a decimal point is present|Scientific notation removes the ambiguity|"
     "Number of significant figures shows the precision, not the magnitude"),
    ("Arithmetic with significant figures",
     "Addition / subtraction \u2192 keep the least number of decimal places|Multiplication / division \u2192 keep the least number of "
     "significant figures|Rounding: digit > 5 round up, < 5 round down, = 5 round to the even digit"),
    ("Measuring instruments",
     "Vernier calipers: LC = 1 MSD \u2212 1 VSD = 1 MSD / number of vernier divisions|Screw gauge: LC = pitch / number of head divisions|"
     "Reading = main scale + (vernier or head division \u00d7 LC)|Zero error must be subtracted with its sign|"
     "Smaller least count \u2192 more precise"),
    ("Scales of length, mass and time",
     "Astronomical unit 1.5 \u00d7 10\u00b9\u00b9 m|Light year 9.46 \u00d7 10\u00b9\u2075 m|Parsec 3.08 \u00d7 10\u00b9\u2076 m = 3.26 ly|"
     "\u00c5ngstr\u00f6m 10\u207b\u00b9\u2070 m|Fermi 10\u207b\u00b9\u2075 m|Parallax method d = b/\u03b8 (b = baseline, \u03b8 in radians)"),
    ]},

3: {"sub": "Kinematics in one dimension — graphs, the equations of motion, relative velocity",
    "branches": [
    ("Rest, motion and frames",
     "Position needs a frame of reference (axes + clock)|Rest and motion are relative|One-, two- and three-dimensional motion|"
     "Straight-line motion = one dimension"),
    ("Path length vs displacement",
     "Path length — scalar, total distance travelled, never decreases|Displacement — vector, shortest line from start to finish|"
     "|displacement| \u2264 path length, equal only for one-way straight motion|On a closed path displacement = 0 but path length \u2260 0"),
    ("Speed vs velocity",
     "Average speed = total path / total time|Average velocity = \u0394x / \u0394t|Average speed \u2265 |average velocity| always|"
     "Instantaneous velocity v = dx/dt|Instantaneous speed = |instantaneous velocity|"),
    ("Acceleration",
     "a = dv/dt = d\u00b2x/dt\u00b2|Uniform acceleration \u2192 straight v\u2013t graph|Retardation = acceleration opposite to velocity|"
     "Average acceleration = \u0394v/\u0394t|Can be positive, negative or zero"),
    ("The three equations of motion",
     "v = u + at|x = ut + \u00bdat\u00b2|v\u00b2 = u\u00b2 + 2ax|Distance in the n\u1d57\u02b0 second x\u2099 = u + (a/2)(2n \u2212 1)|"
     "Valid only for uniform acceleration in a straight line"),
    ("Reading graphs",
     "Slope of x\u2013t = velocity|Slope of v\u2013t = acceleration|Area under v\u2013t = displacement (signed)|"
     "Area under a\u2013t = change in velocity|Straight x\u2013t line = uniform velocity, horizontal = at rest|"
     "Parabolic x\u2013t = uniform acceleration|An x\u2013t curve can never loop back on itself"),
    ("Free fall & vertical motion",
     "From rest: u = 0, a = g = 9.8 m/s\u00b2|t = \u221a(2h/g), v = \u221a(2gh)|Distances in successive seconds 1 : 3 : 5 : 7|"
     "Upward motion: a = \u2212g, v = 0 at the top, time of ascent = time of descent|Body thrown up returns with the same speed"),
    ("Relative velocity",
     "v_AB = v_A \u2212 v_B|Same direction \u2192 subtract, opposite \u2192 add|Two bodies moving toward each other close at v\u2081 + v\u2082|"
     "Rain\u2013man: hold the umbrella at tan\u03b8 = v_man / v_rain|Relative acceleration is zero when both have the same a "
     "\u2192 relative motion is uniform"),
    ("Stopping distance",
     "Reaction distance = speed \u00d7 reaction time|Braking distance = v\u00b2 / 2a|Total stopping distance = the sum|"
     "Braking distance \u221d v\u00b2, so doubling the speed quadruples it"),
    ("Handy results",
     "Two bodies dropped from the same height reach the ground together (mass independent)|Thrown up and dropped from a tower: "
     "they meet when the sum of their distances = the separation|Average velocity for two equal time intervals = (v\u2081+v\u2082)/2|"
     "Average speed for two equal distances = 2v\u2081v\u2082/(v\u2081+v\u2082)"),
    ]},

4: {"sub": "Vectors, projectile motion, relative velocity in a plane and uniform circular motion",
    "branches": [
    ("Scalars and vectors",
     "Vectors: displacement, velocity, acceleration, force, momentum, torque, angular momentum|"
     "Scalars: distance, speed, mass, work, energy, power, temperature|Equal vectors: same magnitude and same direction|"
     "Negative of a vector: same magnitude, opposite direction"),
    ("Types of vectors",
     "Unit vector \u00c2 = A/|A||Null (zero) vector — zero magnitude, direction undefined|Parallel and antiparallel vectors|"
     "Coplanar vectors|Position vector r = x\u00ee + y\u0135 + z\u0062"),
    ("Resolution of a vector",
     "A = A\u2093\u00ee + A\u1d65\u0135 + A\u1dbb\u0062|A\u2093 = A cos\u03b8, A\u1d65 = A sin\u03b8|A = \u221a(A\u2093\u00b2 + A\u1d65\u00b2)|"
     "tan\u03b8 = A\u1d65/A\u2093|Direction cosines: cos\u00b2\u03b1 + cos\u00b2\u03b2 + cos\u00b2\u03b3 = 1|Components are projections, not vectors by themselves"),
    ("Addition of vectors",
     "Triangle law and parallelogram law|Polygon law — closing side in the opposite sense|Subtraction: A \u2212 B = A + (\u2212B)|"
     "Commutative and associative|Resultant lies between |A \u2212 B| and A + B"),
    ("Resultant magnitude & direction",
     "R = \u221a(A\u00b2 + B\u00b2 + 2AB cos\u03b8)|tan\u03b1 = B sin\u03b8 / (A + B cos\u03b8)|\u03b8 = 0\u00b0 \u2192 R = A + B|"
     "\u03b8 = 90\u00b0 \u2192 R = \u221a(A\u00b2+B\u00b2)|\u03b8 = 180\u00b0 \u2192 R = |A \u2212 B||Equal forces at 120\u00b0 give a resultant equal to either"),
    ("Scalar and vector products",
     "Dot product A\u00b7B = AB cos\u03b8 — scalar, commutative, zero when perpendicular|Cross product A\u00d7B = AB sin\u03b8 n\u0302 — vector, "
     "anticommutive, zero when parallel|A\u00b7A = A\u00b2, A\u00d7A = 0|\u00ee\u00d7\u0135 = \u0062, \u0135\u00d7\u0062 = \u00ee, \u0062\u00d7\u00ee = \u0135|"
     "Area of a triangle = \u00bd|A\u00d7B|, of a parallelogram = |A\u00d7B|"),
    ("Vector inequalities",
     "|A + B| \u2264 |A| + |B|, equal when parallel and in the same sense||A + B| \u2265 ||A| \u2212 |B||, equal when antiparallel|"
     "|A + B| = |A \u2212 B| \u21d4 the vectors are perpendicular"),
    ("Projectile motion",
     "Horizontal: a\u2093 = 0, x = (u cos\u03b8)t|Vertical: a\u1d65 = \u2212g, y = (u sin\u03b8)t \u2212 \u00bdgt\u00b2|"
     "Path y = x tan\u03b8 \u2212 gx\u00b2/(2u\u00b2cos\u00b2\u03b8) — a parabola|Time of flight T = 2u sin\u03b8/g|Height H = u\u00b2sin\u00b2\u03b8/2g|"
     "Range R = u\u00b2sin2\u03b8/g|Independent horizontal and vertical motions"),
    ("Projectile special cases",
     "R maximum = u\u00b2/g at \u03b8 = 45\u00b0|At 45\u00b0, H = R/4 and the velocity at the top is u/\u221a2|"
     "Complementary angles (30\u00b0, 60\u00b0) give the same range|tan\u03b8\u2080 = 4H/R|\u03b8 for H = R is 76\u00b0|"
     "Horizontal projection from a height: T = \u221a(2h/g), R = u\u221a(2h/g)"),
    ("Relative velocity in a plane",
     "River\u2013boat: crossing time = width/v_boat, drift = v_river \u00d7 t|For the shortest path aim upstream at sin\u03b8 = v_river/v_boat|"
     "Resultant speed = \u221a(v_boat\u00b2 + v_river\u00b2)|Rain\u2013umbrella: tan\u03b8 = v_man/v_rain"),
    ("Uniform circular motion",
     "v = \u03c9r, T = 2\u03c0/\u03c9 = 2\u03c0r/v, \u03bd = 1/T|Centripetal acceleration a = v\u00b2/r = \u03c9\u00b2r = 4\u03c0\u00b2r/T\u00b2, always toward the centre|"
     "Speed constant but velocity changes, so it is accelerated motion|Work done by the centripetal force = 0|"
     "v = \u03c9 \u00d7 r|Non-uniform: tangential a\u209c = dv/dt, net a = \u221a(a\u1d04\u00b2 + a\u209c\u00b2)"),
    ]},

5: {"sub": "Newton's laws, momentum, impulse, friction, equilibrium and circular dynamics",
    "branches": [
    ("First law — inertia",
     "A body keeps its state of rest or uniform straight-line motion unless an external unbalanced force acts|"
     "Inertia of rest, of motion and of direction|Mass is the measure of inertia|Defines force and inertial frames|"
     "Examples: jerk of a bus, dust beaten out of a carpet, a person falling forward out of a moving bus"),
    ("Second law — F = ma",
     "F = dp/dt, the rate of change of momentum|For constant mass F = ma|1 N = 1 kg m s\u207b\u00b2|"
     "Gives both magnitude and direction of acceleration|Zero net force \u2192 zero acceleration (first law is contained in it)|"
     "Applications: drawing the hands back while catching, cushions, a loaded trolley, a bullet making a clean hole"),
    ("Third law",
     "F\u2081\u2082 = \u2212F\u2082\u2081 — equal, opposite, simultaneous|Always acts on two different bodies, so the pair never cancels|"
     "Walking, swimming, recoil of a gun, rocket propulsion, a book on a table|Holds for contact and for field forces"),
    ("Linear momentum & impulse",
     "p = mv, a vector along v|Impulse J = F\u0394t = \u0394p (same dimensions as momentum)|Large force for a short time = an impulsive force|"
     "Conservation: with no external force the total momentum of a system is constant|Recoil V = \u2212mv/M|Rocket: thrust = v\u1d63 \u00d7 dm/dt"),
    ("Equilibrium of concurrent forces",
     "\u03a3F = 0 \u2192 \u03a3F\u2093 = 0 and \u03a3F\u1d65 = 0|For complete equilibrium also \u03a3\u03c4 = 0|The force polygon closes on itself|"
     "Lami's theorem: F\u2081/sin\u03b1 = F\u2082/sin\u03b2 = F\u2083/sin\u03b3 for three coplanar concurrent forces in equilibrium"),
    ("Friction — static",
     "Static friction is self-adjusting: 0 \u2264 f\u209b \u2264 f_L|Limiting friction f_L = \u03bc\u209b N|Independent of the apparent area of contact|"
     "Depends on the nature and state (polish, lubrication) of the surfaces|Angle of friction tan\u03c6 = \u03bc\u209b|"
     "Angle of repose \u03b8 = tan\u207b\u00b9\u03bc\u209b"),
    ("Friction — kinetic & rolling",
     "f_k = \u03bc_k N with \u03bc_k < \u03bc\u209b|Almost independent of the speed of sliding|Rolling friction < sliding friction|"
     "Friction is a necessary evil: needed for walking, braking, gripping, writing, belts and clutches|"
     "Reduced by lubricants, ball bearings, polishing, streamlining|On an incline a = g(sin\u03b8 \u2212 \u03bc cos\u03b8)"),
    ("Circular motion of vehicles",
     "Level road: v_max = \u221a(\u03bc r g) — friction supplies the centripetal force|Banked road, no friction needed: v = \u221a(r g tan\u03b8)|"
     "Banked road with friction: v_max = \u221a[r g(\u03bc + tan\u03b8)/(1 \u2212 \u03bc tan\u03b8)]|Vertical loop, topmost point: v_min = \u221a(g r)|"
     "Death-well: mg \u2264 \u03bc N"),
    ("Apparent weight in a lift",
     "At rest or uniform speed: N = mg|Accelerating upward: N = m(g + a) — heavier|Accelerating downward: N = m(g \u2212 a) — lighter|"
     "Free fall (a = g): N = 0 — weightless|a > g downward: the body presses the ceiling"),
    ("Connected bodies & pulleys",
     "String massless and inextensible \u2192 same tension and same acceleration|Smooth pulley \u2192 tension unchanged|"
     "Atwood machine: a = (m\u2081 \u2212 m\u2082)g/(m\u2081 + m\u2082), T = 2m\u2081m\u2082g/(m\u2081 + m\u2082)|Blocks in contact: the contact force is found by "
     "isolating one block"),
    ("How to solve a problem",
     "1 — draw the free-body diagram of each body|2 — choose axes (along and perpendicular to the motion or the plane)|"
     "3 — write \u03a3F = ma for every body|4 — add the constraint relations|5 — solve the simultaneous equations|"
     "Check the limiting cases (m \u2192 0, \u03b8 \u2192 0 or 90\u00b0, \u03bc \u2192 0)"),
    ]},

6: {"sub": "Work, the work–energy theorem, potential energy, conservation of energy, power and collisions",
    "branches": [
    ("Work",
     "W = F\u00b7s = F s cos\u03b8 — a scalar, unit joule|Positive when 0\u00b0 \u2264 \u03b8 < 90\u00b0|Negative when 90\u00b0 < \u03b8 \u2264 180\u00b0|"
     "Zero when \u03b8 = 90\u00b0 or there is no displacement|Variable force: W = \u222bF dx = area under the F\u2013x graph|"
     "Work depends on the frame of reference"),
    ("Kinetic energy",
     "K = \u00bdmv\u00b2 = p\u00b2/2m|Always positive, a scalar|For the same momentum the lighter body has more K|"
     "Doubling v makes K four times and p two times"),
    ("Work–energy theorem",
     "W_net = K\u2091 \u2212 K\u1d62 = \u0394K|Proof from v\u00b2 = u\u00b2 + 2as or from W = \u222bm v dv|Holds for variable forces too|"
     "Use it whenever time is not asked for|The work of the net force, not of any single force"),
    ("Potential energy",
     "Defined only for conservative forces|Gravity U = mgh (near the surface), spring U = \u00bdkx\u00b2|"
     "F = \u2212dU/dx — the force points toward decreasing U|Only differences of U matter; the zero level is a choice"),
    ("Conservative vs non-conservative",
     "Conservative: work is path independent, zero on a closed loop, U can be defined (gravity, spring, electrostatic)|"
     "Non-conservative: work depends on the path, energy is dissipated as heat and sound (friction, drag, viscosity)|"
     "\u222bF\u00b7dl = 0 for a conservative force"),
    ("Conservation of mechanical energy",
     "E = K + U stays constant if only conservative forces act|Free fall: mgh \u21cc \u00bdmv\u00b2, E = mgH at every height|"
     "Pendulum: K maximum at the mean position, U maximum at the extremes|Incline: mgh = \u00bdmv\u00b2 (smooth)|"
     "With friction, the loss equals the work done against friction"),
    ("Power",
     "P = dW/dt = F\u00b7v — unit watt|Average power = W/t|1 kWh = 3.6 \u00d7 10\u2076 J|Efficiency \u03b7 = output/input|"
     "Pump and lift problems: output = mgh/t, input = output/\u03b7|Wind energy: P = \u00bd\u03b7\u03c1Av\u00b3"),
    ("Collisions",
     "Momentum is always conserved if no external force acts|Elastic: kinetic energy also conserved, e = 1|"
     "Inelastic: only momentum, e < 1|Perfectly inelastic: the bodies stick, e = 0, maximum loss of K|"
     "Loss of K = \u00bd[m\u2081m\u2082/(m\u2081+m\u2082)](u\u2081 \u2212 u\u2082)\u00b2|Relative velocity of approach = relative velocity of separation (elastic)"),
    ("One-dimensional elastic collision",
     "v\u2081 = [(m\u2081 \u2212 m\u2082)u\u2081 + 2m\u2082u\u2082]/(m\u2081 + m\u2082)|v\u2082 = [(m\u2082 \u2212 m\u2081)u\u2082 + 2m\u2081u\u2081]/(m\u2081 + m\u2082)|Equal masses exchange velocities|"
     "Heavy on light at rest: light leaves with 2u|Light on heavy at rest: light rebounds with u|"
     "In two dimensions the same laws apply componentwise; equal masses scattering elastically separate at 90\u00b0"),
    ("Equilibrium from U(x)",
     "F = \u2212dU/dx, so F = 0 where U is stationary|d\u00b2U/dx\u00b2 > 0 \u2192 stable|d\u00b2U/dx\u00b2 < 0 \u2192 unstable|"
     "d\u00b2U/dx\u00b2 = 0 \u2192 neutral|Turning points occur where U = E (K = 0)|The body stays in the region where U \u2264 E"),
    ("Vertical circle",
     "Lowest point v = \u221a(5gl), T = 6mg|Horizontal position v = \u221a(3gl), T = 3mg|Topmost point v = \u221a(gl), T = 0|"
     "The string goes slack if the speed at the top is less than \u221a(gl)|Energy is conserved throughout; the tension does no work"),
    ]},

7: {"sub": "Centre of mass, torque, angular momentum, moment of inertia and rolling motion",
    "branches": [
    ("Centre of mass",
     "r_CM = \u03a3m\u1d62r\u1d62 / \u03a3m\u1d62|Two particles: at m\u2082d/(m\u2081+m\u2082) from m\u2081|For a uniform symmetric body it is at the geometric centre|"
     "It may lie outside the material (ring, hollow sphere, boomerang, L-shaped lamina)|A negative-mass trick handles holes and cut-outs"),
    ("Motion of the centre of mass",
     "V_CM = \u03a3m\u1d62v\u1d62/M and P_total = M V_CM|F_ext = M A_CM|Internal forces cannot move the centre of mass|"
     "An exploding shell: the centre of mass follows the same parabola|A child running inside a moving trolley does not change V_CM"),
    ("Vector product and torque",
     "\u03c4 = r \u00d7 F = rF sin\u03b8, unit N m|Direction by the right-hand rule|Torque is maximum when r \u22a5 F|"
     "A couple (equal, opposite, parallel forces) gives pure rotation, \u03c4 = F \u00d7 perpendicular arm|"
     "\u03c4 = dL/dt — the rotational form of Newton's second law"),
    ("Angular momentum",
     "L = r \u00d7 p = rp sin\u03b8, unit kg m\u00b2/s = J s|For a rigid body about a fixed axis L = I\u03c9|Conserved when the external torque is zero|"
     "Examples: a skater folding the arms, a child on a turntable, planets at perihelion and aphelion, a spinning top"),
    ("Moment of inertia",
     "I = \u03a3m\u1d62r\u1d62\u00b2 = Mk\u00b2|k = radius of gyration = \u221a(I/M)|The rotational analogue of mass|"
     "Depends on the total mass, its distribution and the position of the axis, not on \u03c9|"
     "Additive: I of a system = \u03a3I of the parts"),
    ("Standard moments of inertia",
     "Ring about its axis MR\u00b2, about a diameter \u00bdMR\u00b2|Disc about its axis \u00bdMR\u00b2, about a diameter \u00bcMR\u00b2|"
     "Solid sphere about a diameter \u2156MR\u00b2, hollow sphere \u2154MR\u00b2|Rod about the perpendicular bisector ML\u00b2/12, about an end ML\u00b2/3|"
     "Solid cylinder about its axis \u00bdMR\u00b2, hollow cylinder MR\u00b2"),
    ("Theorems of moment of inertia",
     "Perpendicular axes (plane lamina only): I_z = I_x + I_y|Parallel axes: I = I_CM + Md\u00b2|"
     "Ring about a tangent in its own plane \u215cMR\u00b2|Disc about a tangent in its plane \u2158MR\u00b2|Solid sphere about a tangent \u2152MR\u00b2"),
    ("Rotational kinematics",
     "\u03c9 = d\u03b8/dt, \u03b1 = d\u03c9/dt|\u03c9 = \u03c9\u2080 + \u03b1t|\u03b8 = \u03c9\u2080t + \u00bd\u03b1t\u00b2|\u03c9\u00b2 = \u03c9\u2080\u00b2 + 2\u03b1\u03b8|"
     "v = r\u03c9, tangential a\u209c = r\u03b1, centripetal a\u1d04 = r\u03c9\u00b2|Same \u03c9 for every particle of a rigid body"),
    ("Rotational dynamics and energy",
     "\u03c4 = I\u03b1|K_rot = \u00bdI\u03c9\u00b2 = L\u00b2/2I|Work W = \u03c4\u03b8|Power P = \u03c4\u03c9|L = I\u03c9, so if \u03c4_ext = 0 then I\u2081\u03c9\u2081 = I\u2082\u03c9\u2082|"
     "When I decreases, \u03c9 increases and the rotational kinetic energy increases (muscular work supplies it)"),
    ("Rolling motion",
     "No slipping \u2192 v_CM = R\u03c9|K = \u00bdMv\u00b2 + \u00bdI\u03c9\u00b2 = \u00bdMv\u00b2(1 + k\u00b2/R\u00b2)|Contact point is instantaneously at rest|"
     "Down an incline: v = \u221a[2gh/(1 + k\u00b2/R\u00b2)] and a = g sin\u03b8/(1 + k\u00b2/R\u00b2)|Smaller k\u00b2/R\u00b2 \u2192 reaches the bottom first|"
     "Friction is needed to start rolling but does no work"),
    ("Equilibrium of a rigid body",
     "Translational: \u03a3F = 0|Rotational: \u03a3\u03c4 = 0 about any point|Principle of moments: clockwise moments = anticlockwise moments|"
     "Ladder against a smooth wall: friction at the ground supplies the horizontal force|"
     "Centre of gravity is the point where the whole weight can be assumed to act"),
    ]},

8: {"sub": "Universal gravitation, g and its variation, potential, satellites and Kepler's laws",
    "branches": [
    ("Universal law of gravitation",
     "F = GMm/r\u00b2 — attractive, central, along the line joining the centres|G = 6.67 \u00d7 10\u207b\u00b9\u00b9 N m\u00b2 kg\u207b\u00b2, [G] = M\u207b\u00b9L\u00b3T\u207b\u00b2|"
     "G is universal and constant; g varies from place to place|Superposition: forces add as vectors|"
     "Shell theorem: outside a uniform shell it acts as a point mass at the centre; inside, the force is zero"),
    ("Acceleration due to gravity",
     "g = GM/R\u00b2 = 9.8 m/s\u00b2 at the surface|With height g\u2032 = g(1 \u2212 2h/R), so g/4 at h = R and 0 at infinity|"
     "With depth g\u2032 = g(1 \u2212 d/R), zero at the centre|With latitude: g is smaller at the equator (larger R and the centrifugal term)|"
     "g is maximum at the surface, slightly more at the poles|Independent of the mass of the body"),
    ("Gravitational field and potential",
     "Field intensity E = F/m = GM/r\u00b2, directed toward the centre, unit N/kg|Potential V = W/m = \u2212GM/r, unit J/kg, zero at infinity|"
     "U = mV and F = mE|E = \u2212dV/dr|Work done in moving a mass W = \u2212GMm(1/r\u2081 \u2212 1/r\u2082)"),
    ("Gravitational potential energy",
     "U = \u2212GMm/r (zero at infinity)|Negative sign means the system is bound|Energy to free a body at distance r = +GMm/r|"
     "Near the surface \u0394U = mgh is the approximation of this"),
    ("Escape velocity",
     "v\u2091 = \u221a(2GM/R) = \u221a(2gR)|On the earth 11.2 km/s, on the moon 2.3 km/s|Independent of the mass of the body and of the "
     "direction of projection|v\u2091 = \u221a2 \u00d7 v_orbital near the surface|A low escape velocity is why the moon has no atmosphere|"
     "If v < v\u2091 the body returns; r_max = R/(1 \u2212 v\u00b2/2gR)"),
    ("Orbital velocity and period",
     "v\u2080 = \u221a(GM/r) = \u221a(gR\u00b2/r)|Near the surface v\u2080 = \u221a(gR) = 7.9 km/s|T = 2\u03c0\u221a(r\u00b3/GM) = (2\u03c0/v\u2080)r|"
     "Minimum possible period 84.6 min (r = R)|Total energy of an orbiting satellite E = \u2212GMm/2r = \u2212K = U/2|"
     "Larger orbit \u2192 smaller speed, longer period, less negative total energy"),
    ("Artificial satellites",
     "Geostationary (parking) satellite: T = 24 h, in the equatorial plane, west to east, h \u2248 35,800 km, v \u2248 3.1 km/s|"
     "It appears fixed in the sky — used for communication and weather|Polar satellites: low orbit, pass over the poles, "
     "cover the whole earth|Height from the period: h = (GMT\u00b2/4\u03c0\u00b2)^{\u2153} \u2212 R|Binding energy = GMm/2r"),
    ("Kepler's laws",
     "1 — Law of orbits: elliptical paths with the sun at one focus|2 — Law of areas: dA/dt = L/2m = constant, a consequence of "
     "conservation of angular momentum|3 — Law of periods: T\u00b2 \u221d a\u00b3, i.e. T\u00b2 = (4\u03c0\u00b2/GM)a\u00b3|"
     "Used to find the mass of the sun and the distances of planets"),
    ("Weightlessness",
     "In orbit the satellite and everything inside it are in free fall with the same acceleration|"
     "The normal reaction becomes zero and that reaction is what we feel as weight|"
     "Gravity is still present (about 0.22 g at 35,800 km) — it is what keeps the orbit|"
     "The same feeling occurs in a freely falling lift"),
    ("Numerical relations to remember",
     "M = 4\u03c0\u00b2r\u00b3/GT\u00b2 (mass of the central body)|\u03c1_earth = 3g/4\u03c0GR \u2248 5500 kg/m\u00b3|"
     "g at height h vs depth d: for the same distance the decrease with height is twice that with depth|"
     "v\u2091\u00b2 = 2v\u2080\u00b2|T\u00b2 \u221d r\u00b3 and v\u2080\u00b2 \u221d 1/r"),
    ]},


9: {"sub": "Elastic behaviour of solids: stress, strain, moduli and elastic energy",
    "branches": [
    ("Stress & strain basics",
     "Stress = F/A, unit Pa (N/m\u00b2)|Strain = \u0394dimension/original \u2014 dimensionless|Types: longitudinal, volumetric, shearing|Tensile vs compressive stress"),
    ("Hooke's law",
     "stress \u221d strain within elastic limit|\u03c3 = Y\u03b5|Fails beyond proportional limit|Modulus = property of material, not shape"),
    ("Elastic moduli (3)",
     "Young's Y = longitudinal stress/strain|Bulk B = \u2212\u0394p/(\u0394V/V); compressibility = 1/B|Shear G = tangential stress/shear strain|Relation: Y = 9BG/(3B + G)"),
    ("Stress-strain curve",
     "Proportional limit P \u2192 elastic limit / yield Y|Plastic region \u2192 ultimate strength U \u2192 fracture F|Ductile: long plastic zone (Cu, Al)|Brittle: breaks right after yield (glass)"),
    ("Elastic potential energy",
     "U = \u00bdF\u0394L = \u00bdkx\u00b2 (spring)|Energy density u = \u00bd \u00d7 stress \u00d7 strain|Area under straight part of curve|Compressed solid: PE of atoms increases"),
    ("Steel vs others",
     "Steel more elastic than quartz, copper, rubber|Springs & beams made of steel|Elastomers: large strain, no Hooke region|Aorta behaves like an elastomer"),
    ("Design applications",
     "I-shaped girders: depth\u00b3 beats width, saves material|Depression \u03b4 = FL\u00b3/(4bd\u00b3Y)|Crane cable thickness from safe stress|Mountain height limited by rock's elastic limit"),
    ("Numericals to master",
     "\u0394L = FL/(AY)|Y from stress/strain|B from \u0394p and \u0394V/V|Energy density \u00bdY\u03b5\u00b2"),
    ],
    },
10: {"sub": "Fluids at rest and in motion: pressure, buoyancy, Bernoulli, viscosity, surface tension",
    "branches": [
    ("Pressure & Pascal",
     "P = F/A; 1 atm = 1.013 \u00d7 10\u2075 Pa = 76 cm Hg|P = P\u2080 + \u03c1gh (hydrostatic)|Pascal: enclosed pressure transmitted equally|Hydraulic lift: F\u2082 = F\u2081(A\u2082/A\u2081)"),
    ("Buoyancy & flotation",
     "Upthrust = weight of displaced fluid (Archimedes)|Apparent weight = W \u2212 \u03c1\u2097Vg|Float: \u03c1/\u03c3 = V\u1d62\u2099/V|Ice floats; 4\u00b0C water densest"),
    ("Streamline vs turbulent",
     "Streamline: smooth layers, no crossing|Turbulent: eddies above critical speed|Reynolds Re = \u03c1vd/\u03b7|Re < 1000 laminar, > 2000-4000 turbulent"),
    ("Continuity & Bernoulli",
     "A\u2081v\u2081 = A\u2082v\u2082 (mass conservation)|P + \u03c1gh + \u00bd\u03c1v\u00b2 = constant (energy)|Fast flow \u21d2 low pressure|Lift, sprayer, venturi, storm roofs"),
    ("Viscosity",
     "F = \u03b7A(dv/dz); unit Pa s (poise = 0.1)|Liquids: T\u2191 \u21d2 \u03b7\u2193; gases: T\u2191 \u21d2 \u03b7\u2191|Stokes drag F = 6\u03c0\u03b7rv|Terminal v\u209c = 2r\u00b2(\u03c1\u2212\u03c3)g/9\u03b7"),
    ("Surface tension",
     "S = force/length = energy/area (N/m)|Drop: \u0394P = 2S/R; bubble: 4S/R|T\u2191 \u21d2 S\u2193; zero at critical temperature|Drops & bubbles spherical = minimum area"),
    ("Capillarity & contact angle",
     "h = 2S cos\u03b8/(r\u03c1g)|Water-glass: \u03b8 acute (rise)|Mercury-glass: \u03b8 obtuse (fall)|Wicks, soil water, ink in pen nib"),
    ("Everyday fluids",
     "Raindrop: terminal velocity|River fast in narrow gorge|Two ships attract when close|Hot soup spreads (low S)"),
    ],
    },
11: {"sub": "Heat, temperature, expansion, calorimetry and heat transfer",
    "branches": [
    ("Temperature & scales",
     "C/5 = (F\u221232)/9 = (K\u2212273.15)/5|Absolute zero = \u2212273.15\u00b0C|Triple point of water = 273.16 K|Zeroth law: thermal equilibrium"),
    ("Thermal expansion",
     "\u03b1, \u03b2 = 2\u03b1, \u03b3 = 3\u03b1|\u0394L = L\u03b1\u0394T; gaps in rails & bridges|Apparent vs real expansion of liquids|Anomalous water: densest at 4\u00b0C"),
    ("Specific heat & calorimetry",
     "Q = mc\u0394T; c(water) = 4186 J/kg K|1 cal = 4.186 J|Heat lost = heat gained|Water as coolant / hot-water bags"),
    ("Latent heat & change of state",
     "Q = mL at constant temperature|L\u1da0(ice) = 3.36 \u00d7 10\u2075 J/kg; L\u1e65(steam) = 22.6 \u00d7 10\u2075|Melting/boiling plateaus on T-t graph|Boiling point \u2191 with pressure (cooker)"),
    ("Conduction",
     "H = KA(T\u2081\u2212T\u2082)/L; K in W/m K|Metals high, air & wool low|Series/parallel slabs|Ice in wool / igloo warm"),
    ("Convection & radiation",
     "Convection: fluid motion (sea breeze)|Radiation: no medium, speed of light|Black body: perfect absorber + emitter|Kirchhoff: good absorber = good emitter"),
    ("Black-body laws",
     "Stefan: E = e\u03c3T\u2074, \u03c3 = 5.67 \u00d7 10\u207b\u2078|Wien: \u03bb\u2098T = 2.898 \u00d7 10\u207b\u00b3 m K|Sun's surface T from \u03bb\u2098|Greenhouse effect: CO\u2082 traps IR"),
    ("Newton's law of cooling",
     "dQ/dt \u221d (T \u2212 T\u209b) for small excess|Mean-temperature shortcut for numerals|Valid \u2264 ~40 K excess|60\u219240 in 7 min \u21d2 next 7 min = 28\u00b0C"),
    ],
    },
}


def _esc(s):
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def render(n, title, sub=None, accent="c1"):
    """EduRev-style horizontal tree: black hub pill on the left, a grey spine,
    colour-coded branch boxes wired by elbow connectors to white leaf boxes."""
    d = MINDMAPS.get(n)
    if not d:
        return ""
    branches = d["branches"]
    pts = sum(len([x for x in b.split("|") if x.strip()]) for _h, b in branches)
    out = ['<section class="edmap rv" id="mm">']
    out.append('<div class="edhead">'
               '<span class="edbadge">Mind map \u00b7 Chapter %d</span>'
               '<h2 class="edtitle">%s</h2>'
               '<span class="edstat">%d branches<br><b>%d</b> points</span>'
               '<p class="edsub">%s</p></div>'
               % (n - 1, _esc(title), len(branches), pts, _esc(sub or d["sub"])))
    out.append('<div class="edscroll"><div class="edtree">'
               '<div class="edhubcol"><span class="edhub">%s</span>'
               '<span class="edhubline"></span><span class="edspine"></span></div>'
               '<ol class="edbrs">' % _esc(title))
    for i, (head, body) in enumerate(branches):
        leaves = "".join('<li>%s</li>' % _esc(x.strip()) for x in body.split("|") if x.strip())
        out.append('<li class="edbr k%d"><span class="el1"></span>'
                   '<span class="ednode">%s</span><span class="el2"></span>'
                   '<ul class="edleaves">%s</ul></li>' % (i % 5, _esc(head), leaves))
    out.append('</ol></div></div>')
    out.append('<p class="edfoot">Read this map once before you touch the questions \u2014 every formula and '
               'fact the chapter needs is on it. Scroll sideways on a phone.</p>')
    out.append('</section>')
    return "".join(out)
