one_letter_code = {"A":{"A"},
                   "C":{"C"},
                   "G":{"G"},
                   "U":{"U"},
                   "T":{"U"},
                   "W":{"U","A"},
                   "S":{"C","G"},
                   "K":{"U","G"},
                   "N":{"C","G","U","A"},
                   "Y":{"C","U"},
                   "R":{"G","A"},
                   "M":{"A","C"},
                   "V":{"A","C","G"},
                   "H":{"A","C","U"},
                   "D":{"A","G","U"},
                   "B":{"C","G","U"},}

base_pairs_table = {"A":"U","U":"A","G":"CU","C":"G","N":"NGUCA","S":"SGC","W":"WAU","K":"KGU","Y":"YCU","R":"RGA","M":"MAC","V":"VAGC","H":"HACU","D":"DAGU","B":"BCGU"}

VALID_BASES = ("A","C","G","U")
NUCLEOTIDE_CHARS = set(one_letter_code.keys())

restriction_motifs = [
        "GGUCUC",
        "GAGACC",
        "GAAGAC",
        "GUCUUC",
        "CGUCUC",
        "GAGACG",
        "GCUCUUC",
        "GAAGAGC",
        "AUCUGUU",
    ]


direction_markers = ["╭","╰","╮","╯",chr(92),"/", "-","─","|"]
flips =[((0),{"╰":"╭","╭":"╰","╯":"╮","╮":"╯","/":chr(92),chr(92):"/"},"Flipped file:"),
        ((1),{"╯":"╭","╮":"╰","╭":"╯","╰":"╮"},"Reversed file:"),
        ((0,1),{"╰":"╭","╭":"╰","╯":"╮","╮":"╯","/":chr(92),chr(92):"/"},"Reversed and Flipped file:")]
