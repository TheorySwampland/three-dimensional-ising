# Repository Guide

## Architecture

* `research/<unit>/`: workspace for one exploration task.

* `dag/`: the result DAG, written only by `script/dag/dag.py`; its entry is `dag/INDEX.md`.

* `frontier/`: frontier of each target, written by the frontier maintainer.

* `config/`: configuration of scripts.
* `script/`: scripts.

* `workflow/`: workflows.
* `metaflow/`: workflow of workflows; `metaflow/seed/` is distributed from RepositorySeed.

## Role

Roles and the capabilities they need: [Role](metaflow/role.md).

## Task Routing

Change `metaflow/` only with human permission.

* Designing or evolving any workflow: [Meta Workflow](metaflow/README.md).

* Building the DAG from annotations and semantic extraction, and its coverage: [DAG Build](workflow/dag.md).
* Writing the frontier of a target: [Frontier](workflow/frontier.md).
* How researchers annotate their outputs: [Annotation](workflow/annotation.md).
