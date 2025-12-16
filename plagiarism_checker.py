"""
Plagiarism Checker Using Data Structures & N-Grams
===================================================
Advanced plagiarism detection using phrase chunks (trigrams) instead of individual words.

Data Structures Used:
- Sets: Store unique 3-word phrases (O(1) lookup time)
- Hashing: Fast phrase comparison
- Set Operations: Intersection & Union

Algorithm: Jaccard Similarity on N-Grams (3-word phrases)
Similarity = (Common Phrases / Total Unique Phrases) × 100
"""

import string
import os

# Stop words - common words that don't indicate plagiarism
STOP_WORDS = {
    'i', 'me', 'my', 'myself', 'we', 'our', 'ours', 'ourselves', 'you', 'your', 
    'yours', 'yourself', 'yourselves', 'he', 'him', 'his', 'himself', 'she', 
    'her', 'hers', 'herself', 'it', 'its', 'itself', 'they', 'them', 'their', 
    'theirs', 'themselves', 'what', 'which', 'who', 'whom', 'this', 'that', 
    'these', 'those', 'am', 'is', 'are', 'was', 'were', 'be', 'been', 'being', 
    'have', 'has', 'had', 'having', 'do', 'does', 'did', 'doing', 'a', 'an', 
    'the', 'and', 'but', 'if', 'or', 'because', 'as', 'until', 'while', 'of', 
    'at', 'by', 'for', 'with', 'about', 'against', 'between', 'into', 'through', 
    'during', 'before', 'after', 'above', 'below', 'to', 'from', 'up', 'down', 
    'in', 'out', 'on', 'off', 'over', 'under', 'again', 'further', 'then', 
    'once', 'here', 'there', 'when', 'where', 'why', 'how', 'all', 'both', 
    'each', 'few', 'more', 'most', 'other', 'some', 'such', 'no', 'nor', 
    'not', 'only', 'own', 'same', 'so', 'than', 'too', 'very', 's', 't', 
    'can', 'will', 'just', 'don', 'should', 'now', 'also'
}


def read_file(filename):
    """Read text from file"""
    try:
        with open(filename, 'r', encoding='utf-8') as file:
            return file.read()
    except:
        print(f"❌ Error: Cannot read '{filename}'")
        return ""


def clean_text(text):
    """
    Clean text: lowercase + remove punctuation + split into words
    """
    # Lowercase
    text = text.lower()
    
    # Remove punctuation
    text = text.translate(str.maketrans('', '', string.punctuation))
    
    # Split into words
    words = text.split()
    
    return words


def create_ngrams(words, n=3):
    """
    Create n-grams (phrases of n consecutive words) from word list.
    Filters out phrases that contain only stop words.
    
    Example with n=3:
    ["programming", "helps", "students", "learn"] 
    → ["programming helps students", "helps students learn"]
    """
    ngrams = []
    
    for i in range(len(words) - n + 1):
        # Get n consecutive words
        phrase_words = words[i:i+n]
        
        # Check if phrase has at least one meaningful word (not all stop words)
        has_meaningful_word = any(word not in STOP_WORDS for word in phrase_words)
        
        if has_meaningful_word:
            # Join words into a phrase
            phrase = " ".join(phrase_words)
            ngrams.append(phrase)
    
    return ngrams


def calculate_similarity(ngrams1, ngrams2):
    """
    Calculate similarity using Jaccard Similarity on n-grams
    Formula: (Common Phrases / Total Unique Phrases) × 100
    """
    # Convert to sets (removes duplicates, enables fast comparison)
    set1 = set(ngrams1)
    set2 = set(ngrams2)
    
    # Find common phrases (intersection)
    common = set1 & set2
    
    # Find total unique phrases (union)
    total = set1 | set2
    
    # Calculate percentage
    if len(total) == 0:
        return 0.0
    
    similarity = (len(common) / len(total)) * 100
    
    return similarity


def get_plagiarism_level(similarity):
    """Return plagiarism level based on similarity score"""
    if similarity >= 50:
        return "🔴 HIGH PLAGIARISM"
    elif similarity >= 30:
        return "🟠 MODERATE PLAGIARISM"
    elif similarity >= 15:
        return "🟡 LOW PLAGIARISM"
    else:
        return "🟢 LIKELY ORIGINAL"


