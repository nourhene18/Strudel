setcpm(107/4)

stack(
    s("<[bd bd bd ~] [bd bd bd bd] [bd ~ bd bd] [bd bd bd bd]>").gain(0.49),
    s("<[~ sd ~ sd] [~ sd ~ [sd sd]] [~ sd ~ [sd sd]] [~ sd ~ [sd sd]]>").gain(0.49),
    s("<[hh hh hh hh hh hh hh hh] [~ ~ hh hh hh hh ~ hh] [hh ~ hh hh ~ hh hh hh] [hh ~ hh hh ~ hh hh hh]>").gain(0.27),
    note("<[a1 ~ a1 a1 c2 a1 a1 c2] [a1 e2 c2 ~ ~ a1 a1 a1] [a1 e2 c2 ~ e2 c2 a1 e2] [a1 e2 a1 ~ ~ a1 c2 ~]>").s("gm_synth_bass_2").gain(0.36),
    note("<[[a3,c4,e4] ~ [a3,c4,e4] ~] [[a3,c4,e4]@2 ~ [a3,c4,e4]] [[a3,c4,e4]@3 ~] [[a3,c4,e4] ~ [a3,c4,e4] ~]>").s("gm_epiano2").gain(0.27)
)
