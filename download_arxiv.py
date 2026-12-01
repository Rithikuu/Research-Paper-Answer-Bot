
import time
import urllib.request
from pathlib import Path
from urllib.error import URLError, HTTPError

import arxiv

PAPERS_DIR = Path(__file__).parent / "data" / "papers"
PAPERS_DIR.mkdir(parents=True, exist_ok=True)

QUERIES = [
    'Retrieval-Augmented Generation',
    'large language models information retrieval',
    'text embeddings semantic search',
    'vector databases retrieval systems',
]

MAX_PAPERS = 25


def download_pdf(url, filepath):
    request = urllib.request.Request(
        url,
        headers={"User-Agent": "ResearchPaperAnswerBot/1.0"}
    )

    with urllib.request.urlopen(request, timeout=60) as response:
        content = response.read()

    if not content.startswith(b"%PDF"):
        raise ValueError("The downloaded file is not a valid PDF.")

    filepath.write_bytes(content)


def main():
    client = arxiv.Client(
        page_size=25,
        delay_seconds=3,
        num_retries=3,
    )

    seen_ids = set()
    successful = 0

    for query in QUERIES:
        if successful >= MAX_PAPERS:
            break

        print(f"\nSearching arXiv for: {query}")

        search = arxiv.Search(
            query=f'all:"{query}"',
            max_results=MAX_PAPERS,
            sort_by=arxiv.SortCriterion.Relevance,
        )

        try:
            for paper in client.results(search):
                if successful >= MAX_PAPERS:
                    break

                paper_id = paper.get_short_id().replace("/", "_")

                if paper_id in seen_ids:
                    continue
                seen_ids.add(paper_id)

                filepath = PAPERS_DIR / f"{paper_id}.pdf"

                if filepath.exists() and filepath.stat().st_size > 0:
                    print(f"Already downloaded: {filepath.name}")
                    successful += 1
                    continue

                print(f"\nDownloading: {paper.title}")

                try:
                    download_pdf(paper.pdf_url, filepath)
                    successful += 1
                    print(f"Saved: {filepath.name}")
                    time.sleep(2)

                except (HTTPError, URLError, TimeoutError, ValueError) as error:
                    print(f"Failed: {paper_id} — {error}")

                except Exception as error:
                    print(f"Unexpected error for {paper_id}: {error}")

        except Exception as error:
            print(f"Search error: {error}")

    total = len(list(PAPERS_DIR.glob("*.pdf")))

    print("\n========== DOWNLOAD SUMMARY ==========")
    print(f"Successfully downloaded in this run: {successful}")
    print(f"Total PDF files in folder: {total}")
    print(f"Folder: {PAPERS_DIR}")


if __name__ == "__main__":
    main()
