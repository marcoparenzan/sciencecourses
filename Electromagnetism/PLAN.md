# Electromagnetism, law by law: course plan

From the meaning of a vector field to Maxwell's equations, energy, waves and the link with circuits. One question runs through the course: **which laws are independent, and which follow from them?**

**30 lessons in 5 parts**, numbered part.chapter. Every chapter is one lesson: one notebook that can be published as a single lecture.

Status (2027-01-02): **all 30 lessons are written and run** in C# and PySharp. None has been reviewed by a person. Published on 2027-01-02 at <https://sciencecourses.marcoparenzan.it/electromagnetism>.

## The ideas that run through the course

| Idea | What the reader sees |
|---|---|
| Every law is checked | A flux, a circulation or a balance is summed numerically and compared with what the law says |
| Integral and local | Each law is a statement about a surface or a loop, and about a point |
| The sums are short | Vectors, line integrals, surface integrals, field lines: a few functions in the first code cell of every lesson |
| The number type is a choice | The C# vector is written once with generic math (`V3<T>`) |

A lesson has: a question, the idea with its equations, a picture, a computation, a check, the answer, the limits, exercises with solutions and a summary. Values such as charges, sizes and currents are invented for the examples; physical constants are the usual measured ones.

## The lessons

### 1. Fields and tools

1.1 A field: a value at every point  
1.2 Along a path: line integrals and circulation  
1.3 Through a surface: flux  
1.4 Divergence: what is born at a point  
1.5 Curl: how much a field turns  
1.6 The map of the laws  

### 2. Static fields

2.1 Coulomb's law  
2.2 Superposition and the dipole  
2.3 Gauss's law for electricity  
2.4 Gauss at work: sphere, line, plane  
2.5 Potential and equipotentials  
2.6 The field of a current: Biot and Savart  
2.7 Gauss's law for magnetism  
2.8 Ampère's law  

### 3. Changing fields

3.1 Charge is conserved: the continuity equation  
3.2 Faraday's law of induction  
3.3 Moving loops and changing fields  
3.4 Lenz's rule and inductance  
3.5 Maxwell's term: the displacement current  
3.6 The four equations together  

### 4. Matter and energy

4.1 The Lorentz force  
4.2 Crossed fields: drift and velocity selector  
4.3 Ohm's law at a point  
4.4 Energy stored in the fields  
4.5 Poynting's theorem: where energy flows  
4.6 At an interface: boundary conditions  

### 5. Waves and circuits

5.1 From the equations to waves  
5.2 Plane waves: energy and polarisation  
5.3 Reflection at an interface  
5.4 From fields to circuits  
