#!/bin/bash
# For each known (5,5,42)-graph (McKay's file r55_42some.g6, not included here; download it from
# McKay's Ramsey data page), does the graph or its complement contain K2 v C5 (graph6 F~vNG)?
# Usage: r55.sh PATH/TO/r55_42some.g6   (needs ./sub, compiled from sub.c)
# Output words: "grafo i EVITA" = graph i avoids it; "grafos" = graphs;
# "evitan_K2vC5_en_ambos" = number avoiding K2 v C5 in both colours.
D=$(cd "$(dirname "$0")" && pwd)
i=0; evita=0
while read -r g; do i=$((i+1)); r=$($D/sub "$g" 'F~vNG' | head -1);
  if echo "$r" | grep -q 'en rojo: NO.*en azul: NO'; then evita=$((evita+1)); echo "grafo $i EVITA: $g"; fi
done < "$1"
echo "grafos=$i evitan_K2vC5_en_ambos=$evita"
