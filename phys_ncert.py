# -*- coding: utf-8 -*-
"""RBSE Class 11 Physics — NCERT important questions (textbook exercises),
chapters 2-8 only (HY 2026-27 syllabus). English, with full model answers.

Format is identical to the PYQ banks:
    dict(no, t, m, q, o="a|b|c|d", a=HTML)
`no` is the question number inside this NCERT set; `m` is the usual board mark value.
"""

NCERT_IMP = {
2: [
 dict(no=1, t="MCQ", m=1, q="The volume of a cube of side 1 cm is equal to:",
      o="1 m\u00b3|10\u207b\u2076 m\u00b3|10\u207b\u2074 m\u00b3|10\u207b\u00b2 m\u00b3",
      a="<p><b>(b) 10&#8315;&#8310; m&sup3;.</b> (1 cm)&sup3; = (10&#8315;&sup2; m)&sup3;. Remember: 1 cm&sup2; = 10&#8315;&#8308; m&sup2;, "
        "1 L = 10&#8315;&sup3; m&sup3;.</p>"),
 dict(no=2, t="MCQ", m=1, q="The surface area of a solid cylinder of radius 2.0 cm and height 10.0 cm is equal to:",
      o="1.5 \u00d7 10\u2074 mm\u00b2|1.5 \u00d7 10\u00b3 mm\u00b2|1.5 \u00d7 10\u2075 mm\u00b2|4.7 \u00d7 10\u00b3 mm\u00b2",
      a="<p><b>(a) 1.5 &times; 10&#8308; mm&sup2;.</b> A = 2&pi;r(r + h) = 2&pi; &times; 2 &times; 12 = 48&pi; = 150.8 cm&sup2; "
        "= 1.508 &times; 10&#8308; mm&sup2;.</p>"),
 dict(no=3, t="MCQ", m=1, q="A vehicle moving with a speed of 30 km/h covers the following distance in 1 s:",
      o="30 m|8.3 m|3.0 m|10.8 m",
      a="<p><b>(b) 8.3 m.</b> 30 km/h = 30 &times; 5/18 = 8.33 m/s &rArr; 8.33 m in one second. (1 km/h = 5/18 m/s.)</p>"),
 dict(no=4, t="MCQ", m=1, q="The relative density of lead is 11.3. Its density in SI units is:",
      o="11.3 kg/m\u00b3|1.13 \u00d7 10\u00b3 kg/m\u00b3|1.13 \u00d7 10\u2074 kg/m\u00b3|11.3 g/m\u00b3",
      a="<p><b>(c) 1.13 &times; 10&#8308; kg/m&sup3;.</b> Relative density is dimensionless: &rho; = 11.3 &times; 1000 kg/m&sup3; "
        "= 11.3 g/cm&sup3;.</p>"),
 dict(no=5, t="MCQ", m=1, q="G = 6.67 \u00d7 10\u207b\u00b9\u00b9 N m\u00b2 kg\u207b\u00b2 is equal to the following in CGS units:",
      o="6.67 \u00d7 10\u207b\u2078 cm\u00b3 g\u207b\u00b9 s\u207b\u00b2|6.67 \u00d7 10\u207b\u00b9\u00b9 cm\u00b3 g\u207b\u00b9 s\u207b\u00b2|6.67 \u00d7 10\u207b\u2077 dyn cm\u00b2 g\u207b\u00b2|6.67 \u00d7 10\u207b\u2078 N cm\u00b2 g\u207b\u00b2",
      a="<p><b>(a) 6.67 &times; 10&#8315;&#8312; cm&sup3; g&#8315;&sup1; s&#8315;&sup2;.</b> 1 N m&sup2; kg&#8315;&sup2; = "
        "(10&#8309; g cm s&#8315;&sup2;)(10&#8308; cm&sup2;)/(10&sup3; g)&sup2; = 10&#8311;&#8309; cm&sup3; g&#8315;&sup1; s&#8315;&sup2;.</p>"),
 dict(no=6, t="MCQ", m=1,
      q="A new unit of length is chosen such that the speed of light in vacuum is unity. Light takes 8 min 20 s to cover the distance from the sun to the earth. That distance in the new unit is:",
      o="500|300|1000|8.3",
      a="<p><b>(a) 500.</b> If c = 1 (new length unit per second), distance = time = 8 min 20 s = 500 s &rArr; 500 new units.</p>"),
 dict(no=7, t="SA", m=2,
      q="A calorie is a unit of heat and equals about 4.2 J, where 1 J = 1 kg m\u00b2 s\u207b\u00b2. Suppose we employ a system of units in which the unit of mass is \u03b1 kg, of length \u03b2 m and of time \u03b3 s. Show that a calorie has the magnitude 4.2 \u03b1\u207b\u00b9\u03b2\u207b\u00b2\u03b3\u00b2 in terms of the new units.",
      a="<p>[energy] = [M L&sup2; T&#8315;&sup2;]. Express 1 kg = (1/&alpha;) new mass units, 1 m = (1/&beta;) new length units, "
        "1 s = (1/&gamma;) new time units. So 1 J = (1/&alpha;)(1/&beta;)&sup2;(1/&gamma;)&#8315;&sup2; new energy units "
        "= &alpha;&#8315;&sup1;&beta;&#8315;&sup2;&gamma;&sup2;.</p>"
        "<p>Hence 1 calorie = 4.2 J = <b>4.2 &alpha;&#8315;&sup1; &beta;&#8315;&sup2; &gamma;&sup2;</b> new units.</p>"),
 dict(no=8, t="SA", m=2,
      q="A physical quantity P is related to four observables as P = A\u00b3B\u00b2/(\u221aC D). The percentage errors in A, B, C and D are 1%, 3%, 4% and 2% respectively. What is the percentage error in P? If the value of P comes out to be 3.763, to what value should you round off the result?",
      a="<p>Fractional errors add with powers: &Delta;P/P = 3(&Delta;A/A) + 2(&Delta;B/B) + &frac12;(&Delta;C/C) + 1(&Delta;D/D).</p>"
        "<p>Percentage error = 3(1) + 2(3) + &frac12;(4) + 2 = 3 + 6 + 2 + 2 = <b>13%</b>.</p>"
        "<p>Rounding: the error is in the first decimal place, so P = <b>3.8</b>.</p>"),
 dict(no=9, t="SA", m=2,
      q="State the number of significant figures in: 0.007 m\u00b2, 2.64 \u00d7 10\u00b2\u2074 kg, 0.2370 g cm\u207b\u00b3, 6.320 J, 6.032 N m\u207b\u00b2, 0.0006032 m\u00b2.",
      a="<p><b>1, 3, 4, 4, 4, 4</b> respectively. Rules used: leading zeros are never significant (0.007 &rarr; 1); the power of ten "
        "does not count (2.64 &times; 10&sup2;&#8308; &rarr; 3); a trailing zero after a decimal point is significant "
        "(0.2370 &rarr; 4); zeros between digits are significant (6.032 &rarr; 4).</p>"),
 dict(no=10, t="SA", m=2,
      q="The length, breadth and thickness of a rectangular sheet of metal are 4.234 m, 1.005 m and 2.01 cm respectively. Give the area and volume of the sheet to correct significant figures.",
      a="<p>h = 2.01 cm = 0.0201 m (three significant figures &mdash; the least precise reading).</p>"
        "<p>Surface area = 2(lb + bh + hl) = 2(4.2552 + 0.0202 + 0.0851) = <b>8.72 m&sup2;</b>.</p>"
        "<p>Volume = 4.234 &times; 1.005 &times; 0.0201 = <b>0.0855 m&sup3;</b>.</p>"),
 dict(no=11, t="SA", m=2,
      q="A laser signal reflected from the moon returns to the earth after 2.56 s. What is the distance of the moon from the earth? (c = 3 \u00d7 10\u2078 m/s)",
      a="<p>The signal travels twice the distance: 2d = c t = 3 &times; 10&#8312; &times; 2.56 = 7.68 &times; 10&#8312; m.</p>"
        "<p>d = <b>3.84 &times; 10&#8312; m</b> (384,000 km) &mdash; the lunar ranging technique.</p>"),
 dict(no=12, t="SA", m=2,
      q="A SONAR on a submarine sends a signal and receives the echo after 77.0 s. The speed of sound in water is 1450 m/s. How far away is the enemy submarine?",
      a="<p>2d = v t = 1450 &times; 77 = 1.1165 &times; 10&#8309; m &rArr; d = <b>55.8 km</b> (5.58 &times; 10&#8308; m).</p>"),
 dict(no=13, t="SA", m=3,
      q="The unit of length convenient on the nuclear scale is a fermi (1 f = 10\u207b\u00b9\u2075 m). Empirically r = r\u2080A\u00b9\u1d5f\u00b3 with r\u2080 = 1.2 f. Show that the nuclear mass density is nearly constant for all nuclei and estimate the mass density of a sodium nucleus.",
      a="<p>Mass M &asymp; A &times; (mass of a nucleon) = A &times; 1.66 &times; 10&#8315;&sup2;&#8311; kg; volume "
        "V = (4/3)&pi;r&sup3; = (4/3)&pi;r&#8320;&sup3;A.</p>"
        "<p>&rho; = M/V = 3 &times; 1.66 &times; 10&#8315;&sup2;&#8311;/(4&pi;r&#8320;&sup3;) &mdash; A cancels, so &rho; is the same for every "
        "nucleus. Numerically &rho; &asymp; <b>2.3 &times; 10&#185;&#8311; kg/m&sup3;</b>.</p>"
        "<p>Compare: the atomic (bulk) density of sodium is 970 kg/m&sup3;, i.e. about 10&#185;&#8308; times smaller &mdash; an atom is "
        "almost empty space.</p>"),
 dict(no=14, t="SA", m=2,
      q="Which of the following relations for the displacement y of a particle undergoing periodic motion is dimensionally correct: (a) y = a sin 2\u03c0t/T, (b) y = a sin vt, (c) y = (a/T) sin t/a?",
      a="<p><b>(a) is correct.</b> The argument of a sine must be dimensionless: 2&pi;t/T has [T]/[T] = none. In (b) vt has "
        "dimensions [L]; in (c) t/a mixes time with length. Also y and a must have the same dimensions in all three.</p>"),
 dict(no=15, t="LA", m=4,
      q="Give three examples of estimation of large numbers from ordinary observation: (a) the total mass of rain-bearing clouds over India during the monsoon, (b) the average density of the sun, (c) the diameter of Jupiter.",
      a="<p><b>(a)</b> Rainfall recorded &asymp; 215 cm = 2.15 m over area A = 3.3 &times; 10&#185;&sup2; m&sup2; &rArr; "
        "volume 7.1 &times; 10&#185;&sup2; m&sup3; &rArr; mass &asymp; <b>7 &times; 10&#185;&#8309; kg</b>.</p>"
        "<p><b>(b)</b> M = 2 &times; 10&sup3;&#8304; kg, R = 7 &times; 10&#8312; m &rArr; &rho; = 3M/(4&pi;R&sup3;) &asymp; "
        "<b>1.4 &times; 10&sup3; kg/m&sup3;</b> &mdash; of the order of the density of solids and liquids, because of the enormous "
        "gravitational compression.</p>"
        "<p><b>(c)</b> Angular diameter &theta; = 35.72&Prime; = 35.72 &times; 4.85 &times; 10&#8310; rad = 1.73 &times; 10&#8315;&#8308; rad; "
        "distance d = 824.7 &times; 10&#8310; km = 8.247 &times; 10&#185;&sup1; m &rArr; D = &theta;d = <b>1.43 &times; 10&#8312; m</b>.</p>"),
 dict(no=16, t="SA", m=2,
      q="Describe a method to estimate the diameter of a thread using a metre scale. Also state which of these is the most precise device for measuring length: a vernier caliper of 20 divisions, a screw gauge of pitch 1 mm and 100 divisions, or an optical instrument that can measure to within a wavelength of light.",
      a="<p><b>Thread:</b> wrap the thread closely around a pencil in n turns without gaps, measure the total length l on a metre "
        "scale, then diameter = l/n. Repeat for different n and average.</p>"
        "<p><b>Least counts:</b> vernier = 1/20 mm = 0.05 mm; screw gauge = pitch/divisions = 1/100 mm = 0.01 mm; optical "
        "instrument &asymp; 6 &times; 10&#8315;&#8308; mm. So the <b>optical instrument is the most precise</b> by many orders of "
        "magnitude.</p>"),
],

3: [
 dict(no=1, t="MCQ", m=1, q="For a particle in one-dimensional motion, the quantity that can never be negative is:",
      o="Velocity|Displacement|Speed|Acceleration",
      a="<p><b>(c) Speed</b> &mdash; it is the magnitude of the rate of change of path length, always &ge; 0. Velocity, "
        "displacement and acceleration are vectors with signs fixed by the chosen axis.</p>"),
 dict(no=2, t="MCQ", m=1, q="The magnitude of the average velocity of a particle is:",
      o="Equal to its average speed|Greater than its average speed|Never greater than its average speed|Independent of the time interval",
      a="<p><b>(c) Never greater than its average speed.</b> |displacement| &le; path length, so |v&#7505;&#8347;| = |&Delta;x|/&Delta;t &le; "
        "path/&Delta;t = average speed. Equality holds only for one-way straight-line motion.</p>"),
 dict(no=3, t="MCQ", m=1, q="A body starts from rest and moves with uniform acceleration. The distances covered in the 1st, 2nd and 3rd seconds are in the ratio:",
      o="1 : 2 : 3|1 : 4 : 9|1 : 3 : 5|1 : 8 : 27",
      a="<p><b>(c) 1 : 3 : 5.</b> s&#8345; = u + (a/2)(2n &minus; 1) with u = 0 &rArr; s&#8345; &prop; (2n &minus; 1) = 1 : 3 : 5 : 7&hellip; "
        "(1 : 4 : 9 is the ratio of total distances from the start.)</p>"),
 dict(no=4, t="MCQ", m=1, q="The area under a velocity&ndash;time graph between t\u2081 and t\u2082 gives:",
      o="The acceleration|The displacement|The instantaneous speed|The jerk",
      a="<p><b>(b) The displacement</b>, &Delta;x = &int;v dt. Area above the time axis is positive, below it negative; the "
        "algebraic sum is the displacement and the sum of magnitudes is the path length.</p>"),
 dict(no=5, t="SA", m=2,
      q="A woman walks to her office 2.5 km away at 5 km/h, finds it closed and returns home at 2.5 km/h. Give the average velocity and average speed for (i) 0&ndash;30 min, (ii) 0&ndash;50 min, (iii) 0&ndash;90 min.",
      a="<p>Outward journey: 2.5/5 = 30 min; return: 2.5/2.5 = 60 min.</p>"
        "<p><b>(i) 0&ndash;30 min:</b> displacement 2.5 km, path 2.5 km &rArr; average velocity = average speed = <b>5 km/h</b>.</p>"
        "<p><b>(ii) 0&ndash;50 min:</b> she has been returning for 20 min &rArr; 0.83 km back; displacement = 1.67 km, "
        "path = 3.33 km, time = 5/6 h &rArr; average velocity = <b>2 km/h</b>, average speed = <b>4 km/h</b>.</p>"
        "<p><b>(iii) 0&ndash;90 min:</b> she is home &rArr; average velocity = <b>0</b>, average speed = 5 km/1.5 h = <b>3.3 km/h</b>.</p>"),
 dict(no=6, t="SA", m=2,
      q="A drunkard takes 5 steps forward and 3 steps backward repeatedly, each step 1 m long and taking 1 s. He falls into a pit 13 m from the start. Find the time at which he falls, and describe the x&ndash;t graph.",
      a="<p>Per cycle of 8 s he gains 2 m. After 32 s (4 cycles) he is at 8 m. Then 5 forward steps take him 9, 10, 11, 12, 13 m at "
        "t = 33, 34, 35, 36, 37 s &rArr; he falls at <b>t = 37 s</b>.</p>"
        "<p>The x&ndash;t graph is a zig-zag staircase: rising in steps of 5, falling in steps of 3, repeating every 8 s.</p>"),
 dict(no=7, t="SA", m=2,
      q="A jet aeroplane travelling at 500 km/h ejects its products of combustion at 1500 km/h relative to the jet plane. What is the speed of the combustion products with respect to an observer on the ground?",
      a="<p>v&#7509;&#8347; = v&#7510; + v&#7509;&#8346; where the exhaust is ejected backwards: 500 + (&minus;1500) = <b>&minus;1000 km/h</b>.</p>"
        "<p>The negative sign means the gases move opposite to the plane's motion at 1000 km/h relative to the ground.</p>"),
 dict(no=8, t="SA", m=2,
      q="A car moving at 126 km/h is brought to a stop within 200 m. What is the retardation of the car and how long does it take to stop?",
      a="<p>u = 126 km/h = 35 m/s, v = 0, s = 200 m. From v&sup2; = u&sup2; + 2as: "
        "a = &minus;1225/400 = <b>&minus;3.06 m/s&sup2;</b>.</p>"
        "<p>t = (v &minus; u)/a = 35/3.06 = <b>11.4 s</b>.</p>"),
 dict(no=9, t="SA", m=3,
      q="Two trains A and B, each 400 m long, move on parallel tracks with the same speed 72 km/h, A ahead of B. B accelerates at 1 m/s\u00b2 to overtake A. After 50 s the guard of B just brushes past the driver of A. What was the original distance between them?",
      a="<p>Relative speed at the start is zero, so the relative displacement in 50 s is "
        "s&#8347;&#8338;&#7507; = &frac12;at&sup2; = &frac12; &times; 1 &times; 2500 = <b>1250 m</b>.</p>"
        "<p>This relative gain must equal length of B + initial gap + length of A (rear of B to front of A): "
        "1250 = 400 + d + 400 &rArr; d = <b>450 m</b>.</p>"),
 dict(no=10, t="SA", m=2,
      q="A police van moving at 30 km/h fires a bullet at a thief's car speeding away in the same direction at 192 km/h. If the muzzle speed of the bullet is 150 m/s, with what speed does the bullet hit the thief's car?",
      a="<p>Van speed = 8.33 m/s; thief = 53.33 m/s. Bullet speed w.r.t. ground = 150 + 8.33 = 158.33 m/s.</p>"
        "<p>Speed relative to the thief's car = 158.33 &minus; 53.33 = <b>105 m/s</b> &mdash; this is the speed that matters for damage.</p>"),
 dict(no=11, t="SA", m=3,
      q="From the top of a tower 100 m high a ball is dropped and, at the same instant, another ball is projected vertically upward from the ground with 25 m/s. When and where will they meet? (g = 9.8 m/s\u00b2)",
      a="<p>Let t be the time. Distance fallen by the first ball = &frac12;gt&sup2;; distance risen by the second = 25t &minus; &frac12;gt&sup2;. "
        "They meet when the sum = 100 m:</p>"
        "<p>&frac12;gt&sup2; + 25t &minus; &frac12;gt&sup2; = 100 &rArr; 25t = 100 &rArr; <b>t = 4 s</b> (the g-terms cancel).</p>"
        "<p>Height above the ground = 25(4) &minus; &frac12;(9.8)(16) = 100 &minus; 78.4 = <b>21.6 m</b>.</p>"),
 dict(no=12, t="LA", m=4,
      q="Two stones are thrown up simultaneously from the edge of a 200 m high cliff with initial speeds 15 m/s and 30 m/s. Verify that the graph of the relative position of the second stone with respect to the first is as expected: a straight line followed by a curved part. Give the equations of both parts.",
      a="<p>x&#8321; = 15t &minus; &frac12;gt&sup2;, x&#8322; = 30t &minus; &frac12;gt&sup2; (measured upward from the cliff top). "
        "While both are in the air, x&#8322; &minus; x&#8321; = 15t &mdash; a <b>straight line</b> through the origin "
        "(gravity cancels, so the relative acceleration is zero).</p>"
        "<p>Stone 1 lands when &minus;200 = 15t &minus; 4.9t&sup2; &rArr; t &asymp; 8.1 s. After that only stone 2 is in flight and "
        "x&#8322; &minus; x&#8321;(final) = 30t &minus; 4.9t&sup2; &minus; (&minus;200) &mdash; a <b>parabola</b>, ending at "
        "t &asymp; 10.1 s when stone 2 also lands.</p>"),
 dict(no=13, t="SA", m=2,
      q="A driver has a reaction time of 0.2 s and is moving at 30 m/s. On applying the brakes the car decelerates at 6 m/s\u00b2. Find the total stopping distance.",
      a="<p>Reaction distance = 30 &times; 0.2 = 6 m. Braking distance = v&sup2;/(2a) = 900/12 = 75 m.</p>"
        "<p>Total = <b>81 m</b>. Stopping distance rises as the square of the speed &mdash; doubling the speed quadruples the "
        "braking part.</p>"),
 dict(no=14, t="LA", m=4,
      q="Derive the three equations of uniformly accelerated motion using calculus, and obtain v\u00b2 = u\u00b2 + 2as graphically from the area under the v&ndash;t graph.",
      a="<p><b>(1)</b> a = dv/dt &rArr; dv = a dt &rArr; <b>v = u + at</b>.</p>"
        "<p><b>(2)</b> v = dx/dt &rArr; dx = (u + at)dt &rArr; <b>x = ut + &frac12;at&sup2;</b>.</p>"
        "<p><b>(3)</b> a = v dv/dx &rArr; v dv = a dx &rArr; &int;v dv = a&int;dx &rArr; <b>v&sup2; = u&sup2; + 2ax</b>.</p>"
        "<p><b>Graphical:</b> the v&ndash;t graph is a straight line from u to v in time t. Area of the trapezium "
        "s = (u + v)t/2. Substituting t = (v &minus; u)/a: s = (v&sup2; &minus; u&sup2;)/(2a) &rArr; v&sup2; = u&sup2; + 2as.</p>"),
 dict(no=15, t="SA", m=2,
      q="Rain is falling vertically with a speed of 30 m/s. A woman rides a bicycle with a speed of 10 m/s in the north-to-south direction. In what direction should she hold her umbrella?",
      a="<p>Relative to her, the rain has velocity v&#8347; = 30 m/s downward and 10 m/s toward the north "
        "(opposite to her motion). tan&theta; = 10/30 = 1/3 &rArr; &theta; = <b>18&deg; with the vertical, tilted toward the north</b>.</p>"),
],

4: [
 dict(no=1, t="MCQ", m=1, q="Which of the following is a vector quantity?",
      o="Heat|Work|Impulse|Distance",
      a="<p><b>(c) Impulse</b> J = F&Delta;t = &Delta;p, a vector along the change of momentum. Heat and work are scalars "
        "(energy), and distance is the scalar path length.</p>"),
 dict(no=2, t="MCQ", m=1, q="If |A + B| = |A \u2212 B|, the angle between A and B is:",
      o="0\u00b0|90\u00b0|45\u00b0|180\u00b0",
      a="<p><b>(b) 90&deg;.</b> Squaring both sides gives A&sup2; + B&sup2; + 2AB cos&theta; = A&sup2; + B&sup2; &minus; 2AB cos&theta; "
        "&rArr; cos&theta; = 0. (Equal diagonals &rArr; the parallelogram is a rectangle.)</p>"),
 dict(no=3, t="MCQ", m=1, q="For a projectile, the maximum height equals the horizontal range when the angle of projection is:",
      o="45\u00b0|76\u00b0|60\u00b0|30\u00b0",
      a="<p><b>(b) 76&deg;.</b> u&sup2;sin&sup2;&theta;/2g = u&sup2;sin2&theta;/g &rArr; tan&theta; = 4 &rArr; &theta; = 75.96&deg;.</p>"),
 dict(no=4, t="MCQ", m=1, q="At the highest point of a projectile's path, the angle between its velocity and acceleration is:",
      o="0\u00b0|45\u00b0|90\u00b0|180\u00b0",
      a="<p><b>(c) 90&deg;.</b> At the top the vertical component of velocity is zero, so the velocity is purely horizontal while "
        "the acceleration (g) is vertical.</p>"),
 dict(no=5, t="SA", m=2,
      q="Can you associate a vector with (a) the length of a wire bent into a loop, (b) a plane area, (c) a sphere? Explain.",
      a="<p><b>(a) No</b> &mdash; a loop has no unique direction (the same length can be bent into loops in any plane).</p>"
        "<p><b>(b) Yes</b> &mdash; the <b>area vector</b> A = A n&#770; normal to the plane; its sense is fixed by the right-hand rule "
        "around the boundary. Area is used as a vector in flux calculations.</p>"
        "<p><b>(c) No</b> &mdash; a sphere is symmetric in all directions, so no unique direction can be attached to it.</p>"),
 dict(no=6, t="SA", m=3,
      q="A bullet fired at an angle of 30\u00b0 with the horizontal hits the ground 3.0 km away. By adjusting its angle of projection, can a target 5.0 km away be hit? Assume the muzzle speed is fixed.",
      a="<p>R = u&sup2;sin2&theta;/g. At &theta; = 30&deg;: 3000 = (u&sup2;/g) sin60&deg; &rArr; u&sup2;/g = 3000/0.866 = 3464 m.</p>"
        "<p>Maximum range (at 45&deg;) = u&sup2;/g = <b>3.46 km</b>, which is less than 5 km. So <b>no</b> &mdash; the target cannot "
        "be hit without increasing the muzzle speed.</p>"),
 dict(no=7, t="SA", m=3,
      q="An aircraft is flying at a height of 3400 m above the ground. If the angle subtended at a ground observation point by the aircraft positions 10 s apart is 30\u00b0, what is the speed of the aircraft?",
      a="<p>Half the angle is 15&deg;, so half the horizontal distance covered in 10 s = 3400 tan15&deg; = 3400 &times; 0.268 = 911 m.</p>"
        "<p>Total distance = 1822 m &rArr; v = 1822/10 = <b>182 m/s</b> (&asymp; 656 km/h).</p>"),
 dict(no=8, t="SA", m=2,
      q="The position of a particle is given by r = 3t \u00ee + 2t\u00b2 \u0135 + 5 k\u0302. Find the velocity and acceleration, and the magnitude and direction of the velocity at t = 1 s.",
      a="<p><b>v</b> = dr/dt = 3&#238; + 4t&#301;; <b>a</b> = dv/dt = 4&#301; m/s&sup2; (constant, along +y).</p>"
        "<p>At t = 1: v = 3&#238; + 4&#301;, |v| = 5 m/s, making tan&alpha; = 4/3 &rArr; <b>53&deg; with the x-axis</b>.</p>"),
 dict(no=9, t="SA", m=3,
      q="A cyclist is riding with a speed of 27 km/h. As he approaches a circular turn of radius 80 m he applies brakes and reduces his speed at the constant rate of 0.5 m/s every second. What is the magnitude and direction of the net acceleration on the turn?",
      a="<p>v = 27 km/h = 7.5 m/s. Centripetal a&#7515; = v&sup2;/R = 56.25/80 = 0.703 m/s&sup2; (toward the centre); "
        "tangential a&#7511; = 0.5 m/s&sup2; (against the motion).</p>"
        "<p>Net a = &radic;(0.703&sup2; + 0.5&sup2;) = <b>0.86 m/s&sup2;</b>, making an angle tan&sup1;&sup1;(0.703/0.5) = "
        "<b>54.6&deg; with the direction of velocity</b> (tilted inward).</p>"),
 dict(no=10, t="SA", m=2,
      q="Establish, with equality conditions, the vector inequalities: |a + b| \u2264 |a| + |b| and |a + b| \u2265 ||a| \u2212 |b||.",
      a="<p>From |a + b|&sup2; = a&sup2; + b&sup2; + 2ab cos&theta; &le; a&sup2; + b&sup2; + 2ab = (a + b)&sup2;, since cos&theta; &le; 1 "
        "&rArr; |a + b| &le; |a| + |b|, <b>equal when &theta; = 0</b> (parallel, same sense). This is the triangle inequality.</p>"
        "<p>Similarly |a + b|&sup2; &ge; a&sup2; + b&sup2; &minus; 2ab = (a &minus; b)&sup2; (worst case &theta; = 180&deg;), so "
        "|a + b| &ge; |a &minus; b| and by symmetry &ge; |b &minus; a| &rArr; |a + b| &ge; ||a| &minus; |b||, "
        "<b>equal when the vectors are antiparallel</b>.</p>"),
 dict(no=11, t="SA", m=3,
      q="Given a + b + c + d = 0, state which of these are correct: (a) each of a, b, c, d must be a null vector; (b) |a + c| = |b + d|; (c) |a| can never be greater than |b| + |c| + |d|; (d) b + c must lie in the plane of a and d if a and d are not collinear, and in the line of a and d if they are collinear.",
      a="<p><b>(a) False.</b> Four non-zero vectors can close a quadrilateral.</p>"
        "<p><b>(b) True.</b> a + b + c + d = 0 &rArr; a + c = &minus;(b + d) &rArr; the magnitudes are equal.</p>"
        "<p><b>(c) True.</b> |a| = |b + c + d| &le; |b| + |c| + |d| by the triangle inequality.</p>"
        "<p><b>(d) True.</b> b + c = &minus;(a + d), which lies in the plane of a and d; if a and d are collinear, it lies on that "
        "same line.</p>"),
 dict(no=12, t="SA", m=2,
      q="Rain is falling vertically at 30 m/s. A woman rides a bicycle at 10 m/s north to south. In what direction should she hold her umbrella? (Also: a swimmer crosses a 1 km wide river with speed 4 km/h in still water while the river flows at 3 km/h \u2014 how far downstream does he drift?)",
      a="<p><b>Umbrella:</b> tan&theta; = 10/30 &rArr; &theta; = 18&deg; with the vertical, tilted toward the north.</p>"
        "<p><b>River:</b> crossing time = 1/4 h. Drift = river speed &times; time = 3 &times; 0.25 = <b>750 m downstream</b>. "
        "Resultant velocity = &radic;(4&sup2; + 3&sup2;) = 5 km/h at 37&deg; to the bank.</p>"),
 dict(no=13, t="SA", m=3,
      q="Show that for a projectile launched from the origin, the angle \u03b8 between the velocity and the x-axis as a function of time is \u03b8 = tan\u207b\u00b9(v\u2080y \u2212 gt)/v\u2080x, and that for a projectile fired from the origin the launch angle satisfies tan \u03b8\u2080 = 4h_m/L.",
      a="<p>v&#8339; = v&#8320;&#8339; (constant), v&#7527; = v&#8320;&#7527; &minus; gt &rArr; tan&theta; = (v&#8320;&#7527; &minus; gt)/v&#8320;&#8339;.</p>"
        "<p>At launch, tan&theta;&#8320; = v&#8320;&#7527;/v&#8320;&#8339;. Now h&#7504; = v&#8320;&#7527;&sup2;/2g and L = 2v&#8320;&#8339;v&#8320;&#7527;/g, "
        "so 4h&#7504;/L = 4(v&#8320;&#7527;&sup2;/2g)/(2v&#8320;&#8339;v&#8320;&#7527;/g) = v&#8320;&#7527;/v&#8320;&#8339; = <b>tan&theta;&#8320;</b>.</p>"),
 dict(no=14, t="LA", m=5,
      q="Derive, for projectile motion launched with speed u at angle \u03b8, the equation of the trajectory and the expressions for the time of flight, maximum height and horizontal range. Show that the path is a parabola and that the maximum range is four times the corresponding maximum height.",
      a="<p>x = (u cos&theta;)t &rArr; t = x/(u cos&theta;). Substituting in y = (u sin&theta;)t &minus; &frac12;gt&sup2; gives "
        "<span class='fx'>y = x tan&theta; &minus; gx&sup2;/(2u&sup2;cos&sup2;&theta;)</span> &mdash; of the form y = ax &minus; bx&sup2;, "
        "a <b>parabola</b>.</p>"
        "<p><b>Time of flight</b> T = 2u sin&theta;/g (from y = 0).</p>"
        "<p><b>Maximum height</b> H = u&sup2;sin&sup2;&theta;/(2g) (from v&#7527; = 0 at t = T/2).</p>"
        "<p><b>Range</b> R = u&#8339;T = u&sup2;sin2&theta;/g; maximum R&#7504;&#8338;&#8347; = u&sup2;/g at &theta; = 45&deg;.</p>"
        "<p>At 45&deg;, H = u&sup2;/4g &rArr; <b>R&#7504;&#8338;&#8347; = 4H</b>.</p>"),
 dict(no=15, t="LA", m=5,
      q="Define uniform circular motion. Derive the expression for the centripetal acceleration and show that it is always directed toward the centre. Also relate v, \u03c9, R and T.",
      a="<p>Consider a particle at P on a circle of radius R with velocity <b>v</b> = v(&minus;sin&theta;&#238; + cos&theta;&#301;) after time "
        "t it is at angle &theta; = &omega;t. Then d<b>v</b>/dt = v&omega;(&minus;cos&theta;&#238; &minus; sin&theta;&#301;) = "
        "&minus;&omega;&sup2;<b>r</b>.</p>"
        "<p>So <span class='fx'>a = v&sup2;/R = &omega;&sup2;R</span> directed along &minus;<b>r</b>, i.e. <b>toward the centre</b> "
        "(centripetal). It changes only the direction of v, never its magnitude, and therefore does no work.</p>"
        "<p>Relations: v = &omega;R; T = 2&pi;/&omega; = 2&pi;R/v; &nu; = 1/T; a = 4&pi;&sup2;R/T&sup2;. Vector form "
        "<b>v</b> = <b>&omega;</b> &times; <b>r</b>, <b>a</b> = <b>&omega;</b> &times; <b>v</b>.</p>"),
 dict(no=16, t="SA", m=2,
      q="A cyclist starts from the centre O of a circular park of radius 1 km, reaches the edge P along OP, cycles along the circumference and returns to O along QO. If the round trip takes 10 min, what is (a) the net displacement, (b) the average velocity and (c) the average speed?",
      a="<p><b>(a)</b> He ends at the starting point, so net displacement = <b>zero</b>.</p>"
        "<p><b>(b)</b> Average velocity = displacement/time = <b>zero</b>.</p>"
        "<p><b>(c)</b> Path length = 1 km + (quarter circumference &pi;/2 = 1.57 km) + 1 km = 3.57 km; time = 1/6 h &rArr; "
        "average speed = <b>21.4 km/h</b> (&asymp; 5.95 m/s).</p>"),
],

5: [
 dict(no=1, t="MCQ", m=1, q="Newton's first law of motion defines:",
      o="Energy|Inertia and force|Momentum|Work",
      a="<p><b>(b) Inertia and force.</b> It defines inertia (the property of resisting change of state) and, implicitly, force as "
        "the external agent that changes that state; it also defines inertial frames of reference.</p>"),
 dict(no=2, t="MCQ", m=1,
      q="A monkey of mass 40 kg climbs a rope that can stand a maximum tension of 600 N. In which case will the rope break? (a) climbs up with 6 m/s\u00b2, (b) climbs down with 4 m/s\u00b2, (c) climbs up with uniform speed 5 m/s, (d) falls nearly freely.",
      o="(a)|(b)|(c)|(d)",
      a="<p><b>(a).</b> T = m(g + a) = 40(9.8 + 6) = 632 N &gt; 600 N &rArr; the rope breaks. "
        "(b) T = 40(9.8 &minus; 4) = 232 N; (c) T = mg = 392 N; (d) T = 0.</p>"),
 dict(no=3, t="MCQ", m=1, q="The coefficient of friction between two surfaces has the dimensions:",
      o="[M L\u207b\u00b9 T\u2070]|[M\u207b\u00b9 L T\u00b2]|[M\u2070 L\u2070 T\u2070] (none)|[M L T\u207b\u00b2]",
      a="<p><b>(c) None</b> &mdash; &mu; = f/N is a ratio of two forces, hence dimensionless. Its value is always &lt; 1 for ordinary "
        "surfaces and depends only on the nature and state of the surfaces.</p>"),
 dict(no=4, t="MCQ", m=1, q="A body of mass m is moving on a level circular path of radius r with speed v. The work done by the centripetal force in one complete revolution is:",
      o="mv\u00b2/r|2\u03c0rmv\u00b2|Zero|mv\u00b2",
      a="<p><b>(c) Zero.</b> The centripetal force is always perpendicular to the instantaneous displacement, so "
        "W = F&middot;ds cos90&deg; = 0 at every instant (kinetic energy stays constant).</p>"),
 dict(no=5, t="SA", m=3,
      q="Give the magnitude and direction of the net force on: (a) a raindrop falling vertically with constant speed, (b) a cork of mass 10 g floating on water, (c) a kite held stationary in the sky, (d) a car moving with a constant velocity of 30 km/h on a rough road, (e) a high-speed electron in space far from all material objects and with no fields present.",
      a="<p>In <b>every</b> case the net force is <b>zero</b>, because the velocity is constant (or zero) &rArr; a = 0 &rArr; "
        "F&#7524;&#8338;&#7524; = 0 (Newton's first law).</p>"
        "<p>Details: (a) weight balanced by air drag; (b) weight balanced by upthrust; (c) weight balanced by the tension and wind "
        "force; (d) the engine thrust balances friction and drag; (e) no force at all acts &mdash; it moves with constant velocity.</p>"),
 dict(no=6, t="SA", m=2,
      q="A stone of mass 0.25 kg tied to the end of a string of length 1.5 m is whirled round in a horizontal circle at 40 rev/min. What is the tension in the string? If the string can withstand a maximum tension of 200 N, what is the maximum speed with which the stone can be whirled?",
      a="<p>&omega; = 40 &times; 2&pi;/60 = 4.19 rad/s. T = m&omega;&sup2;r = 0.25 &times; 17.5 &times; 1.5 = <b>6.57 N</b> "
        "(tension supplies the centripetal force).</p>"
        "<p>For T = 200 N: v&#7504;&#8338;&#8347; = &radic;(Tr/m) = &radic;(200 &times; 1.5/0.25) = &radic;1200 = <b>34.6 m/s</b>.</p>"),
 dict(no=7, t="SA", m=2,
      q="If the string of the whirling stone breaks suddenly, the stone: (a) moves radially outwards, (b) flies off tangentially, (c) flies off at an angle to the tangent. Which is correct and why?",
      a="<p><b>(b) It flies off tangentially.</b> At the instant the string breaks, the centripetal force vanishes and the stone "
        "continues with the velocity it had at that moment &mdash; which is along the tangent (Newton's first law). It never moves "
        "radially outward; the 'centrifugal force' is only a pseudo-force in the rotating frame.</p>"),
 dict(no=8, t="SA", m=3,
      q="Two masses of 10 kg and 20 kg are connected by a massless spring. A force of 200 N acts on the 20 kg mass. At the instant when the 10 kg mass has an acceleration of 12 m/s\u00b2, what is the acceleration of the 20 kg mass?",
      a="<p>Force on the 10 kg mass from the spring = 10 &times; 12 = 120 N; by Newton's third law the spring pulls back on the "
        "20 kg mass with 120 N.</p>"
        "<p>Net force on the 20 kg mass = 200 &minus; 120 = 80 N &rArr; a = 80/20 = <b>4 m/s&sup2;</b>.</p>"),
 dict(no=9, t="SA", m=3,
      q="A helicopter of mass 1000 kg rises with a vertical acceleration of 15 m/s\u00b2. The crew and passengers have a total mass of 300 kg. Give the magnitude and direction of (a) the force on the floor by the crew and passengers, (b) the action of the rotor on the surrounding air, (c) the force on the helicopter due to the surrounding air. (g = 10 m/s\u00b2)",
      a="<p><b>(a)</b> The people press the floor down with m(g + a) = 300(10 + 15) = <b>7500 N downward</b>.</p>"
        "<p><b>(b)</b> The rotor pushes the whole system (1300 kg) up: it acts on the air downward with 1300(25) = "
        "<b>32,500 N</b>.</p>"
        "<p><b>(c)</b> The air's reaction on the helicopter = <b>32,500 N vertically upward</b> (Newton's third law).</p>"),
 dict(no=10, t="SA", m=2,
      q="A stream of water flowing horizontally with a speed of 15 m/s gushes out of a tube of cross-sectional area 10\u207b\u00b2 m\u00b2 and hits a vertical wall nearby. What is the force exerted on the wall by the impact of water, assuming it does not rebound?",
      a="<p>Mass striking the wall per second = &rho;Av = 1000 &times; 10&#8315;&sup2; &times; 15 = 150 kg/s.</p>"
        "<p>Change of momentum per second = 150 &times; 15 = 2250 kg m/s&sup2; &rArr; F = <b>2250 N</b> "
        "(in general F = &rho;Av&sup2;; if the water rebounded with the same speed the force would double).</p>"),
 dict(no=11, t="SA", m=3,
      q="A 40 kg box is placed 5 m from the open end of a truck. The coefficient of friction between the box and the surface is 0.15. The truck accelerates at 2 m/s\u00b2 on a straight road. At what distance from the starting point does the box fall off the truck? (g = 10 m/s\u00b2)",
      a="<p>Friction can give the box at most a = &mu;g = 1.5 m/s&sup2;. Relative to the truck the box therefore slides backward "
        "with 2 &minus; 1.5 = 0.5 m/s&sup2;.</p>"
        "<p>To cover 5 m: 5 = &frac12;(0.5)t&sup2; &rArr; t&sup2; = 20 &rArr; t = 4.47 s.</p>"
        "<p>Distance moved by the truck = &frac12;(2)(20) = <b>20 m</b>.</p>"),
 dict(no=12, t="SA", m=2,
      q="A disc revolves with a speed of 33\u2153 rpm and has a radius of 15 cm. Two coins are placed at 4 cm and 14 cm from the centre. If the coefficient of friction between the records and the coins is 0.15, which coin will ride with the disc?",
      a="<p>&omega; = 33.33 &times; 2&pi;/60 = 3.49 rad/s. Maximum acceleration friction can supply = &mu;g = 1.47 m/s&sup2;.</p>"
        "<p>Required &omega;&sup2;r: at 4 cm = 12.2 &times; 0.04 = 0.49 m/s&sup2; &lt; 1.47 &rArr; <b>the coin at 4 cm rides with the "
        "disc</b>; at 14 cm = 1.71 m/s&sup2; &gt; 1.47 &rArr; the coin at 14 cm slips off tangentially.</p>"),
 dict(no=13, t="SA", m=2,
      q="A motorcyclist riding in a 'death-well' (a vertical loop of radius 25 m) does not drop down at the uppermost point even though he is not attached to the roof. Explain why, and find the minimum speed required there.",
      a="<p>At the top both the weight and (if any) the normal reaction point toward the centre and together supply the centripetal "
        "force: mg + N = mv&sup2;/R. The minimum speed corresponds to N = 0:</p>"
        "<p>v&#7504;&#7522;&#7518; = &radic;(gR) = &radic;(9.8 &times; 25) = <b>15.7 m/s</b>. Above this speed the roof pushes him down and "
        "he stays in contact.</p>"),
 dict(no=14, t="SA", m=3,
      q="A block of mass 3 kg is pushed against a vertical wall by a horizontal force of 700 N. The coefficient of friction between the block and the wall is 0.25. What is the frictional force on the block? Will it slip? (g = 9.8 m/s\u00b2)",
      a="<p>Normal reaction N = 700 N (the applied horizontal force). Limiting friction f&#7504; = &mu;N = 0.25 &times; 700 = 175 N.</p>"
        "<p>Weight = 3 &times; 9.8 = 29.4 N &lt; 175 N &rArr; the block does <b>not</b> slip; the actual frictional force is only "
        "<b>29.4 N upward</b>, balancing the weight (static friction is self-adjusting).</p>"),
 dict(no=15, t="LA", m=5,
      q="Derive the expression for the maximum safe speed of a vehicle on a banked circular road when friction is present, and also the optimum speed at which no friction is needed.",
      a="<p>Road banked at angle &theta;, radius R, coefficient &mu;. Resolving the normal reaction N: "
        "N cos&theta; + f sin&theta; = mg and N sin&theta; &minus; f cos&theta; = mv&sup2;/R, with f = &mu;N at the limit.</p>"
        "<p><b>Optimum (no friction):</b> tan&theta; = v&sup2;/Rg &rArr; <span class='fx'>v&#8342;&#7524; = &radic;(Rg tan&theta;)</span> "
        "&mdash; the centripetal force comes entirely from the horizontal component of N.</p>"
        "<p><b>Maximum safe speed:</b> <span class='fx'>v&#7504;&#8338;&#8347; = &radic;[Rg(&mu; + tan&theta;)/(1 &minus; &mu; tan&theta;)]</span>. "
        "For an unbanked road (&theta; = 0) this reduces to v&#7504;&#8338;&#8347; = &radic;(&mu;Rg).</p>"),
 dict(no=16, t="LA", m=5,
      q="State the law of conservation of linear momentum and prove it from Newton's second and third laws. Give three applications.",
      a="<p><b>Law:</b> if no external force acts on a system, its total linear momentum remains constant.</p>"
        "<p><b>Proof:</b> for two interacting bodies, F&#8321;&#8322; = &minus;F&#8322;&#8321; (third law). With F = dp/dt: "
        "dp&#8321;/dt = &minus;dp&#8322;/dt &rArr; d(p&#8321; + p&#8322;)/dt = 0 &rArr; p&#8321; + p&#8322; = constant. "
        "Generally F&#8338;&#8349;&#7524; = dP/dt, so F&#8338;&#8349;&#7524; = 0 &rArr; P = constant.</p>"
        "<p><b>Applications:</b> (1) recoil of a gun, V = &minus;mv/M; (2) rocket propulsion, mv&#8338; = &minus;MV&#8342;; "
        "(3) collisions and explosions; (4) a person jumping from a boat pushes it backward; (5) the 'fan boat' and the "
        "garden-hose reaction.</p>"),
 dict(no=17, t="LA", m=5,
      q="Two blocks A (5 kg) and B (10 kg), in contact with each other, rest against a rigid partition. The coefficient of friction between the blocks and the table is 0.15. A force of 200 N is applied horizontally to A. What is (a) the reaction of the partition, (b) the action&ndash;reaction pair between A and B? What happens when the partition is removed? (g = 9.8 m/s\u00b2)",
      a="<p>Friction on A = 0.15 &times; 5 &times; 9.8 = 7.35 N; on B = 0.15 &times; 10 &times; 9.8 = 14.7 N.</p>"
        "<p><b>(a)</b> The system is at rest, so the partition must balance the net push: reaction = 200 &minus; 7.35 &minus; 14.7 = "
        "<b>177.95 N</b>, opposite to the applied force.</p>"
        "<p><b>(b)</b> A pushes B with 200 &minus; 7.35 = <b>192.65 N</b>; B pushes back on A with the same magnitude.</p>"
        "<p><b>Partition removed:</b> a = (200 &minus; 22.05)/15 = 11.86 m/s&sup2;. Now A needs 5 &times; 11.86 = 59.3 N net, so it "
        "pushes B with 200 &minus; 7.35 &minus; 59.3 = <b>133.35 N</b> &mdash; the action&ndash;reaction force <b>changes</b>.</p>"),
],
}
