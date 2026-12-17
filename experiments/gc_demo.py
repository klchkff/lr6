import gc
import weakref


class Node:
    def __init__(self):
        self.next = None


was_enabled = gc.isenabled()
gc.disable()

try:
    a = Node()
    b = Node()

    a.next = b
    b.next = a

    ref_a = weakref.ref(a)
    ref_b = weakref.ref(b)

    del a, b

    print('После del a, b')
    print('Узел A жив?', ref_a() is not None)
    print('Узел B жив?', ref_b() is not None)

    gc.collect()

    print('После gc.collect()')
    print('Узел A жив?', ref_a() is not None)
    print('Узел B жив?', ref_b() is not None)

finally:
    if was_enabled:
        gc.enable()
