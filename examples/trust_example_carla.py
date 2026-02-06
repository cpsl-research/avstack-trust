from argparse import ArgumentParser

import numpy as np
import matplotlib.pyplot as plt

from avapi.carla import CarlaScenesManager

from avstack.geometry import GlobalOrigin3D
from avstack.modules.perception.fov_estimator import FastRayTraceBevLidarFovEstimator

from avtrust.config import AVTRUST
from avtrust.estimator import CentralizedTrustEstimator
from avtrust.measurement import PsmGenerator


def main(args):

    # Set up the scene manager
    CSM = CarlaScenesManager(data_dir=args.data_dir)

    # Load in the config file
    config = AVTRUST.load_config(args.config)

    # Build the estimators
    fov_estimator: FastRayTraceBevLidarFovEstimator = AVTRUST.build(
        config.fov_estimator
    )
    trust_estimator: CentralizedTrustEstimator = AVTRUST.build(config.trust_estimator)

    # Pick a scene and loop over it
    idx_scene = 0
    CSD = CSM.get_scene_dataset_by_index(idx_scene)
    for frame in CSD.frames:
        print(f"Processing frame {frame}")

        # Get the positions of each agent in the global frame
        agents = CSD.get_agents(frame, agent=agent)
        position_agents_global = agents.change_reference(GlobalOrigin3D)

        # In CARLA, we already have multiple agents
        objs_agents_global = {}
        fov_agents_global = {}
        for agent in CSD.get_agents(frame):

            # Load the LiDAR data for this agent
            lidar_data = CSD.get_lidar_data(frame, agent=agent)

            # Get the objects for each agent in the LiDAR frame
            # NOTE: we could also run LiDAR-based perception
            objs_agents = CSD.get_objects(frame, agent=agent, sensor="lidar")

            # Transform the objects to the global frame
            objs_agents_global[agent] = objs_agents.change_reference(GlobalOrigin3D)

            # Estimate the FOV of the agent from LiDAR
            # We do the global frame to make it easier
            fov_agents_global[agent] = fov_estimator(lidar_data, in_global=True)

        # Now run the trust estimator on the objects received from each agent and their FOVs
        trust_agents, trust_tracks, psms_agents, psms_tracks = trust_estimator(
            position_agents=position_agents_global,
            fov_agents=fov_agents_global,
            tracks_agents=objs_agents_global,
            tracks_cc=CSD.get_objects(frame),  # HACK for the example, just use all objects as tracks
            trust_agents=trust_estimator.trust_agents,
            trust_tracks=trust_estimator.trust_tracks,
        )

        breakpoint()

if __name__ == "__main__":
    parser = ArgumentParser()
    parser.add_argument("--dataroot", type=str, default="./data/CARLA/multi-agent-v1")
    args = parser.parse_args()

    main(args)