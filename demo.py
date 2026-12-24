from lab import *

r = estimate([Row(1, 1, .5, 1., (.25, .5)), Row(0, 1, .5, 0., (.25, .5))])
print(f'direct={r.direct:.2f}; DR={r.doubly_robust:.2f}; matched={r.matched}')
