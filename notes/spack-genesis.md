# Genesis of the BVR Sim Software Environment

Date: 2026-11-29

## Objective

Construct an isolated, reproducible scientific computing
environment for BVR Sim using Spack.

## Publication baseline

Repository: https://github.com/lizi-Margin/bvr_sim

Publication tag: arxiv-v1

Commit: 026b914e9aece5733e7afa6df8e85b09cdaf31b9

## Software management philosophy

Begin with dependency interrogation rather than installation.

- Identify the application's declared dependencies.
- Identify available Spack recipes.
- Identify supported Python versions.
- Examine existing installations.
- Concretize before compiling.
- Test uncertain compatibility assumptions.
- Interrogate the resulting environment.

## Python version selection

BVR Sim specifies JSBSim 1.1.14.

Interrogation of the PyPI distribution metadata established
that Linux x86-64 binary wheels were available for CPython
through version 3.12.

Python 3.13 and 3.14 wheels were not available for this release.

Python 3.12.14 was therefore selected.

This was a compatibility decision based on available evidence,
not a preference for an older Python release.

## Spack environment

    spack env create env-bvr
    spack env activate env-bvr

    spack add python@3.12.14
    spack add py-pip
    spack add py-numpy
    spack add py-scipy
    spack add py-gymnasium
    spack add py-opencv-python
    spack add py-tqdm
    spack add py-colorama

    time spack concretize

## Concretization results

| Package          | Version   |
|------------------|-----------|
| Python           | 3.12.14   |
| Pip              | 26.1.2    |
| NumPy            | 2.5.3     |
| SciPy            | 1.18.1    |
| Gymnasium        | 1.1.1     |
| OpenCV           | 4.12.0.88 |
| tqdm             | 4.67.3    |
| Colorama         | 0.4.6     |

Compiler: GCC 15.2.0

Concretization wall time: 11.434 seconds.

## Compatibility experiment

Before committing to the complete installation, test the
older JSBSim binary distribution against the selected Python
and NumPy versions.

    time spack install python@3.12.14 py-pip

    python -m venv /tmp/bvr-abi-test

    /tmp/bvr-abi-test/bin/python -m pip install \
        --only-binary=:all: numpy==2.5.3 JSBSim==1.1.14

    /tmp/bvr-abi-test/bin/python -c \
        'import numpy, jsbsim; fdm = jsbsim.FGFDMExec(None)'

Result: successful import and initialization.

This established basic compatibility, not comprehensive ABI
verification.

## Complete Spack installation

    time spack install

| Operation                  | Wall time |
|----------------------------|-----------|
| Python and Pip             | 43.052 s  |
| Remaining installation     | 619.062 s |

The resulting concretized environment contained 93 installed
packages, including external dependencies.

All six Spack-managed application modules imported successfully.

## Outstanding work

The following application dependencies were not available
through the existing Spack package repository:

- JSBSim
- commentjson

A temporary pip environment supplied these dependencies and
the transitive lark-parser dependency.

See spack-pip-conflict.md for the resulting integration issue.

The next objective is to supply the missing Spack recipes and
construct an entirely Spack-managed environment.

Archive the final spack.yaml and spack.lock files.

Verify the replacement environment by reproducing the archived
Global 5000 cruise trim experiment.

## Principle

The environment is part of the computational experiment.

Its construction, interrogation, and verification deserve
the same attention as the numerical algorithm.
