# DesignScore Architecture and Software-Design Diagrams

This directory contains 23 editable PlantUML source files. The exact inventory is:

1. `01-system-context.puml`
2. `02-dfd-level0.puml`
3. `03-dfd-level1.puml`
4. `04-dfd-level2.puml`
5. `05-use-case.puml`
6. `06-uml-class.puml`
7. `07-sequence-annotated-feedback.puml`
8. `08-sequence-proposed-lecturer-review.puml`
9. `09-erd-proposed.puml`
10. `10-c4-container.puml`
11. `11-submission-state.puml`
12. `12-data-lineage.puml`
13. `13-model-lifecycle.puml`
14. `14-nassi-shneiderman.puml`
15. `15-control-flow-graph.puml`
16. `16-v-model.puml`
17. `17-cpm-pert.puml`
18. `18-gantt.puml` - illustrative relative durations, no calendar dates
19. `19-risk-heat-map.puml`
20. `20-annotated-git-branch.puml` - reconstructed, no fictitious merge or undocumented commit
21. `21-rich-picture.puml`
22. `22-fault-tree.puml`
23. `23-kano-model.puml`

The sources distinguish existing functionality from proposed or reconstructed views. Lecturer override, region-linked annotations and formal MLOps are not implemented in the current application. The CPM/PERT and Gantt are planning views rather than an established historical schedule. The Git graph is reconstructed from repository evidence and clearly identifies working-tree documentation.

Every source should carry `Assignment token: CB21-G3PN-TG26`.

## Rendering status

No PNG or SVG output was generated. Java, the PlantUML command-line tool and Graphviz `dot` were not available in the verified environment. The repository JAR at `UML Diagrams/plantuml.jar` remains available, but it needs a compatible Java runtime to execute.

Safest next step: obtain approval to install/use Java and PlantUML, or use a separately approved existing renderer. Render with the local JAR without downloading external packages, then review generated filenames and syntax.
