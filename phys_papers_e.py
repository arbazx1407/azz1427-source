# -*- coding: utf-8 -*-
"""RBSE Class 11 Physics — extra PYQ for the extended syllabus (Ch 9-11).

Transcribed from the same scanned papers (OCR in /home/user/ocr_phys/):
HY24A = 13/09/2024, HY24B = 14/07/2024, AN24 = NDP-116 annual.
These lists are *appended* to the existing paper question lists in build.py.
`no` values start at 51 so qids never collide with the original paper numbers.
"""

PAPERS_E = {
"HY24A": [
 dict(ch=9, no=51, t="TF", m=1, q="The elasticity of steel is higher than that of quartz.",
      a="<p><b>True.</b> For the same stress, steel deforms less and returns to its original shape "
        "better than quartz &mdash; i.e. steel has a larger Young's modulus. A material that resists "
        "deformation more (needs more stress for the same strain) is called <i>more elastic</i>.</p>"),
 dict(ch=9, no=52, t="VSA", m=1, q="Write Hooke's law.",
      a="<p>Within the elastic limit, <b>stress &prop; strain</b>, so &sigma; = Y&epsilon; where Y is the "
        "modulus of elasticity (Young's modulus). The law fails beyond the proportional limit.</p>"),
 dict(ch=9, no=53, t="VSA", m=1, q="Draw the stress-strain curve.",
      a="<p>Curve: straight line O&rarr;P (<b>proportional limit</b>, Hooke's region), then elastic limit / "
        "<b>yield point Y</b>, plastic region with <b>ultimate strength U</b>, ending at <b>fracture point F</b>. "
        "Slope of OP = Young's modulus. Beyond Y the wire shows permanent (plastic) strain.</p>"),
 dict(ch=9, no=54, t="LA", m=4,
      q="A copper wire of length 6 m and cross-sectional area 1.2 cm\u00b2 is stretched with a force of "
        "4.8 \u00d7 10\u00b3 N. If Young's modulus of copper is 1.2 \u00d7 10\u00b9\u00b9 N/m\u00b2, calculate: "
        "(a) stress (b) strain.",
      a="<p><b>(a) Stress</b> = F/A = 4.8 &times; 10&sup3; / (1.2 &times; 10&#8315;&#8308;) = "
        "<b>4 &times; 10&#8311; N/m&sup2;</b>.<br><b>(b) Strain</b> = stress/Y = 4 &times; 10&#8311; / "
        "1.2 &times; 10&sup1;&sup1; = <b>3.33 &times; 10&#8315;&#8308;</b> (dimensionless). "
        "(Extension would be strain &times; L = 2 mm.)</p>"),
],
"HY24B": [
 dict(ch=10, no=51, t="MCQ", m=1, q="The surface tension of a liquid at its critical temperature is:",
      o="Finite|Zero|Positive|Negative",
      a="<p><b>(b) Zero.</b> At the critical temperature the liquid-vapour interface disappears (meniscus "
        "vanishes), so surface tension becomes zero.</p>"),
 dict(ch=9, no=52, t="FILL", m=1, q="When a solid is compressed, the potential energy of its atoms \u2026",
      a="<p><b>increases.</b> Compression pushes atoms closer than the equilibrium separation r&#8320;; "
        "work done against inter-atomic repulsion is stored as potential energy.</p>"),
 dict(ch=9, no=53, t="VSA", m=1, q="What is the value of the elastic potential energy of a stretched spring?",
      a="<p>U = &frac12;kx&sup2; = &frac12;Fx (area under the force-extension line), where x is the extension "
        "and k the spring constant. Per unit volume this becomes &frac12; &times; stress &times; strain.</p>"),
 dict(ch=10, no=54, t="VSA", m=1, q="What is turbulent flow?",
      a="<p>Flow in which the velocity at any point changes irregularly with time and fluid layers mix in "
        "swirls (eddies). It appears above the critical speed; Reynolds number Re = &rho;vd/&eta; exceeds "
        "about 2000-4000.</p>"),
 dict(ch=11, no=55, t="SA", m=2, q="Write Newton's law of cooling and state the necessary restrictions on it.",
      a="<p>Rate of heat loss &prop; excess temperature: dQ/dt = k(T &minus; T<sub>s</sub>). "
        "<b>Restrictions:</b> (i) excess temperature small (&le; ~40 K), (ii) surroundings uniform and at rest "
        "(no forced convection change), (iii) surface nature/area unchanged during cooling.</p>"),
 dict(ch=9, no=56, t="SA", m=2, q="Define stress and strain and write their units.",
      a="<p><b>Stress</b> = restoring force per unit area, &sigma; = F/A, SI unit N/m&sup2; (pascal). "
        "<b>Strain</b> = change in dimension / original dimension; it is a ratio &rArr; <b>no unit, "
        "dimensionless</b>. Types: longitudinal, volumetric, shearing strain.</p>"),
 dict(ch=10, no=57, t="LA", m=4,
      q="Explain by giving an example what is meant by viscosity. Describe the effect of temperature on viscosity.",
      a="<p><b>Viscosity</b> is the property of a fluid that opposes relative motion between its layers; "
        "the viscous drag between layers is F = &eta;A(dv/dz). Example: honey is more viscous than water; "
        "machine oil thickens in winter. SI unit: Pa s (poise = 0.1 Pa s).<br><b>Effect of temperature:</b> "
        "in <i>liquids</i> heating weakens cohesive forces &rArr; viscosity <b>decreases</b>; in <i>gases</i> "
        "heating increases molecular momentum transfer &rArr; viscosity <b>increases</b>.</p>"),
 dict(ch=10, no=58, t="LA", m=4, q="What is capillarity? Mention some practical examples based on capillarity.",
      a="<p><b>Capillarity</b> is the rise (or fall) of a liquid in a very narrow tube due to surface tension "
        "and adhesion/cohesion: h = 2S cos&theta;/(r&rho;g). Examples: (i) oil rises in a lamp wick, "
        "(ii) water rises through soil pores to plant roots, (iii) ink flows to the pen nib, "
        "(iv) mercury <i>falls</i> in a glass tube (&theta; obtuse).</p>"),
],
"AN24": [
 dict(ch=10, no=51, t="MCQ", m=1, q="The height of the mercury column in a tube at atmospheric pressure is:",
      o="70 cm|58 cm|46 cm|76 cm",
      a="<p><b>(d) 76 cm.</b> One atmosphere balances a 76 cm column of mercury: P = h&rho;g = "
        "0.76 &times; 13.6 &times; 10&sup3; &times; 9.8 &asymp; 1.013 &times; 10&#8309; Pa.</p>"),
 dict(ch=11, no=52, t="MCQ", m=1, q="At which temperature is the density of water maximum?",
      o="4\u00b0C|0\u00b0C|\u221225\u00b0C|\u221227\u00b0C",
      a="<p><b>(a) 4&deg;C.</b> Because of anomalous expansion water <i>contracts</i> from 0&deg;C to 4&deg;C, "
        "so its volume is minimum (density maximum, 1000 kg/m&sup3;) at 4&deg;C &mdash; this is why lakes "
        "freeze from the top down and aquatic life survives.</p>"),
 dict(ch=10, no=53, t="FILL", m=1, q="Bernoulli's theorem is based on the law of conservation of \u2026",
      a="<p><b>energy.</b> For a streamlined, incompressible, non-viscous flow: P + &rho;gh + &frac12;&rho;v&sup2; "
        "= constant &mdash; i.e. pressure, potential and kinetic energy per unit volume trade off but total "
        "mechanical energy stays conserved.</p>"),
 dict(ch=9, no=54, t="FILL", m=1,
      q="The property of a substance to regain its original position after removing the deforming force is "
        "called \u2026",
      a="<p><b>elasticity.</b> (The opposite property &mdash; staying deformed &mdash; is plasticity; "
        "e.g. putty, dough.)</p>"),
 dict(ch=11, no=55, t="FILL", m=1, q="The boiling point \u2026 with an increase in pressure.",
      a="<p><b>increases.</b> Boiling happens when vapour pressure equals external pressure; raising the "
        "external pressure needs a higher temperature (pressure cooker principle). The reverse holds at "
        "altitude, where water boils below 100&deg;C.</p>"),
 dict(ch=9, no=56, t="SA", m=2, q="Define Hooke's law. Also draw the stress-strain curve.",
      a="<p><b>Hooke's law:</b> within elastic limit stress &prop; strain (&sigma; = Y&epsilon;). "
        "<b>Curve:</b> linear Hooke region up to proportional limit P, elastic limit/yield Y, plastic zone, "
        "ultimate strength U, fracture F. The straight-part slope gives Y; area under the line gives elastic "
        "energy density.</p>"),
 dict(ch=10, no=57, t="VSA", m=1, q="On which principle does the hydraulic lift work?",
      a="<p><b>Pascal's law:</b> pressure applied to an enclosed fluid is transmitted equally in all "
        "directions. A small force F&#8321; on area A&#8321; creates pressure that lifts a large load: "
        "F&#8322; = F&#8321;(A&#8322;/A&#8321;) &mdash; hydraulic lifts, brakes and presses all use this.</p>"),
 dict(ch=11, no=58, t="VSA", m=1, q="Write the relation between the Celsius scale and the Fahrenheit scale.",
      a="<p>F = (9/5)C + 32, equivalently C/5 = (F &minus; 32)/9. Check: 0&deg;C = 32&deg;F, "
        "100&deg;C = 212&deg;F. (Kelvin: K = C + 273.15.)</p>"),
 dict(ch=11, no=59, t="SA", m=3,
      q="Define Newton's law of cooling. A body cools in 7 minutes from 60\u00b0C to 40\u00b0C. What will be "
        "its temperature after the next 7 minutes? The temperature of the surroundings is 10\u00b0C.",
      a="<p><b>Law:</b> dQ/dt &prop; (T &minus; T<sub>s</sub>) for small excess temperature.<br>"
        "Interval 1: mean T = 50&deg;C, fall 20&deg; in 7 min &rArr; 20/7 = k(50 &minus; 10) &rArr; k = 1/14 per min.<br>"
        "Interval 2: (40 &minus; T)/7 = (1/14)[(40 + T)/2 &minus; 10] &rArr; 2(40 &minus; T) = (20 + T)/2 "
        "&rArr; 160 &minus; 4T = 20 + T &rArr; T = <b>28&deg;C</b>.</p>"),
 dict(ch=10, no=60, t="LA", m=5,
      q="Write down Stokes' law. Using this law find the expression for terminal velocity of a body falling "
        "in an infinitely extended homogeneous liquid. Also draw the variation graph of terminal velocity with time.",
      a="<p><b>Stokes' law:</b> viscous drag on a sphere of radius r moving at speed v: F = 6&pi;&eta;rv.<br>"
        "<b>Terminal velocity:</b> at v<sub>t</sub> weight = buoyancy + drag: (4/3)&pi;r&sup3;(&rho; &minus; &sigma;)g = "
        "6&pi;&eta;rv<sub>t</sub> &rArr; <b>v<sub>t</sub> = 2r&sup2;(&rho; &minus; &sigma;)g / 9&eta;</b>.<br>"
        "<b>Graph:</b> velocity rises steeply at first (drag small), curve flattens and becomes a horizontal "
        "line at v<sub>t</sub> &mdash; acceleration drops to zero.</p>"),
 dict(ch=10, no=61, t="LA", m=5,
      q="Define angle of contact and capillary action. Find the relation between surface tension and the rise "
        "of a liquid in a capillary column. Also give two examples of capillarity in daily life.",
      a="<p><b>Angle of contact &theta;:</b> angle between the tangent to the liquid surface at the point of "
        "contact and the solid surface, measured inside the liquid (water-glass acute, mercury-glass obtuse).<br>"
        "<b>Capillary rise:</b> vertical component of surface tension balances the column weight: "
        "2S cos&theta; &middot; (2&pi;r)&hellip; per unit: h = <b>2S cos&theta;/(r&rho;g)</b>.<br>"
        "<b>Examples:</b> wick of a lamp / candle draws oil up; water rising in soil and tree sap; blotting "
        "paper absorbing ink.</p>"),
],
}
