import os
text = 'I left on time, but my GPS took "recalculating" as a personal challenge and routed me through my own neighborhood twice.'
print(text)
os.makedirs('/output', exist_ok=True)
open('/output/entry.txt', 'w').write(text)
