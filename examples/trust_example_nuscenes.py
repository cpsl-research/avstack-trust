from argparse import ArgumentParser

import numpy as np
import matplotlib.pyplot as plt

from avapi.nuscenes import nuScenesManager

from avtrust.config import AVTRUST
from avtrust.estimator import CentralizedTrustEstimator
from avtrust.measurement import PsmGenerator


def main(args):

    # Set up the scene manager
    NSM = nuScenesManager(version="v1.0-mini", dataroot=args.dataroot)

    # Load in the config file
    config = AVTRUST.load_config(args.config)

    # Build the estimator
    estimator: CentralizedTrustEstimator = AVTRUST.build(config.trust_estimator)

    # Pick a scene and loop over it
    idx_scene = 0
    NSD = NSM.get_scene_dataset_by_index(idx_scene)
    for frame in NSD.frames:
        print(f"Processing frame {frame}")

        # Get the ground truth positions of objects
        # Note: we could also run perception on sensor data
        objs = NSD.get_objects(frame)

        # Since this is just the nuscenes dataset, we


if __name__ == "__main__":
    parser = ArgumentParser()
    parser.add_argument("--dataroot", type=str, default="/home/spencer/Data/nuScenes")
    args = parser.parse_args()

    main(args)