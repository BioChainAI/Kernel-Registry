"""Checks candidate layouts against immutable Einstein Tile field allocation.
This is mechanical validation, not proof, safety certification, or production promotion.
"""
FIELD_RANGES=[('core',0,31),('scale',32,35),('stream_slot',36,39),('form_id',40,43),
              ('step_index',44,47),('gate',48,55),('structure',56,57),
              ('wheel_unit',58,60),('cycle_step',61,63)]
CANONICAL_FIXED={n for n,a,b in FIELD_RANGES if n not in ('core','gate')}

def validate_candidate(m):
    if m.get('status') in ('PROVEN','CERTIFIED','APPROVED'):
        return False,'self_certification_forbidden'
    form=m.get('form_id')
    if not isinstance(form,int) or not (0<=form<=15): return False,'form_id_invalid'
    if form!=15 and m.get('overrides_canonical_form',False): return False,'canonical_override_forbidden'
    fields=m.get('fields',[])
    used=set()
    for f in fields:
        if not all(isinstance(f.get(k),int) for k in ('lsb','width')):return False,'field_range_invalid'
        lo=f['lsb'];hi=lo+f['width']-1
        if lo<0 or hi>63 or f['width']<1: return False,'field_out_of_bounds'
        occupied=set(range(lo,hi+1))
        if occupied & used:return False,'field_overlap'
        used|=occupied
        if not (occupied <= set(range(0,32)) or occupied <= set(range(48,56))):
            return False,'fixed_header_overwrite'
    if not m.get('coder_hash') or not m.get('test_vectors_hash'):
        return False,'missing_provenance'
    return True,'candidate_structurally_valid_only'
