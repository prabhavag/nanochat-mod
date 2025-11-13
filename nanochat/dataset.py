"""
The base/pretraining dataset is a set of parquet files.
Contains utilties for:
- iterating over the dataset and yielding documents from it
- downloading the files on demand if they are not on disk

For details of how the dataset was prepared, see `repackage_data_reference.py`.

"""

import os
from typing import Iterator, List, Optional
import pyarrow.parquet as pq

# -----------------------------------------------------------------------------
# The specifics of the current pretraining dataset
# The URL on the internet where the data is hosted and downloaded from on demand
DATASET_URL = (
    "https://huggingface.co/datasets/karpathy/fineweb-edu-100b-shuffle/resolve/main"
)
MAX_SHARD = 1822  # the last data shard is shard-1822.parquet
index_to_filename = lambda index: f"shard-{index:05d}.parquet"
base_dir = get_base_dir()
DATA_DIR = os.path.join(base_dir, "base_data")
os.makedirs(DATA_DIR, exist_ok=True)

# -----------------------------------------------------------------------------
# These functions are useful utilities to other modules, can/should be imported


def list_parquet_files(data_dir: Optional[str] = None) -> List[str]:
    """
    List all parquet files in the given directory.
    """
    data_dir = DATA_DIR if data_dir is None else data_dir
    parquet_files = sorted(
        [
            os.path.join(data_dir, f)
            for f in os.listdir(data_dir)
            if f.endswith(".parquet") and not f.endswith(".tmp")
        ]
    )
    parquet_paths = [os.path.join(DATA_DIR, f) for f in parquet_files]
    return parquet_files


def parquets_iter_batched(split: str, start: int = 0, step: int = 1) -> Iterator[str]:
    """
    Iterate through the dataset, in batches of underlying row_groups for efficiency
    split: "train" or "val". last parquet file will be used for validation.
    start: start index of the first row_group to yield
    step: number of row_groups to skip between each yield
    """
    assert split in ["train", "val"], "split must be either 'train' or 'val'"
    parquet_paths = list_parquet_files()
    parquet_paths = parquet_paths[:-1] if split == "train" else parquet_paths[-1:]
    for filepath in parquet_paths:
        pf = pq.ParquetFile(filepath)
        for rg_idx in range(start, pf.num_row_groups, step):
        yield path
