# mermaid — flowchart sequenceDiagram erDiagram stateDiagram syntax

- Category: Linux_Git_Vercel_CICD
- Library ID: /mermaid-js/mermaid
- Source: Context7 MCP

### State Diagram Example

Source: https://github.com/mermaid-js/mermaid/blob/develop/e2e/platform/showcase_default.html

State diagram with nested states and transitions. Uses stateDiagram syntax.

```mermaid
      stateDiagram
        [*] --> Active

        state Active {
            [*] --> NumLockOff
            NumLockOff --> NumLockOn : EvNumLockPressed
            NumLockOn --> NumLockOff : EvNumLockPressed
            --
            [*] --> CapsLockOff
            CapsLockOff --> CapsLockOn : EvCapsLockPressed
            CapsLockOn --> CapsLockOff : EvCapsLockPressed
            --
            [*] --> ScrollLockOff
            ScrollLockOff --> ScrollLockOn : EvCapsLockPressed
            ScrollLockOn --> ScrollLockOff : EvCapsLockPressed
        }
        state SomethingElse {
          A --> B
          B --> A
        }

        Active --> SomethingElse
        note right of SomethingElse : This is the note to the right.
      
```

--------------------------------

### Simple state diagram with transitions

Source: https://github.com/mermaid-js/mermaid/blob/develop/packages/docs/syntax/stateDiagram.md

Basic state diagram showing states and transitions with start and end markers. Uses stateDiagram syntax.

```mermaid
---
title: Simple sample
---
stateDiagram
    [*] --> Still
    Still --> [*]

    Still --> Moving
    Moving --> Still
    Moving --> Crash
    Crash --> [*]
```

--------------------------------

### State diagram (stateDiagram-v2)

Source: https://github.com/mermaid-js/mermaid/blob/develop/e2e/platform/showcase_dark.html

State diagram using 'stateDiagram-v2' syntax with composite states, transitions, and a note. Similar to the stateDiagram example but uses v2 syntax and different state name.

```mermaid
      stateDiagram-v2
        [*] --> Active

        state Active {
            [*] --> NumLockOff
            NumLockOff --> NumLockOn : EvNumLockPressed
            NumLockOn --> NumLockOff : EvNumLockPressed
            --
            [*] --> CapsLockOff
            CapsLockOff --> CapsLockOn : EvCapsLockPressed
            CapsLockOn --> CapsLockOff : EvCapsLockPressed
            --
            [*] --> ScrollLockOff
            ScrollLockOff --> ScrollLockOn : EvCapsLockPressed
            ScrollLockOn --> ScrollLockOff : EvCapsLockPressed
        }
        state SomethingElse {
          A --> B
          B --> A
        }

        Active --> SomethingElse2
        SomethingElse2 --> [*]
        note right of SomethingElse2 : This is the note to the right.
      
```

--------------------------------

### sequenceDiagram: participants and messages

Source: https://github.com/mermaid-js/mermaid/blob/develop/packages/docs/syntax/sequenceDiagram.md

Documented syntax for declaring sequence diagram participants explicitly and sending messages between them with an arrow and text. Directly answers 'sequenceDiagram participants and messages'.

```mermaid
sequenceDiagram
    participant Alice
    participant Bob
    Bob->>Alice: Hi Alice
    Alice->>Bob: Hi Bob
```

--------------------------------

### Basic flowchart with decision and labels

Source: https://github.com/mermaid-js/mermaid/blob/develop/packages/docs/syntax/flowchart.md

Shows a publishing workflow with a decision node and labeled edges. Add 'revise --> review' to loop back for another review.

```mermaid
flowchart LR
    draft[Write a draft] --> review{Approved?}
    review -->|Yes| publish[Publish]
    review -->|No| revise[Revise]

```
