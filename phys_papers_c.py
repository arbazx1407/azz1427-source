# -*- coding: utf-8 -*-
"""RBSE Class 11 Physics — question bank (Part C): annual papers, English.
Only questions of the HY syllabus (Ch 2-8) are kept; annual-only chapters are skipped.
AN24  = Annual/Sem 2023-24 (NDP-116, 16/05/2025, bilingual)
HY23  = HY 2022-23 (16/01/2023, Hindi paper -> English)
AN23A = Annual 2022-23 (15/03/2023, Hindi paper -> English, physics portion)
AN23B = Annual 2022-23 (22/05/2023, Hindi paper -> English)
"""

PAPERS_C = {
    "AN24": {"label": "Annual 2023-24 (NDP-116)", "year": 2024, "kind": "Annual (full year)",
             "marks": "70 marks", "qs": [
        dict(ch=8, no=1, t="MCQ", m=1, q="The dimensional formula of the universal gravitational constant G is:",
             o="[M L\u00b3 T\u207b\u00b2]|[M\u207b\u00b9 L\u00b3 T\u207b\u00b2]|[M\u207b\u00b9 L\u00b2 T\u207b\u00b2]|[M\u207b\u00b9 L\u00b3 T\u207b\u00b9]",
             a="<p><b>(b) [M&#8315;&sup1;L&sup3;T&#8315;&sup2;].</b> From F = GMm/r&sup2;, [G] = [F][r&sup2;]/[m]&sup2; "
               "= [MLT&#8315;&sup2;][L&sup2;]/[M&sup2;] = [M&#8315;&sup1;L&sup3;T&#8315;&sup2;].</p>"),
        dict(ch=2, no=2, t="MCQ", m=1,
             q="If the graph between two physical quantities is a straight line through the origin, the two quantities are:",
             o="Constant|Equal|Proportional|Inversely proportional",
             a="<p><b>(c) Proportional.</b> y = mx &rArr; y &prop; x; the slope m is the constant of proportionality.</p>"),
        dict(ch=4, no=3, t="MCQ", m=1, q="The unit vector along \u00ee + 2\u0135 + \u0062 is:",
             o="(\u00ee + 2\u0135 + \u0062)/\u221a6|(\u00ee + 2\u0135 \u2212 \u0062)/6|(\u00ee + 2\u0135 + \u0062)/6|(\u00ee \u2212 2\u0135 + \u0062)/3",
             a="<p><b>(a) (&#238; + 2&#301; + &#380;)/&radic;6.</b> |A| = &radic;(1 + 4 + 1) = &radic;6; unit vector = A/|A|.</p>"),
        dict(ch=5, no=4, t="MCQ", m=1, q="The maximum value of static friction is called:",
             o="Rolling friction|Kinetic friction|Limiting friction|None of these",
             a="<p><b>(c) Limiting friction.</b> f&#7504; = &mu;&#8347;N &mdash; the largest static friction just before sliding "
               "begins; kinetic friction is slightly smaller than it.</p>"),
        dict(ch=6, no=5, t="MCQ", m=1, q="The scalar product of force and velocity is called:",
             o="Work|Power|Momentum|Impulse",
             a="<p><b>(b) Power.</b> P = <b>F</b>&middot;<b>v</b> = Fv cos&theta;; SI unit watt. "
               "(F&middot;d is work and F&middot;t is impulse.)</p>"),
        dict(ch=8, no=7, t="MCQ", m=1, q="The value of g is maximum at:",
             o="The surface of the earth|A height above the surface|A depth below the surface|The centre of the earth",
             a="<p><b>(a) At the surface of the earth.</b> Going up, g&#8242; = g(1 &minus; 2h/R); going down, "
               "g&#8242; = g(1 &minus; d/R); at the centre g = 0. So the surface value is the largest.</p>"),
        dict(ch=8, no=17, t="FILL", m=1, q="In planetary motion, the orbit of a planet around the sun is ______ .",
             a="<p><b>Elliptical</b>, with the sun at one focus (Kepler's first law). A circle is only a special case of "
               "the ellipse.</p>"),
        dict(ch=3, no=18, t="FILL", m=1, q="The slope of a velocity&ndash;time graph represents ______ .",
             a="<p><b>Acceleration</b> (a = dv/dt). The area under the same graph gives the displacement.</p>"),
        dict(ch=4, no=19, t="FILL", m=1, q="The horizontal range of a projectile is maximum for an angle of ______ .",
             a="<p><b>45&deg;.</b> R = u&sup2;sin2&theta;/g &rArr; R&#7504;&#8338;&#8347; = u&sup2;/g at 2&theta; = 90&deg;; then "
               "H = R/4.</p>"),
        dict(ch=5, no=20, t="FILL", m=1, q="The change in momentum of a body is always equal to the ______ applied to it.",
             a="<p><b>Impulse.</b> J = F&Delta;t = &Delta;p = p&#8337; &minus; p&#7522; (impulse&ndash;momentum theorem); SI unit N s.</p>"),
        dict(ch=2, no=21, t="VSA", m=1, q="Write the names of the two complementary (supplementary) units in the SI system.",
             a="<p><b>Radian (rad)</b> for plane angle and <b>steradian (sr)</b> for solid angle. Together with the seven base "
               "units and the derived units they complete the SI.</p>"),
        dict(ch=3, no=22, t="VSA", m=1, q="Draw the velocity&ndash;time graph of a body moving with zero acceleration.",
             a="<p>A <b>straight horizontal line parallel to the time axis</b> at height v = u: zero acceleration means constant "
               "velocity, so the slope (dv/dt) is zero and the area under the line (= vt) is the distance covered.</p>"),
        dict(ch=4, no=23, t="VSA", m=1,
             q="A force of 10 N acts on a body at an angle of 60\u00b0 with the horizontal. Find the horizontal and vertical components of the force.",
             a="<p>F&#8339; = F cos60&deg; = 10 &times; 0.5 = <b>5 N</b>; F&#7527; = F sin60&deg; = 10 &times; (&radic;3/2) = "
               "<b>5&radic;3 &asymp; 8.66 N</b>. Check: &radic;(5&sup2; + 8.66&sup2;) = 10 N.</p>"),
        dict(ch=4, no=24, t="VSA", m=1, q="State the law of polygon of vector addition.",
             a="<p>If a number of vectors are represented, in order, by the sides of an open polygon taken in the same sense, "
               "then their resultant is represented in magnitude and direction by the <b>closing side of the polygon taken in "
               "the opposite sense</b>: A + B + C + D + E = closing side (reversed). It is the extension of the triangle law.</p>"),
        dict(ch=3, no=25, t="VSA", m=1,
             q="The displacement of a moving particle is given by x = 5 + 10t + 5t\u00b2. Find its instantaneous acceleration.",
             a="<p>v = dx/dt = 10 + 10t and a = dv/dt = <b>10 m/s&sup2;</b> (uniform, independent of t). At t = 0, u = 10 m/s.</p>"),
        dict(ch=5, no=31, t="SA", m=3,
             q="Write Newton's second law of motion and give any two examples of it from daily life.",
             a="<p><b>Law:</b> the rate of change of linear momentum of a body is directly proportional to the applied force and "
               "takes place in the direction of the force: <span class='fx'>F = dp/dt</span>; for constant mass "
               "<span class='fx'>F = ma</span>. It defines the unit of force (1 N = 1 kg m s&#8315;&sup2;) and gives the measure of "
               "inertia (m = F/a).</p>"
               "<p><b>Examples:</b> (1) a fielder draws his hands back while catching a ball &mdash; increasing &Delta;t reduces "
               "F = &Delta;p/&Delta;t; (2) a person jumps onto a soft cushion / sand and is hurt less than on concrete; "
               "(3) the same force gives a loaded trolley less acceleration than an empty one; (4) a bullet makes a clean hole "
               "because the contact time is very small.</p>"),
        dict(ch=6, no=32, t="SA", m=3,
             q="Show that the mechanical energy of a freely falling body is always conserved.",
             a="<p>Let a body of mass m fall from height H (u = 0). At height h its speed v satisfies v&sup2; = 2g(H &minus; h).</p>"
               "<p><b>At the top (h = H):</b> K = 0, U = mgH &rArr; E = mgH.</p>"
               "<p><b>At height h:</b> K = &frac12;mv&sup2; = mg(H &minus; h) and U = mgh &rArr; E = mgH.</p>"
               "<p><b>At the ground (h = 0):</b> K = &frac12;mv&sup2; = mgH and U = 0 &rArr; E = mgH.</p>"
               "<p>So K + U = mgH at every point &mdash; potential energy is converted into kinetic energy but the total "
               "mechanical energy stays constant (gravity is a conservative force; air resistance neglected).</p>"),
        dict(ch=7, no=33, t="SA", m=3,
             q="State the law of conservation of angular momentum. If the earth suddenly shrinks to one-fourth of its radius (mass unchanged), find the new duration of the day.",
             a="<p><b>Law:</b> if the external torque on a system is zero, its total angular momentum remains constant: "
               "<span class='fx'>I&#8321;&omega;&#8321; = I&#8322;&omega;&#8322;</span>.</p>"
               "<p>Treating the earth as a sphere, I = (2/5)MR&sup2;. After shrinking, R&#8242; = R/4 &rArr; "
               "I&#8242; = (2/5)M(R/4)&sup2; = I/16.</p>"
               "<p>Conserving L: I&omega; = (I/16)&omega;&#8242; &rArr; &omega;&#8242; = 16&omega; &rArr; T&#8242; = T/16 = 24/16 = "
               "<b>1.5 hours</b>. (Same idea: a spinning skater folds the arms and spins faster.)</p>"),
        dict(ch=8, no=34, t="SA", m=3, q="Find the escape velocity for a body on the earth.",
             a="<p>Work needed to take a mass m from the surface to infinity = GMm/R. This must equal the kinetic energy given: "
               "&frac12;mv&#8338;&sup2; = GMm/R &rArr; <span class='fx'>v&#8338; = &radic;(2GM/R) = &radic;(2gR)</span>.</p>"
               "<p>Numerically: v&#8338; = &radic;(2 &times; 9.8 &times; 6.4 &times; 10&#8310;) = 1.12 &times; 10&#8308; m/s = "
               "<b>11.2 km/s</b>. It is independent of the mass of the body; v&#8338; = &radic;2 &times; v&#8342; (orbital velocity).</p>"),
    ]},

    "HY23": {"label": "HY 2022-23 (16/01/2023)", "year": 2023, "kind": "Half-yearly",
             "marks": "50 marks", "qs": [
        dict(ch=2, no=3, t="VSA", m=1, q="Write the dimensional formula of power.",
             a="<p><b>[M L&sup2; T&#8315;&sup3;].</b> P = W/t &rArr; [ML&sup2;T&#8315;&sup2;]/[T]. SI unit watt = J/s.</p>"),
        dict(ch=2, no=4, t="VSA", m=1, q="How many significant figures are there in 23.023?",
             a="<p><b>Five.</b> All non-zero digits and every zero between them are significant; here 2,3,0,2,3.</p>"),
        dict(ch=3, no=5, t="VSA", m=1, q="The slope of a velocity&ndash;time curve expresses which physical quantity?",
             a="<p><b>Acceleration</b>, a = dv/dt. A straight sloping line &rArr; uniform acceleration; a horizontal line &rArr; "
               "uniform velocity; a curve &rArr; variable acceleration.</p>"),
        dict(ch=4, no=6, t="VSA", m=1, q="What is a vector quantity?",
             a="<p>A physical quantity that has <b>both magnitude and direction</b> and obeys the triangle (parallelogram) law of "
               "addition &mdash; e.g. displacement, velocity, acceleration, force, momentum. Vectors are written in bold or with "
               "an arrow, and can be resolved into components.</p>"),
        dict(ch=4, no=7, t="VSA", m=1, q="If A = 4\u00ee \u2212 3\u0135 + 5\u0062, find the magnitude of the vector A.",
             a="<p>|A| = &radic;(4&sup2; + (&minus;3)&sup2; + 5&sup2;) = &radic;(16 + 9 + 25) = &radic;50 = "
               "<b>5&radic;2 &asymp; 7.07</b>.</p>"),
        dict(ch=3, no=15, t="SA", m=2, q="Establish the formula for the distance covered by a body in the n\u1d57\u02b0 second of uniformly accelerated motion.",
             a="<p>x&#8345; = x(n) &minus; x(n&minus;1) = [un + &frac12;an&sup2;] &minus; [u(n&minus;1) + &frac12;a(n&minus;1)&sup2;]</p>"
               "<p><span class='fx'>x&#8345; = u + (a/2)(2n &minus; 1)</span>. Note it is a distance (scalar); dimensionally it "
               "looks like velocity but means 'distance in that one second'. For free fall from rest the ratio is 1:3:5:7&hellip;</p>"),
        dict(ch=3, no=16, t="SA", m=2,
             q="A car starts from rest and attains a velocity of 30 m/s in 2 seconds. Find the acceleration and the velocity of the car after 7 seconds.",
             a="<p>a = (v &minus; u)/t = (30 &minus; 0)/2 = <b>15 m/s&sup2;</b>.</p>"
               "<p>v(7) = u + at = 0 + 15 &times; 7 = <b>105 m/s</b> (assuming the same uniform acceleration continues).</p>"),
        dict(ch=5, no=17, t="VSA", m=1, q="Write Newton's first law of motion.",
             a="<p>Every body continues in its state of rest or of uniform motion in a straight line unless compelled by an "
               "external unbalanced force to change that state &mdash; the law of inertia; it also defines the inertial frames.</p>"),
        dict(ch=5, no=18, t="VSA", m=1, q="Write the necessary condition for the equilibrium of concurrent (concurrent coplanar) forces.",
             a="<p>The vector sum of all the forces must be zero: <span class='fx'>&Sigma;F = 0</span>, i.e. &Sigma;F&#8339; = 0 and "
               "&Sigma;F&#7527; = 0 (and for complete equilibrium &Sigma;&tau; = 0 as well). Then the force polygon closes on itself.</p>"),
        dict(ch=5, no=19, t="SA", m=2,
             q="A bullet of mass m is fired with velocity v from a stationary free gun of mass M. Find the recoil velocity of the gun.",
             a="<p>Total momentum before firing = 0. After firing: mv + MV = 0 &rArr; "
               "<span class='fx'>V = &minus;mv/M</span> &mdash; opposite to the bullet; the heavier the gun, the smaller the recoil "
               "(that is why a gun is held firmly against the shoulder).</p>"),
        dict(ch=5, no=20, t="SA", m=2, q="Why does a cricket player draw his hands backward while catching a ball?",
             a="<p>From F = &Delta;p/&Delta;t, the change of momentum of the ball is fixed; by pulling the hands back the player "
               "<b>increases the time &Delta;t</b> of the catch, so the retarding force F on his hands becomes smaller and he is "
               "not hurt. The same impulse is delivered more gently.</p>"),
        dict(ch=6, no=21, t="SA", m=2,
             q="A force F = 3\u00ee + 4\u0135 \u2212 5\u0062 displaces a body through d = 5\u00ee + 4\u0135 + 3\u0062. Find the work done.",
             a="<p>W = <b>F</b>&middot;<b>d</b> = (3)(5) + (4)(4) + (&minus;5)(3) = 15 + 16 &minus; 15 = <b>16 J</b>.</p>"),
        dict(ch=6, no=22, t="SA", m=2, q="State the work&ndash;energy theorem and establish it.",
             a="<p><b>Statement:</b> the work done by the net force on a body equals the change in its kinetic energy, "
               "W = K&#8337; &minus; K&#7522;.</p>"
               "<p><b>Proof:</b> W = &int;F dx = &int;m(dv/dt)dx = &int;m v dv = &frac12;mv&sup2; &minus; &frac12;mu&sup2; = &Delta;K. "
               "Equivalently, from v&sup2; = u&sup2; + 2as, multiplying by m/2 gives &frac12;mv&sup2; &minus; &frac12;mu&sup2; = mas = Fs = W.</p>"),
        dict(ch=8, no=23, t="SA", m=2, q="Establish the formula for the variation of g with height h above the earth's surface.",
             a="<p>g = GM/R&sup2; at the surface; g&#8242; = GM/(R + h)&sup2; at height h. Hence g&#8242;/g = R&sup2;/(R + h)&sup2; = "
               "(1 + h/R)&#8315;&sup2;, and for h &lt;&lt; R, <span class='fx'>g&#8242; &asymp; g(1 &minus; 2h/R)</span>. "
               "So g decreases with height (g/4 at h = R, zero at infinity). Inside the earth g&#8242; = g(1 &minus; d/R).</p>"),
        dict(ch=8, no=24, t="SA", m=2,
             q="A planet has the same mass as the earth but its density is eight times that of the earth. How many times will g on that planet be compared with the earth's surface?",
             a="<p>Same mass M with density 8&rho; &rArr; volume V&#8242; = V/8 &rArr; radius R&#8242; = R/2 "
               "(since V &prop; R&sup3;).</p>"
               "<p>g&#8242; = GM/R&#8242;&sup2; = GM/(R/2)&sup2; = 4 GM/R&sup2; = <b>4 times g</b>.</p>"),
        dict(ch=2, no=25, t="SA", m=2,
             q="The time period T of a simple pendulum depends on its length l, the mass m of the bob and g. Derive the formula for T by the dimensional method.",
             a="<p>Let T = k l&#8319; m&#7499; g&#7498;. Dimensions: [T] = [L]&#8319;[M]&#7499;[L T&#8315;&sup2;]&#7498; "
               "= M&#7499; L&#8319;&#8314;&#7498; T&#8315;&sup2;&#7498;.</p>"
               "<p>Comparing: &minus;2c = 1 &rArr; c = &minus;&frac12;; b = 0 (mass does not enter); a + c = 0 &rArr; a = &frac12;.</p>"
               "<p>So <span class='fx'>T = k&radic;(l/g)</span>; experiment gives k = 2&pi;: T = 2&pi;&radic;(l/g) &mdash; independent "
               "of the mass of the bob.</p>"),
        dict(ch=4, no=28, t="LA", m=4,
             q="What is the triangle law of vector addition? Using it, establish the formula for the magnitude of the resultant of two vectors. OR: What is projectile motion? Derive the formulae for its range and maximum height.",
             a="<p><b>Triangle law:</b> if two vectors are represented by two sides of a triangle taken in order, their resultant "
               "is represented by the third side taken in the opposite order: A + B = closing side.</p>"
               "<p>With angle &theta; between A and B: R cos&alpha; = A + B cos&theta;, R sin&alpha; = B sin&theta; &rArr; "
               "<span class='fx'>R = &radic;(A&sup2; + B&sup2; + 2AB cos&theta;)</span>, tan&alpha; = B sin&theta;/(A + B cos&theta;). "
               "Special cases: &theta; = 0&deg; &rarr; R = A + B; 90&deg; &rarr; &radic;(A&sup2;+B&sup2;); 180&deg; &rarr; |A &minus; B|.</p>"
               "<p><b>OR (projectile):</b> x = (u cos&theta;)t, y = (u sin&theta;)t &minus; &frac12;gt&sup2; &rArr; parabolic path "
               "y = x tan&theta; &minus; gx&sup2;/(2u&sup2;cos&sup2;&theta;). Time of flight T = 2u sin&theta;/g; "
               "<span class='fx'>H = u&sup2;sin&sup2;&theta;/2g</span>; <span class='fx'>R = u&sup2;sin2&theta;/g</span>, maximum at 45&deg;.</p>"),
        dict(ch=6, no=29, t="LA", m=4,
             q="What is an elastic collision? For a head-on elastic collision of two bodies, establish the formulae for their velocities after the collision. OR: State the law of conservation of mechanical energy and prove that the total mechanical energy of a freely falling body remains constant.",
             a="<p><b>Elastic collision:</b> momentum and kinetic energy are both conserved (e = 1).</p>"
               "<p>Momentum: m&#8321;u&#8321; + m&#8322;u&#8322; = m&#8321;v&#8321; + m&#8322;v&#8322;. Kinetic energy: "
               "&frac12;m&#8321;u&#8321;&sup2; + &frac12;m&#8322;u&#8322;&sup2; = &frac12;m&#8321;v&#8321;&sup2; + &frac12;m&#8322;v&#8322;&sup2;. "
               "Solving the two together:</p>"
               "<p><span class='fx'>v&#8321; = [(m&#8321; &minus; m&#8322;)u&#8321; + 2m&#8322;u&#8322;]/(m&#8321; + m&#8322;)</span> and "
               "<span class='fx'>v&#8322; = [(m&#8322; &minus; m&#8321;)u&#8322; + 2m&#8321;u&#8321;]/(m&#8321; + m&#8322;)</span>.</p>"
               "<p>Checks: equal masses exchange velocities; u&#8322; = 0 with m&#8321; = m&#8322; &rArr; v&#8321; = 0, v&#8322; = u&#8321;; "
               "m&#8321; &gt;&gt; m&#8322; &rArr; v&#8321; &asymp; u&#8321;, v&#8322; &asymp; 2u&#8321;.</p>"
               "<p><b>OR:</b> for a falling body E = K + U = &frac12;mv&sup2; + mgh; with v&sup2; = 2g(H &minus; h), "
               "E = mg(H &minus; h) + mgh = mgH = constant at every height.</p>"),
        dict(ch=8, no=30, t="ESSAY", m=5,
             q="What is escape velocity? Prove that the velocity needed to escape from the earth's gravity is 11.2 km/s. OR: What is a satellite? Obtain the expression for the height of a satellite above the earth's surface.",
             a="<p><b>Escape velocity</b> v&#8338; = minimum projection speed for a body never to return: energy conservation gives "
               "&frac12;mv&#8338;&sup2; &minus; GMm/R = 0 &rArr; <span class='fx'>v&#8338; = &radic;(2GM/R) = &radic;(2gR)</span> "
               "= &radic;(2 &times; 9.8 &times; 6.4 &times; 10&#8310;) = <b>11.2 km/s</b>; independent of the mass of the body.</p>"
               "<p><b>OR (satellite height):</b> orbital speed at radius r: v&#8342; = &radic;(GM/r). With time period T, "
               "v&#8342; = 2&pi;r/T &rArr; r&sup3; = GMT&sup2;/4&pi;&sup2; &rArr; r = (GMT&sup2;/4&pi;&sup2;)&#8309;&#8311;&sup3;; "
               "height above the surface <span class='fx'>h = r &minus; R = (GMT&sup2;/4&pi;&sup2;)&#8309;&#8311;&sup3; &minus; R</span>. "
               "For a near-surface satellite T = 2&pi;&radic;(R/g) &asymp; 84.6 min; for a geostationary satellite T = 24 h &rArr; h &asymp; 35,800 km.</p>"),
    ]},

    "AN23A": {"label": "Annual 2022-23 (15/03/2023)", "year": 2023, "kind": "Annual",
              "marks": "70 marks", "qs": [
        dict(ch=3, no=6, t="VSA", m=2, q="Write the difference between speed and velocity.",
             a="<p><b>Speed</b> = distance/time, a scalar, always positive, tells only how fast. <b>Velocity</b> = "
               "displacement/time, a vector, can be positive, negative or zero, tells how fast and in which direction. "
               "For straight-line motion without turning the two magnitudes are equal; on a closed path the average velocity "
               "can be zero while the average speed is not.</p>"),
        dict(ch=6, no=7, t="SA", m=2, q="Distinguish between conservative and non-conservative forces with examples.",
             a="<p><b>Conservative:</b> work is path-independent and zero over a closed loop; a potential energy can be defined "
               "(F = &minus;dU/dx). Examples: gravity, spring force, electrostatic force.</p>"
               "<p><b>Non-conservative:</b> work depends on the path and is dissipated as heat/sound; no potential energy. "
               "Examples: friction, air resistance, viscous drag.</p>"),
        dict(ch=8, no=8, t="VSA", m=2, q="Write the difference between g and G.",
             a="<p><b>g</b> = acceleration due to gravity: varies from place to place (height, depth, latitude), is zero at the "
               "centre of the earth, unit m/s&sup2;, a vector. <b>G</b> = universal gravitational constant: the same everywhere in "
               "the universe, 6.67 &times; 10&#8315;&sup1;&sup1; N m&sup2; kg&#8315;&sup2;, dimensions [M&#8315;&sup1;L&sup3;T&#8315;&sup2;], "
               "a scalar. They are related by g = GM/R&sup2;.</p>"),
        dict(ch=2, no=11, t="SA", m=2, q="Check the correctness of the relation v = u + at by the dimensional method.",
             a="<p>[v] = [L T&#8315;&sup1;]; [u] = [L T&#8315;&sup1;]; [at] = [L T&#8315;&sup2;][T] = [L T&#8315;&sup1;]. "
               "All three terms have the same dimensions, so by the principle of homogeneity the relation is dimensionally "
               "correct.</p>"),
        dict(ch=5, no=12, t="SA", m=2, q="Write Newton's second law and prove F = ma from it.",
             a="<p>p = mv; F &prop; dp/dt = d(mv)/dt = m dv/dt (m constant) = ma. With the SI choice of unit (1 N produces "
               "1 m/s&sup2; on 1 kg) the constant of proportionality is 1, so <span class='fx'>F = ma</span>. The law also shows "
               "force is the rate of change of momentum and gives the direction of the force.</p>"),
        dict(ch=5, no=13, t="VSA", m=2, q="Give the advantages (uses) of friction.",
             a="<p>(1) Walking and running are possible only because of friction between the shoes and the ground; "
               "(2) vehicles grip the road &mdash; brakes, tyres and banking all rely on friction; (3) nails, screws, knots, "
               "writing with chalk/pencil, tying things work due to friction; (4) machines transmit power through belts and "
               "clutches; (5) meteorites burn up in the atmosphere because of friction; (6) friction lets us hold objects.</p>"),
        dict(ch=6, no=14, t="SA", m=2, q="What is the work&ndash;energy theorem? Prove it for a constant force.",
             a="<p><b>Theorem:</b> W&#7524;&#8338;&#7524; = &Delta;K = K&#8337; &minus; K&#7522;.</p>"
               "<p>For a constant force F along the displacement s: v&sup2; = u&sup2; + 2as &rArr; &frac12;mv&sup2; &minus; &frac12;mu&sup2; = mas = Fs = W. "
               "So the work done equals the change in kinetic energy. (For a variable force, W = &int;F dx = &int;m v dv gives the "
               "same result.)</p>"),
    ]},

    "AN23B": {"label": "Annual 2022-23 (22/05/2023)", "year": 2023, "kind": "Annual",
              "marks": "70 marks", "qs": [
        dict(ch=4, no=1, t="MCQ", m=1,
             q="For a vector A with components A\u2093 and A\u1d65, the correct relation between the magnitude and the components is:",
             o="A\u00b2 = A\u2093\u00b2 + A\u1d65\u00b2|A = A\u2093 + A\u1d65|A = A\u2093\u00b2 + A\u1d65\u00b2|A\u00b2 = \u221a(A\u2093\u00b2 + A\u1d65\u00b2)",
             a="<p><b>(a) A&sup2; = A&#8339;&sup2; + A&#7527;&sup2;</b> (Pythagoras, since the rectangular components are "
               "perpendicular); A = &radic;(A&#8339;&sup2; + A&#7527;&sup2;).</p>"),
        dict(ch=6, no=3, t="MCQ", m=1, q="The relation between instantaneous power P, force F and instantaneous velocity v is:",
             o="P = R/v|F = p/v|v = F/P|P = F\u00b7v",
             a="<p><b>(d) P = F&middot;v.</b> P = dW/dt = F&middot;(dr/dt) = F&middot;v = Fv cos&theta;; average power = W/t.</p>"),
        dict(ch=7, no=4, t="MCQ", m=1,
             q="The rotational kinetic energy K, moment of inertia I and angular velocity \u03c9 are related as:",
             o="K = I\u03c9/2|K = I\u03c9\u00b2/2|K = 2I\u03c9\u00b2|K = I\u00b2\u03c9/2",
             a="<p><b>(b) K = &frac12;I&omega;&sup2;.</b> The exact rotational analogue of K = &frac12;mv&sup2; with m &rarr; I and "
               "v &rarr; &omega;.</p>"),
        dict(ch=7, no=5, t="MCQ", m=1, q="According to the perpendicular-axes theorem:",
             o="I\u2093 = I\u1d67 + I\u1d65|I\u1d67 = I\u2093 \u2212 I\u1d65|I\u2093 = I\u1d67 + I\u1d65|I\u1d67 = I\u2093 + I\u1d65",
             a="<p><b>(d) I&#7522; = I&#8339; + I&#7527;</b> &mdash; for a plane lamina, the moment of inertia about the axis "
               "perpendicular to its plane equals the sum of those about two mutually perpendicular axes in the plane meeting at "
               "the same point.</p>"),
        dict(ch=8, no=6, t="MCQ", m=1,
             q="The escape speed of a body released from the surface of the earth is (R = radius of earth, g = surface gravity):",
             o="\u221a(gR)|\u221a(2gR)|2\u221a(gR)|\u221a(g/2R)",
             a="<p><b>(b) &radic;(2gR)</b> = 11.2 km/s. (&radic;(gR) = 7.9 km/s is the orbital speed near the surface.)</p>"),
        dict(ch=2, no=11, t="VSA", m=2, q="Write the SI unit and the dimensional formula of force.",
             a="<p>SI unit: <b>newton (N) = kg m s&#8315;&sup2;</b>; dimensions <b>[M L T&#8315;&sup2;]</b> from F = ma. "
               "1 N = 10&#8309; dyne.</p>"),
        dict(ch=2, no=12, t="VSA", m=2, q="Define absolute error and relative error.",
             a="<p><b>Absolute error</b> = the magnitude of the difference between the true value and an individual measured "
               "value, |&Delta;a&#7522;| = |a&#7504;&#8338;&#8339;&#7518; &minus; a&#7522;|; its mean &Delta;a&#7504;&#8338;&#8339;&#7518; is the best "
               "estimate of the error.</p>"
               "<p><b>Relative error</b> = mean absolute error / true value = &Delta;a&#7504;&#8338;&#8339;&#7518;/a&#7504;&#8338;&#8339;&#7518;; expressed "
               "as a percentage it becomes the <b>percentage error</b>.</p>"),
        dict(ch=3, no=13, t="VSA", m=2, q="Write two differences between path length (distance) and displacement.",
             a="<p>(1) Path length is the actual length of the path (scalar, never decreases); displacement is the straight line "
               "from start to finish (vector, can be zero for a closed path).</p>"
               "<p>(2) Path length depends on the route taken, displacement does not; and always |displacement| &le; path length, "
               "with equality only for one-way straight-line motion.</p>"),
        dict(ch=5, no=14, t="VSA", m=2, q="Write the laws of static and kinetic friction.",
             a="<p><b>Static:</b> f&#8347; is self-adjusting (0 &le; f&#8347; &le; f&#7504;), f&#7504; = &mu;&#8347;N is the limiting value; "
               "independent of the area of contact.</p>"
               "<p><b>Kinetic:</b> once sliding begins, f&#8342; = &mu;&#8342;N with &mu;&#8342; &lt; &mu;&#8347;; it is almost independent of "
               "the speed of sliding and of the area of contact; direction opposite to the relative motion.</p>"),
        dict(ch=6, no=15, t="SA", m=2, q="Establish the formula for the potential energy of a spring.",
             a="<p>The restoring force of a spring stretched by x is F = &minus;kx. Work done against it (stored as PE): "
               "U = &int;&#8320;&#8345; kx dx = <span class='fx'>&frac12;kx&sup2;</span>. The same energy is stored on compression; "
               "U is minimum at the natural length and the force is conservative.</p>"),
        dict(ch=6, no=16, t="SA", m=2, q="Explain the conservation of mechanical energy with an example.",
             a="<p>If only conservative forces act, K + U = constant &mdash; energy changes form but the total stays the same. "
               "<b>Example (falling body):</b> at the top U = mgH, K = 0; halfway U = K = mgH/2; at the ground K = mgH, U = 0. "
               "Other examples: a swinging pendulum (ignoring air), a mass on a spring, a smooth inclined plane.</p>"),
        dict(ch=3, no=18, t="SA", m=3, q="Write the kinematic equations of motion for an object moving with uniform acceleration.",
             a="<p><span class='fx'>v = u + at</span>; <span class='fx'>x = ut + &frac12;at&sup2;</span>; "
               "<span class='fx'>v&sup2; = u&sup2; + 2ax</span>; and distance in the n&#7511;&#8338; second "
               "<span class='fx'>x&#8345; = u + (a/2)(2n &minus; 1)</span>. For free fall u = 0, a = g; for upward motion a = &minus;g.</p>"),
        dict(ch=5, no=20, t="SA", m=3, q="State Newton's second law of motion and establish the relation between force, mass and acceleration.",
             a="<p>F &prop; dp/dt, p = mv. For constant m: F = k m dv/dt = k ma; choosing SI units (k = 1) gives "
               "<span class='fx'>F = ma</span>. So force = rate of change of momentum; zero force &rArr; zero acceleration "
               "(first law follows); the ratio F/a defines the inertial mass.</p>"),
        dict(ch=7, no=25, t="SA", m=5,
             q="Match the moment of inertia: (i) ring about a diameter, (ii) hollow cylinder about its own axis, (iii) circular disc about a diameter, (iv) solid sphere about a diameter, (v) thin rod about an axis through its centre perpendicular to its length.",
             a="<p><b>(i) Ring about a diameter = &frac12;MR&sup2;</b> &nbsp; <b>(ii) Hollow cylinder about its axis = MR&sup2;</b> "
               "&nbsp; <b>(iii) Disc about a diameter = &frac14;MR&sup2;</b> &nbsp; <b>(iv) Solid sphere about a diameter = (2/5)MR&sup2;</b> "
               "&nbsp; <b>(v) Rod about the perpendicular bisector = ML&sup2;/12</b>.</p>"
               "<p>(Useful extras: ring about a tangent in its plane = (3/2)MR&sup2;; disc about a tangent in its plane = (5/4)MR&sup2;; "
               "solid sphere about a tangent = (7/5)MR&sup2;; rod about an end = ML&sup2;/3.)</p>"),
    ]},
}
