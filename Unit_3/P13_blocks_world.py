# State represented by on relations and table blocks.
def valid_state(on, on_table, blocks):
    supported=set(on.values()) | set(on_table)
    if supported != set(blocks): return False, "Every block must be supported exactly once"
    if len(on.values()) != len(set(on.values())): return False, "A block cannot support two blocks in this simple model"
    for top in on:
        seen={top}; cur=top
        while cur in on:
            cur=on[cur]
            if cur in seen: return False, "Cycle detected"
            seen.add(cur)
    return True, "Valid stacking state"
if __name__=="__main__":
    blocks={'A','B','C'}; on={'A':'B'}; on_table={'B','C'}
    print(valid_state(on,on_table,blocks))
