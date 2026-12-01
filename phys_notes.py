# -*- coding: utf-8 -*-
"""Curated revision notes, rewritten from the UDAY 2027 class slides into a
topic-ordered study sheet (nothing copied slide-by-slide). English only.
Key = internal NCERT chapter number."""

NOTES = {
3: [
 dict(t="Rest, motion and the frame of reference",
      b="<p>Nothing in this universe is absolutely at rest &mdash; rest and motion are always "
        "judged <i>relative to an observer</i>. That observer sits inside a <b>frame of reference</b>: "
        "a coordinate system plus a clock. The fixed point you measure positions from is the "
        "<b>reference point (origin)</b>.</p>"
        "<ul><li><b>Point object:</b> a body whose size is negligible compared with the distance it "
        "travels (a train between two stations, a car on a long highway). A tumbling beaker or a "
        "spinning cricket ball is <i>not</i> a point object.</li>"
        "<li>Same body can be at rest for one observer and in motion for another &mdash; motion is a "
        "combined property of object <i>and</i> observer.</li></ul>"),
 dict(t="Distance and displacement",
      b="<p><b>Distance</b> is the total path actually covered; <b>displacement</b> is the shortest "
        "straight line from the starting point to the finishing point, with a direction. "
        "Distance is a scalar (never negative); displacement is a vector (positive, negative or zero).</p>"
        "<ul><li>Both share the SI unit metre (m).</li>"
        "<li>|displacement| = distance <b>only</b> when the motion is along a straight line without "
        "turning back.</li>"
        "<li>Round trip &rarr; displacement zero but distance is not.</li></ul>"
        "<p class=\"nform\">Example worth remembering: farmer on a square field of side 10 m, one round "
        "in 40 s. After 2 min 20 s (= 140 s = 3&frac12; rounds) he stands at the opposite corner, so "
        "displacement = diagonal = 10&radic;2 &asymp; 14.1 m.</p>"),
 dict(t="Speed and velocity &mdash; average to instantaneous",
      b="<p><b>Average speed</b> = total distance &divide; total time (scalar). "
        "<b>Average velocity</b> = net displacement &divide; total time (vector). "
        "They are equal only when the path is straight and one-directional.</p>"
        "<ul><li>Zero displacement &rarr; average velocity zero even though you moved.</li>"
        "<li><b>Instantaneous</b> value = the average taken over a shrinking time interval "
        "(&Delta;t &rarr; 0); that is what a speedometer shows.</li>"
        "<li>Half the distance at v&#8321; and half at v&#8322;: average speed is the "
        "<i>harmonic mean</i> 2v&#8321;v&#8322;/(v&#8321;+v&#8322;) &mdash; not the simple mean.</li>"
        "<li>Equal <i>times</i> at two speeds: average speed is the simple mean (v&#8321;+v&#8322;)/2.</li>"
        "<li>Rest pauses count in total time: 400 m in 5 s + rest 5 s + 600 m in 15 s gives "
        "1000 m &divide; 25 s = 40 m/s.</li></ul>"),
 dict(t="Acceleration and its direction",
      b="<p>Acceleration = rate of change of velocity, a = &Delta;v/&Delta;t, unit m/s&sup2;. "
        "It is a vector, and its sign alone does not tell you speeding up or slowing down &mdash; "
        "compare its direction with velocity:</p>"
        "<ul><li>a and v same direction &rarr; speed increasing.</li>"
        "<li>a and v opposite &rarr; speed decreasing (deceleration).</li>"
        "<li>v = 0 at an instant does not mean a = 0 (a ball at the top of its flight still has a = g).</li>"
        "<li>Uniform acceleration: equal changes of velocity in equal times &mdash; only then do the "
        "three equations of motion apply.</li></ul>"),
 dict(t="The three equations of uniformly accelerated motion",
      b="<p>For constant a, starting with velocity u:</p>"
        "<p class=\"nform\">v = u + at &nbsp;&middot;&nbsp; s = ut + &frac12;at&sup2; "
        "&nbsp;&middot;&nbsp; v&sup2; = u&sup2; + 2as</p>"
        "<p>Distance in the n<sup>th</sup> second: <b>s&#8345; = u + (a/2)(2n &minus; 1)</b>. "
        "Starting from rest, distances in successive equal time intervals run 1 : 3 : 5 : 7 &hellip; "
        "(so a body covering S&#8321;, S&#8322;, S&#8323; in the 1st, 2nd, 3rd five-second blocks obeys "
        "S&#8322; = 3S&#8321; and S&#8323; = 5S&#8321;). Derivations come three ways &mdash; calculus, "
        "graphical (area under v&ndash;t), and algebraic elimination &mdash; keep the graphical one "
        "ready for the board exam.</p>"),
 dict(t="Motion under gravity (free fall)",
      b="<p>Near the earth, every freely falling body has a = g = 9.8 m/s&sup2; downward, whatever its "
        "mass. Fix one sign convention (say up positive, then a = &minus;g) and stick to it for the "
        "whole numerical.</p>"
        "<ul><li>Dropped from rest: u = 0, so v = gt, h = &frac12;gt&sup2;, v&sup2; = 2gh.</li>"
        "<li>Thrown up with u: highest point H = u&sup2;/2g, time up = u/g, total time of flight "
        "T = 2u/g; speed on return to the start = u (symmetry).</li>"
        "<li>At the highest point v = 0 but a = g &mdash; classic trap.</li>"
        "<li>Two bodies, one dropped and one thrown, or thrown from a tower: write both position "
        "equations and set them equal to find the meeting time.</li></ul>"),
 dict(t="Reading motion graphs",
      b="<p>Two rules unlock every graph question: <b>slope of x&ndash;t gives velocity</b>, "
        "<b>slope of v&ndash;t gives acceleration</b>, and <b>area under v&ndash;t gives displacement</b>.</p>"
        "<ul><li>x&ndash;t horizontal line = rest; straight slanted line = uniform velocity; "
        "parabola = uniform acceleration.</li>"
        "<li>v&ndash;t horizontal line = uniform velocity (area = rectangle); slanted straight line = "
        "uniform acceleration (area = trapezium); curved line = non-uniform acceleration.</li>"
        "<li>Compare two travellers (the two children / the woman walking to office): steeper x&ndash;t "
        "slope = faster walker; earlier start = graph leaving the axis first; equal arrival = same "
        "end-time; crossings = overtaking.</li>"
        "<li>Negative slope on v&ndash;t means deceleration, and area below the time axis means the "
        "body moved backwards.</li></ul>"),
 dict(t="Relative velocity in one dimension",
      b="<p>Velocity of A as seen by B: <b>v&#8320;&#8336; = v&#8320; &minus; v&#8336;</b> (same straight "
        "line, mind the signs). Same direction &rarr; subtract; opposite &rarr; add. Use it for "
        "overtaking trains, cars closing a gap, and a boat or swimmer against a stream. On an x&ndash;t "
        "graph the relative velocity is simply the difference of the two slopes.</p>"),
],
8: [
 dict(t="Gravitation vs gravity and Newton's universal law",
      b="<p><b>Gravitation</b> is the attraction between any two masses anywhere in the universe; "
        "<b>gravity</b> is its special case where one of the bodies is the earth. Newton's law ties "
        "them together:</p>"
        "<p class=\"nform\">F = GMm/r&sup2; &nbsp;&middot;&nbsp; G = 6.67&times;10&#8315;&#185;&#185; "
        "N m&sup2; kg&#8315;&sup2; &nbsp;&middot;&nbsp; vector form: F&#8407;&#8321;&#8322; = "
        "&minus;GMm r&#770;/r&sup2;</p>"
        "<ul><li>Force is mutual (third-law pair), central (along the line), and independent of the "
        "medium between the bodies.</li>"
        "<li>Superposition: add the pull of every mass as vectors &mdash; triangle/square corner "
        "problems live here.</li>"
        "<li>Shell theorem: outside a uniform sphere it acts like a point mass at the centre; inside "
        "a uniform shell the field is zero.</li></ul>"),
 dict(t="Acceleration due to gravity and weight",
      b="<p>At the earth's surface every free body falls with g = GM/R&sup2; &asymp; 9.8 m/s&sup2; "
        "&mdash; independent of its mass (Galileo's leaning-tower point). <b>Weight</b> W = mg is the "
        "gravitational pull on the body; mass never changes, weight does.</p>"
        "<ul><li>g is a vector pointing to the centre; at the earth's centre g = 0.</li>"
        "<li>Weightlessness in a freely falling lift or orbiting satellite is N = 0, not g = 0.</li>"
        "<li>Apparent weight in a lift: N = m(g &plusmn; a) &mdash; same formula as the NLM "
        "chapter.</li></ul>"),
 dict(t="How g varies: height, depth and latitude",
      b="<p>g is not a constant number &mdash; it fades above the surface and inside the earth:</p>"
        "<p class=\"nform\">height (h &ll; R): g&#8242; = g(1 &minus; 2h/R) &nbsp;&middot;&nbsp; "
        "exact: gR&sup2;/(R+h)&sup2; &nbsp;&middot;&nbsp; depth: g&#8242; = g(1 &minus; d/R)</p>"
        "<ul><li>Equal small changes: g drops twice as fast with height as with depth (2h vs d "
        "coefficients).</li>"
        "<li>Earth's spin makes g smallest at the equator, largest at the poles (oblate shape adds "
        "to it).</li>"
        "<li>Board numerical: percentage change in weight at height h or depth d &mdash; plug into "
        "the linear forms.</li></ul>"),
 dict(t="Gravitational field and potential",
      b="<p>The <b>field intensity</b> at a point is the force on unit mass placed there, "
        "E = GM/r&sup2; (N/kg). The <b>potential</b> V is the work needed to bring unit mass from "
        "infinity, V = &minus;GM/r (J/kg) &mdash; negative because gravity only attracts.</p>"
        "<p class=\"nform\">E = &minus;dV/dr &nbsp;&middot;&nbsp; U = mV = &minus;GMm/r</p>"
        "<ul><li>Inside a uniform shell: E = 0 but V = constant (&minus;GM/R), not zero.</li>"
        "<li>Potential energy near the surface: &Delta;U = mgh is the small-height approximation of "
        "&minus;GMm/r.</li>"
        "<li>Field lines point inward; equipotential surfaces are spheres perpendicular to "
        "them.</li></ul>"),
 dict(t="Escape velocity",
      b="<p>The minimum speed that lets a body leave the earth forever (kinetic energy just cancels "
        "the negative potential energy):</p>"
        "<p class=\"nform\">v&#8320; = &radic;(2GM/R) = &radic;(2gR) &asymp; 11.2 km/s</p>"
        "<ul><li>Independent of the body's mass and launch direction &mdash; a stone and a rocket "
        "need the same speed.</li>"
        "<li>Launch slower and it returns (or orbits); the moon's low escape velocity is why it "
        "could not hold an atmosphere.</li>"
        "<li>Relation to orbital speed near the surface: v&#8320; = &radic;2 &times; v&#8348;.</li>"
        "</ul>"),
 dict(t="Satellites: orbital speed, period and the geostationary ring",
      b="<p>Gravity supplies the centripetal force, so a satellite at radius r must move at:</p>"
        "<p class=\"nform\">v&#8348; = &radic;(GM/r) &nbsp;&middot;&nbsp; T = 2&pi;&radic;(r&sup3;/GM) "
        "&nbsp;&middot;&nbsp; near surface v&#8348; &asymp; 7.9 km/s (&asymp; 84 min period)</p>"
        "<ul><li>Higher orbit &rarr; slower satellite, longer year (T&sup2; &prop; r&sup3; is "
        "Kepler's third law in disguise).</li>"
        "<li>Geostationary: T = 24 h &rArr; r &asymp; 42,200 km (&asymp; 35,800 km up), equatorial "
        "plane, same direction as earth's spin &mdash; TV and weather satellites.</li>"
        "<li>Polar orbits sweep the whole globe as earth turns below &mdash; spy and mapping "
        "satellites.</li></ul>"),
 dict(t="Energy of an orbiting satellite",
      b="<p>In a circular orbit the kinetic and potential energies lock together:</p>"
        "<p class=\"nform\">K = GMm/2r &nbsp;&middot;&nbsp; U = &minus;GMm/r &nbsp;&middot;&nbsp; "
        "E = K + U = &minus;GMm/2r</p>"
        "<ul><li>Total energy is <b>negative</b> &mdash; the satellite is bound; E &rarr; 0 means it "
        "escapes.</li>"
        "<li>Raising an orbit needs energy input: &Delta;E = GMm/2 (1/r&#8321; &minus; 1/r&#8322;); "
        "atmospheric drag shrinks orbits and speeds the satellite up while bleeding total "
        "energy.</li>"
        "<li>Virial pattern: K = &minus;E and U = 2E &mdash; memorise the trio.</li></ul>"),
 dict(t="Kepler's three laws",
      b="<p><b>1. Orbits are ellipses</b> with the sun at one focus (circles are the special case). "
        "<b>2. Equal areas in equal times</b> &mdash; the planet sweeps faster when nearer; this is "
        "conservation of angular momentum. <b>3. T&sup2; &prop; a&sup3;</b> for every body around the "
        "same centre.</p>"
        "<p class=\"nform\">T&sup2; = (4&pi;&sup2;/GM) a&sup3; &nbsp;&middot;&nbsp; "
        "T&#8321;&sup2;/T&#8322;&sup2; = a&#8321;&sup3;/a&#8322;&sup3;</p>"
        "<ul><li>Derive the third law by setting gravity = centripetal force for a circular orbit "
        "&mdash; two lines, often asked.</li>"
        "<li>Use it to compare moons and planets without knowing G or M.</li>"
        "<li>Second law &rArr; r&sup2;&omega; = constant &rArr; speed maximum at perihelion.</li>"
        "</ul>"),
],
9: [
 dict(t="Elasticity, plasticity and the elastic limit",
      b="<p>Apply a deforming force and every body changes shape a little. <b>Elastic</b> bodies "
        "(steel, glass, quartz, rubber) spring back completely when the force goes; <b>plastic</b> "
        "ones (lead, wax, clay) keep the deformation. Real materials sit in between &mdash; elastic "
        "only up to a point.</p>"
        "<ul><li><b>Elastic limit:</b> the largest stress up to which the body still returns "
        "completely; beyond it, permanent set appears.</li>"
        "<li>Elastic fatigue breaks old bridges and crane ropes; elastic hysteresis is the lag "
        "between stress and strain while loading/unloading.</li>"
        "<li>Steel is <i>more elastic</i> than rubber &mdash; same stress, smaller strain, perfect "
        "return. Exam trap: 'more elastic' does not mean stretchier.</li></ul>"),
 dict(t="Stress and strain \\u2014 the paired quantities",
      b="<p><b>Stress</b> = restoring force per unit area (N/m&sup2;); <b>strain</b> = fractional "
        "change, dimensionless. Three matching pairs:</p>"
        "<ul><li>Longitudinal (tensile/compressive) stress &harr; longitudinal strain &Delta;L/L.</li>"
        "<li>Shear (tangential) stress &harr; shear strain &Delta;x/L (angle &theta; &asymp; "
        "&Delta;x/L).</li>"
        "<li>Hydraulic (volume) stress &harr; volume strain &Delta;V/V.</li></ul>"
        "<p class=\"nform\">stress = F/A &nbsp;&middot;&nbsp; strain = change/original &nbsp;"
        "&middot;&nbsp; strain has no unit</p>"),
 dict(t="Hooke's law and the three moduli",
      b="<p>Within the elastic limit, stress is proportional to strain &mdash; Hooke's law. The "
        "constant of proportionality is the modulus, and each strain type gets its own:</p>"
        "<p class=\"nform\">Y = (F/A)/(&Delta;L/L) &nbsp;&middot;&nbsp; B = &minus;P/(&Delta;V/V) "
        "&nbsp;&middot;&nbsp; G = (F/A)/&theta;</p>"
        "<ul><li>The minus sign in B keeps it positive because volume shrinks under pressure; "
        "compressibility = 1/B (largest for gases).</li>"
        "<li>Liquids and gases have no Y or G &mdash; they have no shape to restore.</li>"
        "<li>Board numbers: copper wire stress 4&times;10&#8311; N/m&sup2;, strain 3.33&times;10&#8315;"
        "&#8308; &mdash; keep units consistent (cm&sup2; &rarr; m&sup2; first!).</li></ul>"),
 dict(t="Poisson's ratio and the Y\\u2013B\\u2013G web",
      b="<p>Stretch a wire and it also gets thinner; <b>Poisson's ratio</b> &sigma; = lateral strain / "
        "longitudinal strain links the two. It also ties the three moduli together:</p>"
        "<p class=\"nform\">Y = 3B(1 &minus; 2&sigma;) = 2G(1 + &sigma;) &nbsp;&rArr;&nbsp; "
        "Y = 9BG/(3B + G)</p>"
        "<ul><li>Given any two of Y, B, G (plus &sigma; where needed), the third follows &mdash; a "
        "standard 2-mark derivation.</li>"
        "<li>&sigma; = 0.5 means volume never changes (perfectly incompressible rubber-like "
        "material).</li></ul>"),
 dict(t="The stress\\u2013strain curve, point by point",
      b="<p>Load a wire slowly and plot: straight line to the <b>proportional limit</b> (Hooke's "
        "region, slope = Y), then <b>elastic limit / yield point Y</b>, then the plastic region with "
        "<b>ultimate strength U</b>, ending at <b>fracture point F</b>.</p>"
        "<ul><li>Ductile materials (copper, aluminium) show a long plastic region; brittle ones "
        "(glass, cast iron) snap just after the elastic limit.</li>"
        "<li>Between Y and U the wire flows &mdash; permanent set; unloading from there leaves a "
        "residual strain.</li>"
        "<li>Area under the curve = energy absorbed per unit volume (toughness).</li></ul>"),
 dict(t="Elastic potential energy of a stretched wire",
      b="<p>Stretching stores the work done against the internal restoring force. Since force grows "
        "linearly with extension, average force = &frac12;F:</p>"
        "<p class=\"nform\">U = &frac12; F &Delta;L = &frac12; &times; stress &times; strain &times; "
        "volume &nbsp;&middot;&nbsp; u = &frac12;Y&epsilon;&sup2; per unit volume</p>"
        "<ul><li>This stored energy is what snaps a broken wire's ends apart &mdash; and powers "
        "springs (U = &frac12;kx&sup2; is the same idea).</li>"
        "<li>Strain energy per volume compares materials fairly &mdash; use it when volumes "
        "differ.</li></ul>"),
 dict(t="Why elasticity matters: bridges, girders, mountains",
      b="<p>A beam of length l, breadth b, depth d sagging under load W sags by "
        "&delta; &prop; Wl&sup3;/(bd&sup3;Y) &mdash; so depth beats breadth (cube power!), which is "
        "why girders are I-shaped and bridges are rated by load and age.</p>"
        "<ul><li>Maximum height of a mountain &asymp; 10 km: beyond it the base shear stress "
        "(&rho;gh) exceeds the rock's elastic limit and the rock flows.</li>"
        "<li>Hollow shafts are stronger per kilogram than solid ones &mdash; material far from the "
        "axis resists twisting better.</li>"
        "<li>Elastic after-effect and fatigue explain why old structures get safety "
        "inspections.</li></ul>"),
 dict(t="Numerical survival kit",
      b="<p>Every solids numerical is three lines: convert units, write the modulus definition, "
        "solve. Checklist:</p>"
        "<ul><li>Area in m&sup2; (1 cm&sup2; = 10&#8315;&#8308; m&sup2;), extension in m.</li>"
        "<li>Series wires: same force, extensions add; parallel: extensions equal, forces add.</li>"
        "<li>Thermal stress in a constrained rod = Y&alpha;&Delta;T &mdash; links this chapter to "
        "Thermal Properties.</li>"
        "<li>Self-weight extension of a hanging rod = &rho;gL&sup2;/(2Y) &mdash; half of the "
        "same-load-at-end value.</li></ul>"),
],
10: [
 dict(t="What is a fluid, and what is pressure",
      b="<p>A <b>fluid</b> is anything that flows &mdash; liquids and gases both &mdash; because it "
        "cannot withstand shearing stress; it simply takes the shape of its vessel. "
        "<b>Pressure</b> is the normal force per unit area, P = F/A, a scalar measured in pascal "
        "(Pa = N/m&sup2;).</p>"
        "<ul><li>Other units worth memorising: 1 atm = 1.013&times;10&#8309; Pa = 76 cm Hg = 760 torr "
        "= 1.013 bar.</li>"
        "<li><b>Pascal's law:</b> pressure applied to an enclosed fluid transmits unchanged to every "
        "point and wall &mdash; hydraulic lift and brakes multiply force because "
        "F&#8322;/F&#8321; = A&#8322;/A&#8321;.</li>"
        "<li>Board numerical pattern: 50 kg girl on a 1 cm-diameter heel &rarr; "
        "P = mg/(&pi;r&sup2;) &asymp; 6.2&times;10&#8310; Pa.</li></ul>"),
 dict(t="Pressure inside a liquid column",
      b="<p>Depth alone decides liquid pressure &mdash; shape and width of the vessel do not matter:</p>"
        "<p class=\"nform\">P = P&#8320; + &rho;gh &nbsp;&middot;&nbsp; gauge pressure = &rho;gh</p>"
        "<ul><li>Barometer: 76 cm of mercury balances one atmosphere; a manometer reads gauge "
        "pressure.</li>"
        "<li>Dam walls are thicker at the bottom because &rho;gh grows with depth.</li>"
        "<li>Two connected vessels settle at the same level whatever their shapes (hydrostatic "
        "paradox).</li></ul>"),
 dict(t="Buoyancy and Archimedes' principle",
      b="<p>A body immersed in a fluid is pushed up by the <b>buoyant force</b>, equal to the weight "
        "of fluid displaced &mdash; that is Archimedes' principle, and it is why things feel lighter "
        "in water.</p>"
        "<p class=\"nform\">F&#8336; = &rho;&#7522;&#8322;&#8345;&#8340; V g &nbsp;&middot;&nbsp; "
        "apparent weight = mg &minus; &rho;Vg</p>"
        "<ul><li>Float if average density &lt; fluid density; sink if more; hover if equal.</li>"
        "<li>Law of floatation: a floating body displaces its own weight &mdash; ice in a glass keeps "
        "the level unchanged when it melts.</li>"
        "<li>Ships, submarines, balloons and hydrometers are all Archimedes machines.</li></ul>"),
 dict(t="Streamline flow and the continuity equation",
      b="<p>In <b>streamline (laminar)</b> flow every particle following a path repeats the path of "
        "the particle before it; streamlines never cross. Mass conservation for an incompressible "
        "fluid gives:</p>"
        "<p class=\"nform\">A&#8321;v&#8321; = A&#8322;v&#8322; &nbsp;&middot;&nbsp; "
        "Reynolds number Re = &rho;vd/&eta; (&lt;1000 laminar, &gt;2000 turbulent)</p>"
        "<ul><li>A river runs fast where it narrows &mdash; same water, smaller area.</li>"
        "<li>Tapping a flowing pipe: squeeze the outlet and the jet speeds up.</li>"
        "<li>Between 1000 and 2000 the flow is unsteady &mdash; the transition region.</li></ul>"),
 dict(t="Bernoulli's principle and its tricks",
      b="<p>For streamline flow of an ideal (inviscid, incompressible) fluid, the sum of pressure, "
        "kinetic and potential energy per unit volume stays constant along a streamline &mdash; it "
        "is simply the work&ndash;energy theorem for fluids:</p>"
        "<p class=\"nform\">P + &frac12;&rho;v&sup2; + &rho;gh = constant &nbsp;&middot;&nbsp; "
        "efflux (Torricelli): v = &radic;(2gh)</p>"
        "<ul><li>Fast air = low pressure: aerofoil lift, venturimeter, Bunsen burner, curve of a "
        "spinning ball.</li>"
        "<li>Storms lift roofs and fast trains pull platform passengers &mdash; pressure difference "
        "across the body.</li>"
        "<li>Derivation ready: pressure work (P&#8321;&minus;P&#8322;)V = &Delta;KE + &Delta;PE per "
        "volume V.</li></ul>"),
 dict(t="Viscosity and Stokes' law",
      b="<p><b>Viscosity</b> is internal fluid friction &mdash; the tangential force between flowing "
        "layers. For a small sphere falling slowly through a viscous fluid, Stokes' law gives the "
        "drag:</p>"
        "<p class=\"nform\">F&#8347; = 6&pi;&eta;rv &nbsp;&middot;&nbsp; terminal velocity "
        "v&#8345; = 2r&sup2;(&rho; &minus; &sigma;)g / 9&eta;</p>"
        "<ul><li>Viscous force grows with relative velocity and contact area; solid friction does "
        "not &mdash; that comparison table is a favourite short question.</li>"
        "<li>At terminal velocity weight = drag + buoyancy, so the sphere falls at constant speed; "
        "raindrops and parachutes live here.</li>"
        "<li>&eta; drops with temperature for liquids (and rises for gases) &mdash; hot oil pours "
        "easily.</li></ul>"),
 dict(t="Surface tension and surface energy",
      b="<p>A liquid surface behaves like a stretched membrane &mdash; <b>surface tension</b> S is the "
        "force per unit length (N/m), equal to surface energy per unit area (J/m&sup2;). Drops are "
        "spherical because a sphere minimises area for a given volume.</p>"
        "<p class=\"nform\">excess pressure: drop = 2S/r &nbsp;&middot;&nbsp; soap bubble = 4S/r "
        "&nbsp;&middot;&nbsp; air cavity in liquid = 2S/r</p>"
        "<ul><li>Two surfaces in a soap film &rarr; double the 2S/r term.</li>"
        "<li>Blowing a bigger bubble from a smaller one: energy = S &times; change in total area "
        "(count both surfaces).</li>"
        "<li>Detergents cut S &mdash; that is how soap water wets cloth and enters fabric "
        "gaps.</li></ul>"),
 dict(t="Angle of contact and capillary rise",
      b="<p>The <b>angle of contact</b> &theta; is measured inside the liquid between the tangent to "
        "the liquid surface and the solid at the point of contact. It depends on the pair of "
        "materials, surface cleanliness, the medium above, and temperature.</p>"
        "<p class=\"nform\">capillary rise: h = 2S cos&theta;/(&rho;gr) &nbsp;&middot;&nbsp; "
        "&theta; &lt; 90&deg; rises (water-glass), &theta; &gt; 90&deg; depresses (mercury-glass)</p>"
        "<ul><li>Concave meniscus &harr; acute angle &harr; adhesion beats cohesion; convex is the "
        "opposite.</li>"
        "<li>Oil climbs lamp wicks, water rises in soil, ink moves in blotting paper &mdash; all "
        "capillarity.</li>"
        "<li>Narrower tube &rarr; higher rise (h &prop; 1/r); in free fall the rise vanishes.</li>"
        "</ul>"),
],
11: [
 dict(t="Heat, internal energy and temperature",
      b="<p><b>Heat</b> is energy in transit &mdash; the part of internal energy that flows from a hot "
        "body to a cold one because of their temperature difference. <b>Internal energy</b> is the "
        "energy of molecular configuration plus random motion stored inside a body; temperature is "
        "the number that decides which way heat will flow.</p>"
        "<ul><li>CGS unit of heat: calorie &mdash; heat needed to raise 1 g of water from 14.5&deg;C "
        "to 15.5&deg;C.</li>"
        "<li>Mechanical equivalent: 1 cal = 4.186 J (Joule's constant) &mdash; heat and work are the "
        "same currency.</li>"
        "<li>Heat flows hot &rarr; cold until temperatures equalise; no temperature difference, no "
        "heat flow, even if internal energies differ hugely.</li></ul>"),
 dict(t="Thermometry and the temperature scales",
      b="<p>Fixed points (ice point, steam point) anchor the scales; conversion is a straight-line "
        "rescaling:</p>"
        "<p class=\"nform\">C/100 = (F &minus; 32)/180 = (K &minus; 273.15)/100</p>"
        "<ul><li>Triple point of water = 273.16 K &mdash; the modern standard fixed point.</li>"
        "<li>A <i>change</i> of 1&deg;C = a change of 1 K = a change of 1.8&deg;F.</li>"
        "<li>Quick checks: 0&deg;C = 32&deg;F = 273.15 K; &minus;40 is where Celsius and Fahrenheit "
        "readings agree.</li></ul>"),
 dict(t="Thermal expansion \\u2014 solids and liquids",
      b="<p>Heating stretches the average molecular spacing, so lengths, areas and volumes all grow:</p>"
        "<p class=\"nform\">&Delta;L = L&alpha;&Delta;T &nbsp;&middot;&nbsp; &Delta;A = A&beta;&Delta;T "
        "&nbsp;&middot;&nbsp; &Delta;V = V&gamma;&Delta;T &nbsp;&middot;&nbsp; &beta; = 2&alpha;, "
        "&gamma; = 3&alpha;</p>"
        "<ul><li>Holes expand too &mdash; a metal ring's gap widens exactly like solid metal would.</li>"
        "<li>Railway gaps, bridge joints, tight lids under hot water &mdash; all &alpha; stories.</li>"
        "<li>Thermal stress in a clamped rod: stress = Y&alpha;&Delta;T.</li>"
        "<li>Liquids: <b>apparent</b> expansion = real expansion minus the vessel's expansion; water "
        "is the rebel &mdash; it contracts from 0 to 4&deg;C (maximum density at 4&deg;C), which is "
        "why lakes freeze top-down and fish survive.</li>"
        "<li>Board favourite: copper (88 cm, &alpha;=1.7&times;10&#8315;&#8309;) and aluminium rods "
        "whose length <i>difference</i> never changes &rArr; L&#8321;&alpha;&#8321; = "
        "L&#8322;&alpha;&#8322; &rArr; aluminium = 68 cm.</li></ul>"),
 dict(t="Specific heat, heat capacity and calorimetry",
      b="<p><b>Specific heat</b> c = heat per unit mass per degree (J kg&#8315;&#185; K&#8315;&#185;); "
        "<b>heat capacity</b> C = mc of the whole body. Water's huge c (4186) is why coastal climates "
        "are mild and radiators use water.</p>"
        "<p class=\"nform\">Q = mc&Delta;T &nbsp;&middot;&nbsp; calorimetry: heat lost = heat gained</p>"
        "<ul><li>Mixture temperature: T = (m&#8321;c&#8321;T&#8321; + m&#8322;c&#8322;T&#8322;)/"
        "(m&#8321;c&#8321; + m&#8322;c&#8322;) when no heat leaks.</li>"
        "<li>Include the calorimeter's own heat capacity when the question mentions it.</li>"
        "<li>On a heating curve, sloped parts give c (steep = small c), flat parts give latent "
        "heat.</li></ul>"),
 dict(t="Change of state and latent heat",
      b="<p>During melting or boiling the temperature stands still &mdash; every joule goes into "
        "rearranging molecules, not speeding them up. <b>Latent heat</b> L is that energy per unit "
        "mass at constant temperature and pressure.</p>"
        "<p class=\"nform\">Q = mL &nbsp;&middot;&nbsp; L&#7522;&#8342;&#8320; (ice) = "
        "3.34&times;10&#8309; J/kg &nbsp;&middot;&nbsp; L&#8347;&#8345;&#8320;&#8341; (steam) = "
        "2.26&times;10&#8310; J/kg</p>"
        "<ul><li>Steam burns worse than boiling water at the same temperature &mdash; it dumps the "
        "latent heat first.</li>"
        "<li>Ice at 0&deg;C cools drinks better than water at 0&deg;C for the same reason.</li>"
        "<li>Evaporation cools because the fastest molecules escape, taking extra energy with "
        "them.</li></ul>"),
 dict(t="Conduction and thermal resistance",
      b="<p>In conduction heat creeps through a body layer by layer without bulk flow of material. "
        "In steady state the heat current is:</p>"
        "<p class=\"nform\">H = KA(T&#8321; &minus; T&#8322;)/l &nbsp;&middot;&nbsp; "
        "R = l/(KA) &nbsp;&middot;&nbsp; series: R = R&#8321;+R&#8322;, same H &nbsp;&middot;&nbsp; "
        "parallel: same &Delta;T, H = H&#8321;+H&#8322;</p>"
        "<ul><li>K is large for metals (free electrons carry), tiny for glass, wood, air &mdash; "
        "hence wool, double glazing, igloos.</li>"
        "<li>Composite slab in series: interface temperature follows from equal H through both "
        "layers.</li>"
        "<li>Two rods with &Delta;L independent of T (the copper&ndash;aluminium pair) is an "
        "expansion idea, not conduction &mdash; don't mix the formula boxes.</li></ul>"),
 dict(t="Convection, radiation and the black body",
      b="<p>Convection moves heat by actual fluid flow (sea breeze, ventilators, mantle currents). "
        "<b>Radiation</b> needs no medium at all &mdash; it is electromagnetic waves, and a "
        "<b>black body</b> absorbs (and therefore emits) everything falling on it.</p>"
        "<p class=\"nform\">Stefan&ndash;Boltzmann: P = &sigma;AeT&#8308;, &sigma; = "
        "5.67&times;10&#8315;&#8312; W m&#8315;&#178; K&#8315;&#8308; &nbsp;&middot;&nbsp; "
        "Wien: &lambda;&#8341; T = 2.898&times;10&#8315;&sup3; m K</p>"
        "<ul><li>Kirchhoff's law: good absorbers are good emitters at the same wavelength &mdash; a "
        "black pot heats fast and cools fast.</li>"
        "<li>Wien explains colours: hotter stars look bluer, a cooling rod glows red &rarr; dull.</li>"
        "<li>Absorptive power a&#8346; = absorbed/incident; for a perfect black body a&#8346; = 1.</li>"
        "</ul>"),
 dict(t="Newton's law of cooling",
      b="<p>The rate of heat loss is proportional to the excess temperature over the surroundings, "
        "provided the excess is small (&lsim; 40 K) and losses are by convection/radiation mix:</p>"
        "<p class=\"nform\">dT/dt = &minus;k(T &minus; T&#8320;) &nbsp;&middot;&nbsp; average form: "
        "(T&#8321;&minus;T&#8322;)/t = k[(T&#8321;+T&#8322;)/2 &minus; T&#8320;]</p>"
        "<ul><li>Cooling curve is exponential &mdash; fast at first, then crawling.</li>"
        "<li>Board pattern: 60&deg;C &rarr; 40&deg;C in 7 min with surroundings at 10&deg;C gives "
        "&asymp; 28&deg;C after the next 7 min (use the average form twice).</li>"
        "<li>Verify experimentally with a lagged calorimeter + thermometer readings at equal "
        "intervals; plot rate vs mean excess &rarr; straight line.</li></ul>"),
],
5: [
 dict(t="Force and the Aristotle trap",
      b="<p>A force is a push or a pull &mdash; SI unit newton (N). It can start, stop, bend or break "
        "motion, and it can change shape and size. Aristotle believed a moving object needs a constant "
        "force to keep moving; that is the <b>fallacy</b> this chapter kills &mdash; a force is needed "
        "only to <i>change</i> motion (or to cancel friction).</p>"
        "<ul><li>No net force &rarr; velocity stays exactly as it was (rest stays rest, motion stays "
        "uniform).</li>"
        "<li>Force is a vector: magnitude, direction and point of application all matter.</li></ul>"),
 dict(t="First law and inertia",
      b="<p><b>Newton's first law:</b> a body keeps its state of rest or uniform straight-line motion "
        "unless a net external force compels it to change. The stubbornness behind this is "
        "<b>inertia</b>, and it is measured by mass.</p>"
        "<ul><li>Inertia of rest (passenger falls backward when a bus starts), inertia of motion "
        "(falls forward when it stops), inertia of direction (leans outward on a turn).</li>"
        "<li>Classic demos: coin drops into the glass when the card is flicked; dust flies off a "
        "beaten carpet.</li>"
        "<li>More mass = more inertia = harder to accelerate or stop.</li></ul>"),
 dict(t="Momentum, second law and impulse",
      b="<p>Momentum p&#8407; = m v&#8407; is the 'quantity of motion'. The second law says the net "
        "force equals the rate of change of momentum:</p>"
        "<p class=\"nform\">F&#8407; = dp&#8407;/dt &nbsp;&rArr;&nbsp; F = ma (constant mass) "
        "&nbsp;&middot;&nbsp; impulse J&#8407; = F&#8407;&Delta;t = &Delta;p&#8407;</p>"
        "<ul><li>Catching a cricket ball with drawn-back hands, cushions in packaging, airbags &mdash; "
        "all spread &Delta;t so the force stays small (same impulse, gentler push).</li>"
        "<li>Worked pattern: F = (6&icirc; &minus; 8&jcirc;) N with a = 5 m/s&sup2; &rarr; "
        "|F| = 10 N &rarr; m = 2 kg.</li>"
        "<li>Graph tip: area under a F&ndash;t graph = change in momentum.</li></ul>"),
 dict(t="Third law and conservation of momentum",
      b="<p>Every action has an equal and opposite reaction &mdash; and the pair acts on "
        "<b>different bodies</b>, so they never cancel each other on one object. From this follows "
        "<b>conservation of momentum</b>: with no external force, total momentum of a system is "
        "constant.</p>"
        "<p class=\"nform\">m&#8321;u&#8321; + m&#8322;u&#8322; = m&#8321;v&#8321; + m&#8322;v&#8322;</p>"
        "<ul><li>Gun recoil: v&#8340;&#8345;&#8345; = &minus;mv/M; rocket propulsion; two skaters "
        "pushing apart; explosion fragments flying with zero total momentum.</li>"
        "<li>Walking, swimming, a horse pulling a cart &mdash; all third-law stories.</li></ul>"),
 dict(t="Free body diagrams, normal force and tension",
      b="<p>Isolate ONE body, draw every force ON it (weight down, normal perpendicular to contact, "
        "tension along the string away from the body, friction along the surface), then apply "
        "F = ma along chosen axes. The diagram does half the numerical for you.</p>"
        "<ul><li>Normal force is <b>not</b> always mg &mdash; in a lift N = m(g &plusmn; a); two blocks "
        "falling freely together press each other with zero normal force.</li>"
        "<li>Tension is a pulling force in a string/rope; a massless string carries the same tension "
        "throughout, and a frictionless pulley only redirects it.</li>"
        "<li>Massless spring: F = kx restoring, along the spring axis.</li></ul>"),
 dict(t="Standard machines: lift, incline, pulley, spring",
      b="<p>Four set-ups cover most board numericals:</p>"
        "<p class=\"nform\">lift: N = m(g &plusmn; a) &nbsp;&middot;&nbsp; smooth incline: "
        "a = g sin&theta;, N = mg cos&theta; &nbsp;&middot;&nbsp; two-mass pulley: "
        "a = (m&#8321;&minus;m&#8322;)g/(m&#8321;+m&#8322;), T = 2m&#8321;m&#8322;g/(m&#8321;+m&#8322;)</p>"
        "<ul><li>Lift accelerating up feels heavier, down feels lighter, free fall (a = g) feels "
        "<b>weightless</b>.</li>"
        "<li>On an incline, split weight into mg sin&theta; (down the slope) and mg cos&theta; "
        "(into the slope).</li>"
        "<li>Atwood machine: heavier side descends; if masses equal, a = 0.</li>"
        "<li>Spring balance reads the tension, not the weight, when accelerating.</li></ul>"),
 dict(t="Frames of reference and pseudo force",
      b="<p>An <b>inertial frame</b> is non-accelerating (rest or constant velocity) &mdash; all of "
        "Newton's laws hold exactly there. An accelerating frame is <b>non-inertial</b>, and to keep "
        "F = ma working inside it we invent a <b>pseudo (fictitious) force</b>:</p>"
        "<p class=\"nform\">F&#8407;&#8347;&#8348; = &minus;m a&#8407;&#8341;&#8343;&#8320;&#8342;"
        " (opposite to the frame's acceleration)</p>"
        "<ul><li>Passenger thrown sideways on a turning bus, pendulum tilting in an accelerating car, "
        "lift weighing &mdash; all solved cleanly with the pseudo force.</li>"
        "<li>Pseudo forces have no reaction pair; they exist only inside the accelerated frame.</li>"
        "<li>Earth is approximately inertial for everyday problems.</li></ul>"),
 dict(t="Friction \\u2014 the exam add-on",
      b="<p>Friction opposes relative slipping between surfaces. Static friction self-adjusts up to a "
        "ceiling; kinetic friction is roughly constant and smaller.</p>"
        "<p class=\"nform\">f&#8347; &le; &mu;&#8347; N &nbsp;&middot;&nbsp; f&#8352; = &mu;&#8352; N "
        "&nbsp;&middot;&nbsp; angle of repose: tan&theta; = &mu;&#8347;</p>"
        "<ul><li>Graph of applied force vs friction: rises linearly to &mu;&#8347;N, then drops to "
        "&mu;&#8352;N once sliding starts.</li>"
        "<li>On an incline the block slips at the angle of repose; braking distance and banked-road "
        "grip both live here.</li>"
        "<li>Rolling friction &lt; kinetic &lt; static &mdash; why wheels and ball bearings win.</li>"
        "</ul>"),
],
4: [
 dict(t="Scalars and vectors \u2014 the two families of quantities",
      b="<p><b>Scalars</b> carry only magnitude (mass, time, temperature, current, distance); "
        "<b>vectors</b> carry magnitude <i>and</i> a direction, and they obey the vector rules "
        "(displacement, velocity, force, momentum). A vector is drawn as an arrow: length = "
        "magnitude, arrowhead = direction.</p>"
        "<ul><li>Two vectors are <b>equal</b> only when both magnitude and direction match &mdash; "
        "sliding a vector parallel to itself changes nothing.</li>"
        "<li>Multiplying a vector by a scalar stretches or flips it; a <b>unit vector</b> "
        "(&Acirc; = A&#8407;/|A&#8407;|) keeps only the direction.</li>"
        "<li>Position vector r&#8407; = x&icirc; + y&jcirc; + zk&#770; points from the origin to the "
        "particle.</li></ul>"),
 dict(t="Adding and subtracting vectors",
      b="<p>Head-to-tail chaining is the <b>triangle law</b>; tail-to-tail with a parallelogram gives "
        "the same resultant along the diagonal. For two vectors A&#8407;, B&#8407; at angle &theta;:</p>"
        "<p class=\"nform\">R = &radic;(A&sup2; + B&sup2; + 2AB cos&theta;) &nbsp;&middot;&nbsp; "
        "tan &alpha; = B sin&theta; / (A + B cos&theta;)</p>"
        "<ul><li>&theta; = 0&deg; &rarr; R = A + B (maximum); &theta; = 180&deg; &rarr; R = |A &minus; B| "
        "(minimum); &theta; = 90&deg; &rarr; R = &radic;(A&sup2; + B&sup2;).</li>"
        "<li>The resultant always lies between |A &minus; B| and A + B &mdash; use this to reject "
        "impossible MCQ options instantly.</li>"
        "<li>Subtraction is addition of the reversed vector: A&#8407; &minus; B&#8407; = A&#8407; + "
        "(&minus;B&#8407;), so the cos term flips sign.</li>"
        "<li>Worked pattern: resultant of 2 N and 3 N is 4 N &rarr; cos&theta; = &frac14; &rarr; "
        "&theta; = cos&#8315;&#185;(1/4) &asymp; 75.5&deg;.</li></ul>"),
 dict(t="Resolution, components and unit vectors",
      b="<p>Any vector splits along the axes: A&#8407; = A&#8339;&icirc; + A&#8341;&jcirc; + "
        "A&#8346;k&#770; with A&#8339; = A cos&alpha;, A&#8341; = A cos&beta;, A&#8346; = A cos&gamma;. "
        "In the x&ndash;y plane, A&#8339; = A cos&theta; and A&#8341; = A sin&theta;.</p>"
        "<p class=\"nform\">|A&#8407;| = &radic;(A&#8339;&sup2; + A&#8341;&sup2; + A&#8346;&sup2;) "
        "&nbsp;&middot;&nbsp; &icirc;&middot;&icirc; = &jcirc;&middot;&jcirc; = k&#770;&middot;k&#770; = 1, "
        "&icirc;&middot;&jcirc; = 0</p>"
        "<ul><li>Components make addition trivial: add x-parts and y-parts separately.</li>"
        "<li>Unit vector parallel to a resultant: divide the resultant by its own magnitude.</li>"
        "<li>A vector perpendicular to the plane of &icirc; and &jcirc; is &plusmn;k&#770;.</li></ul>"),
 dict(t="Dot product and cross product",
      b="<p><b>Dot (scalar) product:</b> A&#8407;&middot;B&#8407; = AB cos&theta; &mdash; a number. "
        "Zero for perpendicular vectors; work W = F&#8407;&middot;s&#8407; and power P = "
        "F&#8407;&middot;v&#8407; are dot products.</p>"
        "<p><b>Cross (vector) product:</b> |A&#8407;&times;B&#8407;| = AB sin&theta;, direction by the "
        "right-hand rule, perpendicular to both. Zero for parallel vectors; torque "
        "&tau;&#8407; = r&#8407;&times;F&#8407; and angular momentum L&#8407; = r&#8407;&times;p&#8407; "
        "are cross products.</p>"
        "<p class=\"nform\">&icirc;&times;&jcirc; = k&#770;, &jcirc;&times;k&#770; = &icirc;, "
        "k&#770;&times;&icirc; = &jcirc; (reverse order flips the sign)</p>"
        "<ul><li>Dot product is commutative; cross product is <b>not</b> "
        "(A&#8407;&times;B&#8407; = &minus;B&#8407;&times;A&#8407;).</li>"
        "<li>A&#8407;&middot;A&#8407; = A&sup2; gives a quick magnitude check.</li></ul>"),
 dict(t="Projectile motion \u2014 launched at an angle",
      b="<p>Split the motion: horizontal velocity u cos&theta; never changes (no horizontal force), "
        "vertical motion is free fall with u sin&theta;. The two are independent &mdash; that single "
        "idea solves every projectile numerical.</p>"
        "<p class=\"nform\">T = 2u sin&theta;/g &nbsp;&middot;&nbsp; H = u&sup2; sin&sup2;&theta;/2g "
        "&nbsp;&middot;&nbsp; R = u&sup2; sin 2&theta;/g &nbsp;&middot;&nbsp; path: parabola</p>"
        "<ul><li>Range is maximum at &theta; = 45&deg; (R&#8341;&#8320;&#8339; = u&sup2;/g); angles "
        "&theta; and 90&deg;&minus;&theta; give the <i>same</i> range but different heights and times.</li>"
        "<li>At the top: v = u cos&theta; (horizontal only), height = H.</li>"
        "<li>Velocity at any instant: v = &radic;(v&#8339;&sup2; + v&#8341;&sup2;) with "
        "v&#8341; = u sin&theta; &minus; gt.</li></ul>"),
 dict(t="Horizontal projectile \u2014 fired off a height",
      b="<p>A body leaving a table or cliff edge horizontally has u&#8339; = u, u&#8341; = 0. It falls "
        "exactly like a dropped stone while drifting sideways at constant speed &mdash; so both hit "
        "the ground together.</p>"
        "<p class=\"nform\">t = &radic;(2h/g) &nbsp;&middot;&nbsp; x = u t &nbsp;&middot;&nbsp; "
        "trajectory: y = g x&sup2;/2u&sup2;</p>"
        "<ul><li>Time of fall depends only on height, never on u.</li>"
        "<li>Position-vector questions: r&#8407;(t) = r&#8407;&#8320; + v&#8407;t for constant velocity "
        "(e.g. (4&icirc;+5&jcirc;) m/s for 3 s from (1,3) lands at (13,18)).</li></ul>"),
 dict(t="Uniform circular motion",
      b="<p>Constant <i>speed</i> on a circle still means accelerated motion, because the velocity "
        "<i>direction</i> keeps turning. Angular velocity &omega; = &Delta;&theta;/&Delta;t = "
        "2&pi;/T (rad/s) and v = &omega;r.</p>"
        "<p class=\"nform\">a&#8342; = v&sup2;/r = &omega;&sup2;r, always towards the centre "
        "(centripetal)</p>"
        "<ul><li>Frequency f = 1/T; for n revolutions per minute, &omega; = 2&pi;n/60.</li>"
        "<li>If speed also changes, add tangential acceleration a&#8345; = dv/dt along the motion; "
        "net acceleration = &radic;(a&#8342;&sup2; + a&#8345;&sup2;), tilted off the radius.</li>"
        "<li>Uniform case: &omega; constant, a&#8345; = 0; non-uniform case: neither holds.</li></ul>"),
 dict(t="Relative velocity in a plane (exam add-on)",
      b="<p>Same rule as one dimension, now with components: v&#8407;&#8320;&#8336; = v&#8407;&#8320; "
        "&minus; v&#8407;&#8336;. The two board favourites: <b>rain&ndash;man</b> (umbrella tilted along "
        "v&#8407;&#8341;&#8320;&#8342;&#8320; &minus; v&#8407;&#8341;&#8320;&#8345;) and "
        "<b>boat&ndash;river</b> (crossing straight across means aiming upstream so the river current "
        "cancels). Draw the triangle, then use components &mdash; never add speeds blindly.</p>"),
],
}
