# -*- coding: utf-8 -*-
"""RBSE Class 11 Physics — question bank (Part D): the two Hindi-medium HY 2023-24
school sets (X-38 and KW-321, 14/07/2024), translated into English.
Only HY-syllabus chapters (2-8) are kept.
"""

PAPERS_D = {
    "HY24C": {"label": "HY 2023-24 (Set X-38)", "year": 2024, "kind": "Half-yearly",
              "marks": "50 marks", "qs": [
        dict(ch=2, no=1, t="MCQ", m=1, q="The number of significant figures in 0.007 is:",
             o="3|2|1|4",
             a="<p><b>(c) 1.</b> Leading zeros are never significant; only the digit 7 counts.</p>"),
        dict(ch=4, no=2, t="MCQ", m=1, q="For the maximum horizontal range of a projectile, the angle of projection should be:",
             o="45\u00b0|30\u00b0|60\u00b0|90\u00b0",
             a="<p><b>(a) 45&deg;.</b> R = u&sup2;sin2&theta;/g is maximum when sin2&theta; = 1 &rArr; &theta; = 45&deg;.</p>"),
        dict(ch=6, no=3, t="MCQ", m=1, q="On doubling the velocity of a body, its kinetic energy becomes:",
             o="Double|Three times|Four times|Unchanged",
             a="<p><b>(c) Four times.</b> K = &frac12;mv&sup2; &prop; v&sup2; &rArr; (2v)&sup2; = 4v&sup2;. "
               "(Momentum only doubles.)</p>"),
        dict(ch=2, no=5, t="MCQ", m=1, q="The dimensional formula [M L\u00b2 T\u207b\u00b9] belongs to:",
             o="Planck's constant|Force|Power|Gravitational constant",
             a="<p><b>(a) Planck's constant.</b> From E = h&nu;, [h] = [ML&sup2;T&#8315;&sup2;]/[T&#8315;&sup1;] = [ML&sup2;T&#8315;&sup1;] "
               "&mdash; the same as angular momentum.</p>"),
        dict(ch=4, no=6, t="MCQ", m=1, q="The path of a projectile is:",
             o="Circular|Elliptical|A straight line|Parabolic",
             a="<p><b>(d) Parabolic.</b> y = x tan&theta; &minus; gx&sup2;/(2u&sup2;cos&sup2;&theta;).</p>"),
        dict(ch=8, no=7, t="MCQ", m=1, q="The value of the universal gravitational constant is:",
             o="6.67 \u00d7 10\u207b\u00b9\u00b9 N m\u00b2/kg\u00b2|6.67 \u00d7 10\u00b9\u00b9 N m\u00b2/kg\u00b2|6.67 \u00d7 10\u207b\u00b9\u00b3 N m\u00b2/kg\u00b2|6.67 \u00d7 10\u207b\u2077 N m\u00b2/kg\u00b2",
             a="<p><b>(a) 6.67 &times; 10&#8315;&sup1;&sup1; N m&sup2; kg&#8315;&sup2;</b> (measured by Cavendish).</p>"),
        dict(ch=3, no=8, t="MCQ", m=1, q="Motion in which equal distances are covered in equal intervals of time is called:",
             o="Non-uniform motion|Uniform motion|One-dimensional motion|None of these",
             a="<p><b>(b) Uniform motion</b> &mdash; constant speed (zero acceleration); the x&ndash;t graph is a straight line.</p>"),
        dict(ch=3, no=9, t="FILL", m=1,
             q="The system with respect to which the position of a particle is studied is called a ______ .",
             a="<p><b>Frame of reference.</b> A set of coordinate axes + a clock; e.g. the platform frame and the train frame "
               "give different positions and velocities of the same passenger.</p>"),
        dict(ch=5, no=10, t="FILL", m=1, q="The maximum value of static friction is called ______ friction.",
             a="<p><b>Limiting friction</b>, f&#7504; = &mu;&#8347;N.</p>"),
        dict(ch=8, no=11, t="FILL", m=1, q="The escape velocity of a body from the earth is ______ .",
             a="<p><b>11.2 km/s</b> (= &radic;(2gR)); from the moon it is only 2.3 km/s.</p>"),
        dict(ch=6, no=12, t="FILL", m=1, q="When the displacement is along the direction of the force, the work done is ______ .",
             a="<p><b>Positive and maximum</b>: W = Fs cos0&deg; = Fs. (Perpendicular &rArr; W = 0; opposite &rArr; W = &minus;Fs.)</p>"),
        dict(ch=4, no=14, t="VSA", m=1, q="Write the formula for the horizontal range of a projectile.",
             a="<p><span class='fx'>R = u&sup2; sin2&theta;/g</span>; maximum value u&sup2;/g at &theta; = 45&deg;; "
               "complementary angles give the same range.</p>"),
        dict(ch=2, no=15, t="VSA", m=1, q="Write the names of two dimensionless quantities.",
             a="<p>Any two of: <b>strain, refractive index, coefficient of friction, relative density, angle (in radians), "
               "Poisson's ratio</b> &mdash; each is a ratio of similar quantities, so dimensions [M&#8304;L&#8304;T&#8304;].</p>"),
        dict(ch=6, no=16, t="VSA", m=1, q="Write the unit of the spring constant.",
             a="<p><b>N/m</b> (kg s&#8315;&sup2;); dimensions [M T&#8315;&sup2;]. From F = kx, k = F/x. A stiffer spring has a larger k.</p>"),
        dict(ch=8, no=17, t="VSA", m=1, q="Why is the earth flattened at the poles?",
             a="<p>Because the earth rotates about the polar axis: the centrifugal effect is largest at the equator and zero at "
               "the poles, and the material of the earth bulges outward at the equator. Hence the equatorial radius is about "
               "21 km larger than the polar radius (the earth is an oblate spheroid), which is also why g is slightly larger at "
               "the poles.</p>"),
        dict(ch=3, no=18, t="VSA", m=1, q="What does the slope of a distance&ndash;time graph represent?",
             a="<p><b>Speed</b> (slope = &Delta;x/&Delta;t). A steeper slope = greater speed; a horizontal line = body at rest; "
               "a curve = changing speed.</p>"),
        dict(ch=2, no=19, t="VSA", m=1, q="1 newton is equal to how many dyne?",
             a="<p><b>1 N = 10&#8309; dyne.</b> 1 N = 1 kg m s&#8315;&sup2; = 1000 g &times; 100 cm s&#8315;&sup2; = 10&#8309; g cm s&#8315;&sup2;.</p>"),
        dict(ch=4, no=20, t="VSA", m=1, q="Forces of 3 N and 4 N act on a body perpendicular to each other. Find the resultant force.",
             a="<p>R = &radic;(3&sup2; + 4&sup2;) = &radic;25 = <b>5 N</b>, at tan&alpha; = 4/3 &rArr; &alpha; &asymp; 53&deg; with the "
               "3 N force.</p>"),
        dict(ch=4, no=21, t="SA", m=2, q="Establish the relation between angular velocity \u03c9 and linear velocity v.",
             a="<p>In circular motion of radius r, an angle d&theta; corresponds to arc ds = r d&theta;. Dividing by dt: "
               "<span class='fx'>v = r&omega;</span> (v tangential, &omega; along the axis). In vector form <b>v</b> = <b>&omega;</b> &times; <b>r</b>.</p>"),
        dict(ch=6, no=22, t="SA", m=2, q="What is work? Find the work done by a variable force.",
             a="<p><b>Work</b> W = <b>F</b>&middot;<b>s</b> = Fs cos&theta; &mdash; a scalar, SI unit joule; W = 0 when the force is "
               "perpendicular to the displacement.</p>"
               "<p><b>Variable force:</b> dW = F(x)dx &rArr; <span class='fx'>W = &int;&#8339;&#8321;&#8339;&#8322; F(x) dx</span> = the area "
               "between the F&ndash;x curve and the x-axis from x&#8321; to x&#8322;. Example: spring, W = &frac12;kx&sup2;.</p>"),
        dict(ch=8, no=24, t="SA", m=2, q="Explain the change in the value of g as we go above the surface of the earth.",
             a="<p>g&#8242; = GM/(R + h)&sup2; = g(1 + h/R)&#8315;&sup2; &asymp; g(1 &minus; 2h/R) for h &lt;&lt; R. So g decreases with "
               "height: g/4 at h = R (6400 km), g/9 at h = 2R, and g &rarr; 0 as h &rarr; &infin;. (Inside the earth "
               "g&#8242; = g(1 &minus; d/R), zero at the centre.)</p>"),
        dict(ch=7, no=25, t="SA", m=2, q="Define torque and angular momentum.",
             a="<p><b>Torque</b> &tau; = r &times; F = rF sin&theta; &mdash; the turning effect of a force; unit N m; it changes the "
               "rotational state.</p>"
               "<p><b>Angular momentum</b> L = r &times; p = rp sin&theta; &mdash; the rotational analogue of linear momentum; unit "
               "kg m&sup2;/s (J s). For a rigid body L = I&omega;, and &tau; = dL/dt.</p>"),
        dict(ch=3, no=26, t="SA", m=2,
             q="Draw the velocity&ndash;time graph for uniformly accelerated motion. What does the slope of this graph represent?",
             a="<p>A <b>straight inclined line</b>: v = u + at, intercept u on the velocity axis and slope a (rising for "
               "acceleration, falling for retardation). The <b>slope = acceleration</b> and the <b>area under the line = "
               "displacement</b> (trapezium area = (u + v)t/2 = ut + &frac12;at&sup2;).</p>"),
        dict(ch=6, no=28, t="SA", m=2,
             q="An engine produces 20 kW of power. How much time will it take to lift a mass of 400 kg to a height of 40 m?",
             a="<p>Work needed W = mgh = 400 &times; 9.8 &times; 40 = 1.568 &times; 10&#8309; J (taking g = 10: 1.6 &times; 10&#8309; J).</p>"
               "<p>t = W/P = 1.568 &times; 10&#8309;/2 &times; 10&#8308; = <b>7.84 s</b> (with g = 10 m/s&sup2;, t = 8 s).</p>"),
        dict(ch=8, no=30, t="SA", m=2, q="Write Kepler's laws of planetary motion briefly.",
             a="<p><b>1. Law of orbits:</b> planets move in ellipses with the sun at one focus.</p>"
               "<p><b>2. Law of areas:</b> dA/dt = constant (angular momentum conserved) &mdash; equal areas in equal times.</p>"
               "<p><b>3. Law of periods:</b> T&sup2; &prop; a&sup3;, i.e. T&sup2; = (4&pi;&sup2;/GM)a&sup3;; it also gives the mass of "
               "the sun from the earth's orbit.</p>"),
        dict(ch=5, no=32, t="LA", m=4,
             q="State Newton's third law of motion and explain it with three examples. OR: Describe the motion of a vehicle on a level circular path and obtain the formula for its maximum speed.",
             a="<p><b>Third law:</b> F&#8321;&#8322; = &minus;F&#8322;&#8321; &mdash; action and reaction are equal and opposite and act on "
               "different bodies. <b>Examples:</b> (1) walking &mdash; the foot pushes the ground back, the ground pushes the body "
               "forward; (2) a gun recoils when a bullet is fired; (3) a swimmer pushes water back and moves forward; "
               "(4) a rocket moves by pushing the exhaust gases backward.</p>"
               "<p><b>OR (level circular road):</b> the centripetal force mv&sup2;/r must be supplied by friction f &le; &mu;&#8347;N = "
               "&mu;&#8347;mg &rArr; <span class='fx'>v&#7504;&#8338;&#8347; = &radic;(&mu;&#8347;rg)</span>. For safety roads are banked: "
               "without friction v&#8342;&#8344;&#7524; = &radic;(rg tan&theta;); with friction "
               "v&#7504;&#8338;&#8347; = &radic;[rg(&mu;&#8347; + tan&theta;)/(1 &minus; &mu;&#8347;tan&theta;)].</p>"),
    ]},

    "HY24D": {"label": "HY 2023-24 (Set KW-321)", "year": 2024, "kind": "Half-yearly",
              "marks": "50 marks", "qs": [
        dict(ch=2, no=1, t="MCQ", m=1, q="The dimensional formula of power is:",
             o="[M L\u00b2 T\u207b\u00b2]|[M L\u00b2 T\u207b\u00b3]|[M L\u00b2 T\u00b3]|[M L\u00b0 T\u00b3]",
             a="<p><b>(b) [M L&sup2; T&#8315;&sup3;].</b> P = W/t = [ML&sup2;T&#8315;&sup2;]/[T].</p>"),
        dict(ch=4, no=2, t="MCQ", m=1, q="Displacement is which kind of quantity?",
             o="Scalar|Vector|Neither|None of these",
             a="<p><b>(b) Vector</b> &mdash; it has magnitude and direction (from initial to final position) and adds by the "
               "triangle law; it can be zero even after the body has moved.</p>"),
        dict(ch=3, no=3, t="MCQ", m=1, q="The distance covered in the n\u1d57\u02b0 second of uniformly accelerated motion is:",
             o="x\u2099 = ut + \u00bdat\u00b2|x\u2099 = ut \u2212 \u00bda(2n\u22121)|x\u2099 = u + \u00bda(2n\u22121)|x\u2099 = u + \u00bda(2n+1)",
             a="<p><b>(c) x&#8345; = u + (a/2)(2n &minus; 1).</b> It is x(n) &minus; x(n &minus; 1).</p>"),
        dict(ch=5, no=4, t="MCQ", m=1,
             q="A person in a lift is moving upward with acceleration. The apparent weight of the person will be:",
             o="Less than the real weight|Equal to the real weight|More than the real weight|Zero",
             a="<p><b>(c) More than the real weight.</b> N = m(g + a) &gt; mg. (Downward acceleration &rArr; N = m(g &minus; a); "
               "free fall &rArr; N = 0, weightlessness.)</p>"),
        dict(ch=5, no=5, t="MCQ", m=1, q="Impulse has the same dimensions as:",
             o="Force|Momentum|Energy|Acceleration",
             a="<p><b>(b) Momentum.</b> J = F&Delta;t &rArr; [MLT&#8315;&sup2;][T] = [M L T&#8315;&sup1;] = [p]. Impulse&ndash;momentum "
               "theorem: J = &Delta;p.</p>"),
        dict(ch=8, no=6, t="MCQ", m=1, q="At a height h above the earth's surface, the value of g is:",
             o="g' = g(1 \u2212 h/R)|g' = g(1 + h/R)|g' = g(1 \u2212 2h/R)|g' = g(1 + 2h/R)",
             a="<p><b>(c) g&#8242; = g(1 &minus; 2h/R)</b> (for h &lt;&lt; R; exactly, g&#8242; = g(1 + h/R)&#8315;&sup2;).</p>"),
        dict(ch=2, no=7, t="FILL", m=1, q="A cube of side 1 cm has a volume of ______ m\u00b3.",
             a="<p><b>10&#8315;&#8310; m&sup3;.</b> (1 cm)&sup3; = (10&#8315;&sup2; m)&sup3; = 10&#8315;&#8310; m&sup3;.</p>"),
        dict(ch=2, no=8, t="FILL", m=1, q="1 kg m\u00b2 s\u207b\u00b2 = ______ g cm\u00b2 s\u207b\u00b2.",
             a="<p><b>10&#8311;.</b> 1 kg m&sup2; s&#8315;&sup2; = 1000 g &times; (100 cm)&sup2; s&#8315;&sup2; = 10&#8311; g cm&sup2; s&#8315;&sup2; "
               "(i.e. 1 J = 10&#8311; erg).</p>"),
        dict(ch=2, no=9, t="VSA", m=1, q="How many significant figures are there in the number 2640?",
             a="<p><b>Three</b> (2, 6, 4) &mdash; the trailing zero of a number without a decimal point is not significant.</p>"),
        dict(ch=3, no=10, t="VSA", m=1, q="Write the third equation of motion.",
             a="<p><span class='fx'>v&sup2; = u&sup2; + 2as</span> &mdash; the time-independent equation; for free fall "
               "v&sup2; = u&sup2; + 2gh.</p>"),
        dict(ch=3, no=11, t="VSA", m=1, q="What does the area under a velocity&ndash;time graph represent?",
             a="<p><b>Displacement</b> (distance if only magnitudes are taken). For uniform acceleration the area is a trapezium: "
               "s = (u + v)t/2 = ut + &frac12;at&sup2;.</p>"),
        dict(ch=5, no=12, t="VSA", m=1, q="Explain impulse briefly.",
             a="<p><b>Impulse</b> J = F &times; &Delta;t (for a constant force) = &int;F dt in general; it equals the change in "
               "momentum, J = &Delta;p. SI unit N s, dimensions [MLT&#8315;&sup1;]. Applications: cushions and springs in vehicles, "
               "drawing the hands back while catching, a jerk vs a slow pull on a string.</p>"),
    ]},
}
