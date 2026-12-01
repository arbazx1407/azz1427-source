# -*- coding: utf-8 -*-
"""RBSE Class 11 Physics — real paper question bank (Part A).

Transcribed from the scanned papers uploaded by the student (OCR in /home/user/ocr_phys/).
Every question, option and model answer is in English.
Fields: ch = NCERT chapter, no = question number in the paper, t = type,
        m = marks, q = question, o = "a|b|c|d" (MCQ only), a = model answer (HTML).
Types: MCQ · FILL · TF · VSA (1 mark) · SA (2-3 marks) · LA (4-5 marks) · ESSAY
"""

PAPERS_A = {
    "HY22": {"label": "HY 2021-22 (07/07/2022)", "year": 2022, "kind": "Half-yearly",
             "marks": "school pattern", "qs": [
        dict(ch=2, no=1, t="MCQ", m=1, q="Which physical quantity is a derived quantity?",
             o="Mass|Length|Time|Velocity",
             a="<p><b>(d) Velocity.</b> Velocity = displacement/time, so it is obtained from the "
               "fundamental quantities length and time &rArr; derived. Mass, length and time are fundamental.</p>"),
        dict(ch=3, no=2, t="MCQ", m=1, q="What is the rate of change of displacement with time called?",
             o="Velocity|Acceleration|Speed|Distance",
             a="<p><b>(a) Velocity.</b> v = d<b>x</b>/dt &mdash; a vector. (Rate of change of <i>speed</i> with time "
               "would be acceleration; rate of change of distance is speed.)</p>"),
        dict(ch=4, no=3, t="MCQ", m=1, q="The path of a projectile is:",
             o="Simple linear|Parabolic|Ellipsoidal|Hyperbola",
             a="<p><b>(b) Parabolic.</b> x = (u cos&theta;)t is linear in t while y = (u sin&theta;)t &minus; &frac12;gt&sup2; "
               "is quadratic &rArr; eliminating t gives y = x tan&theta; &minus; gx&sup2;/(2u&sup2;cos&sup2;&theta;), the equation of a parabola.</p>"),
        dict(ch=5, no=4, t="MCQ", m=1,
             q="A block is placed on a table. The reaction force will be:",
             o="Downward, by the table|Downward, by the block|Upward, by the table|Upward, by the block",
             a="<p><b>(c) Upward, by the table.</b> The block presses the table down with its weight; the table "
               "exerts an equal and opposite normal reaction <b>R = mg upward on the block</b> (Newton's third law).</p>"),
        dict(ch=6, no=5, t="MCQ", m=1,
             q="The value of the coefficient of restitution for a perfectly elastic collision is:",
             o="1|0|\u221e|\u22121",
             a="<p><b>(a) 1.</b> e = (velocity of separation)/(velocity of approach). For a perfectly elastic "
               "collision both momentum and kinetic energy are conserved &rArr; e = 1. For a perfectly inelastic "
               "collision e = 0.</p>"),
        dict(ch=6, no=6, t="FILL", m=1, q="Einstein's mass&ndash;energy relation is ______ .",
             a="<p><b>E = mc&sup2;</b> (mass can be converted into energy and vice versa; c = 3 &times; 10&#8313; m/s). "
               "1 u of mass &hArr; 931.5 MeV of energy.</p>"),
        dict(ch=2, no=7, t="FILL", m=1, q="1 joule is equal to ______ erg.",
             a="<p><b>1 J = 10&#8311; erg.</b> 1 J = 1 kg m&sup2; s&#8315;&sup2; and 1 erg = 1 g cm&sup2; s&#8315;&sup2; "
               "= 10&#8315;&#8311; J.</p>"),
        dict(ch=3, no=8, t="FILL", m=1, q="A vehicle's speedometer measures ______ .",
             a="<p><b>Instantaneous speed</b> (the magnitude of instantaneous velocity at that moment).</p>"),
        dict(ch=4, no=9, t="TF", m=1, q="The dot product of two vectors is a vector. (True / False)",
             a="<p><b>False.</b> A &middot; B = AB cos&theta; is a <b>scalar</b>. It is the cross product "
               "A &times; B that is a vector.</p>"),
        dict(ch=3, no=10, t="TF", m=1, q="The slope of a velocity&ndash;time curve represents displacement. (True / False)",
             a="<p><b>False.</b> Slope of a v&ndash;t graph = <b>acceleration</b>. The <b>area</b> under the v&ndash;t "
               "graph gives the displacement.</p>"),
        dict(ch=2, no=11, t="TF", m=1,
             q="The dimensions of a physical quantity change in different systems of units. (True / False)",
             a="<p><b>False.</b> Dimensions depend only on the nature of the quantity, not on the system of units. "
               "Force is [M L T&#8315;&sup2;] in SI, CGS and every other system.</p>"),
        dict(ch=3, no=12, t="VSA", m=1, q="What is negative acceleration called?",
             a="<p><b>Retardation (deceleration).</b> When the velocity of a body decreases with time, a is opposite "
               "to v &rArr; a is negative, e.g. a body thrown up, brakes applied to a car.</p>"),
        dict(ch=4, no=13, t="VSA", m=1, q="What is a null vector?",
             a="<p>A vector whose <b>magnitude is zero</b> and whose <b>direction is undefined</b> (indeterminate). "
               "It is written as <b>0</b>; e.g. A + (&minus;A) = 0, and the net displacement of a body that returns "
               "to its starting point.</p>"),
        dict(ch=6, no=14, t="VSA", m=1, q="Write the number of joules in 1 kWh.",
             a="<p><b>1 kWh = 3.6 &times; 10&#8310; J.</b> 1 kWh = 1000 W &times; 3600 s = 3.6 &times; 10&#8310; J "
               "(one commercial unit of electrical energy).</p>"),
        dict(ch=6, no=15, t="VSA", m=2, q="Define conservative and non-conservative forces.",
             a="<p><b>Conservative force:</b> the work done in moving a body between two points is independent of the "
               "path, and the work done in a closed path is zero. Examples: gravitational force, spring (elastic) force, "
               "electrostatic force.</p>"
               "<p><b>Non-conservative (dissipative) force:</b> work done depends on the path and is not zero around a "
               "closed loop; mechanical energy is lost as heat or sound. Examples: friction, viscous drag, air resistance.</p>"),
        dict(ch=5, no=16, t="VSA", m=2, q="Why is Newton's first law of motion called the law of inertia?",
             a="<p>Because it defines the property of <b>inertia</b> &mdash; the inability of a body to change its state "
               "of rest or of uniform motion by itself. A body continues in its state unless an external unbalanced force "
               "acts on it; the larger the mass, the larger the inertia. Hence the first law is also called the law of inertia, "
               "and it also defines the inertial frame and the qualitative idea of force.</p>"),
        dict(ch=4, no=17, t="VSA", m=2, q="State the parallelogram law of addition of vectors.",
             a="<p>If two vectors <b>A</b> and <b>B</b> acting at a point are represented in magnitude and direction by the "
               "two adjacent sides of a parallelogram drawn from that point, then their <b>resultant R</b> is represented in "
               "magnitude and direction by the diagonal of the parallelogram passing through that point.</p>"
               "<p><span class='fx'>R = &radic;(A&sup2; + B&sup2; + 2AB cos&theta;)</span>, and "
               "<span class='fx'>tan&alpha; = B sin&theta; / (A + B cos&theta;)</span>.</p>"),
        dict(ch=3, no=18, t="VSA", m=2, q="Write the difference between distance and displacement.",
             a="<p><b>Distance:</b> total length of the actual path travelled; a <b>scalar</b>; always positive; "
               "can never be zero for a moving body; depends on the path.</p>"
               "<p><b>Displacement:</b> the shortest straight line from the initial to the final position, with direction; "
               "a <b>vector</b>; can be positive, negative or zero; independent of the path.</p>"
               "<p>Magnitude of displacement &le; distance; they are equal only for straight-line motion without turning back.</p>"),
        dict(ch=2, no=19, t="SA", m=2, q="Write down the uses of dimensional analysis.",
             a="<p><b>1. To check the correctness of a physical relation</b> (principle of homogeneity) &mdash; e.g. verify "
               "v = u + at or T = 2&pi;&radic;(l/g).</p>"
               "<p><b>2. To derive relations between physical quantities</b> &mdash; e.g. the period of a simple pendulum, "
               "F = mv&sup2;/r for circular motion.</p>"
               "<p><b>3. To convert the value of a physical quantity from one system of units to another</b> &mdash; "
               "n&#8321;[M&#8321;L&#8321;T&#8321;] = n&#8322;[M&#8322;L&#8322;T&#8322;], e.g. 1 J = 10&#8311; erg.</p>"
               "<p><b>Limitation:</b> it cannot find dimensionless constants, and it fails if a quantity depends on more than "
               "three variables or on trigonometric / exponential functions.</p>"),
        dict(ch=2, no=20, t="SA", m=3, q="What is an error? Describe the different types of errors.",
             a="<p><b>Error</b> = the difference between the measured value and the true value of a physical quantity: "
               "e = measured value &minus; true value.</p>"
               "<p><b>1. Systematic errors</b> &mdash; of known origin, they affect all readings in one direction: "
               "instrumental (zero error, wear), imperfection in experimental technique, personal error (parallax, "
               "reaction time). They can be reduced by calibration and better technique.</p>"
               "<p><b>2. Random errors</b> &mdash; of unknown origin, equally likely to be positive or negative "
               "(fluctuation of temperature, vibration, reading between divisions). Reduced by taking a large number of "
               "readings and using the arithmetic mean.</p>"
               "<p><b>3. Least-count error</b> &mdash; the smallest value an instrument can measure; reduced by using a "
               "higher-precision instrument.</p>"
               "<p><b>Expression of errors:</b> absolute error |&Delta;a&#7522;|, mean absolute error &Delta;a&#7504;&#8338;&#8339;&#7518;, "
               "relative error &Delta;a&#7504;&#8338;&#8339;&#7518;/a&#7504;&#8338;&#8339;&#7518;, and percentage error "
               "(&Delta;a&#7504;&#8338;&#8339;&#7518;/a&#7504;&#8338;&#8339;&#7518;) &times; 100%.</p>"
               "<p><b>Combination:</b> for x = a &plusmn; b, &Delta;x = &Delta;a + &Delta;b; for products/quotients the "
               "relative errors add; for x = a&#8319; the fractional error is n times.</p>"),
        dict(ch=3, no=21, t="LA", m=3,
             q="For uniformly accelerated motion, derive the three equations of motion by the mathematical (calculus) method.",
             a="<p>Let a body start with initial velocity <b>u</b> and move with constant acceleration <b>a</b> for time t.</p>"
               "<p><b>(1) v = u + at.</b> a = dv/dt &rArr; dv = a dt. Integrating from 0 to t: "
               "<span class='fx'>&int;&#7518;&#8320; dv = a&int;&#7518;&#8320; dt &rArr; v &minus; u = at &rArr; v = u + at</span>.</p>"
               "<p><b>(2) x = ut + &frac12;at&sup2;.</b> v = dx/dt = u + at &rArr; dx = (u + at)dt. Integrating: "
               "<span class='fx'>x = ut + &frac12;at&sup2;</span> (x&#8320; = 0).</p>"
               "<p><b>(3) v&sup2; = u&sup2; + 2ax.</b> a = dv/dt = (dv/dx)(dx/dt) = v dv/dx &rArr; v dv = a dx. "
               "Integrating: <span class='fx'>v&sup2;/2 &minus; u&sup2;/2 = ax &rArr; v&sup2; = u&sup2; + 2ax</span>.</p>"
               "<p>Also, distance in the n&#7511;&#8338; second: x&#8345; = u + (a/2)(2n &minus; 1).</p>"),
        dict(ch=4, no=22, t="LA", m=3,
             q="For projectile motion, obtain the expressions for the time of flight (T), the maximum height (H) and the horizontal range (R).",
             a="<p>A body is projected with speed u at angle &theta; with the horizontal: u&#8339; = u cos&theta;, u&#7527; = u sin&theta;.</p>"
               "<p><b>Time of flight:</b> at y = 0, (u sin&theta;)T &minus; &frac12;gT&sup2; = 0 &rArr; "
               "<span class='fx'>T = 2u sin&theta;/g</span>.</p>"
               "<p><b>Maximum height:</b> at the top v&#7527; = 0 &rArr; 0 = u&sup2;sin&sup2;&theta; &minus; 2gH &rArr; "
               "<span class='fx'>H = u&sup2;sin&sup2;&theta;/2g</span>, reached at t = T/2.</p>"
               "<p><b>Horizontal range:</b> R = u&#8339; &times; T = u cos&theta; &times; (2u sin&theta;/g) &rArr; "
               "<span class='fx'>R = u&sup2; sin2&theta;/g</span>. R is maximum at &theta; = 45&deg;: "
               "<span class='fx'>R&#7504;&#8338;&#8347; = u&sup2;/g</span>, and then H = R/4.</p>"),
        dict(ch=5, no=23, t="LA", m=4,
             q="What do you understand by friction? Explain limiting friction, kinetic friction and rolling friction.",
             a="<p><b>Friction</b> is the opposing force that acts tangentially at the surface of contact between two bodies "
               "and opposes their relative motion (or the tendency of relative motion). f&#7504;&#8338;&#8347; = &mu;&#8339; N.</p>"
               "<p><b>1. Static friction</b> &mdash; acts when the body is at rest; it is self-adjusting (0 &le; f&#8347; &le; f&#7504;).</p>"
               "<p><b>2. Limiting friction (f&#7504;)</b> &mdash; the <b>maximum</b> value of static friction, just before the body "
               "starts sliding. f&#7504; = &mu;&#8347;N, where &mu;&#8347; is the coefficient of static friction; it is independent of the "
               "area of contact and depends on the nature and roughness of the surfaces.</p>"
               "<p><b>3. Kinetic (dynamic) friction</b> &mdash; acts when the body is actually sliding: f&#8342; = &mu;&#8342;N, with "
               "&mu;&#8342; &lt; &mu;&#8347;. It has two parts &mdash; sliding friction and rolling friction &mdash; and is nearly "
               "independent of the speed of sliding.</p>"
               "<p><b>4. Rolling friction</b> &mdash; the resistance to the rolling of a body (wheel, ball) over a surface; it arises "
               "from deformation at the contact and is <b>much smaller than sliding friction</b>, which is why wheels and ball bearings are used.</p>"
               "<p><b>Angle of friction:</b> tan&lambda; = &mu;&#8347;. <b>Angle of repose:</b> tan&theta; = &mu;&#8347; for a body just "
               "about to slide down an incline.</p>"),
        dict(ch=6, no=24, t="LA", m=4,
             q="What is kinetic energy? Prove that the kinetic energy of a body is K = &frac12;mv&sup2;, and explain the work&ndash;energy theorem.",
             a="<p><b>Kinetic energy</b> is the energy possessed by a body by virtue of its motion: "
               "<span class='fx'>K = &frac12;mv&sup2; = p&sup2;/2m</span>. It is a scalar, its SI unit is the joule, "
               "and it can never be negative.</p>"
               "<p><b>Derivation (work&ndash;energy theorem).</b> Let a constant force F act on a mass m and move it through dx, "
               "changing the speed from u to v. Work done W = &int;F dx = &int;m(dv/dt)dx = &int;m v dv "
               "= <span class='fx'>&frac12;mv&sup2; &minus; &frac12;mu&sup2;</span>.</p>"
               "<p>If the body starts from rest (u = 0), W = &frac12;mv&sup2; = kinetic energy. Hence the <b>work&ndash;energy theorem: "
               "the work done by the net force on a body equals the change in its kinetic energy, W&#7524;&#8338;&#7524; = &Delta;K = K&#8337; &minus; K&#7522;.</b></p>"
               "<p>In differential form dW = F&middot;dx = m v dv &rArr; dW/dt = F&middot;v = power.</p>"),
        dict(ch=5, no=25, t="ESSAY", m=5,
             q="State the law of conservation of linear momentum and, using it, deduce Newton's third law of motion.",
             a="<p><b>Law of conservation of momentum:</b> if no external force acts on a system, the total linear momentum of the "
               "system remains constant. From Newton's second law, F&#8338;&#8349;&#7524; = dP/dt; for F&#8338;&#8349;&#7524; = 0, dP/dt = 0 "
               "&rArr; P = constant.</p>"
               "<p><b>Derivation for two bodies.</b> Let masses m&#8321; and m&#8322; with velocities u&#8321; and u&#8322; (u&#8321; &gt; u&#8322;) "
               "collide for a time &Delta;t. During the collision m&#8321; exerts force F&#8321;&#8322; on m&#8322; and m&#8322; exerts "
               "F&#8322;&#8321; on m&#8321;. Impulse on m&#8321; = F&#8322;&#8321;&Delta;t = m&#8321;v&#8321; &minus; m&#8321;u&#8321; and on "
               "m&#8322; = F&#8321;&#8322;&Delta;t = m&#8322;v&#8322; &minus; m&#8322;u&#8322;.</p>"
               "<p>Since no external force acts, total momentum is conserved: m&#8321;u&#8321; + m&#8322;u&#8322; = m&#8321;v&#8321; + m&#8322;v&#8322; "
               "&rArr; m&#8321;(v&#8321; &minus; u&#8321;) = &minus;m&#8322;(v&#8322; &minus; u&#8322;) &rArr; "
               "<span class='fx'>F&#8322;&#8321; = &minus;F&#8321;&#8322;</span>.</p>"
               "<p>That is exactly <b>Newton's third law</b>: to every action there is an equal and opposite reaction. "
               "The same argument gives the recoil of a gun, rocket propulsion and the motion of a boat when a person jumps out.</p>"),
    ]},

    "HY24A": {"label": "HY 2023-24 (14/07/2024)", "year": 2024, "kind": "Half-yearly",
              "marks": "50 marks", "qs": [
        dict(ch=2, no=1, t="MCQ", m=1, q="One nanometre is equal to:",
             o="10\u207b\u2076 m|10\u207b\u2079 m|10\u207b\u00b9\u00b2 m|10\u207b\u00b9\u2075 m",
             a="<p><b>(b) 10&#8315;&#8313; m.</b> nano = 10&#8315;&#8313;. (femto = 10&#8315;&sup1;&#8309;, "
               "pico = 10&#8315;&sup1;&sup2;, micro = 10&#8315;&#8310;, angstrom = 10&#8315;&sup1;&#8308; m.)</p>"),
        dict(ch=2, no=2, t="MCQ", m=1,
             q="If the graph between two physical quantities is a straight line passing through the origin, then the two quantities are:",
             o="Constant|Equal|Directly proportional|Inversely proportional",
             a="<p><b>(c) Directly proportional.</b> A straight line through the origin means y = kx &rArr; y &prop; x. "
               "(A straight line with a non-zero intercept means y = mx + c, i.e. not strictly proportional.)</p>"),
        dict(ch=4, no=3, t="MCQ", m=1, q="The unit vector along 2\u00ee + 3\u0135 + 4\u0062 is:",
             o="(2\u00ee + 3\u0135 + 4\u0062)/\u221a29|(2\u00ee + 3\u0135 + 4\u0062)/29|(2\u00ee + 3\u0135 + 4\u0062)/5|\u00ee + \u0135 + \u0062",
             a="<p><b>(a) (2&#238; + 3&#301; + 4&#380;)/&radic;29.</b> |A| = &radic;(4 + 9 + 16) = &radic;29 and "
               "A&#770; = A/|A|.</p>"),
        dict(ch=5, no=4, t="MCQ", m=1, q="1 kilogram-weight is equal to:",
             o="1 N|9.8 N|98 N|980 N",
             a="<p><b>(b) 9.8 N.</b> 1 kg-wt = mg = 1 &times; 9.8 = 9.8 N. (1 g-wt = 980 dyne.)</p>"),
        dict(ch=6, no=5, t="MCQ", m=1,
             q="If the linear momentum of a particle is p, its kinetic energy is:",
             o="p\u00b2/2m|p/2m|2m/p\u00b2|p\u00b2m/2",
             a="<p><b>(a) p&sup2;/2m.</b> K = &frac12;mv&sup2; = (mv)&sup2;/2m = <span class='fx'>p&sup2;/2m</span>. "
               "So if momentum is doubled, K becomes four times; if K is doubled, p becomes &radic;2 times.</p>"),
        dict(ch=7, no=6, t="MCQ", m=1,
             q="In the absence of an external force, the velocity of the centre of mass of a system:",
             o="Will be zero|Will be constant|Will increase|Will decrease",
             a="<p><b>(b) Will be constant.</b> F&#8338;&#8349;&#7524; = M a&#7508;&#7504; = M dv&#7508;&#7504;/dt; for F&#8338;&#8349;&#7524; = 0, "
               "a&#7508;&#7504; = 0 &rArr; v&#7508;&#7504; = constant (internal forces cannot change v&#7508;&#7504;). "
               "If the CM was at rest it stays at rest.</p>"),
        dict(ch=10, no=7, t="MCQ", m=1, q="At the critical temperature, the surface tension of a liquid:",
             o="Becomes infinite|Becomes zero|Remains positive|Becomes negative",
             a="<p><b>(b) Becomes zero.</b> At the critical temperature the meniscus between liquid and vapour disappears, "
               "the latent heat of vaporisation becomes zero and surface tension S &rarr; 0 &mdash; that is why hot water "
               "washes better and droplets form only below T&#7508;.</p>"),
        dict(ch=2, no=8, t="MCQ", m=1, q="The dimensions of work are:",
             o="[M L T\u207b\u00b2]|[M\u207b\u00b9 L\u00b3 T\u207b\u00b2]|[M L\u00b2 T\u207b\u00b2]|[M L\u00b2 T\u207b\u00b9]",
             a="<p><b>(c) [M L&sup2; T&#8315;&sup2;].</b> W = F &times; s &rArr; [MLT&#8315;&sup2;][L]. The same dimensions belong to "
               "energy, torque and heat. ([MLT&#8315;&sup1;] = momentum, [M&#8315;&sup1;L&sup3;T&#8315;&sup2;] = G.)</p>"),
        dict(ch=9, no=9, t="FILL", m=1, q="When a solid is compressed (pressed), the potential energy of its atoms ______ .",
             a="<p><b>Increases.</b> Compression decreases the interatomic distance below the equilibrium distance r&#8320;, "
               "strong repulsive forces come into play and the work done in compressing is stored as potential energy.</p>"),
        dict(ch=7, no=10, t="FILL", m=1,
             q="The centre of mass of a system of particles of equal mass is located at their ______ .",
             a="<p><b>Geometrical centre</b> (the mean of their position vectors): R&#7508;&#7504; = (&Sigma;m&#7522;r&#7522;)/&Sigma;m&#7522; "
               "= (r&#8321; + r&#8322; + &hellip; + r&#8345;)/n when all masses are equal.</p>"),
        dict(ch=4, no=11, t="FILL", m=1,
             q="If A and B are two vectors and the angle between them is &theta;, then A &middot; B = ______ .",
             a="<p><b>A &middot; B = AB cos&theta;</b> (a scalar). Special cases: &theta; = 0&deg; &rArr; AB; "
               "&theta; = 90&deg; &rArr; 0 (perpendicular vectors); &theta; = 180&deg; &rArr; &minus;AB; and A &middot; A = A&sup2;.</p>"),
        dict(ch=4, no=12, t="FILL", m=1,
             q="In projectile motion under gravity, the horizontal component of velocity ______ .",
             a="<p><b>Remains constant (u cos&theta;)</b>, because there is no acceleration in the horizontal direction; "
               "only the vertical component changes (v&#7527; = u sin&theta; &minus; gt). At the maximum height the speed of "
               "the projectile is u cos&theta;.</p>"),
        dict(ch=2, no=13, t="VSA", m=1, q="How many significant figures are there in the number 0.00031?",
             a="<p><b>Two</b> (3 and 1). Leading zeros only locate the decimal point and are never significant.</p>"),
        dict(ch=2, no=14, t="VSA", m=1, q="What is the unit of Planck's constant?",
             a="<p><b>J s</b> (kg m&sup2; s&#8315;&sup1;); its dimensional formula is [M L&sup2; T&#8315;&sup1;] &mdash; the same as "
               "angular momentum. h = 6.626 &times; 10&#8315;&sup3;&#8308; J s.</p>"),
        dict(ch=3, no=15, t="VSA", m=1, q="What does the slope of a velocity&ndash;time graph indicate?",
             a="<p><b>Acceleration</b> (a = dv/dt). A straight sloping line &rArr; uniform acceleration; a horizontal line &rArr; "
               "zero acceleration (uniform velocity); the <b>area</b> under the graph gives the displacement.</p>"),
        dict(ch=2, no=16, t="VSA", m=1, q="Write the dimensional formulae of momentum and of impulse.",
             a="<p><b>Momentum p = mv &rArr; [M L T&#8315;&sup1;]</b> and <b>impulse J = F &times; t &rArr; [M L T&#8315;&sup1;]</b> "
               "&mdash; both are the same, since impulse = change in momentum. SI unit of both: N s (kg m/s).</p>"),
        dict(ch=3, no=17, t="VSA", m=1, q="Write all three equations of uniformly accelerated motion.",
             a="<p><span class='fx'>(1) v = u + at &nbsp; (2) x = ut + &frac12;at&sup2; &nbsp; (3) v&sup2; = u&sup2; + 2ax</span>. "
               "Also x&#8345; = u + (a/2)(2n &minus; 1) for the n&#7511;&#8338; second. For a freely falling body take u = 0, a = g; "
               "for a body thrown up take a = &minus;g.</p>"),
        dict(ch=6, no=18, t="VSA", m=1, q="What is the elastic potential energy of a stretched spring?",
             a="<p><span class='fx'>U = &frac12;kx&sup2;</span> per unit length of spring constant k stretched (or compressed) by x "
               "&mdash; the work done against the restoring force F = &minus;kx. Energy density in a stretched wire = &frac12; &times; stress &times; strain.</p>"),
        dict(ch=8, no=19, t="VSA", m=1,
             q="How will the escape velocity change if the mass of the satellite is doubled?",
             a="<p><b>No change.</b> v&#8338; = &radic;(2GM/R) = &radic;(2gR) &mdash; it is independent of the mass of the projected "
               "body. For the earth v&#8338; = 11.2 km/s whatever the mass of the satellite.</p>"),
        dict(ch=10, no=20, t="VSA", m=1, q="What is Stokes' formula (Stokes' law)?",
             a="<p>The viscous drag on a small sphere of radius r moving with speed v through a fluid of viscosity &eta; is "
               "<span class='fx'>F = 6&pi;&eta;rv</span>. Terminal velocity: <span class='fx'>v&#7524; = 2r&sup2;(&rho; &minus; &sigma;)g/9&eta;</span> "
               "&rArr; v&#7524; &prop; r&sup2; and v&#7524; &prop; 1/&eta;.</p>"),
        dict(ch=10, no=21, t="SA", m=2, q="What is turbulent flow?",
             a="<p>A flow in which the velocity of the fluid particles at a point changes irregularly with time, eddies and "
               "vortices are formed and the streamlines cross each other &mdash; the flow is not steady and much energy is "
               "dissipated. It sets in when the <b>Reynolds number Re = &rho;vd/&eta; exceeds about 2000</b> (for water in a pipe "
               "Re &gt; 4000 is fully turbulent). Example: rapids in a river, smoke rising and breaking into swirls.</p>"),
        dict(ch=8, no=22, t="SA", m=2, q="Mention Kepler's laws of planetary motion.",
             a="<p><b>1. Law of orbits:</b> every planet revolves around the sun in an elliptical orbit with the sun at one focus.</p>"
               "<p><b>2. Law of areas:</b> the line joining the sun and a planet sweeps out equal areas in equal intervals of time "
               "&rArr; dA/dt = L/2m = constant (angular momentum is conserved); the planet moves faster near perihelion.</p>"
               "<p><b>3. Law of periods:</b> the square of the time period is proportional to the cube of the semi-major axis, "
               "<span class='fx'>T&sup2; &prop; a&sup3;</span>, i.e. T&sup2; = (4&pi;&sup2;/GM)a&sup3;.</p>"),
        dict(ch=11, no=23, t="SA", m=2,
             q="Write Newton's law of cooling and state the conditions (restrictions) for it.",
             a="<p><b>Law:</b> the rate of loss of heat of a body is directly proportional to the difference between its mean "
               "temperature and the temperature of the surroundings, provided the difference is small: "
               "<span class='fx'>dQ/dt = &minus;k(T&#8322; &minus; T&#7522;)</span>, i.e. "
               "<span class='fx'>&minus;dT/dt = K(T &minus; T&#8320;)</span>.</p>"
               "<p><b>Conditions:</b> (1) T &minus; T&#8320; must be small (usually &le; 30 &deg;C); (2) heat loss must be mainly by "
               "convection and the surrounding temperature must remain constant; (3) the body must be uniformly hot and its "
               "surface conditions unchanged during cooling. In average form: (T&#8321; &minus; T&#8322;)/t = K[(T&#8321; + T&#8322;)/2 &minus; T&#8320;].</p>"),
        dict(ch=9, no=24, t="SA", m=2, q="Define stress and strain and write their units.",
             a="<p><b>Stress</b> = restoring force per unit area of cross-section, <span class='fx'>&sigma; = F/A</span>. "
               "SI unit <b>N m&#8315;&sup2; (pascal)</b>, dimensions [M L&#8315;&sup1; T&#8315;&sup2;]. Types: longitudinal "
               "(normal) stress, tangential (shearing) stress and hydraulic (volume) stress.</p>"
               "<p><b>Strain</b> = change in dimension/original dimension, <span class='fx'>&epsilon; = &Delta;L/L</span>. "
               "It is a <b>dimensionless ratio with no unit</b>. Types: longitudinal, shearing and volume strain.</p>"),
        dict(ch=7, no=25, t="SA", m=2,
             q="Why is the handle of a hand pump made long, while the handle of a screwdriver is made wide?",
             a="<p>Because <b>&tau; = F &times; r ( = rF sin&theta;)</b>. To produce the same turning effect (torque) a "
               "<b>larger perpendicular distance r needs a smaller force</b>.</p>"
               "<p>A long pump handle gives a large r, so a small downward force produces a large torque. A wide screwdriver "
               "handle increases the radius at which the fingers apply the tangential frictional force, so the couple (and "
               "hence the torque) is larger for the same grip force. This is also why a long spanner, a door handle far from "
               "the hinges and a heavy flywheel rim are used.</p>"),
        dict(ch=6, no=26, t="SA", m=2, q="Write the main characteristics of potential energy.",
             a="<p><b>1.</b> It is possessed by a body by virtue of its position or configuration (a stretched spring, a body "
               "raised to a height, a compressed gas).</p>"
               "<p><b>2.</b> It is defined only for a <b>conservative force</b>: U = &minus;&int;F&middot;dx, and "
               "F = &minus;dU/dx. For friction no potential energy can be defined.</p>"
               "<p><b>3.</b> It is a <b>scalar</b>; SI unit joule, dimensions [M L&sup2; T&#8315;&sup2;].</p>"
               "<p><b>4.</b> Its value depends on the chosen <b>reference (zero) level</b>, so it can be negative; only the "
               "<b>change</b> in potential energy has physical meaning.</p>"
               "<p><b>5.</b> For a system of particles it is shared (e.g. gravitational U = &minus;GMm/r belongs to the "
               "earth&ndash;body system). Forms: gravitational U = mgh, elastic U = &frac12;kx&sup2;.</p>"),
        dict(ch=7, no=28, t="SA", m=2,
             q="Find the moment of inertia of a thin ring about an axis touching its circumference (a tangent) and lying in the plane of the ring.",
             a="<p>For a thin ring of mass M and radius R: about a diameter I&#8339; = &frac12;MR&sup2; "
               "(since I&#8339; = I&#8347; = &frac12;MR&sup2; and I&#8350; = I&#8339; + I&#8347; = MR&sup2;).</p>"
               "<p>By the <b>parallel-axis theorem</b>, about a tangent in the plane of the ring: "
               "<span class='fx'>I = I&#8339; + MR&sup2; = &frac12;MR&sup2; + MR&sup2; = (3/2)MR&sup2;</span>. "
               "(About a tangent perpendicular to the plane: I = I&#8350; + MR&sup2; = 2MR&sup2;.)</p>"),
        dict(ch=3, no=29, t="SA", m=2,
             q="Explain the difference between instantaneous velocity and instantaneous acceleration.",
             a="<p><b>Instantaneous velocity</b> = the velocity of the body at a particular instant, "
               "<span class='fx'>v = lim&#8338;&#8346;&#8320; &Delta;x/&Delta;t = dx/dt</span>; it is a vector along the tangent to the path, "
               "SI unit m/s. It is the slope of the x&ndash;t graph at that instant.</p>"
               "<p><b>Instantaneous acceleration</b> = the rate of change of velocity at that instant, "
               "<span class='fx'>a = dv/dt = d&sup2;x/dt&sup2;</span>, SI unit m/s&sup2;; it is the slope of the v&ndash;t graph.</p>"
               "<p>Difference: v tells how fast the position changes, a tells how fast v changes. v can be zero while a is "
               "non-zero (a body at the top of its vertical flight: v = 0, a = g), and a can be zero while v is non-zero "
               "(uniform motion).</p>"),
        dict(ch=5, no=30, t="SA", m=2, q="Write the laws of friction.",
             a="<p><b>1.</b> Friction always acts tangentially at the surface of contact and opposes the relative motion "
               "(or the tendency of motion).</p>"
               "<p><b>2.</b> Limiting friction is directly proportional to the normal reaction: f&#7504; = &mu;&#8339;N; "
               "&mu; depends only on the nature and state (polish) of the two surfaces.</p>"
               "<p><b>3.</b> Limiting friction is <b>independent of the area</b> of contact (for a given normal reaction).</p>"
               "<p><b>4.</b> Kinetic friction is slightly less than limiting friction (&mu;&#8342; &lt; &mu;&#8347;) and is "
               "almost independent of the velocity of sliding.</p>"
               "<p><b>5.</b> Rolling friction is much smaller than sliding friction for the same pair of surfaces.</p>"),
        dict(ch=7, no=31, t="LA", m=4,
             q="Establish the relation between torque and angular momentum, and hence obtain &tau; = I&alpha;.",
             a="<p><b>Angular momentum</b> of a particle: <span class='fx'>L = r &times; p</span>, |L| = rp sin&theta;, "
               "direction by the right-hand screw rule; for a rigid body rotating about a fixed axis L = I&omega;.</p>"
               "<p><b>Torque:</b> <span class='fx'>&tau; = r &times; F</span>.</p>"
               "<p>Differentiating L: dL/dt = d(r &times; p)/dt = (dr/dt) &times; p + r &times; (dp/dt) = v &times; mv + r &times; F. "
               "The first term is zero because v and p are parallel, so "
               "<span class='fx'>&tau; = dL/dt</span> &mdash; the rotational form of Newton's second law.</p>"
               "<p>For a rigid body about a fixed axis L = I&omega; and I is constant, so &tau; = I(d&omega;/dt) = "
               "<span class='fx'>I&alpha;</span>. Consequence: if &tau;&#8338;&#8349;&#7524; = 0 then L = constant &mdash; the law of "
               "conservation of angular momentum (a spinning skater pulling the arms in, a diver, the whirling of a stone).</p>"),
        dict(ch=11, no=32, t="LA", m=4, q="(i) State Wien's displacement law. (ii) State Stefan's law.",
             a="<p><b>(i) Wien's displacement law:</b> the wavelength &lambda;&#7504; at which the intensity of radiation emitted by a "
               "black body is maximum is inversely proportional to its absolute temperature: "
               "<span class='fx'>&lambda;&#7504; T = b = 2.898 &times; 10&#8315;&sup3; m K</span>. Hotter bodies look bluer; this law is "
               "used to estimate the surface temperature of stars.</p>"
               "<p><b>(ii) Stefan's law (Stefan&ndash;Boltzmann law):</b> the total radiant energy emitted per unit area per unit "
               "time by a black body is proportional to the fourth power of its absolute temperature: "
               "<span class='fx'>E = &sigma;T&#8308;</span>, with &sigma; = 5.67 &times; 10&#8315;&#8312; W m&#8315;&sup2; K&#8315;&#8308;. "
               "For a real body E = e&sigma;T&#8308; (e = emissivity), and for a body at T in surroundings at T&#8320; the net rate of "
               "loss is <span class='fx'>E = e&sigma;(T&#8308; &minus; T&#8320;&#8308;)</span>.</p>"),
        dict(ch=5, no=33, t="LA", m=4, q="Mention Newton's laws of motion and explain them in detail.",
             a="<p><b>First law (law of inertia):</b> a body continues in its state of rest or of uniform motion in a straight "
               "line unless acted upon by an external unbalanced force. It defines inertia (of rest, of motion and of direction) "
               "and the inertial frame of reference, and gives the qualitative definition of force.</p>"
               "<p><b>Second law:</b> the rate of change of linear momentum of a body is directly proportional to the applied "
               "force and takes place in the direction of the force: <span class='fx'>F = dp/dt = ma</span> for constant mass. "
               "It gives the quantitative measure of force (1 N = 1 kg m/s&sup2;), defines mass as inertial resistance, and covers "
               "variable-mass systems such as rockets (F = v&#7523;&#8338; dm/dt). Impulse J = F&Delta;t = &Delta;p.</p>"
               "<p><b>Third law:</b> to every action there is always an equal and opposite reaction; the two forces act on "
               "<b>different</b> bodies simultaneously, so they never cancel each other. Examples: walking, recoil of a gun, "
               "swimming, rocket propulsion, a book on a table.</p>"
               "<p>Consequences: conservation of linear momentum for an isolated system, and the equilibrium conditions "
               "&Sigma;F = 0 and &Sigma;&tau; = 0.</p>"),
        dict(ch=8, no=34, t="ESSAY", m=5,
             q="What is escape velocity? Prove that the velocity required to escape from the earth's gravity is 11.2 km/s.",
             a="<p><b>Escape velocity</b> is the minimum velocity with which a body must be projected from the surface of a planet "
               "so that it never returns (it just escapes the gravitational field).</p>"
               "<p><b>Derivation (energy method).</b> At the surface, total energy E = &frac12;mv&#8338;&sup2; &minus; GMm/R. "
               "At infinity both KE and PE become zero, so E = 0. Hence "
               "<span class='fx'>&frac12;mv&#8338;&sup2; = GMm/R &rArr; v&#8338; = &radic;(2GM/R) = &radic;(2gR)</span>.</p>"
               "<p>For the earth: g = 9.8 m/s&sup2;, R = 6.4 &times; 10&#8310; m &rArr; "
               "v&#8338; = &radic;(2 &times; 9.8 &times; 6.4 &times; 10&#8310;) = 1.12 &times; 10&#8308; m/s = <b>11.2 km/s</b>.</p>"
               "<p><b>Properties:</b> independent of the mass of the body and of the angle of projection; depends only on the "
               "mass and radius of the planet (v&#8338; &prop; &radic;(MR)); for the moon it is 2.3 km/s, which is why the moon "
               "has no atmosphere. Relation with orbital velocity: v&#8338; = &radic;2 v&#8342; = 1.414 v&#8342; (v&#8342; = &radic;(gR) = 7.9 km/s).</p>"),
        dict(ch=6, no=35, t="ESSAY", m=5,
             q="Explain inelastic collision and prove that kinetic energy is not conserved in an inelastic collision.",
             a="<p><b>Inelastic collision:</b> a collision in which the total <b>momentum is conserved</b> but the <b>kinetic "
               "energy is not</b> &mdash; part of the KE is converted into heat, sound, light or deformation energy. The "
               "coefficient of restitution 0 &le; e &lt; 1. In a <b>perfectly inelastic</b> collision the bodies stick together "
               "and move with a common velocity (e = 0) and the loss of KE is maximum.</p>"
               "<p><b>Proof of KE loss.</b> Bodies m&#8321; (velocity u&#8321;) and m&#8322; (velocity u&#8322;) collide and stick "
               "together, moving with v. By conservation of momentum: "
               "<span class='fx'>v = (m&#8321;u&#8321; + m&#8322;u&#8322;)/(m&#8321; + m&#8322;)</span>.</p>"
               "<p>K&#7522; = &frac12;m&#8321;u&#8321;&sup2; + &frac12;m&#8322;u&#8322;&sup2; and K&#8337; = &frac12;(m&#8321; + m&#8322;)v&sup2;. "
               "Substituting v and simplifying:</p>"
               "<p><span class='fx'>&Delta;K = K&#7522; &minus; K&#8337; = [m&#8321;m&#8322;/2(m&#8321; + m&#8322;)] (u&#8321; &minus; u&#8322;)&sup2;</span>, "
               "which is always positive when u&#8321; &ne; u&#8322;.</p>"
               "<p>So KE after the collision is always less than before: energy is not conserved as kinetic energy (though total "
               "energy, including heat and deformation, is conserved). For m&#8322; at rest: &Delta;K = &frac12; [m&#8321;m&#8322;/(m&#8321;+m&#8322;)] u&#8321;&sup2;.</p>"),
        dict(ch=6, no=36, t="ESSAY", m=5, q="Explain and derive the work&ndash;energy theorem.",
             a="<p><b>Statement:</b> the work done by the net force acting on a body is equal to the change in its kinetic energy, "
               "<span class='fx'>W = &Delta;K = K&#8337; &minus; K&#7522;</span>.</p>"
               "<p><b>Derivation.</b> For a body of mass m moving along x under a force F: "
               "W = &int;&#8339;&#7522;&#8345;&#8343; F dx = &int;m(dv/dt)dx = &int;m(dx/dt)dv = &int;m v dv "
               "= <span class='fx'>&frac12;m(v&sup2; &minus; u&sup2;)</span> = K&#8337; &minus; K&#7522;.</p>"
               "<p>The same result follows from v&sup2; = u&sup2; + 2as: multiplying by m/2 gives &frac12;mv&sup2; &minus; &frac12;mu&sup2; = mas = Fs = W.</p>"
               "<p><b>Discussion:</b> W &gt; 0 &rArr; KE increases (force along motion); W &lt; 0 &rArr; KE decreases (friction, "
               "braking). The theorem holds for variable forces and in three dimensions, W = &int;<b>F</b>&middot;d<b>r</b>. "
               "Power P = dW/dt = F&middot;v.</p>"
               "<p><b>Conservation of mechanical energy:</b> for conservative forces W = &minus;&Delta;U, so &Delta;K + &Delta;U = 0 "
               "&rArr; K + U = constant (a freely falling body, a simple pendulum, a spring&ndash;mass system).</p>"),
        dict(ch=8, no=37, t="ESSAY", m=5,
             q="Calculate the total energy of an orbiting satellite and define its binding energy.",
             a="<p>For a satellite of mass m in a circular orbit of radius r around the earth (mass M): "
               "gravitational force provides the centripetal force, GMm/r&sup2; = mv&#8342;&sup2;/r &rArr; "
               "<span class='fx'>v&#8342; = &radic;(GM/r) = &radic;(gR&sup2;/r)</span>.</p>"
               "<p><b>KE</b> = &frac12;mv&#8342;&sup2; = GMm/2r. &nbsp; <b>PE</b> = &minus;GMm/r. &nbsp; Hence</p>"
               "<p><span class='fx'>E&#8348; = KE + PE = &minus;GMm/2r = &minus;mgR&sup2;/2r = &minus;&frac12;mv&#8342;&sup2;</span> &mdash; negative, "
               "which means the satellite is bound to the earth. For r = R (just above the surface) E&#8348; = &minus;GMm/2R = &minus;mgR/2.</p>"
               "<p><b>Binding energy</b> = the minimum energy that must be supplied to the satellite to free it from the earth's "
               "field = &minus;E&#8348; = <span class='fx'>GMm/2r</span>; binding energy per unit mass = GM/2r = v&#8342;&sup2;/2.</p>"
               "<p>Also: T = 2&pi;r/v&#8342; = 2&pi;&radic;(r&sup3;/GM) &rArr; T&sup2; &prop; r&sup3; (Kepler's third law); a geostationary "
               "satellite has r &asymp; 42,000 km, h &asymp; 35,800 km, T = 24 h, v&#8342; &asymp; 3.1 km/s; a polar satellite has a low "
               "orbit. When a satellite is dragged by the atmosphere, r decreases, v&#8342; and KE increase while E&#8348; becomes more negative.</p>"),
        dict(ch=10, no=38, t="ESSAY", m=5,
             q="Explain with an example what is meant by viscosity. Describe the effect of temperature on viscosity.",
             a="<p><b>Viscosity</b> is the internal friction of a fluid: the property by which a layer of fluid opposes the "
               "relative motion of the adjacent layer. Example: honey flows slowly, water flows easily; a spinning top in air "
               "keeps moving for long, but stops quickly in water.</p>"
               "<p><b>Newton's law of viscous force:</b> for a velocity gradient dv/dx, the tangential force per unit area is "
               "<span class='fx'>F/A = &eta;(dv/dx)</span>, where &eta; is the coefficient of viscosity. SI unit: "
               "<b>poiseuille (Pa s) = N s m&#8315;&sup2;</b>; CGS unit poise (1 Pa s = 10 poise); dimensions [M L&#8315;&sup1; T&#8315;&sup1;]. "
               "&eta; of water &asymp; 10&#8315;&sup3; Pa s, air &asymp; 1.8 &times; 10&#8315;&#8309; Pa s.</p>"
               "<p><b>Velocity of flow between parallel layers</b> gives the parabolic profile; the viscous drag on a sphere is "
               "given by Stokes' law F = 6&pi;&eta;rv, leading to terminal velocity v&#7524; = 2r&sup2;(&rho; &minus; &sigma;)g/9&eta;.</p>"
               "<p><b>Effect of temperature:</b> in <b>liquids</b> viscosity <b>decreases</b> with a rise in temperature "
               "(the intermolecular cohesive forces weaken, so layers slide more easily &mdash; hot oil flows faster). In "
               "<b>gases</b> viscosity <b>increases</b> with temperature (molecular speeds increase, so more momentum is "
               "transferred between layers). For liquids &eta; &prop; e^(E/kT); for gases &eta; &prop; &radic;T. Viscosity of an "
               "ideal gas is independent of pressure.</p>"),
        dict(ch=10, no=39, t="ESSAY", m=5,
             q="What is capillarity? Mention practical examples based on capillarity.",
             a="<p><b>Capillarity</b> is the phenomenon of the rise (or fall) of a liquid in a very narrow tube when it is "
               "dipped in the liquid. The height is given by <b>Jurin's law</b>: "
               "<span class='fx'>h = 2S cos&theta;/(&rho;gr)</span>, where S is the surface tension, &theta; the angle of contact, "
               "&rho; the density and r the radius of the tube. Hence h &prop; 1/r &mdash; the narrower the tube, the higher the rise.</p>"
               "<p>If &theta; &lt; 90&deg; (water&ndash;glass, &theta; &asymp; 0) the liquid rises and the meniscus is concave; "
               "if &theta; &gt; 90&deg; (mercury&ndash;glass, &theta; &asymp; 140&deg;) the liquid is depressed and the meniscus is convex. "
               "For h &times; r = constant, and the energy required is supplied by the surface energy.</p>"
               "<p><b>Examples:</b> (1) oil rises up the wick of a lamp and water up a towel/blotting paper; (2) water reaches "
               "the leaves through the fine capillaries of a plant; (3) a mud-plastered wall dries because moisture is drawn "
               "out through capillaries, while damp-proof courses use porous material; (4) bricks, sponges and blotting paper "
               "absorb water; (5) in soldering, flux flows into the joint by capillarity; (6) mercury does not wet glass, so "
               "it is depressed in a thermometer's fine bore.</p>"),
    ]},
}
