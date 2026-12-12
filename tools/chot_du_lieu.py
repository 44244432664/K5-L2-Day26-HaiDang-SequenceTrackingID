"""Rebuild local deliverables from preserved P2 snapshots; never modify goc/ or CVAT.

P1 output is reconstructed, not the missing historical Phase 1 submission.
Only unique, exactly matching cuboids at overlap frames share a gid.
"""
import copy
import csv
import hashlib
import json
from pathlib import Path

import ghep

ROOT = Path(__file__).resolve().parent.parent


def write_json(path, document):
    path.write_text(json.dumps([document], ensure_ascii=False, indent=2), encoding="utf-8")


def write_csv(path, rows, fields):
    with path.open("w", encoding="utf-8-sig", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fields)
        writer.writeheader()
        writer.writerows(rows)


def main():
    if (ROOT / "NHAT_KY_SUA_QC.json").exists():
        raise RuntimeError("Da co ban sua QC. Khong chay lai tu goc/ vi se ghi de ket qua QC hien tai.")
    docs = [ghep.doc(ROOT / f"nop_bai/p2/goc/{i}.json") for i in range(1, 6)]
    hashes = {str(i): hashlib.sha256((ROOT / f"nop_bai/p2/goc/{i}.json").read_bytes()).hexdigest()
              for i in range(1, 6)}
    objects, rows = {}, []
    for member, (doc, (start, stop)) in enumerate(zip(docs, ghep.CHIA[5]), 1):
        shape_lookup = {id(shape): index for index, shape in enumerate(doc.get("shapes", []))}
        member_rows = []
        for row in ghep.khoi(doc):
            if not start <= row["frame"] <= stop:
                continue
            kind = "tracks" if row["track"] is not None else "shapes"
            index = row["track"] if kind == "tracks" else shape_lookup[id(row["shape"])]
            key = (member, kind, index)
            row = dict(row, key=key)
            objects.setdefault(key, []).append(row)
            member_rows.append(row)
        rows.append(member_rows)

    parent = {key: key for key in objects}

    def find(key):
        while parent[key] != key:
            parent[key] = parent[parent[key]]
            key = parent[key]
        return key

    def signature(row):
        return row["label"], tuple(row["p"])

    links = []
    for left in range(4):
        frame = ghep.CHIA[5][left][1]
        a = [r for r in rows[left] if r["frame"] == frame]
        b = [r for r in rows[left + 1] if r["frame"] == frame]
        for group in (a, b):
            if len({signature(r) for r in group}) != len(group):
                raise ValueError(f"Ambiguous duplicate cuboid at boundary {frame}")
        lookup = {signature(r): r for r in b}
        if {signature(r) for r in a} != set(lookup):
            raise ValueError(f"Non-exact boundary {frame}: needs manual review")
        for x in a:
            y = lookup[signature(x)]
            parent[find(y["key"])] = find(x["key"])
            links.append(dict(frame=frame, nguoi_truoc=left + 1, nguoi_sau=left + 2,
                              doi_tuong_truoc=str(x["key"]), doi_tuong_sau=str(y["key"]),
                              lop=x["label"], sai_lech=0, key=x["key"]))

    components = {}
    for key, entries in objects.items():
        components.setdefault(find(key), []).extend(entries)
    ordered = sorted(components, key=lambda root: (
        min(r["key"][0] for r in components[root]),
        min(r["frame"] for r in components[root]), root))
    gid_map = {root: str(index) for index, root in enumerate(ordered, 1)}
    patched = copy.deepcopy(docs)
    mappings = []
    for key in sorted(objects):
        member, kind, index = key
        gid = gid_map[find(key)]
        obj = patched[member - 1][kind][index]
        obj["attributes"] = [a for a in obj.get("attributes", []) if a["name"] != "gid"]
        obj["attributes"].append({"name": "gid", "value": gid})
        if kind == "tracks":
            for shape in obj["shapes"]:
                shape["attributes"] = [a for a in shape.get("attributes", []) if a["name"] != "gid"]
        mappings.append(dict(stt=member, loai=kind, chi_so_json_0_based=index,
                             lop=obj["label"], gid=gid,
                             frame_dau=min(r["frame"] for r in objects[key]),
                             frame_cuoi=max(r["frame"] for r in objects[key])))

    # Validate before writing: one object per gid/frame/member and one class per gid.
    for member, doc in enumerate(patched, 1):
        active = [r for r in ghep.khoi(doc) if ghep.CHIA[5][member - 1][0] <= r["frame"] <= ghep.CHIA[5][member - 1][1]]
        ids = [(r["frame"], r["gid"]) for r in active]
        assert len(ids) == len(set(ids)), f"Duplicate gid in member {member}"
        assert all(r["gid"].isdigit() and int(r["gid"]) > 0 for r in active)
    for root, entries in components.items():
        assert len({r["label"] for r in entries}) == 1

    for member, (doc, original) in enumerate(zip(patched, docs), 1):
        # Geometry and object counts stay unchanged.
        assert [(r["frame"], r["label"], r["p"]) for r in ghep.khoi(doc)] == [
            (r["frame"], r["label"], r["p"]) for r in ghep.khoi(original)]
        write_json(ROOT / f"nop_bai/p2/{member}.json", doc)
        p1 = dict(version=0, tags=[], shapes=[], tracks=[], intervals=[])
        for row in rows[member - 1]:
            shape = copy.deepcopy(row["shape"])
            shape.update(frame=row["frame"], points=row["p"], label=row["label"],
                         group=0, source=shape.get("source", "manual"), type="cuboid")
            shape.pop("outside", None)
            attrs = ghep.thuoc_tinh(original["tracks"][row["track"]], row["shape"]) if row["track"] is not None else ghep.thuoc_tinh(row["shape"])
            shape["attributes"] = [{"name": k, "value": v} for k, v in attrs.items() if k != "gid"]
            p1["shapes"].append(shape)
        write_json(ROOT / f"nop_bai/p1/{member}.json", p1)

    ledger = []
    for root in ordered:
        entries = components[root]
        first = min(entries, key=lambda r: (r["frame"], r["key"][0]))
        p = first["p"]
        ledger.append(dict(gid=gid_map[root], lop=first["label"],
                           mo_ta=f"Tam tai frame {first['frame']}: x={p[0]:.2f} y={p[1]:.2f} z={p[2]:.2f}; noi hinh hoc chinh xac tai frame goi; can ra truc quan",
                           frame_dau=min(r["frame"] for r in entries),
                           frame_cuoi=max(r["frame"] for r in entries),
                           nguoi_cap=min(r["key"][0] for r in entries)))
    write_csv(ROOT / "SO_ID.csv", ledger, ["gid", "lop", "mo_ta", "frame_dau", "frame_cuoi", "nguoi_cap"])
    write_csv(ROOT / "GID_DA_GAN.csv", mappings, list(mappings[0]))
    for link in links:
        link["gid"] = gid_map[find(link.pop("key"))]
    write_csv(ROOT / "DOI_CHIEU_FRAME_GOI.csv", links, list(links[0]))
    assert hashes == {str(i): hashlib.sha256((ROOT / f"nop_bai/p2/goc/{i}.json").read_bytes()).hexdigest() for i in range(1, 6)}
    print(json.dumps(dict(objects=len(objects), global_ids=len(ledger), exact_boundary_pairs=len(links),
                          p2_original_sha256=hashes), ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
