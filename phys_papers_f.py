# -*- coding: utf-8 -*-
"""RBSE Class 11 Physics — second PYQ wave from the KW-321 paper (HY 2023-24).

Pages 4-6 of KW-321 were re-OCR-ed at 400 dpi (tesseract hin+eng); only the
questions that came out *clean and unambiguous* were transcribed. `no` starts
at 51 so qids never collide with the original HY24D numbers (1-12).
"""

PAPERS_F = {
"HY24D": [
 dict(ch=2, no=51, t="SA", m=2,
      q="The time period of a simple pendulum depends on its length (l), mass of the bob (m) "
        "and acceleration due to gravity (g). Using the method of dimensions, derive the relation "
        "for its time period.",
      a="<p>Let T = k l<sup>a</sup> m<sup>b</sup> g<sup>c</sup>. Writing dimensions: "
        "[M&#8304;L&#8304;T&#185;] = [L]<sup>a</sup>[M]<sup>b</sup>[L T&#8315;&#178;]<sup>c</sup>. "
        "Comparing: b = 0, a + c = 0, &minus;2c = 1 &rArr; c = &minus;&frac12;, a = &frac12;. "
        "So <b>T = k &radic;(l/g)</b>; experiment gives k = 2&pi;, i.e. <b>T = 2&pi; &radic;(l/g)</b>. "
        "Note mass does not appear &mdash; the period is independent of m.</p>"),
 dict(ch=3, no=52, t="SA", m=2,
      q="Using the graphical method, derive the second equation of motion "
        "(x = ut + &frac12;at&sup2;).",
      a="<p>In the v&ndash;t graph of uniformly accelerated motion the figure under the line is a "
        "trapezium: distance x = area = rectangle + triangle = u t + &frac12; t (v &minus; u). "
        "With v = u + at, (v &minus; u) = a t, so <b>x = u t + &frac12; a t&sup2;</b>.</p>"),
 dict(ch=5, no=53, t="SA", m=2,
      q="A block of mass 4 kg rests on a horizontal surface. The surface is slowly raised; the "
        "block just starts to slide when the inclination reaches 15&deg;. Find the coefficient of "
        "static friction between the block and the surface.",
      a="<p>At the limiting angle (angle of repose) &mu;&#8347; = tan &theta;. "
        "&mu;&#8347; = tan 15&deg; = <b>0.27</b> (approx). The mass is irrelevant &mdash; the "
        "condition mg sin&theta; = &mu;&#8347; mg cos&theta; cancels m.</p>"),
 dict(ch=7, no=54, t="SA", m=2,
      q="A particle is located at r&#8407; = (&icirc; &minus; &jcirc; + k&#770;) m. A force "
        "F&#8407; = (7&icirc; + 3&jcirc; &minus; 5k&#770;) N acts on it. Find the torque about the origin.",
      a="<p>&tau;&#8407; = r&#8407; &times; F&#8407; = determinant |&icirc; &jcirc; k&#770;; 1 &minus;1 1; "
        "7 3 &minus;5|.<br>&icirc;: (&minus;1)(&minus;5) &minus; (1)(3) = 2; "
        "&jcirc: &minus;[(1)(&minus;5) &minus; (1)(7)] = 12; "
        "k&#770;: (1)(3) &minus; (&minus;1)(7) = 10.<br>"
        "<b>&tau;&#8407; = (2&icirc; + 12&jcirc; + 10k&#770;) N&middot;m.</b></p>"),
 dict(ch=6, no=55, t="SA", m=2,
      q="Find the loss of kinetic energy in a perfectly inelastic one-dimensional collision of two "
        "bodies.",
      a="<p>After a perfectly inelastic collision both bodies move with "
        "v = (m&#8321;v&#8321; + m&#8322;v&#8322;)/(m&#8321; + m&#8322;). "
        "&Delta;K = K&#7522; &minus; K&#7530; simplifies to "
        "<b>&Delta;K = &frac12; [m&#8321;m&#8322;/(m&#8321;+m&#8322;)] (v&#8321; &minus; v&#8322;)&sup2;</b> "
        "&mdash; always positive, so kinetic energy is always lost (converted to heat, sound, "
        "deformation).</p>"),
 dict(ch=11, no=56, t="SA", m=2,
      q="Explain the conduction and convection methods of heat transfer.",
      a="<p><b>Conduction:</b> heat flows through a body without actual migration of particles &mdash; "
        "the hotter end's atoms vibrate more and pass energy to neighbours (free electrons help in "
        "metals). Rate: H = KA(T&#8321; &minus; T&#8322;)/l. <b>Convection:</b> heat is carried by the "
        "actual movement of fluid particles &mdash; heated fluid expands, becomes lighter and rises, "
        "cooler fluid sinks, setting up convection currents (natural or forced).</p>"),
 dict(ch=11, no=57, t="SA", m=2,
      q="Describe the experimental arrangement for the verification of Newton's law of cooling.",
      a="<p>A calorimeter (copper vessel, blackened outside) filled with hot water is placed inside a "
        "larger vessel whose walls are lagged/double-walled to keep surroundings at steady temperature "
        "T&#8320;. A thermometer reads the water temperature. Note readings at equal intervals; the "
        "fall of temperature per minute is plotted against the mean excess temperature "
        "(&theta; &minus; &theta;&#8320;). Newton's law dT/dt = &minus;k(T &minus; T&#8320;) is verified "
        "if the graph is a straight line through the origin.</p>"),
 dict(ch=4, no=58, t="SA", m=3,
      q="An aeroplane flies at a steady speed of 900 km/h and describes a horizontal loop of radius "
        "1 km. Compare its centripetal acceleration with the acceleration due to gravity.",
      a="<p>v = 900 km/h = 250 m/s, r = 1000 m. "
        "a&#8342; = v&sup2;/r = 250&sup2;/1000 = <b>62.5 m/s&sup2;</b>. "
        "a&#8342;/g = 62.5/9.8 &asymp; <b>6.4</b> &mdash; the centripetal acceleration is about "
        "6.4 times g.</p>"),
 dict(ch=8, no=59, t="SA", m=3,
      q="Derive the expression for the acceleration due to gravity at a depth d below the earth's "
        "surface.",
      a="<p>At depth d only the inner sphere of radius (R &minus; d) attracts (shell theorem). "
        "g&#8242; = G M&#8242;/(R &minus; d)&sup2; with M&#8242; = (4/3)&pi;(R &minus; d)&sup3;&rho;. "
        "So g&#8242; = (4/3)&pi;G&rho;(R &minus; d) = g(R &minus; d)/R, i.e. "
        "<b>g&#8242; = g(1 &minus; d/R)</b> &mdash; g decreases linearly with depth and is zero at "
        "the centre.</p>"),
 dict(ch=10, no=60, t="LA", m=3,
      q="State Bernoulli's theorem and prove it.",
      a="<p><b>Statement:</b> for the streamline flow of an incompressible, non-viscous fluid, "
        "P + &frac12;&rho;v&sup2; + &rho;gh = constant along a streamline. "
        "<b>Proof (work&ndash;energy):</b> in time t a fluid element moves from section 1 (A&#8321;, "
        "v&#8321;, h&#8321;) to section 2 (A&#8322;, v&#8322;, h&#8322;). Work by pressure forces "
        "W = (P&#8321; &minus; P&#8322;)V. This equals the gain in KE + PE: "
        "(P&#8321; &minus; P&#8322;)V = &frac12;&rho;V(v&#8322;&sup2; &minus; v&#8321;&sup2;) + "
        "&rho;Vg(h&#8322; &minus; h&#8321;). Dividing by V and rearranging gives "
        "P&#8321; + &frac12;&rho;v&#8321;&sup2; + &rho;gh&#8321; = P&#8322; + &frac12;&rho;v&#8322;&sup2; "
        "+ &rho;gh&#8322;. It is simply conservation of mechanical energy per unit volume.</p>"),
 dict(ch=6, no=61, t="SA", m=3,
      q="Derive expressions for the kinetic and potential energy of a spring. Show that the total "
        "mechanical energy remains conserved.",
      a="<p>For a spring of constant k stretched by x: <b>U = &frac12;kx&sup2;</b> "
        "(work done against the restoring force). If the mass m moves with speed v, "
        "<b>K = &frac12;mv&sup2;</b>. During oscillation of amplitude A, energy conservation gives "
        "&frac12;mv&sup2; + &frac12;kx&sup2; = <b>&frac12;kA&sup2; = constant</b> &mdash; at the mean "
        "position all energy is kinetic, at the extremes all potential; the total never changes.</p>"),
 dict(ch=7, no=62, t="LA", m=4,
      q="The speed of a motor wheel increases uniformly from 1200 rpm to 3120 rpm in 16 seconds. "
        "(i) What is its angular acceleration? (ii) How many revolutions does the engine make during "
        "this time?",
      a="<p>&omega;&#8320; = 1200 rpm = 40&pi; rad/s, &omega; = 3120 rpm = 104&pi; rad/s, t = 16 s. "
        "<b>(i)</b> &alpha; = (&omega; &minus; &omega;&#8320;)/t = 64&pi;/16 = <b>4&pi; rad/s&sup2; "
        "&asymp; 12.6 rad/s&sup2;</b>. <b>(ii)</b> &theta; = &omega;&#8320;t + &frac12;&alpha;t&sup2; "
        "= 640&pi; + 512&pi; = 1152&pi; rad. Revolutions = 1152&pi;/2&pi; = <b>576</b>.</p>"),
],
}
