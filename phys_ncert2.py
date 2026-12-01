# -*- coding: utf-8 -*-
"""NCERT important questions, chapters 6-8 (continuation of phys_ncert.py)."""

NCERT_IMP2 = {
6: [
 dict(no=1, t="MCQ", m=1, q="The work done by the centripetal force on a body in uniform circular motion is:",
      o="Positive|Negative|Zero|Equal to the kinetic energy",
      a="<p><b>(c) Zero.</b> The force is perpendicular to the displacement at every instant, so F&middot;ds = 0 and the kinetic "
        "energy stays constant.</p>"),
 dict(no=2, t="MCQ", m=1, q="In an elastic collision of two bodies:",
      o="Only momentum is conserved|Only kinetic energy is conserved|Both momentum and kinetic energy are conserved|Neither is conserved",
      a="<p><b>(c) Both are conserved.</b> In an inelastic collision only momentum is conserved; the loss in kinetic energy appears "
        "as heat, sound and deformation.</p>"),
 dict(no=3, t="MCQ", m=1, q="Two bodies have the same momentum. The lighter body has:",
      o="Less kinetic energy|More kinetic energy|The same kinetic energy|Zero kinetic energy",
      a="<p><b>(b) More kinetic energy.</b> K = p&sup2;/2m, so at constant p, K &prop; 1/m.</p>"),
 dict(no=4, t="MCQ", m=1, q="If the kinetic energy of a body becomes four times, its momentum becomes:",
      o="Four times|Three times|Two times|Unchanged",
      a="<p><b>(c) Two times.</b> p = &radic;(2mK) &prop; &radic;K &rArr; &radic;4 = 2.</p>"),
 dict(no=5, t="SA", m=3,
      q="The sign of work done by a force on a body is important. State whether the work is positive or negative in: (a) the work done by a man in lifting a bucket out of a well, (b) the work done by the gravitational force in the above, (c) the work done by friction on a body sliding down an inclined plane, (d) the work done by an applied force on a body moving on a rough horizontal plane with uniform velocity, (e) the work done by the resistive force of air on a vibrating pendulum in bringing it to rest.",
      a="<p><b>(a) Positive</b> &mdash; force and displacement are both upward.</p>"
        "<p><b>(b) Negative</b> &mdash; gravity acts down while the bucket moves up.</p>"
        "<p><b>(c) Negative</b> &mdash; friction opposes the motion.</p>"
        "<p><b>(d) Positive</b> &mdash; the applied force is along the direction of motion (it balances friction, which does equal "
        "negative work, so the net work is zero).</p>"
        "<p><b>(e) Negative</b> &mdash; air resistance is always opposite to the velocity.</p>"),
 dict(no=6, t="SA", m=2,
      q="A body of mass 0.5 kg moves in a straight line with velocity v = ax\u00b3\u2044\u00b2, where a = 5 m\u207b\u00b9\u2044\u00b2 s\u207b\u00b9. What is the work done by the net force during its displacement from x = 0 to x = 2 m?",
      a="<p>At x = 2: v = 5 &times; 2&#185;&#8311;&sup2; = 5 &times; 2.828 = 14.14 m/s (at x = 0, v = 0).</p>"
        "<p>W&#7524;&#8338;&#7524; = &Delta;K = &frac12; &times; 0.5 &times; (14.14)&sup2; = <b>50 J</b>.</p>"),
 dict(no=7, t="SA", m=3,
      q="The blades of a windmill sweep out a circle of area A = 30 m\u00b2 and the wind flows perpendicular to the blades at 36 km/h. If the density of air is 1.2 kg m\u207b\u00b3, (a) what is the mass of the air passing through it in time t? (b) What is the kinetic energy of this air? (c) If 25% of the wind energy is converted into electrical energy, what is the electrical power produced?",
      a="<p>v = 36 km/h = 10 m/s.</p>"
        "<p><b>(a)</b> m = &rho; A v t = 1.2 &times; 30 &times; 10 &times; t = <b>360 t kg</b>.</p>"
        "<p><b>(b)</b> K = &frac12;mv&sup2; = &frac12; &times; 360t &times; 100 = <b>1.8 &times; 10&#8308; t J</b>.</p>"
        "<p><b>(c)</b> P = 0.25 &times; K/t = 0.25 &times; 1.8 &times; 10&#8308; = <b>4.5 kW</b> "
        "(in general P = &frac12;&eta;&rho;Av&sup3;).</p>"),
 dict(no=8, t="SA", m=3,
      q="A body of mass 2 kg initially at rest moves under the action of an applied horizontal force of 20 N on a table with coefficient of kinetic friction 0.1. Compute the work done by the applied force, by friction, by the net force on the body, and the change in kinetic energy in 10 s.",
      a="<p>f = &mu;&#8342;mg = 0.1 &times; 2 &times; 9.8 = 1.96 N; net force = 20 &minus; 1.96 = 18.04 N; "
        "a = 18.04/2 = 9.02 m/s&sup2;; s = &frac12; &times; 9.02 &times; 100 = 451 m.</p>"
        "<p><b>Applied force:</b> 20 &times; 451 = <b>9020 J</b>. <b>Friction:</b> &minus;1.96 &times; 451 = <b>&minus;884 J</b>. "
        "<b>Net force:</b> 18.04 &times; 451 = <b>8136 J</b>.</p>"
        "<p><b>&Delta;K</b> = &frac12; &times; 2 &times; (9.02 &times; 10)&sup2; = <b>8136 J</b> &mdash; equal to the work of the net "
        "force, confirming the work&ndash;energy theorem.</p>"),
 dict(no=9, t="SA", m=2,
      q="A body of mass 1 kg moves along the x-axis with potential energy U(x) = kx\u00b2/2, k = 0.5 N m\u207b\u00b9. If the total energy of the body is 1 J, show that it turns back at x = \u00b1 2 m.",
      a="<p>At the turning point all the energy is potential: &frac12; k x&sup2; = E &rArr; &frac12; &times; 0.5 &times; x&sup2; = 1 "
        "&rArr; x&sup2; = 4 &rArr; <b>x = &plusmn;2 m</b>. At these points K = 0 and the restoring force F = &minus;kx pushes the body "
        "back toward x = 0.</p>"),
 dict(no=10, t="SA", m=2,
      q="Two identical ball bearings in contact with each other and resting on a frictionless table are hit head-on by another ball bearing of the same mass moving initially with speed V. The impact is elastic. What is the possible outcome?",
      a="<p>The incoming bearing stops and the <b>third bearing moves off with speed V</b> while the first two remain at rest. "
        "Any other outcome (e.g. all three moving) would violate conservation of kinetic energy along with momentum; for equal "
        "masses in a head-on elastic collision the velocities are exchanged.</p>"),
 dict(no=11, t="SA", m=2,
      q="Show that the time rate of change of the kinetic energy of a particle is F\u00b7v.",
      a="<p>K = &frac12;mv&sup2; = &frac12;m<b>v</b>&middot;<b>v</b>. Differentiating: dK/dt = m<b>v</b>&middot;(d<b>v</b>/dt) = "
        "<b>v</b>&middot;(m<b>a</b>) = <span class='fx'><b>F</b>&middot;<b>v</b></span> &mdash; this is the instantaneous power "
        "delivered by the net force.</p>"),
 dict(no=12, t="SA", m=3,
      q="A bob of mass m is suspended by a string of length l and is given a horizontal velocity v at the lowest point A such that it describes a semi-circular arc with the string slack only at the topmost point. Find the velocities at the lowest and topmost points and the tensions in the string.",
      a="<p>At the top C the string is just slack, so T = 0 and mg = mv&#7514;&sup2;/l &rArr; <b>v&#7514; = &radic;(gl)</b>.</p>"
        "<p>Energy conservation from A to C: &frac12;mv&#7503;&sup2; = &frac12;mv&#7514;&sup2; + mg(2l) &rArr; "
        "<b>v&#7503; = &radic;(5gl)</b>. At the horizontal position B, v&#7505; = &radic;(3gl).</p>"
        "<p>Tensions: at A, T &minus; mg = mv&#7503;&sup2;/l &rArr; <b>T = 6mg</b>; at B, <b>T = 3mg</b> (the weight has no radial "
        "component); at C, <b>T = 0</b>.</p>"),
 dict(no=13, t="SA", m=3,
      q="A bullet of mass 0.012 kg travelling horizontally at 70 m/s strikes a block of mass 0.4 kg suspended from the ceiling by a thin wire and comes to rest relative to the block. Estimate the height to which the block rises, and the amount of heat produced in the block.",
      a="<p>Momentum conservation: v = (0.012 &times; 70)/(0.412) = <b>2.04 m/s</b>.</p>"
        "<p>Rise h = v&sup2;/2g = 4.16/19.6 = <b>0.212 m</b>.</p>"
        "<p>Heat = loss of kinetic energy = &frac12;(0.012)(70)&sup2; &minus; &frac12;(0.412)(2.04)&sup2; = 29.4 &minus; 0.86 = "
        "<b>28.5 J</b>.</p>"),
 dict(no=14, t="SA", m=2,
      q="The bob of a pendulum of length 1.5 m is released from the horizontal position. How much speed does the bob acquire at the lowest point, given that 5% of its initial energy is dissipated against air resistance?",
      a="<p>Initial energy = mgl = m &times; 9.8 &times; 1.5 = 14.7 m J. After 5% loss: K = 0.95 &times; 14.7 m = 13.965 m.</p>"
        "<p>&frac12;mv&sup2; = 13.965 m &rArr; v = &radic;(27.93) = <b>5.29 m/s</b>.</p>"),
 dict(no=15, t="SA", m=3,
      q="A pump on the ground floor is used to fill a tank of volume 30 m\u00b3 in 15 minutes. If the tank is 40 m above the ground and the efficiency of the pump is 30%, how much electric power is consumed?",
      a="<p>m = 30 &times; 1000 = 3 &times; 10&#8308; kg; output work = mgh = 3 &times; 10&#8308; &times; 9.8 &times; 40 = "
        "1.176 &times; 10&#8311; J in 900 s &rArr; output power = 13.1 kW.</p>"
        "<p>Input = output/&eta; = 13.1/0.3 = <b>43.6 kW</b> &mdash; most of the drawn power is lost as heat.</p>"),
 dict(no=16, t="SA", m=2,
      q="A raindrop of radius 2 mm falls from a height of 500 m. What is the work done by the gravitational force in the first and second halves of its journey? What is the work done by the resistive force if it reaches the ground with a speed of 10 m/s?",
      a="<p>m = (4/3)&pi;r&sup3;&rho; = (4/3)&pi;(2 &times; 10&#8315;&sup3;)&sup3; &times; 10&sup3; = 3.35 &times; 10&#8315;&#8309; kg.</p>"
        "<p>Work by gravity over each 250 m half = mgh = 3.35 &times; 10&#8315;&#8309; &times; 9.8 &times; 250 = <b>0.082 J</b> "
        "(the same in both halves, since gravity is a constant conservative force).</p>"
        "<p>Energy at the top = mgh = 0.164 J; at the ground K = &frac12;mv&sup2; = 1.68 &times; 10&#8315;&#8308; J. "
        "Work by air resistance = 1.68 &times; 10&#8315;&#8308; &minus; 0.164 = <b>&minus;0.162 J</b>.</p>"),
 dict(no=17, t="LA", m=5,
      q="Derive the expressions for the velocities of two bodies after a one-dimensional elastic collision, and discuss the special cases: (a) equal masses, (b) one body very heavy and initially at rest, (c) one body very light and initially at rest.",
      a="<p>Momentum: m&#8321;u&#8321; + m&#8322;u&#8322; = m&#8321;v&#8321; + m&#8322;v&#8322;. Kinetic energy: "
        "m&#8321;u&#8321;&sup2; + m&#8322;u&#8322;&sup2; = m&#8321;v&#8321;&sup2; + m&#8322;v&#8322;&sup2;. Rearranging gives "
        "u&#8321; &minus; u&#8322; = v&#8322; &minus; v&#8321; (relative velocity of approach = of separation) and, solving:</p>"
        "<p><span class='fx'>v&#8321; = [(m&#8321; &minus; m&#8322;)u&#8321; + 2m&#8322;u&#8322;]/(m&#8321; + m&#8322;)</span>, "
        "<span class='fx'>v&#8322; = [(m&#8322; &minus; m&#8321;)u&#8322; + 2m&#8321;u&#8321;]/(m&#8321; + m&#8322;)</span>.</p>"
        "<p><b>(a) m&#8321; = m&#8322;:</b> v&#8321; = u&#8322;, v&#8322; = u&#8321; &mdash; velocities are exchanged "
        "(with u&#8322; = 0 the first stops completely).</p>"
        "<p><b>(b) m&#8321; &gt;&gt; m&#8322;, u&#8322; = 0:</b> v&#8321; &asymp; u&#8321; and v&#8322; &asymp; 2u&#8321; &mdash; the "
        "light body rebounds at double the speed (a ball thrown at a moving truck).</p>"
        "<p><b>(c) m&#8321; &lt;&lt; m&#8322;, u&#8322; = 0:</b> v&#8321; &asymp; &minus;u&#8321; (bounces back with the same speed) "
        "and v&#8322; &asymp; 0 &mdash; a ball dropped on the floor, a neutron hitting a lead block.</p>"),
 dict(no=18, t="LA", m=4,
      q="State the work&ndash;energy theorem and prove it for a variable force acting in one dimension. Hence show that for a conservative force the total mechanical energy is conserved.",
      a="<p><b>Theorem:</b> W&#7524;&#8338;&#7524; = &Delta;K.</p>"
        "<p><b>Proof:</b> W = &int;&#8339;&#8321;&#8339;&#8322; F dx = &int; m(dv/dt) dx = &int; m v dv = &frac12;mv&#8322;&sup2; &minus; "
        "&frac12;mv&#8321;&sup2; = K&#8337; &minus; K&#7522;.</p>"
        "<p><b>Conservation:</b> for a conservative force F = &minus;dU/dx, so W = &minus;&int;(dU/dx)dx = U&#7522; &minus; U&#8337;. "
        "Equating the two results: K&#8337; &minus; K&#7522; = U&#7522; &minus; U&#8337; &rArr; "
        "<span class='fx'>K&#8337; + U&#8337; = K&#7522; + U&#7522;</span> &mdash; the total mechanical energy is constant.</p>"),
],

7: [
 dict(no=1, t="MCQ", m=1, q="The moment of inertia of a uniform circular disc about a diameter is:",
      o="MR\u00b2|MR\u00b2/2|MR\u00b2/4|2MR\u00b2/5",
      a="<p><b>(c) MR&sup2;/4.</b> From the perpendicular-axes theorem, I&#7513; + I&#7527; = I&#8348; = MR&sup2;/2 and by symmetry "
        "I&#7513; = I&#7527; = MR&sup2;/4.</p>"),
 dict(no=2, t="MCQ", m=1, q="The perpendicular-axes theorem is applicable to:",
      o="Every rigid body|Only plane laminar bodies|Only bodies of revolution|Only irregular bodies",
      a="<p><b>(b) Only plane laminar bodies</b> &mdash; the theorem I&#8348; = I&#8339; + I&#7527; requires all the mass to lie in one "
        "plane, with the z-axis perpendicular to it through the intersection point of the x and y axes.</p>"),
 dict(no=3, t="MCQ", m=1, q="For a body rolling without slipping on a horizontal surface, the relation between the linear and angular velocities is:",
      o="v = \u03c9/R|v = R\u03c9|v = \u03c9\u00b2R|v = R/\u03c9",
      a="<p><b>(b) v = R&omega;.</b> The point of contact is instantaneously at rest, so the centre moves at R&omega;. "
        "Then K&#7512;&#8338;&#7507; = &frac12;mv&sup2; + &frac12;I&omega;&sup2;.</p>"),
 dict(no=4, t="MCQ", m=1, q="When no external torque acts on a body, the quantity that remains conserved is:",
      o="Kinetic energy|Angular momentum|Moment of inertia|Angular acceleration",
      a="<p><b>(b) Angular momentum</b>, since &tau; = dL/dt = 0 &rArr; L = I&omega; = constant. (I may change &mdash; then &omega; "
        "changes and the rotational kinetic energy changes too.)</p>"),
 dict(no=5, t="SA", m=2,
      q="Locate the centre of mass of a sphere, a cylinder, a ring and a cube, each of uniform mass density. Does the centre of mass of a body necessarily lie inside the body?",
      a="<p>For all four, by symmetry, the centre of mass is at the <b>geometric centre</b>.</p>"
        "<p><b>No</b> &mdash; for a ring the geometric centre lies in the hollow space, not in the material of the body. Other "
        "examples: a hollow sphere, a banana-shaped boomerang, a horseshoe, an L-shaped or C-shaped lamina.</p>"),
 dict(no=6, t="SA", m=2,
      q="Find the centre of mass of an HCl molecule, given that the separation between the nuclei is 1.27 \u00c5 and that a chlorine atom is about 35.5 times as massive as a hydrogen atom (nearly all the mass is in the nuclei).",
      a="<p>Taking the H nucleus as origin: x&#7512; = (m&#7510; &times; 0 + 35.5m &times; 1.27)/(m + 35.5m) = "
        "35.5 &times; 1.27/36.5 = <b>1.235 &Aring;</b> from the hydrogen nucleus (i.e. only 0.035 &Aring; from the chlorine "
        "nucleus) &mdash; the centre of mass lies very close to the heavier atom.</p>"),
 dict(no=7, t="SA", m=2,
      q="A child sits stationary at one end of a long trolley moving uniformly with speed V on a smooth floor. If the child gets up and runs about on the trolley in any manner, what is the speed of the centre of mass of the (trolley + child) system?",
      a="<p><b>Still V.</b> The forces between the child and the trolley are internal; no external horizontal force acts on the "
        "system, so the velocity of its centre of mass cannot change. The trolley recoils slightly while the child runs, exactly "
        "compensating.</p>"),
 dict(no=8, t="SA", m=2,
      q="A solid cylinder of mass 20 kg rotates about its own axis with angular speed 100 rad/s. The radius of the cylinder is 0.25 m. What is the kinetic energy associated with this rotation and the magnitude of the angular momentum of the cylinder about its axis?",
      a="<p>I = &frac12;MR&sup2; = &frac12; &times; 20 &times; 0.0625 = <b>0.625 kg m&sup2;</b>.</p>"
        "<p>K = &frac12;I&omega;&sup2; = &frac12; &times; 0.625 &times; 10&#8308; = <b>3125 J</b>; "
        "L = I&omega; = 0.625 &times; 100 = <b>62.5 J s</b> (kg m&sup2; s&#8315;&sup1;).</p>"),
 dict(no=9, t="SA", m=3,
      q="A child stands at the centre of a turntable with his two arms outstretched. The turntable rotates at 40 rpm. What is the angular speed of the child if he folds his hands back and thereby reduces his moment of inertia to 2/5 of the initial value? Show that the child's new kinetic energy of rotation is more than the initial value, and account for the increase.",
      a="<p>No external torque &rArr; L conserved: I&#8321;&omega;&#8321; = I&#8322;&omega;&#8322; &rArr; &omega;&#8322; = &omega;&#8321;(I&#8321;/I&#8322;) "
        "= 40 &times; 5/2 = <b>100 rpm</b>.</p>"
        "<p>K&#8322;/K&#8321; = (&frac12;I&#8322;&omega;&#8322;&sup2;)/(&frac12;I&#8321;&omega;&#8321;&sup2;) = (2/5)(100/40)&sup2; = 2.5 &mdash; the "
        "kinetic energy becomes <b>2.5 times</b> the initial value. The extra energy comes from the <b>muscular work</b> the child "
        "does in pulling his arms in.</p>"),
 dict(no=10, t="SA", m=2,
      q="A hollow cylinder of mass 3 kg and radius 40 cm has a rope wound around it. The rope is pulled with a force of 30 N. Find the angular acceleration produced and the linear acceleration of the rope (assume no slipping).",
      a="<p>I = MR&sup2; = 3 &times; 0.16 = 0.48 kg m&sup2;; &tau; = FR = 30 &times; 0.4 = 12 N m.</p>"
        "<p>&alpha; = &tau;/I = 12/0.48 = <b>25 rad/s&sup2;</b>; a = R&alpha; = 0.4 &times; 25 = <b>10 m/s&sup2;</b>.</p>"),
 dict(no=11, t="SA", m=2,
      q="To maintain a rotor at a uniform angular speed of 200 rad/s, an engine has to supply a torque of 180 N m. What is the power of the engine required? (Assume the engine is 100% efficient.)",
      a="<p>P = &tau;&omega; = 180 &times; 200 = <b>36,000 W = 36 kW</b>. This torque only balances the frictional torque &mdash; a "
        "frictionless rotor would need no power at constant &omega;.</p>"),
 dict(no=12, t="SA", m=3,
      q="From a uniform disc of radius R, a circular hole of radius R/2 is cut out, the centre of the hole being at R/2 from the centre of the original disc. Locate the centre of gravity of the remaining flat body.",
      a="<p>Treat the hole as negative mass. Original disc mass M, removed part m = M/4, at distance R/2 from the centre O.</p>"
        "<p>x&#7512; = (M &times; 0 &minus; m &times; R/2)/(M &minus; m) = &minus;(M/4)(R/2)/(3M/4) = <b>&minus;R/6</b>.</p>"
        "<p>So the centre of mass is <b>R/6 from O, on the side opposite to the hole</b>.</p>"),
 dict(no=13, t="SA", m=3,
      q="A solid sphere and a hollow sphere of the same mass and radius roll down the same inclined plane from rest without slipping. Which reaches the bottom first, and which has the greater kinetic energy there? Find the speed of a body rolling down from height h.",
      a="<p>Energy conservation: mgh = &frac12;mv&sup2; + &frac12;I&omega;&sup2; with &omega; = v/R and I = mk&sup2; "
        "&rArr; <span class='fx'>v = &radic;(2gh/(1 + k&sup2;/R&sup2;))</span>.</p>"
        "<p>Solid sphere k&sup2;/R&sup2; = 2/5 &rarr; v = &radic;(10gh/7); hollow sphere 2/3 &rarr; v = &radic;(6gh/5). The "
        "<b>solid sphere arrives first</b> (smaller k&sup2; &rArr; less energy locked in rotation). At the bottom both have the "
        "<b>same total kinetic energy</b> mgh &mdash; only the split between translation and rotation differs.</p>"),
 dict(no=14, t="LA", m=4,
      q="State and prove the theorem of perpendicular axes and the theorem of parallel axes.",
      a="<p><b>Perpendicular axes</b> (plane lamina): for a particle of mass m&#7522; at (x&#7522;, y&#7522;), I&#8339; = &Sigma;m&#7522;y&#7522;&sup2;, "
        "I&#7527; = &Sigma;m&#7522;x&#7522;&sup2;, I&#8348; = &Sigma;m&#7522;(x&#7522;&sup2; + y&#7522;&sup2;) &rArr; "
        "<span class='fx'>I&#8348; = I&#8339; + I&#7527;</span>.</p>"
        "<p><b>Parallel axes:</b> let the axis pass through P, displaced by <b>d</b> from a parallel axis through the centre of mass. "
        "I = &Sigma;m&#7522;|r&#7522; &minus; d|&sup2; = &Sigma;m&#7522;r&#7522;&sup2; + d&sup2;&Sigma;m&#7522; &minus; 2<b>d</b>&middot;&Sigma;m&#7522;r&#7522;. "
        "The last term vanishes because r&#7522; is measured from the centre of mass (&Sigma;m&#7522;r&#7522; = 0). Hence "
        "<span class='fx'>I = I&#7512;&#7504; + Md&sup2;</span>.</p>"
        "<p>Example: I of a disc about a tangent in its plane = MR&sup2;/4 + MR&sup2; = 5MR&sup2;/4.</p>"),
 dict(no=15, t="LA", m=5,
      q="Describe the motion of a rigid body which is rolling without slipping. Show that its total kinetic energy is the sum of translational and rotational parts, and find the speed of the centre of mass for a body rolling down an incline of height h.",
      a="<p>Rolling = translation of the centre of mass + rotation about it, with the contact point instantaneously at rest: "
        "<span class='fx'>v&#7512;&#7504; = R&omega;</span>. The velocity of a point at distance r from the centre is "
        "<b>v</b> + <b>&omega;</b> &times; <b>r</b>; hence the top of the wheel moves at 2v and the bottom at zero.</p>"
        "<p>K = &Sigma;&frac12;m&#7522;v&#7522;&sup2; = &frac12;Mv&#7512;&#7504;&sup2; + &frac12;I&#7512;&#7504;&omega;&sup2; (the cross term "
        "vanishes because &Sigma;m&#7522;r&#7522; = 0).</p>"
        "<p>Down an incline: mgh = &frac12;Mv&sup2;(1 + k&sup2;/R&sup2;) &rArr; "
        "<span class='fx'>v = &radic;(2gh/(1 + k&sup2;/R&sup2;))</span>; the acceleration down the plane is "
        "a = g sin&theta;/(1 + k&sup2;/R&sup2;). Friction is needed to start rolling but does no work (the contact point does not "
        "slide).</p>"),
 dict(no=16, t="SA", m=2,
      q="Define torque and angular momentum and derive the relation \u03c4 = dL/dt for a particle.",
      a="<p><b>&tau;</b> = r &times; F (turning effect of a force; unit N m) and <b>L</b> = r &times; p (rotational analogue of "
        "momentum; unit kg m&sup2; s&#8315;&sup1;).</p>"
        "<p>dL/dt = (dr/dt) &times; p + r &times; (dp/dt) = v &times; mv + r &times; F = 0 + r &times; F = <b>&tau;</b>.</p>"
        "<p>So the external torque equals the rate of change of angular momentum &mdash; the rotational form of Newton's second law; "
        "&tau; = 0 &rArr; L is conserved.</p>"),
],

8: [
 dict(no=1, t="MCQ", m=1, q="The value of g at a height equal to the radius of the earth is:",
      o="g/2|g/4|g/8|Zero",
      a="<p><b>(b) g/4.</b> g&#8242; = g R&sup2;/(R + h)&sup2; = gR&sup2;/(2R)&sup2; = g/4 at h = R = 6400 km.</p>"),
 dict(no=2, t="MCQ", m=1, q="The orbital velocity of a satellite very close to the earth's surface is approximately:",
      o="7.9 km/s|11.2 km/s|3.1 km/s|15.6 km/s",
      a="<p><b>(a) 7.9 km/s.</b> v&#8342; = &radic;(gR) = &radic;(9.8 &times; 6.4 &times; 10&#8310;) = 7.9 &times; 10&sup3; m/s. "
        "Escape velocity is &radic;2 times this = 11.2 km/s.</p>"),
 dict(no=3, t="MCQ", m=1, q="Kepler's second law is a direct consequence of the conservation of:",
      o="Energy|Linear momentum|Angular momentum|Mass",
      a="<p><b>(c) Angular momentum.</b> dA/dt = L/2m = constant, because the gravitational force is central (&tau; = 0). "
        "Hence a planet sweeps equal areas in equal times and moves fastest at perihelion.</p>"),
 dict(no=4, t="MCQ", m=1, q="The gravitational potential energy of a body of mass m at a distance r from the centre of the earth is:",
      o="GMm/r|\u2212GMm/r|GMm/r\u00b2|\u2212GMm/r\u00b2",
      a="<p><b>(b) &minus;GMm/r</b> (zero at infinity). Its negative value means the body is bound; &minus;GMm/r is also the "
        "potential &times; m, with V = &minus;GM/r.</p>"),
 dict(no=5, t="SA", m=2,
      q="Let us assume that our galaxy consists of 2.5 \u00d7 10\u00b9\u00b9 stars each of one solar mass. A star at a distance of 50,000 light years from the galactic centre takes how long to complete one revolution? The diameter of the Milky Way is 10\u2075 light years.",
      a="<p>M&#7512; = 2.5 &times; 10&#185;&sup1; &times; 2 &times; 10&sup3;&#8304; = 5 &times; 10&#8317;&sup1; kg; "
        "r = 50,000 ly = 5 &times; 10&#8308; &times; 9.46 &times; 10&#185;&#8317; = 4.73 &times; 10&sup2;&#8304; m.</p>"
        "<p>T = 2&pi;&radic;(r&sup3;/GM) = 2&pi;&radic;(1.06 &times; 10&#8310;&sup2;/3.34 &times; 10&#8315;&sup1;&#8304;) = "
        "1.12 &times; 10&#185;&#8308; s = <b>3.55 &times; 10&#8312; years</b> (&asymp; 355 million years).</p>"),
 dict(no=6, t="SA", m=2,
      q="If the zero of potential energy is taken at infinity, is the total energy of an orbiting satellite the negative of its kinetic energy or of its potential energy? Also: the energy required to move an orbiting satellite out of the earth's gravitational influence compared with that for a stationary object at the same height \u2014 which is less?",
      a="<p><b>Total energy = &minus;(kinetic energy).</b> K = GMm/2r, U = &minus;GMm/r, so E = K + U = &minus;GMm/2r = &minus;K. "
        "(It is half the potential energy.)</p>"
        "<p>An <b>orbiting satellite needs less energy</b>: it already possesses kinetic energy GMm/2r, so only +GMm/2r must be "
        "supplied to reach E = 0. A stationary object at height h has to be given the whole GMm/r (plus any launch energy).</p>"),
 dict(no=7, t="SA", m=2,
      q="The mass of Jupiter is about one-thousandth of the sun's mass and its orbital radius is about one-fifth of the sun's distance from the earth. Can the sun be considered to move in a circular orbit of radius equal to the sun&ndash;Jupiter separation?",
      a="<p>From Kepler's third law applied to the sun's motion about the common centre of mass: "
        "T&sup2; = 4&pi;&sup2;r&sup3;/GM. With r = 7.46 &times; 10&#185;&sup1; m (one-fifth of an AU &times; ... using r = 1.5 &times; 10&#185;&sup1;/5) "
        "and M = 10&#8315;&sup3; M&#8345;, T comes out &asymp; <b>11.86 years</b> &mdash; exactly Jupiter's orbital period, confirming "
        "the consistency of the two-body picture.</p>"),
 dict(no=8, t="SA", m=3,
      q="A body weighs 63 N on the surface of the earth. What is the gravitational force on it due to the earth at a height equal to half the radius of the earth?",
      a="<p>At h = R/2: g&#8242; = gR&sup2;/(R + R/2)&sup2; = g(4/9).</p>"
        "<p>W&#8242; = 63 &times; 4/9 = <b>28 N</b>.</p>"),
 dict(no=9, t="SA", m=3,
      q="Assuming the earth to be a sphere of uniform mass density, how much would a body weigh (in newtons) half way down to the centre of the earth if it weighed 250 N on the surface?",
      a="<p>Inside a uniform sphere, g&#8242; = g(1 &minus; d/R). At d = R/2, g&#8242; = g/2.</p>"
        "<p>Weight = 250/2 = <b>125 N</b>.</p>"),
 dict(no=10, t="SA", m=3,
      q="A rocket is fired with a speed of 5 km/s from the earth's surface. How far from the centre of the earth does the rocket go before it starts to come back? (M = 6 \u00d7 10\u00b2\u2074 kg, R = 6.4 \u00d7 10\u2076 m)",
      a="<p>Energy conservation: &frac12;mv&sup2; &minus; GMm/R = &minus;GMm/r.</p>"
        "<p>1/r = 1/R &minus; v&sup2;/2GM = 1.5625 &times; 10&#8315;&#8311; &minus; 2.5 &times; 10&#8311;/(7.2 &times; 10&#185;&#8308;) "
        "= 1.5625 &times; 10&#8315;&#8311; &minus; 0.347 &times; 10&#8315;&#8311; = 1.2155 &times; 10&#8315;&#8311; m&#8315;&sup1;.</p>"
        "<p>r = <b>8.2 &times; 10&#8310; m</b>, i.e. a height of 1.8 &times; 10&#8310; m above the surface.</p>"),
 dict(no=11, t="SA", m=3,
      q="A body projected vertically up from the surface of the earth with a speed equal to half the escape speed \u2014 how high does it rise?",
      a="<p>&frac12;m(v&#8338;/2)&sup2; &minus; GMm/R = &minus;GMm/(R + h). With v&#8338;&sup2; = 2GM/R this gives "
        "GM/(8R) = GM/(R + h) &minus; GM/R... simplifying: 1/(R + h) = 1/R &minus; 1/(8R) = 7/(8R).</p>"
        "<p>R + h = 8R/7 &rArr; <b>h = R/7 = 914 km</b> (with R = 6400 km).</p>"),
 dict(no=12, t="SA", m=3,
      q="Two heavy spheres each of mass 100 kg and radius 0.10 m are placed 1.0 m apart on a horizontal table. What is the gravitational force and potential at the midpoint of the line joining their centres? Is an object placed at that point in equilibrium, and is it stable or unstable?",
      a="<p>At the midpoint (r = 0.5 m from each): the forces are equal and opposite &rArr; <b>net force = 0</b>.</p>"
        "<p>Potential (a scalar) V = &minus;2GM/r = &minus;2 &times; 6.67 &times; 10&#8315;&sup1;&sup1; &times; 100/0.5 = "
        "<b>&minus;2.67 &times; 10&#8315;&#8312; J/kg</b>.</p>"
        "<p>The point is an equilibrium point but <b>unstable</b>: a small displacement produces a net force that pushes the object "
        "further away, toward the nearer sphere.</p>"),
 dict(no=13, t="SA", m=2,
      q="Three spheres, each of mass m, are placed at the corners of an equilateral triangle of side 1 m. Find the gravitational potential at the centroid of the triangle. If one sphere is removed, what are the potential and the field at the centroid?",
      a="<p>Distance of each corner from the centroid = (2/3) &times; (altitude) = (2/3)(&radic;3/2) = 1/&radic;3 m.</p>"
        "<p>V = &minus;3Gm/(1/&radic;3) = <b>&minus;3&radic;3 Gm</b>; with m = 1 kg, V = &minus;3.5 &times; 10&#8315;&sup1;&#8304; J/kg.</p>"
        "<p>With one sphere removed: V = &minus;2&radic;3 Gm = &minus;2.3 &times; 10&#8315;&sup1;&#8304; J/kg and the field "
        "E = 2Gm/(1/3) toward the remaining side = <b>6.7 &times; 10&#8315;&sup1;&#8304; N/kg</b> (pointing from the centroid toward "
        "the midpoint of the side joining the two remaining spheres).</p>"),
 dict(no=14, t="SA", m=3,
      q="Estimate the mass of the sun from the mean radius of the earth's orbit (1.5 \u00d7 10\u00b9\u00b9 m). Also find the distance of Jupiter from the sun if its orbital period is 11.86 times that of the earth.",
      a="<p><b>Mass of the sun:</b> M = 4&pi;&sup2;r&sup3;/GT&sup2; = 4&pi;&sup2;(1.5 &times; 10&#185;&sup1;)&sup3;/"
        "[6.67 &times; 10&#8315;&sup1;&sup1; &times; (3.156 &times; 10&#8311;)&sup2;] = <b>2.0 &times; 10&sup3;&#8304; kg</b>.</p>"
        "<p><b>Jupiter:</b> T&sup2; &prop; r&sup3; &rArr; r&#7510; = r&#8338;(T&#7510;/T&#8338;)&sup2;&#8311;&sup3; = "
        "1.5 &times; 10&#185;&sup1; &times; (11.86)&sup2;&#8311;&sup3; = 1.5 &times; 10&#185;&sup1; &times; 5.2 = "
        "<b>7.8 &times; 10&#185;&sup1; m</b> &asymp; 5.2 AU.</p>"),
 dict(no=15, t="LA", m=5,
      q="Derive the expression for the acceleration due to gravity at a height h above and at a depth d below the surface of the earth. Where is g maximum and where does it become zero?",
      a="<p><b>Surface:</b> g = GM/R&sup2;, from F = GMm/R&sup2; = mg.</p>"
        "<p><b>Height h:</b> g&#8242; = GM/(R + h)&sup2; = g(1 + h/R)&#8315;&sup2;. For h &lt;&lt; R, "
        "<span class='fx'>g&#8242; &asymp; g(1 &minus; 2h/R)</span> &mdash; a decrease of 2h/R fractionally; g = g/4 at h = R, "
        "and g &rarr; 0 as h &rarr; &infin;.</p>"
        "<p><b>Depth d:</b> only the mass inside radius (R &minus; d) acts, M&#8242; = M(R &minus; d)&sup3;/R&sup3;, so "
        "g&#8242; = GM&#8242;/(R &minus; d)&sup2; = <span class='fx'>g(1 &minus; d/R)</span> &mdash; decreasing linearly and reaching "
        "<b>zero at the centre</b>.</p>"
        "<p><b>Conclusion:</b> g is maximum at the surface (slightly larger at the poles than at the equator because R&#7505; &lt; R&#7503; "
        "and because of the centrifugal term); it decreases both upward and downward, fastest at first with height near the "
        "surface? (for equal h and d, the decrease with height is twice as rapid).</p>"),
 dict(no=16, t="LA", m=5,
      q="Derive the expression for the escape velocity of a body from the surface of the earth, calculate its value, and discuss whether it depends on the mass or the direction of projection.",
      a="<p>For the body just to escape, its total energy at infinity must be zero: "
        "&frac12;mv&#8338;&sup2; &minus; GMm/R = 0 &rArr; <span class='fx'>v&#8338; = &radic;(2GM/R) = &radic;(2gR)</span>.</p>"
        "<p>Numerically v&#8338; = &radic;(2 &times; 9.8 &times; 6.4 &times; 10&#8310;) = 1.12 &times; 10&#8308; m/s = "
        "<b>11.2 km/s</b>. On the moon it is only 2.3 km/s, which is why the moon has no atmosphere.</p>"
        "<p>It is <b>independent of the mass of the body</b> (m cancels), independent of the direction of projection, and depends "
        "only on the mass and radius of the planet &mdash; v&#8338; &prop; &radic;(M/R). It is &radic;2 times the orbital velocity "
        "near the surface.</p>"),
 dict(no=17, t="LA", m=5,
      q="Define a satellite. Obtain the expressions for the orbital velocity, the time period and the height of an artificial satellite, and describe a geostationary satellite.",
      a="<p><b>Orbital velocity:</b> GMm/r&sup2; = mv&#8342;&sup2;/r &rArr; <span class='fx'>v&#8342; = &radic;(GM/r) = &radic;(gR&sup2;/r)</span>; "
        "near the surface v&#8342; = &radic;(gR) = 7.9 km/s. Greater r &rArr; smaller v&#8342;.</p>"
        "<p><b>Time period:</b> T = 2&pi;r/v&#8342; = <span class='fx'>2&pi;&radic;(r&sup3;/GM)</span> (Kepler's third law). For "
        "r = R, T = 84.6 min &mdash; the minimum possible period.</p>"
        "<p><b>Height:</b> h = r &minus; R = (GMT&sup2;/4&pi;&sup2;)&#8309;&#8311;&sup3; &minus; R.</p>"
        "<p><b>Geostationary (parking) satellite:</b> T = 24 h in the equatorial plane, moving west to east &rArr; r = 42,300 km, "
        "h &asymp; 35,800 km, v&#8342; &asymp; 3.1 km/s. It appears fixed in the sky, so it is used for communication and weather "
        "observation. A <b>polar satellite</b> has a low orbit (a few hundred km) passing over the poles and scans the whole earth.</p>"),
 dict(no=18, t="SA", m=3,
      q="Explain why a person feels weightless inside a satellite orbiting the earth, although gravity is still acting there.",
      a="<p>Inside the satellite the person and the satellite both fall with the same acceleration "
        "g&#8242; = GM/r&sup2; toward the earth &mdash; they are in a state of continuous free fall around the planet. The normal "
        "reaction of the floor becomes <b>zero</b>, and the sensation of weight comes from that reaction, so the person feels "
        "weightless.</p>"
        "<p>Gravity is very much present &mdash; at 35,800 km it is still about 0.22 g; it is precisely what keeps the satellite in "
        "orbit. The same effect is felt in a freely falling lift.</p>"),
 dict(no=19, t="SA", m=2,
      q="State the universal law of gravitation and show that the gravitational force is a conservative central force. Give the value and dimensions of G.",
      a="<p><b>Law:</b> every particle attracts every other with a force F = GMm/r&sup2; directed along the line joining them.</p>"
        "<p><b>Central:</b> F is always along the position vector, so the torque &tau; = r &times; F = 0 &rArr; angular momentum is "
        "conserved. <b>Conservative:</b> the work done between two points is &int;F dr = GMm(1/r&#8321; &minus; 1/r&#8322;), independent "
        "of the path, and zero round a closed loop; a potential energy U = &minus;GMm/r can be defined.</p>"
        "<p><b>G</b> = 6.67 &times; 10&#8315;&sup1;&sup1; N m&sup2; kg&#8315;&sup2;, dimensions [M&#8315;&sup1;L&sup3;T&#8315;&sup2;] "
        "&mdash; measured first by Cavendish.</p>"),
],
}
