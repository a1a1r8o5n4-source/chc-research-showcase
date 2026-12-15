#!/usr/bin/env python3
"""Offline, standard-library-only, independently rerunnable 8-vertex audit.
Run with: python demo/verifier.py
No model API or network connection is used.
"""
import itertools
import json
import pathlib

ROOT = pathlib.Path(__file__).resolve().parent
DATA = json.loads((ROOT / "gold" / "cases.json").read_text(encoding="utf-8"))

def directed_triangle_count(edges, vertices):
    """Method 1: count ordered directed triples, each actual cycle counted three times."""
    E = set(edges)
    n = 0
    for u,v,w in itertools.permutations(vertices, 3):
        if (u,v) in E and (v,w) in E and (w,u) in E:
            n += 1
    assert n % 3 == 0
    return n//3

def count_new_triangles_by_two_paths(edges, source, target, vertices):
    """Method 2: count target -> relay -> source before adding source -> target."""
    E = set(edges)
    return sum((target,z) in E and (z,source) in E for z in vertices if z not in (source,target))

def summary_from_graph(edges):
    E=set(edges)
    H,R=DATA["candidates"],DATA["relays"]
    single={r:sum((h,r) in E for h in H) for r in R}
    pairs={f"{r},{s}":sum((h,r) in E and (h,s) in E for h in H) for r,s in itertools.combinations(R,2)}
    triple=sum(all((h,r) in E for r in R) for h in H)
    return single,pairs,triple

def audit_case(name,given):
    V,H=DATA["vertices"],DATA["candidates"]
    E={tuple(a) for a in DATA["fixed_arcs"]+given["head_to_relay_arcs"]}
    assert all(u in V and v in V and u!=v for u,v in E)
    assert all((v,u) not in E for u,v in E)
    before=directed_triangle_count(E,V)
    assert before==0
    singles,pairs,T=summary_from_graph(E)
    assert singles==DATA["observed_summary"]["per_named_relay_head_count"]
    assert pairs==DATA["observed_summary"]["per_named_pair_common_head_count"]
    assert T==given["expected_triple_intersection"]
    counts=[]
    for h in H:
        arc=("p",h)
        assert arc not in E and (h,"p") not in E
        after=directed_triangle_count(E|{arc},V)
        added=after-before
        by_paths=count_new_triangles_by_two_paths(E,"p",h,V)
        assert added==by_paths,(name,h,added,by_paths)
        counts.append(added)
    assert counts==given["expected_added_triangle_counts_for_p_to_a_b_c_d"]
    safe=[h for h,added in zip(H,counts) if added==0]
    assert safe==given["expected_safe_heads"]
    derived=len(H)-sum(singles.values())+sum(pairs.values())-T
    assert derived==len(safe)==1-T
    assert bool(safe)==(T==0)
    print(f"{name}: triangles_before={before}; summary_single={list(singles.values())}; "
          f"summary_pairs={list(pairs.values())}; triple_T={T}; "
          f"new_triangles_for_[a,b,c,d]={counts}; safe_heads={safe}; PASS")
    return E,safe,T

def run():
    results={name:audit_case(name,obj) for name,obj in DATA["cases"].items()}
    assert results["A"][2]==0 and results["B"][2]==1
    E_A=results["A"][0]
    # Wrong named arc must cause a directed C3 and be rejected.
    assert directed_triangle_count(E_A|{("p","b")},DATA["vertices"])==2
    assert directed_triangle_count(E_A|{("p","a")},DATA["vertices"])==0
    # Tamper with a stored answer to ensure the independent checker detects it.
    bad=json.loads(json.dumps(DATA["cases"]["A"]))
    bad["expected_safe_heads"]=["b"]
    try:
        audit_case("A-tampered-gold",bad)
    except AssertionError:
        print("negative_control_tampered_gold=REJECTED")
    else:
        raise AssertionError("Tampered gold unexpectedly accepted")
    # After learning T=0, observed summary still cannot identify the named safe x.
    relabel={"a":"b","b":"a","c":"c","d":"d"}
    transformed={(relabel.get(u,u),relabel.get(v,v)) for u,v in E_A}
    assert summary_from_graph(E_A)==summary_from_graph(transformed)
    original=[h for h in DATA["candidates"] if directed_triangle_count(E_A|{("p",h)},DATA["vertices"])==0]
    renamed=[h for h in DATA["candidates"] if directed_triangle_count(transformed|{("p",h)},DATA["vertices"])==0]
    assert original==["a"] and renamed==["b"]
    print("negative_control_wrong_named_witness=REJECTED")
    print("positive_control_T0_existence=PASS; positive_control_T1_nonexistence=PASS")
    print("same_summary_and_T_but_named_witness_differs=PASS (a vs b)")
    print("no_query_existence_decision=UNKNOWN (A vs B)")
    print("all_checks=PASS")

if __name__=="__main__":
    run()
