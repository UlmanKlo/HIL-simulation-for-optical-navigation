KPL/MK

Minimal set: Hera trajectory relative to Dimorphos/Didymos + Sun direction.

┌───────────────────────────────────────┬─────────────────────┬──────────────────────────────────┐
│                 File                  │         Why         │     What's inside (checked)      │
├───────────────────────────────────────┼─────────────────────┼──────────────────────────────────┤
│ lsk/naif0012.tls                      │ UTC ↔ SPICE time    │                                  │
├───────────────────────────────────────┼─────────────────────┼──────────────────────────────────┤
│                                       │                     │ Hera (−91) relative to the       │
│ spk/hera_sc_PO_LPO_EMA_2024_v05.bsp   │ The trajectory      │ Didymos barycentre (2065803), 9  │
│                                       │                     │ Feb – 24 Jul 2027                │
├───────────────────────────────────────┼─────────────────────┼──────────────────────────────────┤
│                                       │ Where the asteroids │ Didymos (−658030) and Dimorphos  │
│ spk/didymos_gmv_260901_311001_v01.bsp │  are                │ (−658031) relative to the        │
│                                       │                     │ barycentre                       │
├───────────────────────────────────────┼─────────────────────┼──────────────────────────────────┤
│                                       │ Connects the        │ Barycentre relative to the solar │
│ spk/didymos_hor_000101_500101_v01.bsp │ asteroid system to  │  system barycentre               │
│                                       │ the Sun             │                                  │
├───────────────────────────────────────┼─────────────────────┼──────────────────────────────────┤
│ spk/de432s.bsp                        │ Sun position, for   │ Sun relative to the solar system │
│                                       │ the lamp            │  barycentre                      │
└───────────────────────────────────────┴─────────────────────┴──────────────────────────────────┘
'$K/fk/hera_v16.tf'                      name:id mappings for asteroids

\begindata
   PATH_VALUES  = ( '/home/adam/fit/bp/hera/kernels' )
   PATH_SYMBOLS = ( 'K' )
   KERNELS_TO_LOAD = (
      '$K/lsk/naif0012.tls'
      '$K/spk/de432s.bsp'
      '$K/spk/didymos_hor_000101_500101_v01.bsp'
      '$K/spk/didymos_gmv_260901_311001_v01.bsp'
      '$K/spk/hera_sc_PO_LPO_EMA_2024_v05.bsp'
      '$K/pck/hera_didymos_v06.tpc'
      '$K/fk/hera_v16.tf'
   )
\begintext