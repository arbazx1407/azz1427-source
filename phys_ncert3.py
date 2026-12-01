# -*- coding: utf-8 -*-
"""RBSE Class 11 Physics — NCERT important questions for the extended syllabus
(Ch 9 Mechanical Properties of Solids, Ch 10 Mechanical Properties of Fluids,
Ch 11 Thermal Properties of Matter). Same format as phys_ncert.py:
    dict(no, t, m, q, o="a|b|c|d", a=HTML)
"""

NCERT_IMP3 = {
9: [
 dict(no=1, t="MCQ", m=1, q="The SI unit of Young's modulus of elasticity is:",
      o="N/m|N/m\u00b2|N\u00b7m|It has no unit",
      a="<p><b>(b) N/m&sup2; (pascal).</b> Y = stress/strain = (N/m&sup2;)/(dimensionless) = N/m&sup2;.</p>"),
 dict(no=2, t="MCQ", m=1,
      q="Four wires of the same material are stretched by the same load. The one that stretches the most is:",
      o="L = 1 m, d = 1 mm|L = 2 m, d = 2 mm|L = 3 m, d = 1.5 mm|L = 4 m, d = 0.5 mm",
      a="<p><b>(d) L = 4 m, d = 0.5 mm.</b> &Delta;L = FL/(&pi;r&sup2;Y) &prop; L/d&sup2;. The ratios L/d&sup2; are "
        "1, 0.5, 1.33 and <b>16</b> &rArr; the longest, thinnest wire stretches the most.</p>"),
 dict(no=3, t="MCQ", m=1, q="The modulus of shear (rigidity) relates to a change in:",
      o="Length|Volume|Shape|Mass",
      a="<p><b>(c) Shape.</b> Shear stress (tangential force) changes the <i>shape</i> of a body without "
        "changing its volume; G = shear stress / shear strain.</p>"),
 dict(no=4, t="TF", m=1, q="Strain is a dimensionless quantity.",
      a="<p><b>True.</b> Strain = change in dimension / original dimension &mdash; a ratio of two like "
        "quantities, so it has neither unit nor dimensions.</p>"),
 dict(no=5, t="FILL", m=1, q="Within the elastic limit, the ratio of stress to strain is called the \u2026",
      a="<p><b>modulus of elasticity</b> (here Young's modulus Y). It is a property of the material, not of "
        "the shape or size of the body.</p>"),
 dict(no=6, t="VSA", m=1, q="What is the Young's modulus of a perfectly rigid body?",
      a="<p><b>Infinite.</b> A rigid body shows zero strain for any stress, so Y = stress/0 &rarr; &infin;.</p>"),
 dict(no=7, t="VSA", m=1, q="Define bulk modulus and write its formula.",
      a="<p>Bulk modulus B = normal stress / volumetric strain = &minus;&Delta;p/(&Delta;V/V). The minus sign "
        "keeps B positive because pressure increase shrinks volume. Compressibility = 1/B.</p>"),
 dict(no=8, t="SA", m=2, q="Explain elastic limit, yield point and plastic deformation.",
      a="<p><b>Elastic limit:</b> maximum stress up to which the body fully regains its shape. "
        "<b>Yield point:</b> stress at which deformation becomes permanent &mdash; strain grows without extra "
        "load. <b>Plastic deformation:</b> the permanent strain left after removing the load (region between "
        "yield and fracture on the stress-strain curve).</p>"),
 dict(no=9, t="SA", m=2, q="Derive the expression for elastic potential energy per unit volume of a stretched wire.",
      a="<p>Work done = average force &times; extension = &frac12;F&Delta;L. Per unit volume: "
        "u = &frac12;(F/A)(&Delta;L/L) = <b>&frac12; &times; stress &times; strain</b> = &frac12;Y&epsilon;&sup2;. "
        "This is the area under the straight part of the stress-strain curve.</p>"),
 dict(no=10, t="SA", m=3,
      q="A steel wire of length 2.0 m and cross-sectional area 0.5 cm\u00b2 is loaded with 500 N. "
        "Find the stress, strain and extension. (Y of steel = 2 \u00d7 10\u00b9\u00b9 N/m\u00b2)",
      a="<p>Stress = F/A = 500/(0.5 &times; 10&#8315;&#8308;) = <b>1 &times; 10&#8311; N/m&sup2;</b>. "
        "Strain = stress/Y = 10&#8311;/(2 &times; 10&sup1;&sup1;) = <b>5 &times; 10&#8315;&#8309;</b>. "
        "Extension = strain &times; L = 5 &times; 10&#8315;&#8309; &times; 2 = <b>10&#8315;&#8308; m = 0.1 mm</b>.</p>"),
 dict(no=11, t="SA", m=2, q="Why are metal girders and beams given an I-shaped cross-section?",
      a="<p>Bending produces the largest strain in fibres farthest from the central (neutral) layer, and the "
        "depression &delta; &prop; 1/d&sup3; (depth). An I-section keeps most material near the top and bottom "
        "(large depth) while removing useless middle material &rArr; stiff <i>and</i> light, saving cost.</p>"),
 dict(no=12, t="SA", m=2, q="Why are springs made of steel rather than copper?",
      a="<p>Steel is <b>more elastic</b>: for the same stress it deforms less and returns faster and more "
        "completely (higher Y, wider elastic region). A copper spring would take a permanent set after a few "
        "compressions, so steel is chosen.</p>"),
 dict(no=13, t="LA", m=4, q="Define Young's modulus and derive the expression \u0394L = FL/(AY) for a wire under tension.",
      a="<p><b>Y</b> = longitudinal stress / longitudinal strain (within elastic limit). For a wire of length L, "
        "area A, force F: stress = F/A, strain = &Delta;L/L. Then Y = (F/A)/(&Delta;L/L) &rArr; "
        "<b>&Delta;L = FL/(AY)</b>. Hence extension grows with load and length, shrinks with area and stiffness.</p>"),
 dict(no=14, t="LA", m=4, q="Describe the stress-strain curve of a ductile material and contrast it with a brittle one.",
      a="<p><b>Ductile (copper, aluminium):</b> long plastic region between yield and fracture &mdash; large "
        "permanent strain, can be drawn into wires; curve shows a clear yield plateau.<br><b>Brittle (glass, "
        "cast iron):</b> fracture follows the elastic limit almost immediately &mdash; tiny plastic region, "
        "sudden break.<br>Elastomers (rubber, aorta): large strain even at small stress, no straight Hooke region.</p>"),
 dict(no=15, t="VSA", m=1, q="State one practical use of the elastic behaviour of materials.",
      a="<p>Estimating the proper thickness of bridges/buildings (bending calculations), designing cranes "
        "(cable thickness from Y and safe stress), or explaining why mountains have a maximum possible height "
        "(elastic limit of rock under shear).</p>"),
],
10: [
 dict(no=1, t="MCQ", m=1, q="One pascal is equal to:",
      o="1 N/m|1 N/m\u00b2|1 N\u00b7m|1 kg/m\u00b2",
      a="<p><b>(b) 1 N/m&sup2;.</b> Pressure = force/area; 1 atm = 1.013 &times; 10&#8309; Pa &asymp; 10&#8309; Pa.</p>"),
 dict(no=2, t="MCQ", m=1, q="The Reynolds number is:",
      o="A measure of pressure|Dimensionless|Measured in poise|Equal to viscosity",
      a="<p><b>(b) Dimensionless.</b> Re = &rho;vd/&eta;; Re &lt; ~1000 laminar (streamlined), &gt; ~2000-4000 "
        "turbulent; between them unstable flow.</p>"),
 dict(no=3, t="FILL", m=1, q="The pressure at a depth h below the surface of a liquid of density \u03c1 is P = \u2026",
      a="<p><b>P = P&#8320; + &rho;gh</b>, where P&#8320; is atmospheric pressure. Pressure depends only on depth "
        "and density &mdash; not on the shape of the container (hydrostatic paradox).</p>"),
 dict(no=4, t="TF", m=1, q="A raindrop falls with constant terminal velocity because the viscous drag plus buoyancy balance its weight.",
      a="<p><b>True.</b> As speed grows, Stokes drag 6&pi;&eta;rv grows until weight = buoyancy + drag; "
        "net force zero &rArr; constant terminal velocity v<sub>t</sub> = 2r&sup2;(&rho;&minus;&sigma;)g/9&eta;.</p>"),
 dict(no=5, t="VSA", m=1, q="State Pascal's law and give one application.",
      a="<p>Pressure applied to an enclosed fluid at rest is transmitted unchanged to every point and to the "
        "walls. Applications: hydraulic lift/brakes, dentist's chair, syringe.</p>"),
 dict(no=6, t="VSA", m=1, q="Define streamline (laminar) flow.",
      a="<p>Flow in which every fluid particle following a given path has the same velocity as its "
        "predecessors, and streamlines never cross. It holds below the critical speed (low Re).</p>"),
 dict(no=7, t="VSA", m=1, q="Why is it easier to lift a stone underwater than in air?",
      a="<p>The liquid exerts an upward <b>buoyant force</b> equal to the weight of displaced water "
        "(Archimedes), so the apparent weight = W &minus; &rho;<sub>w</sub>Vg is smaller.</p>"),
 dict(no=8, t="SA", m=2, q="State and prove the equation of continuity for a streamline flow.",
      a="<p>Mass conservation for incompressible flow: A&#8321;v&#8321; = A&#8322;v&#8322; (Av = constant). "
        "Proof: volume entering per second at one end = volume leaving at the other (no accumulation, constant "
        "density) &rArr; A&#8321;v&#8321;&Delta;t = A&#8322;v&#8322;&Delta;t. Hence speed increases where the tube "
        "narrows &mdash; river runs faster in shallow gorges.</p>"),
 dict(no=9, t="SA", m=2, q="State Bernoulli's theorem and give one application.",
      a="<p>Along a streamline of an ideal fluid: P + &rho;gh + &frac12;&rho;v&sup2; = constant (energy conservation). "
        "Applications: lift on an aerofoil, atomiser/sprayer, venturi meter, why roofs fly off in storms, "
        "two ships attracted when passing close.</p>"),
 dict(no=10, t="SA", m=2, q="Write the excess pressure inside a liquid drop and inside a soap bubble. Why the difference?",
      a="<p>Drop (one surface): &Delta;P = 2S/R. Soap bubble (two surfaces, inside + outside): &Delta;P = 4S/R. "
        "Air bubble in liquid: 2S/R. Smaller radius &rArr; larger excess pressure, which is why small bubbles "
        "merge into big ones.</p>"),
 dict(no=11, t="SA", m=3,
      q="Water (S = 0.072 N/m) rises in a capillary tube of radius 0.5 mm. Find the height. "
        "(\u03c1 = 1000 kg/m\u00b3, g = 9.8 m/s\u00b2, \u03b8 \u2248 0)",
      a="<p>h = 2S cos&theta;/(r&rho;g) = (2 &times; 0.072)/(0.5 &times; 10&#8315;&sup3; &times; 1000 &times; 9.8) "
        "= 0.144/4.9 = 0.0294 m &asymp; <b>2.94 cm</b>. Halving the radius would double the rise.</p>"),
 dict(no=12, t="SA", m=2, q="State the effect of temperature on (a) surface tension (b) viscosity of a liquid.",
      a="<p>(a) Surface tension <b>decreases</b> with temperature (cohesive force weakens) &mdash; zero at the "
        "critical temperature; hot soup tastes better because it spreads. (b) Viscosity of liquids also "
        "<b>decreases</b> on heating, while for gases it increases.</p>"),
 dict(no=13, t="LA", m=4, q="State Archimedes' principle and derive the condition for a body to float.",
      a="<p><b>Principle:</b> a body immersed in a fluid experiences an upward buoyant force equal to the weight "
        "of fluid displaced, acting through the centre of buoyancy.<br><b>Flotation:</b> for floating, "
        "W = upthrust &rArr; V&rho;g = V<sub>in</sub>&sigma;g &rArr; <b>&rho;/&sigma; = V<sub>in</sub>/V</b> "
        "(fraction submerged = density ratio). &rho; &lt; &sigma; floats partly above; &rho; = &sigma; floats "
        "fully immersed; &rho; &gt; &sigma; sinks.</p>"),
 dict(no=14, t="LA", m=4, q="Derive Bernoulli's equation from the work-energy theorem.",
      a="<p>Work by pressures: (P&#8321; &minus; P&#8322;)&Delta;V. This equals change of KE + PE: "
        "(P&#8321; &minus; P&#8322;)&Delta;V = &frac12;&rho;&Delta;V(v&#8322;&sup2; &minus; v&#8321;&sup2;) + "
        "&rho;&Delta;V g(h&#8322; &minus; h&#8321;). Dividing by &Delta;V and rearranging: "
        "<b>P&#8321; + &frac12;&rho;v&#8321;&sup2; + &rho;gh&#8321; = P&#8322; + &frac12;&rho;v&#8322;&sup2; + &rho;gh&#8322;</b>.</p>"),
 dict(no=15, t="VSA", m=1, q="Why do two streamlines never intersect?",
      a="<p>At an intersection the fluid particle would have two velocities (two tangent directions) at one "
        "point, which is impossible in steady flow.</p>"),
],
11: [
 dict(no=1, t="MCQ", m=1, q="Absolute zero of temperature equals:",
      o="0\u00b0C|\u2212273.15\u00b0C|\u2212100\u00b0C|273.15 K below freezing",
      a="<p><b>(b) &minus;273.15&deg;C</b> = 0 K &mdash; the temperature at which molecular kinetic energy is "
        "minimum (ideal-gas volume/pressure extrapolate to zero).</p>"),
 dict(no=2, t="MCQ", m=1, q="The triple point of water is:",
      o="273.16 K|0 K|373.15 K|100\u00b0C",
      a="<p><b>(a) 273.16 K</b> (0.01&deg;C) at 611 Pa &mdash; ice, water and vapour coexist; it is a fixed "
        "standard point of thermometry.</p>"),
 dict(no=3, t="FILL", m=1, q="For a solid, the coefficient of volume expansion \u03b3 is related to the linear coefficient \u03b1 by \u03b3 = \u2026",
      a="<p><b>3&alpha;</b> (and area expansion &beta; = 2&alpha;), because volume = L&sup3; expands along all "
        "three dimensions.</p>"),
 dict(no=4, t="TF", m=1, q="Heat can flow between two bodies only if their temperatures differ.",
      a="<p><b>True.</b> Heat is energy in transit due to a temperature difference; it flows from hot to cold "
        "until thermal equilibrium (zeroth law).</p>"),
 dict(no=5, t="VSA", m=1, q="Define one calorie.",
      a="<p>The heat needed to raise 1 g of water from 14.5&deg;C to 15.5&deg;C; 1 cal = 4.186 J "
        "(mechanical equivalent of heat).</p>"),
 dict(no=6, t="VSA", m=1, q="Why is water used in hot-water bags and as a car coolant?",
      a="<p>Water has a very high specific heat (4186 J/kg K): it absorbs or releases a large amount of heat "
        "for a small temperature change, so it stores heat long and removes engine heat efficiently.</p>"),
 dict(no=7, t="VSA", m=1, q="State Wien's displacement law.",
      a="<p>&lambda;<sub>m</sub>T = constant = 2.898 &times; 10&#8315;&sup3; m K &mdash; as a body gets hotter the "
        "peak wavelength of its radiation shifts to shorter wavelengths (red &rarr; yellow &rarr; blue).</p>"),
 dict(no=8, t="VSA", m=1, q="Define thermal conductivity and its SI unit.",
      a="<p>The heat flowing per second through unit area under unit temperature gradient: "
        "H = KA(T&#8321; &minus; T&#8322;)/L. SI unit W m&#8315;&sup1; K&#8315;&sup1;. Metals high, air/glass wool low.</p>"),
 dict(no=9, t="SA", m=2, q="Convert 95\u00b0F into the Celsius and Kelvin scales.",
      a="<p>C = (F &minus; 32) &times; 5/9 = 63 &times; 5/9 = <b>35&deg;C</b>. K = 35 + 273.15 = <b>308.15 K</b>.</p>"),
 dict(no=10, t="SA", m=2, q="Explain the anomalous expansion of water and its importance in nature.",
      a="<p>Between 0&deg;C and 4&deg;C water <i>contracts</i> on heating (volume minimum, density maximum at "
        "4&deg;C). In winter lakes cool: surface water at 4&deg;C sinks, and ice (less dense) forms only on top, "
        "insulating the water below &rArr; aquatic life survives under the ice.</p>"),
 dict(no=11, t="SA", m=3,
      q="0.10 kg of water at 20\u00b0C is mixed with 0.05 kg of water at 80\u00b0C in an insulated vessel. "
        "Find the final temperature (no heat loss).",
      a="<p>Heat lost = heat gained: 0.05 &times; c &times; (80 &minus; T) = 0.10 &times; c &times; (T &minus; 20) "
        "&rArr; 4 &minus; 0.05T = 0.1T &minus; 2 &rArr; 6 = 0.15T &rArr; <b>T = 40&deg;C</b>. "
        "(Principle of calorimetry: heat lost = heat gained.)</p>"),
 dict(no=12, t="SA", m=2, q="Define latent heat. How much heat is needed to melt 50 g of ice at 0\u00b0C? (L = 3.36 \u00d7 10\u2075 J/kg)",
      a="<p><b>Latent heat L</b> = heat per unit mass for a change of state at constant temperature "
        "(Q = mL). Here Q = 0.05 &times; 3.36 &times; 10&#8309; = <b>1.68 &times; 10&#8308; J</b>. Temperature stays "
        "0&deg;C until all ice melts.</p>"),
 dict(no=13, t="SA", m=2, q="Name the three modes of heat transfer with one example of each. How does a thermos flask reduce them?",
      a="<p><b>Conduction</b> (metal rod in flame &mdash; needs matter), <b>convection</b> (water boiling, sea "
        "breeze &mdash; matter moves), <b>radiation</b> (sun to earth &mdash; no medium). A thermos uses vacuum "
        "(kills conduction + convection) and silvered walls (reflects radiation).</p>"),
 dict(no=14, t="SA", m=2, q="Why does a black body make the best radiator and the best absorber?",
      a="<p>A black body absorbs all incident radiation; by Kirchhoff's law a good absorber is a good emitter "
        "at every wavelength, so when hot it radiates the maximum possible energy (Stefan law E = &sigma;T&#8308; "
        "with emissivity 1).</p>"),
 dict(no=15, t="LA", m=4,
      q="Explain linear, superficial and volume thermal expansion with their relations. A steel rod 1.0 m long "
        "(\u03b1 = 1.2 \u00d7 10\u207b\u2075 K\u207b\u00b9) is heated by 50 K. Find its new length.",
      a="<p>&Delta;L/L = &alpha;&Delta;T (linear), &Delta;A/A = &beta;&Delta;T = 2&alpha;&Delta;T (superficial), "
        "&Delta;V/V = &gamma;&Delta;T = 3&alpha;&Delta;T (volume).<br>Rod: &Delta;L = 1.0 &times; 1.2 &times; 10&#8315;&#8309; "
        "&times; 50 = 6 &times; 10&#8315;&#8308; m &rArr; new length = <b>1.0006 m</b>. (Gaps in railway tracks and "
        "bridge expansion joints exist for this reason.)</p>"),
 dict(no=16, t="LA", m=4, q="State the Stefan-Boltzmann law and explain the greenhouse effect.",
      a="<p><b>Law:</b> total radiant power per unit area of a black body E = &sigma;T&#8308;, "
        "&sigma; = 5.67 &times; 10&#8315;&#8309; W m&#8315;&sup2; K&#8315;&#8308; (real body: e&sigma;T&#8308;).<br>"
        "<b>Greenhouse effect:</b> earth radiates long infrared waves; CO&#8322;/CH&#8324/water vapour and glass "
        "absorb and re-radiate them back, trapping heat &mdash; keeps earth warm at night but causes global "
        "warming when enhanced.</p>"),
],
}
