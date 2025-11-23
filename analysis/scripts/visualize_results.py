import matplotlib.pyplot as plt
import os
import re

def read_wordcount(filepath):
    words = []
    counts = []
    try:
        with open(filepath, 'r', encoding='utf-8') as f:
            for line in f:
                clean_line = line.strip().replace('(', '').replace(')', '').replace(',', ' ')
                parts = clean_line.split()
                if len(parts) >= 2:
                    # Handle cases where the word might be empty or weirdly formatted
                    word = parts[0]
                    try:
                        count = int(parts[1])
                        words.append(word)
                        counts.append(count)
                    except ValueError:
                        continue
    except FileNotFoundError:
        print(f"File not found: {filepath}")
        return [], []
    return words, counts

def plot_top_n(words, counts, title, output_file, n=20):
    if not words:
        print(f"No data for {title}")
        return

    # Sort just in case, though Pig output is usually sorted by key, not value
    # We need to zip, sort by count (descending), and unzip
    data = list(zip(words, counts))
    data.sort(key=lambda x: x[1], reverse=True)
    
    top_data = data[:n]
    top_words = [x[0] for x in top_data]
    top_counts = [x[1] for x in top_data]

    plt.figure(figsize=(12, 8))
    plt.bar(top_words, top_counts, color='skyblue')
    plt.xlabel('Palabras')
    plt.ylabel('Frecuencia')
    plt.title(f'Top {n} Palabras - {title}')
    plt.xticks(rotation=45, ha='right')
    plt.tight_layout()
    
    # Create output directory if it doesn't exist
    os.makedirs(os.path.dirname(output_file), exist_ok=True)
    plt.savefig(output_file)
    print(f"Saved chart to {output_file}")
    plt.close()

def main():
    base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    human_file = os.path.join(base_dir, 'output', 'human_wordcount.txt')
    llm_file = os.path.join(base_dir, 'output', 'llm_wordcount.txt')
    output_dir = os.path.join(base_dir, 'plots')

    # Process Human Data
    print("Processing Human Data...")
    h_words, h_counts = read_wordcount(human_file)
    plot_top_n(h_words, h_counts, "Respuestas Humanas (Yahoo!)", os.path.join(output_dir, 'human_top_words.png'))

    # Process LLM Data
    print("Processing LLM Data...")
    l_words, l_counts = read_wordcount(llm_file)
    plot_top_n(l_words, l_counts, "Respuestas LLM (IA)", os.path.join(output_dir, 'llm_top_words.png'))

if __name__ == "__main__":
    main()
