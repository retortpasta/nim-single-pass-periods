# Reading the certified losing partners

Let $F(a,b)$ be the unique third heap size for which the three-heap position is losing with the single pass still available. A row stores the displacement $F(a,b)-b$, including negative values when the completing heap is smaller than the designated second heap. [Lookup and verification code](../verify.py)

The JSON field `rows` is indexed by the fixed heap $a$. Its `onset` is the first column $b$ of the periodic tail and `period` is the least positive additive period. The corresponding `sorted_onset` and `sorted_period` count columns $b\ge a$ only and treat all positions with $F(a,b)<b$ as the same blank symbol. Both forms give the same least periods on the 39 rows here, but their onsets can differ. The top-level `boundary` and `shift` record the two parameters of the common full-history proof. [Row metadata](rows.json)

Inflating `offsets.zlib` produces 1,358,056 signed 8-bit two's-complement displacements. The row starts at its zero-based `byte_offset` and contains the prefix of length `onset` followed by one complete cycle of length `period`. For a requested $b$ inside the prefix use local index $b$. Otherwise use $\text{onset} + ((b-\text{onset})\bmod\text{period})$. Add the signed displacement at that index to the **original** $b$. The main checker independently regenerates and compares every byte. [Displacements](offsets.zlib)
