---
date: 2024/09/09
tags: 
Materia: "[[Reti]]"
---
- voto 29
#### files
- [[libros.pdf]]
- [[reti0.pdf]]
- [[reti1.pdf]]
- [[reti2.pdf]]
- [[reti3.pdf]]
- [[reti4-5.pdf]]
- [[reti6.pdf]]

```base
filters:
  and:
    - file.inFolder("LT/Secondo Anno/Reti")
    - file.ext == "md"
properties:
  file.ctime:
    displayName: Created
views:
  - type: table
    name: Reti
    order:
      - file.name
      - file.ctime
    sort:
      - property: file.ctime
        direction: DESC
```