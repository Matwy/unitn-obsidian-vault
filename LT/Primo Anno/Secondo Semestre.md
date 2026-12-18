## Calendario
[[DISI calendario accademico_2023-24.pdf]]
# Materie
## [[Calcolatori]]
```base
filters:
  and:
    - file.inFolder("LT/Primo Anno/Calcolatori")
    - file.ext == "md"
properties:
  file.ctime:
    displayName: Created
views:
  - type: table
    name: Calcolatori
    order:
      - file.name
      - file.ctime
    sort:
      - property: file.ctime
        direction: DESC
```

## [[FMI]]
```base
filters:
  and:
    - file.inFolder("LT/Primo Anno/FMI")
    - file.ext == "md"
properties:
  file.ctime:
    displayName: Created
views:
  - type: table
    name: FMI
    order:
      - file.name
      - file.ctime
    sort:
      - property: file.ctime
        direction: DESC
```

## [[Probabilità e Statistica]]

```base
filters:
  and:
    - file.inFolder("LT/Primo Anno/probabilitàStatistica")
    - file.ext == "md"
properties:
  file.ctime:
    displayName: Created
views:
  - type: table
    name: Probabilità e Statistica
    order:
      - file.name
      - file.ctime
    sort:
      - property: file.ctime
        direction: DESC
```


## [[Programmazione funzionale]]
```base
filters:
  and:
    - file.inFolder("LT/Primo Anno/Funzionale")
    - file.ext == "md"
properties:
  file.ctime:
    displayName: Created
views:
  - type: table
    name: Programmazione funzionale
    order:
      - file.name
      - file.ctime
    sort:
      - property: file.ctime
        direction: DESC
```

## [[Programmazione 2]]
```base
filters:
  and:
    - file.inFolder("LT/Primo Anno/Programmazione2")
    - file.ext == "md"
properties:
  file.ctime:
    displayName: Created
views:
  - type: table
    name: Programmazione 2
    order:
      - file.name
      - file.ctime
    sort:
      - property: file.ctime
        direction: DESC
```
