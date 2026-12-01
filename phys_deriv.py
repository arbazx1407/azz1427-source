# -*- coding: utf-8 -*-
"""GitHub-inspired round: diagram-design (clean inline SVG figures) and
build-your-own-x (step-by-step derivation builders). Key = NCERT chapter."""

_SVG = ('<svg viewBox="%s" role="img" aria-label="%s" fill="none" '
        'stroke-linecap="round" stroke-linejoin="round">%s</svg>')

DIAGRAMS = {
3: [("Velocity-time graph: the area trick",
     _SVG % ("0 0 300 170", "velocity time graph with shaded trapezium",
      '<path d="M40 10v130h240" stroke="#6d7fa6" stroke-width="1.6"/>'
      '<path d="M40 120 L240 40" stroke="#38bdf8" stroke-width="2.4"/>'
      '<path d="M40 120 L40 140 L240 140 L240 40 Z" fill="rgba(56,189,248,.14)"/>'
      '<path d="M40 120h200" stroke="#6d7fa6" stroke-width="1" stroke-dasharray="4 4"/>'
      '<path d="M240 40v100" stroke="#6d7fa6" stroke-width="1" stroke-dasharray="4 4"/>'
      '<circle cx="40" cy="120" r="3" fill="#38bdf8"/><circle cx="240" cy="40" r="3" fill="#38bdf8"/>'
      '<text x="26" y="124" fill="#9fb4d8" font-size="11">u</text>'
      '<text x="246" y="44" fill="#9fb4d8" font-size="11">v</text>'
      '<text x="236" y="156" fill="#9fb4d8" font-size="11">t</text>'
      '<text x="120" y="100" fill="#7dd3fc" font-size="11">area = ut + &#189;at&#178;</text>'
      '<text x="282" y="16" fill="#6d7fa6" font-size="11">v</text>'
      '<text x="282" y="146" fill="#6d7fa6" font-size="11">t</text>'))],
4: [("Projectile: two independent motions",
     _SVG % ("0 0 300 170", "projectile parabola with velocity components",
      '<path d="M20 150h260" stroke="#6d7fa6" stroke-width="1.6"/>'
      '<path d="M20 150 Q150 -60 280 150" stroke="#38bdf8" stroke-width="2.4"/>'
      '<path d="M20 150 l46 -34" stroke="#fbbf24" stroke-width="2"/>'
      '<path d="M20 150 h46 M66 150 v-34" stroke="#6d7fa6" stroke-width="1.2" stroke-dasharray="4 4"/>'
      '<path d="M150 40 h34 M150 40 v0" stroke="#a3e635" stroke-width="2"/>'
      '<path d="M150 40 v110" stroke="#6d7fa6" stroke-width="1" stroke-dasharray="4 4"/>'
      '<text x="70" y="112" fill="#fbbf24" font-size="11">u</text>'
      '<text x="52" y="164" fill="#9fb4d8" font-size="11">u cos&#952;</text>'
      '<text x="156" y="34" fill="#a3e635" font-size="11">u cos&#952; (top: v = u cos&#952;)</text>'
      '<text x="128" y="98" fill="#9fb4d8" font-size="11">H</text>'
      '<text x="140" y="164" fill="#7dd3fc" font-size="11">R = u&#178; sin2&#952;/g</text>'
      '<circle cx="150" cy="40" r="3" fill="#38bdf8"/>'))],
5: [("Atwood machine: one string, two weights",
     _SVG % ("0 0 300 170", "pulley with two hanging masses",
      '<circle cx="150" cy="36" r="18" stroke="#38bdf8" stroke-width="2.4"/>'
      '<path d="M132 36 v86 M168 36 v86" stroke="#9fb4d8" stroke-width="2"/>'
      '<rect x="112" y="122" width="40" height="30" rx="6" stroke="#fbbf24" stroke-width="2"/>'
      '<rect x="152" y="122" width="36" height="24" rx="6" stroke="#a3e635" stroke-width="2"/>'
      '<path d="M132 96 v-34 M132 66 l-4 8 M132 66 l4 8" stroke="#f472b6" stroke-width="2"/>'
      '<path d="M168 96 v-34 M168 66 l-4 8 M168 66 l4 8" stroke="#f472b6" stroke-width="2"/>'
      '<path d="M132 128 v26 M132 150 l-4 -8 M132 150 l4 -8" stroke="#fb7185" stroke-width="2"/>'
      '<path d="M170 126 v22 M170 144 l-4 -8 M170 144 l4 -8" stroke="#fb7185" stroke-width="2"/>'
      '<text x="118" y="141" fill="#fbbf24" font-size="11">m&#8321;</text>'
      '<text x="158" y="138" fill="#a3e635" font-size="11">m&#8322;</text>'
      '<text x="108" y="62" fill="#f472b6" font-size="11">T</text>'
      '<text x="176" y="62" fill="#f472b6" font-size="11">T</text>'
      '<text x="96" y="166" fill="#fb7185" font-size="11">m&#8321;g</text>'
      '<text x="178" y="162" fill="#fb7185" font-size="11">m&#8322;g</text>'
      '<text x="210" y="100" fill="#7dd3fc" font-size="11">a = (m&#8321;&#8722;m&#8322;)g/(m&#8321;+m&#8322;)</text>'))],
8: [("Circular orbit: gravity is the centripetal force",
     _SVG % ("0 0 300 170", "satellite orbiting earth",
      '<circle cx="110" cy="85" r="34" stroke="#6d7fa6" stroke-width="2"/>'
      '<circle cx="110" cy="85" r="70" stroke="#38bdf8" stroke-width="1.6" stroke-dasharray="5 5"/>'
      '<circle cx="180" cy="85" r="5" fill="#fbbf24"/>'
      '<path d="M180 85 v-30 M180 59 l-4 8 M180 59 l4 8" stroke="#a3e635" stroke-width="2"/>'
      '<path d="M180 85 h-30 M154 85 l8 -4 M154 85 l8 4" stroke="#fb7185" stroke-width="2"/>'
      '<path d="M110 85 h62" stroke="#6d7fa6" stroke-width="1.2" stroke-dasharray="4 4"/>'
      '<text x="96" y="90" fill="#9fb4d8" font-size="11">Earth</text>'
      '<text x="186" y="56" fill="#a3e635" font-size="11">v</text>'
      '<text x="158" y="78" fill="#fb7185" font-size="11">F = GMm/r&#178;</text>'
      '<text x="132" y="100" fill="#9fb4d8" font-size="11">r</text>'
      '<text x="200" y="140" fill="#7dd3fc" font-size="11">v&#8320; = &#8730;(GM/r)</text>'))],
9: [("The stress-strain curve, labelled",
     _SVG % ("0 0 300 170", "stress strain curve with limit points",
      '<path d="M36 10v132h248" stroke="#6d7fa6" stroke-width="1.6"/>'
      '<path d="M36 142 L96 70 Q120 44 150 40 Q200 34 226 52 L252 84" stroke="#38bdf8" stroke-width="2.4"/>'
      '<circle cx="96" cy="70" r="3" fill="#fbbf24"/><circle cx="150" cy="40" r="3" fill="#a3e635"/>'
      '<circle cx="226" cy="52" r="3" fill="#f472b6"/><circle cx="252" cy="84" r="3" fill="#fb7185"/>'
      '<text x="80" y="60" fill="#fbbf24" font-size="10">P proportional</text>'
      '<text x="132" y="30" fill="#a3e635" font-size="10">Y yield</text>'
      '<text x="206" y="42" fill="#f472b6" font-size="10">U ultimate</text>'
      '<text x="256" y="88" fill="#fb7185" font-size="10">F fracture</text>'
      '<text x="240" y="158" fill="#9fb4d8" font-size="11">strain</text>'
      '<text x="8" y="20" fill="#9fb4d8" font-size="11">stress</text>'
      '<text x="52" y="112" fill="#7dd3fc" font-size="10">slope = Y</text>'))],
10: [("Capillary rise and the meniscus",
      _SVG % ("0 0 300 170", "capillary tube in beaker with concave meniscus",
      '<path d="M60 150 h180 M70 150 v-40 M230 150 v-40" stroke="#6d7fa6" stroke-width="1.6"/>'
      '<path d="M70 110 q80 14 160 0" stroke="#38bdf8" stroke-width="1.6"/>'
      '<path d="M136 118 v-78 M164 118 v-78" stroke="#9fb4d8" stroke-width="2"/>'
      '<path d="M136 118 q14 -12 28 0" stroke="#38bdf8" stroke-width="2"/>'
      '<path d="M150 112 v-52 M150 64 l-4 8 M150 64 l4 8" stroke="#a3e635" stroke-width="2"/>'
      '<path d="M112 118 h76" stroke="#6d7fa6" stroke-width="1" stroke-dasharray="4 4"/>'
      '<text x="156" y="80" fill="#a3e635" font-size="11">h = 2S cos&#952;/&#961;gr</text>'
      '<text x="118" y="134" fill="#7dd3fc" font-size="10">&#952; &lt; 90&#176; (water-glass)</text>'
      '<text x="238" y="100" fill="#9fb4d8" font-size="10">liquid</text>'))],
11: [("Heating curve: slopes and plateaus",
      _SVG % ("0 0 300 170", "heating curve of ice to steam",
      '<path d="M36 10v132h248" stroke="#6d7fa6" stroke-width="1.6"/>'
      '<path d="M36 118 h40 L104 92 h44 L196 44 h40 L268 22" stroke="#38bdf8" stroke-width="2.4"/>'
      '<text x="40" y="112" fill="#7dd3fc" font-size="10">ice warms</text>'
      '<text x="104" y="86" fill="#fbbf24" font-size="10">melts (L&#7522;)</text>'
      '<text x="150" y="70" fill="#7dd3fc" font-size="10">water warms</text>'
      '<text x="196" y="38" fill="#fbbf24" font-size="10">boils (L&#8347;)</text>'
      '<text x="240" y="16" fill="#7dd3fc" font-size="10">steam</text>'
      '<text x="240" y="158" fill="#9fb4d8" font-size="11">time &#8594;</text>'
      '<text x="8" y="20" fill="#9fb4d8" font-size="11">T</text>'
      '<text x="60" y="152" fill="#9fb4d8" font-size="10">flat = mL, slope = 1/mc</text>'))],
}

