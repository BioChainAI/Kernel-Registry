"""Checks candidate layouts against immutable Einstein Tile field allocation.
This is mechanical validation, not proof, safety certification, or production promotion.
"""
# SHDCCP-EINSTEIN-2 (00_Ontology_Core/base_64bit_tile.json): Form ID at bits 60-63.
FIELD_RANGES=[('core',0,31),('scale',32,35),('stream_slot',36,39),('step_index',40,43),
              ('gate',44,51),('structure',52,53),('wheel_unit',54,56),
              ('cycle_step',57,59),('form_id',60,63)]
WRITABLE=[set(range(a,b+1)) for n,a,b in FIELD_RANGES if n in ('core','gate')]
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
        if not any(occupied <= bits for bits in WRITABLE):
            return False,'fixed_header_overwrite'
    if not m.get('coder_hash') or not m.get('test_vectors_hash'):
        return False,'missing_provenance'
    return True,'candidate_structurally_valid_only'
