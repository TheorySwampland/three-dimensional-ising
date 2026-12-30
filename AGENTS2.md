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

* Building the DAG from annotations and semantic extraction, and its coverage: [DAG Build](workflow/dag.md).
* Writing the frontier of a target: [Frontier](workflow/frontier.md).
* How researchers annotate their outputs: [Annotation](workflow/annotation.md).

### Meta

Change these documents only with human permission, and commit only what the human has staged.

* Changes to structure, navigation documents and workflows: [Principle](metaflow/seed/principle.md) and [Workflow Design](metaflow/seed/workflow-design.md).
* Changes to scripts and configuration: [Script Design](metaflow/seed/script-design.md).
* Writing or changing any document: [Document Writing](metaflow/seed/document-writing.md).
