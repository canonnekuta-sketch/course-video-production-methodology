# Domain guides

## Programming

Prefer `problem -> intention -> change -> mechanism -> consequence -> proof`.

- Explain boundaries, state changes, data flow, invariants, and trade-offs before low-level syntax.
- Group mechanical edits into one conceptual change.
- Treat compile, test, and runtime verification as different evidence.
- For deliberate failures, state which rule is being violated and where rejection should occur.
- Hold on the completed code or smallest decisive diff while explaining architecture.
- During a long build or startup, continue only with relevant prediction, mechanism, or recap;
  otherwise compress the wait or re-record it. Do not save all explanation for the final output.

Useful screen events include `code_edit`, `file_create`, `compile`, `test_run`, `application_start`, `http_request`, `runtime_output`, and `intentional_error`.

## Networking

Prefer `expected protocol state -> command or packet event -> decisive field -> protocol interpretation`.

- State the expected adjacency, route, timer, metric, or packet exchange before verification.
- Signal the decisive column or field rather than reading the whole table.
- Explain what a state proves and what remains unverified.
- Separate control-plane formation, routing-table installation, and data-plane forwarding.
- Use diagrams for topology and packet flow; use CLI output as evidence.
- While a router converges or a command waits, teach the expected transition without claiming an
  unobserved state. Once output appears, name and interpret only the decisive field.

Useful events include `topology_change`, `configuration`, `protocol_transition`, `diagnostic_command`, `packet_capture`, `route_table`, and `connectivity_test`.

## Cybersecurity and systems

- State the trust boundary, asset, threat, or invariant before showing a control.
- Distinguish configuration presence from effective enforcement.
- Avoid exposing secrets in narration, screenshots, or output.
- For attacks or failures, teach safely in an authorized lab and explain the defensive significance.
- Interpret logs by connecting the smallest relevant field to the hypothesis.

## Databases

- Explain data shape, constraints, transactions, and query intent before syntax.
- Use result sets or execution plans as evidence rather than reading rows.
- Distinguish logical correctness, performance, and concurrency behavior.
