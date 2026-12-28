# fusion_scans.py
# Installation : pip install open3d numpy
import sys, glob
import numpy as np
import open3d as o3d

VOXEL = 0.01  # taille de simplification, en mètres. À ajuster.

def preparer(pcd):
    petit = pcd.voxel_down_sample(VOXEL)
    petit.estimate_normals(
        o3d.geometry.KDTreeSearchParamHybrid(radius=VOXEL * 2, max_nn=30))
    feat = o3d.pipelines.registration.compute_fpfh_feature(
        petit,
        o3d.geometry.KDTreeSearchParamHybrid(radius=VOXEL * 5, max_nn=100))
    return petit, feat

def aligner(source, cible):
    s, fs = preparer(source)
    t, ft = preparer(cible)
    # 1. Alignement grossier
    grossier = o3d.pipelines.registration.registration_ransac_based_on_feature_matching(
        s, t, fs, ft, True, VOXEL * 1.5,
        o3d.pipelines.registration.TransformationEstimationPointToPoint(False), 3,
        [o3d.pipelines.registration.CorrespondenceCheckerBasedOnDistance(VOXEL * 1.5)],
        o3d.pipelines.registration.RANSACConvergenceCriteria(100000, 0.999))
    # 2. Alignement fin
    fin = o3d.pipelines.registration.registration_icp(
        s, t, VOXEL * 0.8, grossier.transformation,
        o3d.pipelines.registration.TransformationEstimationPointToPlane())
    return fin.transformation

def main(dossier, sortie="statue.ply"):
    fichiers = sorted(glob.glob(f"{dossier}/*.ply") + glob.glob(f"{dossier}/*.pcd"))
    if len(fichiers) < 2:
        sys.exit("Il faut au moins deux scans dans le dossier.")
    scans = [o3d.io.read_point_cloud(f) for f in fichiers]

    total = scans[0]
    for i, scan in enumerate(scans[1:], start=2):
        print(f"Alignement du scan {i}/{len(scans)}...")
        scan.transform(aligner(scan, total))
        total += scan
        total = total.voxel_down_sample(VOXEL / 2)

    total.estimate_normals()
    maillage, _ = o3d.geometry.TriangleMesh.create_from_point_cloud_poisson(total, depth=9)
    maillage.compute_vertex_normals()
    o3d.io.write_triangle_mesh(sortie, maillage)
    o3d.io.write_triangle_mesh(sortie.replace(".ply", ".stl"), maillage)
    print("Terminé :", sortie)
    o3d.visualization.draw_geometries([maillage])

if __name__ == "__main__":
    main(sys.argv[1])
