# Multi Agent Trust Estimator

## Installation

Clone this repo and initialize the submodules
```
git clone https://github.com/cpsl-research/avstack-trust --recurse-submodules
```

### Python Environment

We use UV for environment management. To install UV, run

```
curl -LsSf https://astral.sh/uv/install.sh | sh
```

To install the environment, run

```
uv sync
```


## Run

We have a simple example script that demonstrates how to use the estimator.

First, we need to download the nuScenes mini dataset using the AVstack API.

```
cd examples
./download_datasets.sh
```

Then we can run the example script.

```
cd examples
uv run python examples/trust_example_carla.py
```