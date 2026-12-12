"""Read-only geometric audit against original PCD files; never changes labels."""
import csv
import json
import math
import zipfile
from pathlib import Path

import numpy as np

import ghep

ROOT = Path(__file__).resolve().parent.parent


def rotation(rx, ry, rz):
    cx, sx, cy, sy, cz, sz = math.cos(rx), math.sin(rx), math.cos(ry), math.sin(ry), math.cos(rz), math.sin(rz)
    return np.array([[cz, -sz, 0], [sz, cz, 0], [0, 0, 1]]) @ np.array([[cy, 0, sy], [0, 1, 0], [-sy, 0, cy]]) @ np.array([[1, 0, 0], [0, cx, -sx], [0, sx, cx]])


def main():
    rows = ghep.khoi(ghep.doc(ROOT / "nop_bai/p2/nhom.json"))
    output = []
    with zipfile.ZipFile(ROOT / "cvat/d26_nhom_backup.zip") as archive:
        for frame in range(25):
            raw = archive.read(f"data/pointcloud/{frame:06d}.pcd")
            header, binary = raw.split(b"DATA binary\n", 1)
            assert b"FIELDS x y z intensity" in header and b"SIZE 4 4 4 4" in header
            cloud = np.frombuffer(binary, dtype="<f4").reshape(-1, 4)[:, :3].astype(float)
            cloud = cloud[np.isfinite(cloud).all(axis=1)]
            for row in (r for r in rows if r["frame"] == frame):
                p = np.asarray(row["p"], dtype=float)
                local = (cloud - p[:3]) @ rotation(*p[3:6])
                inside = np.all(np.abs(local) <= p[6:9] / 2 + 1e-6, axis=1)
                count = int(inside.sum())
                distance = float(np.linalg.norm(p[:2]))
                # Circumsphere gives a conservative lower bound for every point in the box.
                lower = max(0.0, distance - float(np.linalg.norm(p[6:9])) / 2)
                output.append(dict(frame=frame, gid=row["gid"], lop=row["label"],
                                   so_diem_trong_khoi=count, khoang_cach_tam_xy=round(distance, 3),
                                   can_duoi_khoang_cach_khoi=round(lower, 3),
                                   ca_khoi_xa_goc_co_dinh_hon_40m=lower > 40,
                                   duoi_10_diem=count < 10,
                                   occluded=bool(row["shape"].get("occluded", False))))
    with (ROOT / "QC_DEM_LAI.csv").open("w", encoding="utf-8-sig", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(output[0]))
        writer.writeheader(); writer.writerows(output)
    print(json.dumps(dict(cuboid_frames=len(output),
                          boxes_beyond_40m_from_fixed_origin=sum(r["ca_khoi_xa_goc_co_dinh_hon_40m"] for r in output),
                          fewer_than_10_points=sum(r["duoi_10_diem"] for r in output),
                          gids_beyond_fixed_origin=sorted({r["gid"] for r in output if r["ca_khoi_xa_goc_co_dinh_hon_40m"]}, key=int)), indent=2))


if __name__ == "__main__":
    main()
