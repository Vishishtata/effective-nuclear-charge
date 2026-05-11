
A Python-based computational chemistry project that calculates **Effective Nuclear Charge (Zₑff)** using **Slater’s Rules**.

This project builds electronic configurations and applies orbital-specific shielding rules to compute the net nuclear attraction experienced by an electron.


Features

    `- Calculates **Zₑff for s, p, d, and f orbitals**
    - Automatically generates **electronic configuration**
    - Implements **Slater’s screening rules**
    - Handles:
    - Same shell interactions
    - Lower shell contributions
    - Orbital-specific shielding constants
    - CLI-based input system`


Theory

    The effective nuclear charge is calculated as:

    Zₑff = Z − S

    Where:
    - **Z** = Atomic number  
    - **S** = Screening constant (calculated using Slater’s rules)

Slater’s Rules Summary

For s and p electrons:
    - Same shell (ns, np): **0.35** each (except the electron itself)
    - (n−1) shell: **0.85** each
    - Lower shells: **1.00** each

For d and f electrons:
    - Same subshell (nd/nf): **0.35** each
    - All electrons to the left (in configuration): **1.00** each
    - Electrons to the right: **ignored**

How It Works

1. User inputs:
   - Element symbol (e.g., Fe)
   - Subshell (e.g., 3d)

2. Program:
   - Builds electronic configuration using orbital filling order
   - Iterates through orbitals
   - Applies Slater’s rules conditionally
   - Computes screening constant

3. Outputs:
   - Effective nuclear charge (Zₑff)

