#!/usr/bin/env python3
"""
AI Engine for NoteMind - Provides intelligent features
Zero-dependency core with optional AI enhancements
"""

import re
import json
import hashlib
from typing import List, Dict, Any, Optional, Tuple
from pathlib import Path


class AIEngine:
    """AI-powered features for note management"""
    
    # Common keywords for tag extraction
    TAG_KEYWORDS = {
        "tech": ["python", "javascript", "code", "programming", "api", "database", "server", "cloud", "docker", "kubernetes"],
        "work": ["meeting", "project", "deadline", "task", "report", "client", "team"],
        "learning": ["book", "course", "tutorial", "study", "research", "paper", "learn"],
        "ideas": ["idea", "concept", "brainstorm", "innovation", "creative", "design"],
        "personal": ["journal", "diary", "thought", "reflection", "goal", "plan"],
        "finance": ["budget", "expense", "income", "investment", "money", "cost"],
        "health": ["exercise", "workout", "diet", "medical", "health", "fitness"],
        "travel": ["trip", "vacation", "hotel", "flight", "destination", "travel"],
    }
    
    def __init__(self, config):
        self.config = config
        self.embedding_cache = {}
        self._load_cache()
    
    def _load_cache(self):
        """Load embedding cache"""
        cache_path = Path.home() / ".notemind" / "embedding_cache.json"
        if cache_path.exists():
            try:
                with open(cache_path, "r", encoding="utf-8") as f:
                    self.embedding_cache = json.load(f)
            except:
                self.embedding_cache = {}
    
    def _save_cache(self):
        """Save embedding cache"""
        cache_path = Path.home() / ".notemind" / "embedding_cache.json"
        cache_path.parent.mkdir(parents=True, exist_ok=True)
        try:
            with open(cache_path, "w", encoding="utf-8") as f:
                json.dump(self.embedding_cache, f)
        except:
            pass
    
    def suggest_tags(self, content: str, max_tags: int = 5) -> List[str]:
        """Suggest tags based on content analysis"""
        content_lower = content.lower()
        tag_scores = {}
        
        # Score tags based on keyword matches
        for tag, keywords in self.TAG_KEYWORDS.items():
            score = 0
            for keyword in keywords:
                count = content_lower.count(keyword)
                score += count
            if score > 0:
                tag_scores[tag] = score
        
        # Extract potential tags from hashtags
        hashtags = re.findall(r'#(\w+)', content)
        for tag in hashtags:
            tag = tag.lower()
            tag_scores[tag] = tag_scores.get(tag, 0) + 2
        
        # Sort by score and return top tags
        sorted_tags = sorted(tag_scores.items(), key=lambda x: x[1], reverse=True)
        return [tag for tag, _ in sorted_tags[:max_tags]]
    
    def generate_summary(self, content: str, max_length: int = 200) -> str:
        """Generate a summary of the content"""
        # Remove markdown formatting
        text = re.sub(r'[#*_`\[\]()]', ' ', content)
        text = re.sub(r'\s+', ' ', text).strip()
        
        # Extract first few sentences
        sentences = re.split(r'[.!?]+', text)
        summary = ""
        
        for sentence in sentences:
            sentence = sentence.strip()
            if len(sentence) > 10:  # Skip very short fragments
                if len(summary) + len(sentence) <= max_length:
                    summary += sentence + ". "
                else:
                    break
        
        return summary.strip() or text[:max_length] + "..."
    
    def extract_keywords(self, content: str, max_keywords: int = 10) -> List[str]:
        """Extract important keywords from content"""
        # Simple TF-like keyword extraction
        words = re.findall(r'\b[a-zA-Z]{4,}\b', content.lower())
        
        # Common stop words
        stop_words = {
            "this", "that", "with", "from", "they", "have", "will", "what",
            "when", "where", "which", "while", "about", "been", "being",
            "have", "has", "had", "does", "did", "doing", "would", "could",
            "should", "may", "might", "must", "shall", "can", "need"
        }
        
        # Count word frequencies
        word_counts = {}
        for word in words:
            if word not in stop_words and not word.isdigit():
                word_counts[word] = word_counts.get(word, 0) + 1
        
        # Return top keywords
        sorted_words = sorted(word_counts.items(), key=lambda x: x[1], reverse=True)
        return [word for word, _ in sorted_words[:max_keywords]]
    
    def calculate_similarity(self, text1: str, text2: str) -> float:
        """Calculate similarity between two texts (simple Jaccard)"""
        words1 = set(re.findall(r'\b\w+\b', text1.lower()))
        words2 = set(re.findall(r'\b\w+\b', text2.lower()))
        
        if not words1 or not words2:
            return 0.0
        
        intersection = words1 & words2
        union = words1 | words2
        
        return len(intersection) / len(union)
    
    def find_related_content(self, content: str, candidates: List[Tuple[int, str]], top_k: int = 5) -> List[Tuple[int, float]]:
        """Find related content from candidates"""
        similarities = []
        
        for candidate_id, candidate_content in candidates:
            similarity = self.calculate_similarity(content, candidate_content)
            if similarity > 0.1:  # Threshold
                similarities.append((candidate_id, similarity))
        
        # Sort by similarity
        similarities.sort(key=lambda x: x[1], reverse=True)
        return similarities[:top_k]
    
    def generate_embedding(self, text: str) -> List[float]:
        """Generate simple embedding using word hashing (no ML dependencies)"""
        # Create a simple hash-based embedding
        text_hash = hashlib.md5(text[:1000].encode()).hexdigest()
        
        # Check cache
        if text_hash in self.embedding_cache:
            return self.embedding_cache[text_hash]
        
        # Generate simple embedding based on character n-grams
        embedding = []
        text_lower = text.lower()[:1000]
        
        # Character frequency features
        for i in range(32, 128, 4):  # ASCII range
            count = sum(1 for c in text_lower if ord(c) >= i and ord(c) < i + 4)
            embedding.append(count / max(len(text_lower), 1))
        
        # Word length distribution
        words = text_lower.split()
        for length in range(1, 11):
            count = sum(1 for w in words if len(w) == length)
            embedding.append(count / max(len(words), 1))
        
        # Keyword presence features
        keywords = ["code", "data", "api", "web", "app", "design", "test", "bug", "feature", "doc"]
        for keyword in keywords:
            embedding.append(1.0 if keyword in text_lower else 0.0)
        
        # Normalize
        norm = sum(x * x for x in embedding) ** 0.5
        if norm > 0:
            embedding = [x / norm for x in embedding]
        
        # Cache and return
        self.embedding_cache[text_hash] = embedding
        self._save_cache()
        return embedding
    
    def semantic_search(self, query: str, documents: List[Tuple[int, str]], top_k: int = 10) -> List[Tuple[int, float]]:
        """Perform semantic search using simple embeddings"""
        query_embedding = self.generate_embedding(query)
        
        results = []
        for doc_id, doc_content in documents:
            doc_embedding = self.generate_embedding(doc_content)
            
            # Cosine similarity
            similarity = sum(a * b for a, b in zip(query_embedding, doc_embedding))
            if similarity > 0.3:  # Threshold
                results.append((doc_id, similarity))
        
        # Sort by similarity
        results.sort(key=lambda x: x[1], reverse=True)
        return results[:top_k]
    
    def analyze_sentiment(self, content: str) -> Dict[str, Any]:
        """Simple sentiment analysis"""
        positive_words = ["good", "great", "excellent", "amazing", "love", "happy", "success", "win", "best", "awesome"]
        negative_words = ["bad", "terrible", "awful", "hate", "sad", "fail", "worst", "problem", "issue", "bug"]
        
        content_lower = content.lower()
        
        positive_count = sum(content_lower.count(w) for w in positive_words)
        negative_count = sum(content_lower.count(w) for w in negative_words)
        
        total = positive_count + negative_count
        if total == 0:
            return {"sentiment": "neutral", "score": 0.5}
        
        score = positive_count / total
        if score > 0.6:
            sentiment = "positive"
        elif score < 0.4:
            sentiment = "negative"
        else:
            sentiment = "neutral"
        
        return {"sentiment": sentiment, "score": score}
    
    def extract_tasks(self, content: str) -> List[Dict[str, Any]]:
        """Extract task items from content"""
        tasks = []
        
        # Match task patterns
        patterns = [
            r'(?:^|\n)\s*[-*]\s*\[([ xX])\]\s*(.+?)(?:\n|$)',  # Markdown checkboxes
            r'(?:^|\n)\s*(?:TODO|FIXME|BUG|HACK):?\s*(.+?)(?:\n|$)',  # TODO markers
            r'(?:^|\n)\s*[-*]\s*(?:task|action|todo):?\s*(.+?)(?:\n|$)',  # Task markers
        ]
        
        for pattern in patterns:
            matches = re.finditer(pattern, content, re.IGNORECASE)
            for match in matches:
                if len(match.groups()) == 2:
                    status = "completed" if match.group(1).lower() == "x" else "pending"
                    text = match.group(2).strip()
                else:
                    status = "pending"
                    text = match.group(1).strip()
                
                if text:
                    tasks.append({
                        "text": text,
                        "status": status,
                        "line": content[:match.start()].count("\n") + 1
                    })
        
        return tasks
    
    def suggest_links(self, note_content: str, note_id: int, all_notes: List[Tuple[int, str, str]]) -> List[Tuple[int, float]]:
        """Suggest potential links to other notes"""
        suggestions = []
        
        # Extract potential link targets (titles and headers)
        note_words = set(re.findall(r'\b\w{4,}\b', note_content.lower()))
        
        for other_id, other_title, other_content in all_notes:
            if other_id == note_id:
                continue
            
            score = 0.0
            
            # Title match
            title_words = set(re.findall(r'\b\w+\b', other_title.lower()))
            if title_words & note_words:
                score += len(title_words & note_words) / len(title_words) * 0.5
            
            # Content similarity
            content_score = self.calculate_similarity(note_content, other_content)
            score += content_score * 0.5
            
            if score > 0.2:
                suggestions.append((other_id, score))
        
        suggestions.sort(key=lambda x: x[1], reverse=True)
        return suggestions[:5]
