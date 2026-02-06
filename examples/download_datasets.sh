#!/usr/bin/env bash

set -e

# Download the nuScenes mini dataset using AVstack API
../submodules/avstack-api/data/download_nuScenes_mini.sh ./data/nuScenes
../submodules/avstack-api/data/download_nuScenes_CAN.sh ./data/nuScenes

# Download the CARLA multi-agent dataset using AVstack API
../submodules/avstack-api/data/download_CARLA_datasets.sh multi-agent-v1 ./data/CARLA