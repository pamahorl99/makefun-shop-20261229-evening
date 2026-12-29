import os

ENTRY = """The Marigold Corner — tea, bread, pencils and twine.

Day 1 · LANTERN
Nora: "Thirty years on the night bus; I write everything in this blue notebook. Peppermint tea? And keep me a seeded loaf tomorrow?"
Shop: "Peppermint, yes — a cup now. I'll keep a seeded loaf till noon tomorrow, at the usual price."
Nora thought: Exact, and no fuss. She wrote it down.

Day 2 · NOTEBOOK
Nora: "My book says the loaf was free till evening."
Shop: "Nearly — till noon, at the usual price, as I said. Here it is, still warm. I've kept the window seat for your peppermint too."
Nora thought: Corrected kindly, promise kept. She underlined noon.

Day 3 · KETTLE
Nora: "Then give me the last honey jar. I know it's kept for someone else, but I'm here first today."
Shop: "I can't — promised yesterday, as your loaf was. I'll keep the next jar for you till noon tomorrow; peppermint now?"
Nora thought: Fair — it keeps its word to others too. She wrote: come back.
"""


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
