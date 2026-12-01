# -*- coding: utf-8 -*-
"""RBSE Class 11 Physics — real paper question bank (Part B).
HY 2023-24 (13/09/2024, 50 marks) — transcribed from the scanned paper, English.
Fields: ch, no, t (MCQ/FILL/TF/VSA/SA/LA/ESSAY), m, q, o ("a|b|c|d"), a (HTML answer).
"""

PAPERS_B = {
    "HY24B": {"label": "HY 2023-24 (13/09/2024)", "year": 2024, "kind": "Half-yearly",
              "marks": "50 marks", "qs": [
        dict(ch=5, no=1, t="MCQ", m=1, q="The SI unit of force is:",
             o="Watt|Cubic metre|Newton second|Newton",
             a="<p><b>(d) Newton (N).</b> 1 N = 1 kg m s&#8315;&sup2;. Watt is the unit of power and N s is the unit of "
               "impulse/momentum.</p>"),
        dict(ch=3, no=2, t="MCQ", m=1, q="The slope of a velocity&ndash;time graph represents which physical quantity?",
             o="Acceleration|Velocity|Momentum|Force",
             a="<p><b>(a) Acceleration.</b> a = dv/dt = slope of the v&ndash;t graph; the area under it gives the displacement.</p>"),
        dict(ch=4, no=3, t="MCQ", m=1,
             q="What should be the angle of projection for the maximum horizontal range in projectile motion?",
             o="60\u00b0|90\u00b0|45\u00b0|30\u00b0",
             a="<p><b>(c) 45&deg;.</b> R = u&sup2;sin2&theta;/g is maximum when sin2&theta; = 1 &rArr; 2&theta; = 90&deg; &rArr; "
               "&theta; = 45&deg;; then R&#7504;&#8338;&#8347; = u&sup2;/g and H = R/4.</p>"),
        dict(ch=5, no=4, t="MCQ", m=1, q="One kilogram-weight is equal to:",
             o="1 newton|98 newton|9.8 newton|980 newton",
             a="<p><b>(c) 9.8 newton.</b> 1 kg-wt = mg = 1 &times; 9.8 N. (980 N would be 100 kg-wt.)</p>"),
        dict(ch=6, no=5, t="MCQ", m=1, q="The relationship between linear momentum p and kinetic energy K is:",
             o="K = p\u00b2/2m|K = p/2m|K = 2m/p\u00b2|K = 2p\u00b2m",
             a="<p><b>(a) K = p&sup2;/2m</b>, since p = mv &rArr; p&sup2;/2m = m&sup2;v&sup2;/2m = &frac12;mv&sup2; = K.</p>"),
        dict(ch=7, no=6, t="MCQ", m=1, q="The value of torque is maximum when the angle between F and r is:",
             o="0\u00b0|90\u00b0|180\u00b0|45\u00b0",
             a="<p><b>(b) 90&deg;.</b> &tau; = rF sin&theta; is maximum when sin&theta; = 1, i.e. the force is perpendicular "
               "to the position vector; &tau; = 0 when &theta; = 0&deg; or 180&deg; (force along r).</p>"),
        dict(ch=8, no=7, t="MCQ", m=1, q="What is the value of the escape velocity of an object from the earth's surface?",
             o="11.2 m/s|7.92 km/s|3.1 km/s|11.2 km/s",
             a="<p><b>(d) 11.2 km/s.</b> v&#8338; = &radic;(2gR) = &radic;(2 &times; 9.8 &times; 6.4 &times; 10&#8310;) = 11.2 km/s. "
               "(7.9 km/s is the orbital velocity near the surface and 3.1 km/s is the speed of a geostationary satellite.)</p>"),
        dict(ch=4, no=8, t="MCQ", m=1,
             q="If the horizontal component of a vector is A\u2093 and the vertical component is A\u1d65, the resultant of the vector is:",
             o="A\u2093 + A\u1d65|A\u2093\u00b2 + A\u1d65\u00b2|(A\u2093\u00b2 + A\u1d65\u00b2)\u00bd|(A\u2093\u00b2 \u2212 A\u1d65\u00b2)\u00bd",
             a="<p><b>(c) (A&#8339;&sup2; + A&#7527;&sup2;)&frac12;.</b> The two components are perpendicular, so by Pythagoras "
               "|A| = &radic;(A&#8339;&sup2; + A&#7527;&sup2;) and its direction is tan&theta; = A&#7527;/A&#8339;.</p>"),
        dict(ch=3, no=9, t="VSA", m=1,
             q="A particle moves with initial velocity u and uniform acceleration a. Describe the shape of its velocity&ndash;time graph.",
             a="<p>A <b>straight line with a positive slope</b> that cuts the velocity axis at u (not through the origin): "
               "v = u + at &rArr; slope = a, intercept = u. Area under the line = displacement = ut + &frac12;at&sup2;.</p>"),
        dict(ch=4, no=10, t="MCQ", m=1, q="Two vectors A and B will be perpendicular to each other if:",
             o="A\u00b7B = 0|A\u00d7B = 0|A\u00b7B > 0|A\u00b7B < 0",
             a="<p><b>(a) A &middot; B = 0.</b> A&middot;B = AB cos&theta; = 0 &rArr; &theta; = 90&deg;. "
               "(A &times; B = 0 means the vectors are parallel or antiparallel.)</p>"),
        dict(ch=2, no=11, t="FILL", m=1,
             q="In the international (SI) system of units there are in total ______ fundamental (base) quantities.",
             a="<p><b>Seven</b> &mdash; length (m), mass (kg), time (s), electric current (A), thermodynamic temperature (K), "
               "amount of substance (mol) and luminous intensity (cd).</p>"),
        dict(ch=9, no=12, t="FILL", m=1, q="Girders (beams) are made in the shape of the English letter ______ .",
             a="<p><b>I</b> (an I-shaped cross-section). It gives a large load-bearing surface with less material, increases "
               "the resistance to bending and keeps the depth large, since bending &prop; 1/depth&sup2;.</p>"),
        dict(ch=4, no=13, t="FILL", m=1, q="The speed of a projectile at the maximum height is ______ .",
             a="<p><b>u cos&theta;</b> (the horizontal component only). At the highest point the vertical component becomes zero, "
               "so the projectile has its minimum speed there and its velocity is perpendicular to the acceleration.</p>"),
        dict(ch=5, no=14, t="FILL", m=1, q="The motion of a rocket is based on Newton's ______ law of motion.",
             a="<p><b>Third</b> law (and the conservation of linear momentum). The gases are pushed backward, so the rocket "
               "gets an equal and opposite forward thrust F = v&#7523;&#8338;(dm/dt).</p>"),
        dict(ch=8, no=15, t="FILL", m=1, q="The value of the gravitational acceleration at the centre of the earth is ______ .",
             a="<p><b>Zero.</b> Inside the earth g&#8242; = g(r/R) (for uniform density), so at r = 0, g = 0; the pull from all "
               "directions cancels. Weight of a body at the centre is zero.</p>"),
        dict(ch=7, no=16, t="TF", m=1,
             q="The moment of inertia of a solid sphere about its diameter is (2/5)MR\u00b2. (True / False)",
             a="<p><b>True.</b> I = (2/5)MR&sup2; about any diameter; about a tangent I = (7/5)MR&sup2;. "
               "(A hollow sphere is (2/3)MR&sup2;, a disc (1/2)MR&sup2;, a ring MR&sup2;.)</p>"),
        dict(ch=7, no=17, t="TF", m=1,
             q="The presence of mass at the centre of mass of any object is compulsory. (True / False)",
             a="<p><b>False.</b> The centre of mass is a geometrical point that may lie where there is no mass at all &mdash; "
               "e.g. the centre of a ring, a bangle, a hollow sphere or a banana-shaped boomerang.</p>"),
        dict(ch=7, no=18, t="TF", m=1,
             q="The centre of mass and the centre of gravity coincide for an object of uniform mass density. (True / False)",
             a="<p><b>True.</b> When the density is uniform and g is the same everywhere in the body, the centre of mass and the "
               "centre of gravity are at the same point. They differ only for very large bodies where g varies (or in a "
               "non-uniform gravitational field).</p>"),
        dict(ch=9, no=19, t="TF", m=1,
             q="The elasticity of steel is higher than that of quartz. (True / False)",
             a="<p><b>False.</b> Quartz has a much larger Young's modulus (it deforms very little and regains its shape almost "
               "perfectly), so quartz is <b>more elastic</b> than steel. In physics 'more elastic' means a larger modulus, "
               "not more stretchable.</p>"),
        dict(ch=5, no=20, t="TF", m=1,
             q="The rate of change of momentum of any object is directly proportional to the applied force. (True / False)",
             a="<p><b>True.</b> This is exactly Newton's second law: F = dp/dt; for constant mass F = ma.</p>"),
        dict(ch=2, no=21, t="VSA", m=1, q="Write the dimensional formula of momentum.",
             a="<p><b>[M L T&#8315;&sup1;]</b>, since p = mv &rArr; kg &times; m/s.</p>"),
        dict(ch=2, no=22, t="VSA", m=1, q="How many significant figures are there in 12,400?",
             a="<p><b>Three</b> (1, 2 and 4). Trailing zeros in a whole number without a decimal point are not significant; "
               "written as 12400. or 1.2400 &times; 10&#8308; it would have five.</p>"),
        dict(ch=5, no=23, t="VSA", m=1, q="State Newton's third law of motion.",
             a="<p>To every action there is always an equal and opposite reaction: F&#8321;&#8322; = &minus;F&#8322;&#8321;. The two "
               "forces act simultaneously on two <b>different</b> bodies, so they do not cancel each other.</p>"),
        dict(ch=7, no=24, t="VSA", m=1, q="Define the velocity of the centre of mass.",
             a="<p><span class='fx'>V&#7508;&#7504; = (m&#8321;v&#8321; + m&#8322;v&#8322; + &hellip;)/(&Sigma;m&#7522;) = P&#7524;&#8342;&#7524;&#8338;&#8339;/M</span> "
               "&mdash; the total momentum of the system divided by its total mass, i.e. the velocity of the single point at "
               "which the whole mass may be assumed to be concentrated.</p>"),
        dict(ch=7, no=25, t="VSA", m=1,
             q="Write the relation between torque, moment of inertia and angular acceleration.",
             a="<p><span class='fx'>&tau; = I&alpha;</span> &mdash; the rotational analogue of F = ma; I is the rotational "
               "inertia and &alpha; = d&omega;/dt.</p>"),
        dict(ch=8, no=26, t="VSA", m=1, q="Write any one of Kepler's laws of planetary motion.",
             a="<p><b>Law of periods:</b> the square of the time period of a planet is directly proportional to the cube of the "
               "semi-major axis of its orbit, <span class='fx'>T&sup2; &prop; a&sup3;</span>. "
               "(Or the law of orbits: planets move in ellipses with the sun at one focus; or the law of areas: equal areas in "
               "equal times.)</p>"),
        dict(ch=8, no=27, t="VSA", m=1, q="Write the unit of the universal gravitational constant G.",
             a="<p><b>N m&sup2; kg&#8315;&sup2;</b> (SI); dimensional formula [M&#8315;&sup1;L&sup3;T&#8315;&sup2;]; "
               "G = 6.67 &times; 10&#8315;&sup1;&sup1; N m&sup2; kg&#8315;&sup2;.</p>"),
        dict(ch=8, no=28, t="VSA", m=1,
             q="If 10 g of gold is weighed at the equator and at the poles, where will it weigh more and why?",
             a="<p><b>At the poles.</b> Weight W = mg and g is larger at the poles (g&#8344; = g&#8338;&#8339;(1 + 2h/R) type "
               "corrections: the earth is flattened at the poles, so R is smaller, and there is no centrifugal reduction). "
               "At the equator g is reduced by &omega;&sup2;R &asymp; 0.034 m/s&sup2; and R is larger. The <b>mass</b> (10 g) "
               "stays the same everywhere.</p>"),
        dict(ch=9, no=29, t="VSA", m=1, q="Write Hooke's law.",
             a="<p>Within the elastic limit, the stress produced in a body is directly proportional to the strain: "
               "<span class='fx'>stress = Y &times; strain</span> (or F/A = Y &Delta;L/L), where Y is the modulus of elasticity. "
               "It fails beyond the proportional limit.</p>"),
        dict(ch=9, no=30, t="VSA", m=1, q="Draw the stress&ndash;strain curve for a ductile material (metal wire) and name its points.",
             a="<p>The curve rises linearly from O to the <b>proportional limit (P)</b> &mdash; Hooke's law holds &mdash; then to "
               "the <b>elastic limit / yield point (E)</b>, after which strain increases without extra load: the <b>permanent "
               "set</b> begins. Next comes the <b>ultimate tensile strength (S)</b> (maximum stress), then <b>necking</b> and the "
               "<b>fracture point (F)</b>. Ductile materials (mild steel, copper) show a long plastic region; brittle materials "
               "(glass, cast iron) fracture very close to the elastic limit.</p>"),
        dict(ch=2, no=31, t="SA", m=2,
             q="The kinetic energy of a particle is given by K = &frac12;mv&sup2;. Check the correctness of this equation by the dimensional method.",
             a="<p><b>LHS:</b> [K] = [energy] = [M L&sup2; T&#8315;&sup2;].</p>"
               "<p><b>RHS:</b> [&frac12;mv&sup2;] = [M][L T&#8315;&sup1;]&sup2; = [M L&sup2; T&#8315;&sup2;] (the number &frac12; is "
               "dimensionless).</p>"
               "<p>LHS = RHS, so by the <b>principle of homogeneity</b> the equation is dimensionally correct. (Note: dimensional "
               "correctness does not guarantee that the numerical factor &frac12; is right.)</p>"),
        dict(ch=4, no=32, t="SA", m=2,
             q="The force acting on a particle moving in a circular path depends on its mass m, velocity v and the radius r of the path. Derive the relation by the dimensional method.",
             a="<p>Let F = k m&#8319; v&#7499; r&#7498;. Writing dimensions: "
               "[M L T&#8315;&sup2;] = [M]&#8319;[L T&#8315;&sup1;]&#7499;[L]&#7498; = M&#8319; L&#7499;&#8314;&#7498; T&#8315;&#7499;.</p>"
               "<p>Comparing: a = 1; &minus;b = &minus;2 &rArr; b = 2; b + c = 1 &rArr; c = 1 &minus; 2 = &minus;1.</p>"
               "<p>So <span class='fx'>F = k mv&sup2;/r</span>; experiment (and theory) gives k = 1, i.e. the centripetal force "
               "F = mv&sup2;/r = m&omega;&sup2;r.</p>"),
        dict(ch=3, no=33, t="SA", m=2, q="Derive the first equation of motion (v = u + at) by the calculus method.",
             a="<p>a = dv/dt (constant) &rArr; dv = a dt. Integrating from t = 0 (v = u) to t (v = v): "
               "<span class='fx'>&int;&#7525;&#8344; dv = a &int;&#8320;&#7511; dt &rArr; v &minus; u = at &rArr; v = u + at</span>.</p>"),
        dict(ch=3, no=34, t="SA", m=2,
             q="An object moves with initial velocity u and uniform acceleration a. Find the distance covered by it in the n\u1d57\u02b0 second.",
             a="<p>Distance in the n&#7511;&#8338; second = distance in n seconds &minus; distance in (n &minus; 1) seconds:</p>"
               "<p><span class='fx'>x&#8345; = [un + &frac12;an&sup2;] &minus; [u(n&minus;1) + &frac12;a(n&minus;1)&sup2;] = u + (a/2)(2n &minus; 1)</span>.</p>"
               "<p>For a freely falling body (u = 0, a = g) the distances in successive seconds are in the ratio 1 : 3 : 5 : 7.</p>"),
        dict(ch=3, no=35, t="SA", m=2,
             q="A cycle starts from rest and attains a velocity of 20 m/s in 5 seconds. Calculate its acceleration and the distance covered.",
             a="<p>u = 0, v = 20 m/s, t = 5 s.</p>"
               "<p><b>a</b> = (v &minus; u)/t = 20/5 = <b>4 m/s&sup2;</b>.</p>"
               "<p><b>s</b> = ut + &frac12;at&sup2; = 0 + &frac12; &times; 4 &times; 25 = <b>50 m</b> "
               "(check: v&sup2; = u&sup2; + 2as &rArr; 400 = 2 &times; 4 &times; s &rArr; s = 50 m).</p>"),
        dict(ch=5, no=36, t="SA", m=2,
             q="A bullet of mass m is fired from an independent, stationary gun of mass M. Find the recoil velocity of the gun.",
             a="<p>Initially the total momentum is zero. Let the bullet leave with velocity v and the gun recoil with V. "
               "By conservation of momentum: 0 = mv + MV &rArr; <span class='fx'>V = &minus;mv/M</span>.</p>"
               "<p>The negative sign shows that the gun moves opposite to the bullet; a heavier gun recoils less. The same "
               "principle gives rocket propulsion, where V = v&#7523; ln(m&#8320;/m).</p>"),
        dict(ch=6, no=37, t="SA", m=2,
             q="The velocity of a car is increased from 5 m/s to 20 m/s. If the mass of the car is 450 kg, find the work done on it.",
             a="<p>By the work&ndash;energy theorem, W = &Delta;K = &frac12;m(v&sup2; &minus; u&sup2;).</p>"
               "<p>W = &frac12; &times; 450 &times; (20&sup2; &minus; 5&sup2;) = &frac12; &times; 450 &times; (400 &minus; 25) "
               "= &frac12; &times; 450 &times; 375 = <b>84,375 J &asymp; 8.44 &times; 10&#8308; J</b>.</p>"),
        dict(ch=7, no=38, t="SA", m=2, q="Derive the relation between torque and angular momentum.",
             a="<p>L = r &times; p. Differentiating with respect to time: dL/dt = (dr/dt) &times; p + r &times; (dp/dt) "
               "= v &times; mv + r &times; F = 0 + &tau;.</p>"
               "<p>Hence <span class='fx'>&tau; = dL/dt</span>. If the external torque is zero, L = constant (conservation of "
               "angular momentum), and for a rigid body &tau; = I&alpha;.</p>"),
        dict(ch=7, no=39, t="SA", m=2,
             q="Shaifali is swinging on a swing while sitting on it. If she suddenly stands up, what will be the effect on the motion of the swing and why?",
             a="<p>The <b>time period decreases</b>, so the swing moves faster (more swings per minute).</p>"
               "<p>Reason: on standing up her centre of mass rises, so the effective length l of the pendulum (from the point of "
               "suspension to the CM) becomes shorter. Since <span class='fx'>T = 2&pi;&radic;(l/g)</span> and T &prop; &radic;l, a "
               "smaller l gives a smaller T. Angular momentum is nearly conserved, so the angular speed increases.</p>"),
        dict(ch=8, no=40, t="SA", m=2, q="Derive the formula for the change in the acceleration due to gravity with height.",
             a="<p>At the surface g = GM/R&sup2;. At a height h above the surface, g&#8242; = GM/(R + h)&sup2;.</p>"
               "<p>&rArr; <span class='fx'>g&#8242;/g = R&sup2;/(R + h)&sup2; = 1/(1 + h/R)&sup2;</span>, so "
               "g&#8242; = g(1 + h/R)&#8315;&sup2;.</p>"
               "<p>If h &lt;&lt; R, by the binomial expansion <span class='fx'>g&#8242; &asymp; g(1 &minus; 2h/R)</span> &mdash; g "
               "decreases with height, becoming zero at an infinite distance and g/4 at h = R. Similarly, inside the earth "
               "g&#8242; = g(1 &minus; d/R) for depth d.</p>"),
        dict(ch=9, no=41, t="SA", m=2,
             q="A copper wire of length 6 m and cross-sectional area 1.2 cm\u00b2 is stretched by a force of 4.8 \u00d7 10\u2074 N. If Young's modulus of copper is 1.2 \u00d7 10\u00b9\u00b9 N/m\u00b2, calculate (a) the stress and (b) the strain.",
             a="<p>A = 1.2 cm&sup2; = 1.2 &times; 10&#8315;&#8308; m&sup2;, F = 4.8 &times; 10&#8308; N, Y = 1.2 &times; 10&sup1;&sup1; N/m&sup2;.</p>"
               "<p><b>(a) Stress</b> = F/A = 4.8 &times; 10&#8308; / 1.2 &times; 10&#8315;&#8308; = "
               "<b>4 &times; 10&#8312; N/m&sup2;</b>.</p>"
               "<p><b>(b) Strain</b> = stress/Y = 4 &times; 10&#8312; / 1.2 &times; 10&sup1;&sup1; = "
               "<b>3.33 &times; 10&#8315;&sup3;</b> (no unit).</p>"
               "<p>Extra: extension &Delta;L = strain &times; L = 3.33 &times; 10&#8315;&sup3; &times; 6 = <b>2 &times; 10&#8315;&sup2; m = 2 cm</b>.</p>"),
        dict(ch=4, no=42, t="LA", m=3,
             q="Find the magnitude and direction of the resultant R of two vectors A and B in terms of their magnitudes and the angle \u03b8 between them. Also find the magnitude when the vectors are (i) parallel, (ii) perpendicular and (iii) opposite.",
             a="<p>Let R make an angle &alpha; with A. Resolving B along and perpendicular to A: "
               "R cos&alpha; = A + B cos&theta; and R sin&alpha; = B sin&theta;.</p>"
               "<p>Squaring and adding: <span class='fx'>R = &radic;(A&sup2; + B&sup2; + 2AB cos&theta;)</span>; "
               "dividing: <span class='fx'>tan&alpha; = B sin&theta;/(A + B cos&theta;)</span>.</p>"
               "<p><b>(i) &theta; = 0&deg; (parallel):</b> R = A + B (maximum), along the two vectors.</p>"
               "<p><b>(ii) &theta; = 90&deg; (perpendicular):</b> R = &radic;(A&sup2; + B&sup2;), tan&alpha; = B/A.</p>"
               "<p><b>(iii) &theta; = 180&deg; (opposite):</b> R = |A &minus; B| (minimum), along the larger vector.</p>"
               "<p>Range: |A &minus; B| &le; R &le; A + B; R = &radic;2 A when A = B and &theta; = 90&deg;.</p>"),
        dict(ch=4, no=43, t="ESSAY", m=5,
             q="Prove that the path of projectile motion is parabolic. Derive the formulae for the time of flight and the horizontal range.",
             a="<p><b>Set-up.</b> A body is projected with speed u at angle &theta; to the horizontal. "
               "u&#8339; = u cos&theta; (constant, a&#8339; = 0) and u&#7527; = u sin&theta; (a&#7527; = &minus;g).</p>"
               "<p><b>Path.</b> x = (u cos&theta;)t &rArr; t = x/(u cos&theta;). Substituting in "
               "y = (u sin&theta;)t &minus; &frac12;gt&sup2;:</p>"
               "<p><span class='fx'>y = x tan&theta; &minus; (g x&sup2;)/(2u&sup2;cos&sup2;&theta;)</span> &mdash; of the form "
               "y = ax &minus; bx&sup2;, which is a <b>parabola</b>. Hence the trajectory of a projectile is parabolic.</p>"
               "<p><b>Time of flight:</b> put y = 0 at t = T: (u sin&theta;)T = &frac12;gT&sup2; &rArr; "
               "<span class='fx'>T = 2u sin&theta;/g</span>. Time to reach the highest point = T/2 = u sin&theta;/g.</p>"
               "<p><b>Horizontal range:</b> R = u&#8339; &times; T = u cos&theta; &times; 2u sin&theta;/g = "
               "<span class='fx'>u&sup2; sin2&theta;/g</span>. R is maximum at &theta; = 45&deg;: R&#7504;&#8338;&#8347; = u&sup2;/g. "
               "Complementary angles &theta; and (90&deg; &minus; &theta;) give the same range. Maximum height "
               "H = u&sup2;sin&sup2;&theta;/2g; at &theta; = 45&deg;, H = R/4.</p>"),
        dict(ch=4, no=44, t="ESSAY", m=5,
             q="Define centripetal force and write the formula for centripetal acceleration. Derive the formula for the maximum speed of a vehicle on a level (plane) circular road.",
             a="<p><b>Centripetal acceleration:</b> a body moving on a circle of radius r with constant speed v continuously "
               "changes the direction of its velocity, so it has an acceleration directed towards the centre: "
               "<span class='fx'>a&#7508; = v&sup2;/r = &omega;&sup2;r = v&omega;</span>.</p>"
               "<p><b>Centripetal force:</b> the force needed to produce this acceleration, directed along the radius towards the "
               "centre: <span class='fx'>F&#7508; = mv&sup2;/r = m&omega;&sup2;r</span>. It is not a new kind of force &mdash; it is "
               "supplied by tension (a stone whirled on a string), friction (a car on a level road), gravitation (a planet) or the "
               "normal reaction (a car on a banked road). It does no work because it is perpendicular to the displacement.</p>"
               "<p><b>Maximum speed on a level circular road.</b> For a car of mass m taking a turn of radius r, the required "
               "centripetal force comes from friction: mv&sup2;/r = f &le; &mu;&#8347;N = &mu;&#8347;mg. Hence "
               "<span class='fx'>v&#7504;&#8338;&#8347; = &radic;(&mu;&#8347;rg)</span> &mdash; independent of the mass of the vehicle. "
               "If v exceeds this, the car skids outward. That is why roads are banked: on a banked road of angle &theta;, "
               "v&#8342;&#8344;&#7524; = &radic;(rg tan&theta;) without any friction, and with friction "
               "v&#7504;&#8338;&#8347; = &radic;[rg(&mu;&#8347; + tan&theta;)/(1 &minus; &mu;&#8347; tan&theta;)].</p>"),
        dict(ch=6, no=45, t="ESSAY", m=5,
             q="Define elastic collision and write the formula of the coefficient of restitution. Prove that in a head-on elastic collision of two objects of equal masses, their velocities are interchanged after the collision.",
             a="<p><b>Elastic collision:</b> a collision in which both the linear momentum and the kinetic energy of the system "
               "are conserved (no loss as heat, sound or deformation).</p>"
               "<p><b>Coefficient of restitution:</b> <span class='fx'>e = (relative velocity of separation)/(relative velocity of "
               "approach) = (v&#8322; &minus; v&#8321;)/(u&#8321; &minus; u&#8322;)</span>; e = 1 for a perfectly elastic collision, "
               "e = 0 for a perfectly inelastic one.</p>"
               "<p><b>Proof (equal masses, one at rest).</b> Let m&#8321; = m&#8322; = m, u&#8321; = u, u&#8322; = 0, and the velocities "
               "after the collision be v&#8321; and v&#8322;.</p>"
               "<p>Momentum: mu = mv&#8321; + mv&#8322; &rArr; u = v&#8321; + v&#8322; &hellip; (1)</p>"
               "<p>Kinetic energy: &frac12;mu&sup2; = &frac12;mv&#8321;&sup2; + &frac12;mv&#8322;&sup2; &rArr; u&sup2; = v&#8321;&sup2; + v&#8322;&sup2; &hellip; (2)</p>"
               "<p>Squaring (1): u&sup2; = v&#8321;&sup2; + v&#8322;&sup2; + 2v&#8321;v&#8322;. Comparing with (2): 2v&#8321;v&#8322; = 0, "
               "so v&#8321; = 0 or v&#8322; = 0. v&#8322; = 0 would mean no collision, hence "
               "<span class='fx'>v&#8321; = 0 and v&#8322; = u</span> &mdash; the velocities are interchanged. This is what happens in "
               "Newton's cradle and when one carom striker hits a stationary coin.</p>"
               "<p>General result for any masses: v&#8321; = [(m&#8321;&minus;m&#8322;)u&#8321; + 2m&#8322;u&#8322;]/(m&#8321;+m&#8322;) and "
               "v&#8322; = [(m&#8322;&minus;m&#8321;)u&#8322; + 2m&#8321;u&#8321;]/(m&#8321;+m&#8322;).</p>"),
        dict(ch=6, no=46, t="ESSAY", m=5,
             q="Define inelastic and perfectly inelastic collisions. Prove that in a head-on elastic collision, if a very light body moving with some velocity strikes a heavy body at rest, the light body rebounds with (nearly) the same speed and the heavy body remains at rest.",
             a="<p><b>Inelastic collision:</b> momentum is conserved but kinetic energy is not; some KE is converted into heat, "
               "sound or deformation, and 0 &le; e &lt; 1. Most everyday collisions are inelastic.</p>"
               "<p><b>Perfectly inelastic collision:</b> the two bodies stick together and move with one common velocity after the "
               "collision; e = 0 and the loss of KE is maximum: &Delta;K = [m&#8321;m&#8322;/2(m&#8321;+m&#8322;)](u&#8321; &minus; u&#8322;)&sup2;.</p>"
               "<p><b>Proof of the stated case (elastic, m&#8321; &lt;&lt; m&#8322;, u&#8322; = 0).</b> Using "
               "v&#8321; = [(m&#8321; &minus; m&#8322;)u&#8321; + 2m&#8322;u&#8322;]/(m&#8321; + m&#8322;) and "
               "v&#8322; = [(m&#8322; &minus; m&#8321;)u&#8322; + 2m&#8321;u&#8321;]/(m&#8321; + m&#8322;) with u&#8322; = 0:</p>"
               "<p><span class='fx'>v&#8321; = [(m&#8321; &minus; m&#8322;)/(m&#8321; + m&#8322;)]u&#8321; and v&#8322; = [2m&#8321;/(m&#8321; + m&#8322;)]u&#8321;</span>.</p>"
               "<p>If m&#8321; &lt;&lt; m&#8322; (e.g. a ball hitting a wall, m&#8322; &rarr; &infin;): "
               "v&#8321; &rarr; &minus;u&#8321; and v&#8322; &rarr; 0. So the light body <b>rebounds with the same speed in the opposite "
               "direction</b> and the heavy body <b>remains at rest</b>.</p>"
               "<p>The other limiting cases: if m&#8321; &gt;&gt; m&#8322; with u&#8322; = 0, then v&#8321; &asymp; u&#8321; and v&#8322; &asymp; 2u&#8321; "
               "(a heavy striker sends the light body off at double its speed); if m&#8321; = m&#8322;, the velocities are exchanged.</p>"),
    ]},
}
