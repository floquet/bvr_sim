# Spack and Pip: Environment Visibility

Date: 2026-11-29

## Objective

Establish a Python environment for BVR Sim while retaining
Spack as the primary package manager.

## Initial strategy

Install the available dependencies through Spack.

Create a supplemental Python virtual environment using:

    python -m venv --system-site-packages

Use pip to install packages unavailable in the Spack repository:

- JSBSim 1.1.14
- commentjson 0.9.0
- lark-parser 0.7.8 (transitive dependency)

## Observation

The supplemental virtual environment did not automatically
inherit the aggregated Spack environment view.

Despite NumPy already being installed through Spack, pip
installed another copy of NumPy.

| Package | Spack | Pip |
|---------|-------|-----|
| NumPy   | 2.5.3 | 2.5.5 |

Subsequent interrogation revealed:

- NumPy was imported from the pip virtual environment.
- SciPy was installed through Spack but could not be imported.

The installation succeeded, but the environment was incomplete.

## Temporary resolution

Explicitly expose the Spack environment view:

    export PYTHONPATH=/home/dantopa/spacktivity/genesis/var/spack/environments/env-bvr/.spack-env/view/lib/python3.12/site-packages

Subsequent interrogation confirmed successful imports of:

| Module      | Version   | Provider |
|-------------|-----------|----------|
| numpy       | 2.5.3     | Spack    |
| scipy       | 1.18.1    | Spack    |
| gymnasium   | 1.1.1     | Spack    |
| cv2         | 4.12.0    | Spack    |
| tqdm        | 4.67.3    | Spack    |
| colorama    | 0.4.6     | Spack    |
| jsbsim      | 1.1.14    | Pip      |
| commentjson | 0.9.0     | Pip      |
| lark        | 0.7.8     | Pip      |

## Lessons

1. Successful installation does not establish successful integration.
2. Package installation and Python import resolution are distinct.
3. A virtual environment does not necessarily inherit a Spack view.
4. Package versions alone are insufficient provenance.
5. Interrogate module versions AND absolute module paths.
6. Multiple package managers can introduce redundant installations.
7. Test compatibility rather than assuming compatibility.

## Preferred resolution

Extend Spack with the missing package recipes.

Allow a single concretizer to resolve the complete dependency graph.

Retain the hybrid environment until its replacement has been
constructed and verified.

The observed conflict was one of environment visibility and
dependency ownership, not a demonstrated numerical incompatibility.
