# Electromagnetism, law by law: course plan

From the meaning of a vector field to Maxwell's equations, boundary value problems, matter, waves, radiation and relativity. One question runs through the course: **which laws are independent, and which follow from them?**

**82 lessons in 10 parts**, numbered part.chapter. Every chapter is one lesson: one notebook that can be published as a single lecture.

Status (2027-01-02): all 82 lessons are written and run in C# and PySharp. None has been reviewed by a person. Online at https://sciencecourses.marcoparenzan.it.

## The ideas that run through the course

| Idea | What the reader sees |
|---|---|
| Explained here, implemented in a library | The lesson states and explains each equation; the code calls `MathemaSharp.Electromagnetics` |
| One implementation, two languages | C# calls the library, PySharp calls the same code through the `electromagnetics` module |
| Every law is checked | A flux, a circulation or a balance is summed numerically and compared with what the law says |
| Integral and local | Each law is a statement about a surface or a loop, and about a point |
| The number type is a choice | The library is written once with generic math, for any IEEE 754 type |

A lesson has: a question, the idea with its equations, what the library gives, a picture, a computation, a check, the answer, the limits, exercises with solutions and a summary. Values such as charges, sizes and currents are invented for the examples; physical constants are the usual measured ones.

## The lessons

### 1. Fields and tools

1.1 A field: a value at every point  
1.2 Along a path: line integrals and circulation  
1.3 Through a surface: flux  
1.4 Divergence: what is born at a point  
1.5 Curl: how much a field turns  
1.6 Cylindrical and spherical coordinates  
1.7 The delta function and Helmholtz's theorem  
1.8 The map of the laws  

### 2. Electrostatics

2.1 Coulomb's law  
2.2 Superposition and the dipole  
2.3 Gauss's law for electricity  
2.4 Gauss at work: sphere, line, plane  
2.5 Potential and equipotentials  
2.6 The multipole expansion  
2.7 The energy of a set of charges  
2.8 Conductors and capacitance  

### 3. Boundary value problems

3.1 The method of images  
3.2 Laplace on a grid: relaxation  
3.3 Separation of variables: the slot  
3.4 Separation on a sphere: Legendre polynomials  
3.5 Spherical harmonics: no symmetry asked  
3.6 Separation in polar coordinates: the cylinder  
3.7 Conjugate functions: the edge of a capacitor  

### 4. Fields in matter

4.1 Dielectrics: polarisation and bound charge  
4.2 At an interface: boundary conditions  
4.3 A dielectric sphere in a field  
4.4 Ohm's law at a point  
4.5 Resistance and charge relaxation  
4.6 The vacuum diode: current limited by its own charge  

### 5. Magnetostatics

5.1 The field of a current: Biot and Savart  
5.2 Gauss's law for magnetism  
5.3 Ampère's law  
5.4 Where B jumps: currents on surfaces  
5.5 The vector potential  
5.6 Ampère's law and topology: linking  
5.7 The magnetic dipole  
5.8 The magnetic scalar potential and shielding  
5.9 Magnetic multipoles at every order  
5.10 Forces and torques on currents  
5.11 Magnetic materials: M and H  
5.12 Ferromagnetism: a field that remembers  

### 6. Induction

6.1 Faraday's law of induction  
6.2 Moving loops and changing fields  
6.3 Lenz's rule and inductance  
6.4 Mutual inductance and magnetic energy  
6.5 Eddy currents: the falling magnet  
6.6 Generators and motors  
6.7 The betatron  

### 7. Maxwell's equations and energy

7.1 Charge is conserved: the continuity equation  
7.2 Maxwell's term: the displacement current  
7.3 The four equations together  
7.4 The Lorentz force  
7.5 Crossed fields: drift and velocity selector  
7.6 Energy stored in the fields  
7.7 Poynting's theorem: where energy flows  
7.8 Momentum of the field and the stress tensor  
7.9 Potentials and gauge freedom  

### 8. Waves

8.1 From the equations to waves  
8.2 Plane waves: energy and polarisation  
8.3 Reflection at an interface  
8.4 Oblique incidence: Snell, Brewster and total reflection  
8.5 Waves in conductors: the skin depth  
8.6 Waves in a plasma  
8.7 Waveguides  
8.8 Cavities and lines  
8.9 From fields to circuits  

### 9. Radiation

9.1 Retarded potentials and moving charges  
9.2 Electric dipole radiation  
9.3 Beyond the electric dipole  
9.4 The half-wave antenna  
9.5 Larmor, scattering and the atom that should collapse  
9.6 Radiation reaction  

### 10. Relativity

10.1 The Lorentz transformation  
10.2 Proper time: moving clocks  
10.3 Energy and momentum as one  
10.4 Magnetism is electricity seen in motion  
10.5 The field of a moving charge  
10.6 The field tensor and the invariants  
10.7 Electrodynamics of moving matter  
10.8 Maxwell's equations in four dimensions  
10.9 The Lagrangian of a charge and of the field  
10.10 A charge at nearly the speed of light  
