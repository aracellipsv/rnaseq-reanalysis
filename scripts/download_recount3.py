"""Download gene-level data for one recount3 study into data/raw/."""

from pathlib import Path

import requests

BASE = "https://recount-opendata.s3.amazonaws.com/recount3/release/human/data_sources/sra"
STUDY = "SRP029880"
OUT = Path("data/raw")

def build_urls(study: str) -> list[str]:
    """Return the URLs of the counts, sample metadata and QC files."""
    suffix = study[-2:]
    return [
        f"{BASE}/gene_sums/{suffix}/{study}/sra.gene_sums.{study}.G026.gz",
        f"{BASE}/metadata/{suffix}/{study}/sra.sra.{study}.MD.gz",
        f"{BASE}/metadata/{suffix}/{study}/sra.recount_qc.{study}.MD.gz",
    ]

def download(url: str, folder: Path) -> Path:
    """Download one file and return the path where it was saved."""
    path = folder/url.split("/")[-1]
    response = requests.get(url, timeout=120)
    response.raise_for_status()
    path.write_bytes(response.content)
    return path

def main() -> None:
    """Download the files for one study."""
    OUT.mkdir(parents=True, exist_ok=True)
    urls = build_urls(STUDY)
    for url in urls:
        path = download(url, OUT)
        print(f"Downloaded {path}.")

if __name__ == "__main__":
    main()