DERIVATIONS = {
3: [dict(t="v = u + at (graphical)",
         steps=["Draw the v-t line: it starts at u and climbs with slope a.",
                "Slope = rise/run = (v - u)/t.",
                "Multiply both sides by t: v - u = at.",
                "Rearrange: v = u + at."]),
    dict(t="s&#8345; = u + (a/2)(2n - 1)",
         steps=["Distance in n seconds: s(n) = un + &#189;an&#178;.",
                "Distance in (n-1) seconds: s(n-1) = u(n-1) + &#189;a(n-1)&#178;.",
                "Subtract: s&#8345; = u + &#189;a(2n - 1).",
                "Check: for u = 0 the ratios 1:3:5 fall out at n = 1,2,3."])],
4: [dict(t="Range R = u&#178; sin2&#952;/g",
         steps=["Horizontal velocity u cos&#952; never changes, so R = u cos&#952; &#215; T.",
                "Time of flight T = 2u sin&#952;/g (vertical motion up and back).",
                "Multiply: R = 2u&#178; sin&#952; cos&#952;/g.",
                "Use 2 sin&#952; cos&#952; = sin2&#952;: R = u&#178; sin2&#952;/g.",
                "sin2&#952; peaks at 90&#176; &#8658; &#952; = 45&#176; gives maximum range."]),
    dict(t="Resultant R = &#8730;(A&#178;+B&#178;+2AB cos&#952;)",
         steps=["Place B's tail at A’s head; the closing side is R.",
                "Drop a perpendicular from B’s head: components B cos&#952; and B sin&#952;.",
                "Right triangle: R&#178; = (A + B cos&#952;)&#178; + (B sin&#952;)&#178;.",
                "Expand and use cos&#178;+sin&#178;=1: R&#178; = A&#178; + B&#178; + 2AB cos&#952;."])],
5: [dict(t="F = ma from F = dp/dt",
         steps=["Momentum p = mv, so dp/dt = d(mv)/dt.",
                "Mass constant &#8658; dp/dt = m dv/dt.",
                "dv/dt is acceleration a.",
                "Therefore F = ma; with m changing (rocket) keep F = dp/dt."]),
    dict(t="Recoil: mv + MV = 0",
         steps=["Gun + bullet start at rest: total p = 0.",
                "No external force during firing &#8658; total p stays 0.",
                "After: mv + MV = 0.",
                "So V = -mv/M: the gun kicks backwards, lighter gun kicks harder."])],
8: [dict(t="g = GM/R&#178;",
         steps=["Weight at the surface: W = mg.",
                "Same force from the universal law: F = GMm/R&#178;.",
                "Set them equal: mg = GMm/R&#178;.",
                "Mass cancels: g = GM/R&#178; &#8776; 9.8 m/s&#178;."]),
    dict(t="Kepler III: T&#178; &#8733; r&#179;",
         steps=["Gravity provides centripetal force: GMm/r&#178; = mv&#178;/r.",
                "So v&#178; = GM/r.",
                "Period T = 2&#960;r/v &#8658; T&#178; = 4&#960;&#178;r&#178;/v&#178; = 4&#960;&#178;r&#179;/GM.",
                "Constants collected: T&#178; &#8733; r&#179;."])],
9: [dict(t="U = &#189; F &#916;L for a stretched wire",
         steps=["Restoring force grows linearly: F = (Y A/L) x, like a spring kx.",
                "Work = area under the F-x line = &#189; &#215; base &#215; height.",
                "So W = &#189; F &#916;L = stored elastic energy U.",
                "Divide by volume AL: u = &#189; stress &#215; strain."])],
10: [dict(t="Terminal velocity v&#8345; = 2r&#178;(&#961;-&#963;)g/9&#951;",
          steps=["Forces on the falling sphere: weight down, buoyancy + Stokes drag up.",
                 "Balance at terminal speed: (4/3)&#960;r&#179;&#961;g = (4/3)&#960;r&#179;&#963;g + 6&#960;&#951;rv.",
                 "Cancel 6&#960;r: (2/9)r&#178;(&#961;-&#963;)g = &#951;v.",
                 "Solve: v&#8345; = 2r&#178;(&#961;-&#963;)g/9&#951; &#8212; bigger drops fall faster."])],
11: [dict(t="&#946; = 2&#945; and &#947; = 3&#945;",
          steps=["Linear: L&#8322; = L&#8321;(1 + &#945;&#916;T) for every edge.",
                 "Area = length &#215; width &#8658; (1+&#945;&#916;T)&#178; &#8776; 1 + 2&#945;&#916;T &#8658; &#946; = 2&#945;.",
                 "Volume = cube of edge &#8658; (1+&#945;&#916;T)&#179; &#8776; 1 + 3&#945;&#916;T &#8658; &#947; = 3&#945;.",
                 "(Binomial approximation: drop &#945;&#178; terms, &#945; is tiny.)"])],
}
