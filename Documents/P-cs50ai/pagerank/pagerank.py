import os
import random
import re
import sys

DAMPING = 0.85
SAMPLES = 10000


def main():
    if len(sys.argv) != 2:
        sys.exit("Usage: python pagerank.py corpus")
    corpus = crawl(sys.argv[1])
    ranks = sample_pagerank(corpus, DAMPING, SAMPLES)
    print(f"PageRank Results from Sampling (n = {SAMPLES})")
    for page in sorted(ranks):
        print(f"  {page}: {ranks[page]:.4f}")
    ranks = iterate_pagerank(corpus, DAMPING)
    print(f"PageRank Results from Iteration")
    for page in sorted(ranks):
        print(f"  {page}: {ranks[page]:.4f}")


def crawl(directory): #keys are pages and values are the pages that it links to, done in {"number.html"} format
    """
    Parse a directory of HTML pages and check for links to other pages.
    Return a dictionary where each key is a page, and values are
    a list of all other pages in the corpus that are linked to by the page.
    """
    pages = dict()

    # Extract all links from HTML files
    for filename in os.listdir(directory):
        if not filename.endswith(".html"):
            continue
        with open(os.path.join(directory, filename)) as f:
            contents = f.read()
            links = re.findall(r"<a\s+(?:[^>]*?)href=\"([^\"]*)\"", contents)
            pages[filename] = set(links) - {filename}

    # Only include links to other pages in the corpus
    for filename in pages:
        pages[filename] = set(
            link for link in pages[filename]
            if link in pages
        )

    return pages #keys are pages and values are the pages that it links to, done in {"number.html"} format


def transition_model(corpus, page, damping_factor): #corpus: dict. mapping pages to pages, page is current page
    """
    Return a probability distribution over which page to visit next,
    given a current page.

    With probability `damping_factor`, choose a link at random
    linked to by `page`. With probability `1 - damping_factor`, choose
    a link at random chosen from all pages in the corpus.
    """
    #returns dict

    d = damping_factor
    probs_dict = {}

    possible_nodes = corpus[page]

    if not possible_nodes:
        possible_nodes = corpus.keys()

    for node in corpus:
        node_prob = (1-d)/len(corpus)

        if node in possible_nodes:
            node_prob += d/len(possible_nodes)

        probs_dict[node] = node_prob

    return probs_dict   



def sample_pagerank(corpus, damping_factor, n):
    """
    Return PageRank values for each page by sampling `n` pages
    according to transition model, starting with a page at random.

    Return a dictionary where keys are page names, and values are
    their estimated PageRank value (a value between 0 and 1). All
    PageRank values should sum to 1.
    """
    results = {}
    pages = corpus.keys()
    for page in pages:
        results[page]=0

    page = random.choice(list(corpus.keys()))
    results[page]+=1
    probs_dict = transition_model(corpus, page, damping_factor)
    for i in range(n-1): #since 1 rand page chosen before
        rand_page = random.choices(list(probs_dict.keys()), weights = list(probs_dict.values()))[0]
        probs_dict = transition_model(corpus, rand_page, damping_factor)
        results[rand_page]+=1

    for page in results.keys():
        results[page] = results[page]/n

    return results
    



def iterate_pagerank(corpus, damping_factor):
    """
    Return PageRank values for each page by iteratively updating
    PageRank values until convergence.

    Return a dictionary where keys are page names, and values are
    their estimated PageRank value (a value between 0 and 1). All
    PageRank values should sum to 1.
    """


    pageranks = {}
    for page in corpus:
        pageranks[page] = 1 / len(corpus)

    while True:

        oldpageranks = pageranks.copy()

        for page in corpus:

            rank = (1 - damping_factor) / len(corpus)

            for possible_page in corpus:

                if not corpus[possible_page]:
                    rank += damping_factor * oldpageranks[possible_page] / len(corpus)

                elif page in corpus[possible_page]:
                    rank += damping_factor * oldpageranks[possible_page] / len(corpus[possible_page])

            pageranks[page] = rank

        converged = True

        for page in corpus:
            if abs(pageranks[page] - oldpageranks[page]) >= 0.001:
                converged = False
                break

        if converged:
            return pageranks

     

if __name__ == "__main__":
    main()
