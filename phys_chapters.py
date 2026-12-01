# -*- coding: utf-8 -*-
"""RBSE / NCERT Class 11 Physics — chapter registry (English).

HY syllabus 2026-27 (student's notebook photo): 7 chapters = NCERT Ch 2-8
  Units and Measurements, Motion in a Straight Line, Motion in a Plane,
  Laws of Motion, Work Energy and Power, System of Particles and Rotational
  Motion, Gravitation.   Ch 1 and 9-15 are flagged annual-only ("an").
"""

UNITS = {
    1: "Physical World & Measurement",
    2: "Kinematics",
    3: "Laws of Motion",
    4: "Work, Energy & Power",
    5: "System of Particles & Rigid Body",
    6: "Gravitation",
    7: "Properties of Bulk Matter",
    8: "Thermodynamics & Kinetic Theory",
    9: "Oscillations & Waves",
}

# n: (title, unit, scope, one-line syllabus hint, accent)
CHAPTERS = {
    1:  ("Physical World", 1, "an",
         "Scope of physics, fundamental forces, nature of physical laws.", "c1"),
    2:  ("Units and Measurements", 1, "hy",
         "SI units, dimensions, significant figures, errors, dimensional analysis.", "c2"),
    3:  ("Motion in a Straight Line", 2, "hy",
         "Kinematics: v-t / x-t graphs, the three equations of motion, relative velocity.", "c3"),
    4:  ("Motion in a Plane", 2, "hy",
         "Vectors, resolution, projectile motion, uniform circular motion.", "c4"),
    5:  ("Laws of Motion", 3, "hy",
         "Newton's laws, momentum, impulse, friction, circular dynamics, banking.", "c5"),
    6:  ("Work, Energy and Power", 4, "hy",
         "Work-energy theorem, conservative forces, potential energy, collisions.", "c6"),
    7:  ("System of Particles and Rotational Motion", 5, "hy",
         "Centre of mass, torque, angular momentum, moment of inertia, rolling.", "c7"),
    8:  ("Gravitation", 6, "hy",
         "Universal gravitation, g and its variation, escape velocity, satellites, Kepler.", "c8"),
    9:  ("Mechanical Properties of Solids", 7, "an",
         "Stress-strain, Hooke's law, Young / bulk / shear modulus, elastic energy.", "c9"),
    10: ("Mechanical Properties of Fluids", 7, "an",
         "Pressure, Pascal, Bernoulli, viscosity, Stokes, surface tension, capillarity.", "c10"),
    11: ("Thermal Properties of Matter", 8, "an",
         "Heat and temperature, expansion, calorimetry, conduction, Newton's cooling, radiation.", "c1"),
    12: ("Thermodynamics", 8, "an",
         "Zeroth / first / second law, processes, heat engines, Carnot efficiency.", "c2"),
    13: ("Kinetic Theory", 8, "an",
         "Kinetic theory of gases, mean free path, degrees of freedom, specific heats.", "c3"),
    14: ("Oscillations", 9, "an",
         "SHM, spring and simple pendulum, energy in SHM, damped and forced oscillations.", "c4"),
    15: ("Waves", 9, "an",
         "Transverse / longitudinal waves, progressive wave equation, superposition, standing waves, sound.", "c5"),    9:  ("Mechanical Properties of Solids", 7, "hy",
         "Stress-strain, Hooke's law, elastic moduli (Y, B, G), elastic energy, applications.", "c9"),
    10: ("Mechanical Properties of Fluids", 7, "hy",
         "Pressure, Pascal's law, streamline flow, Bernoulli, viscosity, surface tension, capillarity.", "c10"),
    11: ("Thermal Properties of Matter", 7, "hy",
         "Temperature scales, thermal expansion, specific heat, calorimetry, heat transfer, Newton's cooling.", "c11"),

}

HY_CHAPTERS = [n for n in sorted(CHAPTERS) if CHAPTERS[n][2] == "hy"]   # [2..8]
# Chapters of the half-yearly syllabus (student notebook, HY 2026-27): 7 chapters
ALL_CHAPTERS = [2, 3, 4, 5, 6, 7, 8, 9, 10, 11]


def title(n):
    return CHAPTERS[n][0]


def unit(n):
    return CHAPTERS[n][1]


def unit_name(n):
    """Human label, e.g. 'Unit 6 · Gravitation'."""
    u = CHAPTERS[n][1]
    return "Unit %d · %s" % (u, UNITS[u])


def scope(n):
    return CHAPTERS[n][2]


def hint(n):
    return CHAPTERS[n][3]