def compare_files(file1, file2):
    """Compare two files using n-grams and return similarity score and common phrases"""
    # Read files
    text1 = read_file(file1)
    text2 = read_file(file2)
    
    if not text1 or not text2:
        return 0.0, set()
    
    # Clean text
    words1 = clean_text(text1)
    words2 = clean_text(text2)
    
    # Create 3-word phrases (trigrams)
    ngrams1 = create_ngrams(words1, n=3)
    ngrams2 = create_ngrams(words2, n=3)
    
    # Calculate similarity
    similarity = calculate_similarity(ngrams1, ngrams2)
    
    # Get common phrases
    common_phrases = set(ngrams1) & set(ngrams2)
    
    return similarity, common_phrases


def main():
    """Main function"""
    print("\n" + "="*70)
    print("🔍 PLAGIARISM CHECKER - Advanced N-Gram Detection")
    print("="*70)
    print("   Using 3-word phrase matching for accurate detection")
    
    # Get list of files to check
    print("\n📁 Enter file names to check for plagiarism")
    print("   (Press Enter after each filename, type 'done' when finished)")
    
    files = []
    while True:
        filename = input(f"   File {len(files) + 1}: ").strip()
        
        if filename.lower() == 'done':
            break
        
        if not os.path.exists(filename):
            print(f"   ⚠️  File '{filename}' not found. Try again.")
            continue
        
        files.append(filename)
        print(f"   ✅ Added: {filename}")
        
        if len(files) >= 2:
            choice = input("   Add more files? (y/n): ").strip().lower()
            if choice != 'y':
                break
    
    # Need at least 2 files
    if len(files) < 2:
        print("\n❌ Error: Need at least 2 files to compare!")
        return
    
    print("\n" + "="*70)
    print("🔄 PROCESSING FILES...")
    print("="*70)
    
    # Compare all pairs of files
    results = []
    
    for i in range(len(files)):
        for j in range(i + 1, len(files)):
            file1 = files[i]
            file2 = files[j]
            
            print(f"\n📊 Comparing: {file1} vs {file2}")
            similarity, common_phrases = compare_files(file1, file2)
            
            results.append({
                'file1': file1,
                'file2': file2,
                'similarity': similarity,
                'common_phrases': common_phrases
            })
    
    # Display results
    print("\n" + "="*70)
    print("📈 PLAGIARISM CHECK RESULTS")
    print("="*70)
    
    for idx, result in enumerate(results, 1):
        file1 = result['file1']
        file2 = result['file2']
        similarity = result['similarity']
        common_phrases = result['common_phrases']
        level = get_plagiarism_level(similarity)
        
        print(f"\n{idx}. {file1} ←→ {file2}")
        print(f"   Similarity: {similarity:.2f}%")
        print(f"   Status: {level}")
        print(f"   Common Phrases ({len(common_phrases)}):")
        
        # Show first 10 common phrases
        if common_phrases:
            sample_phrases = sorted(list(common_phrases))[:10]
            for phrase in sample_phrases:
                print(f"      • \"{phrase}\"")
            if len(common_phrases) > 10:
                print(f"      ... and {len(common_phrases) - 10} more phrases")
        else:
            print("      None")
    
    # Summary
    print("\n" + "="*70)
    print("📋 SUMMARY")
    print("="*70)
    
    max_result = max(results, key=lambda x: x['similarity'])
    min_result = min(results, key=lambda x: x['similarity'])
    avg_similarity = sum(r['similarity'] for r in results) / len(results)
    
    print(f"✅ Total Comparisons: {len(results)}")
    print(f"📊 Average Similarity: {avg_similarity:.2f}%")
    print(f"🔺 Highest Similarity: {max_result['similarity']:.2f}% ({max_result['file1']} ←→ {max_result['file2']})")
    print(f"🔻 Lowest Similarity: {min_result['similarity']:.2f}% ({min_result['file1']} ←→ {min_result['file2']})")
    print("="*70)
    
    print("\n✅ Analysis Complete!\n")


if __name__ == "__main__":
    main()
