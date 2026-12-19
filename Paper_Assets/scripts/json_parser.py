import json
import re
from typing import Any

class JSONPreprocessor:
    """
    JSON Preprocessor for AI Requirements Engineering System.
    Handles payloads from Jira, Slack, Email, and generic JSON APIs.
    """

    def __init__(self):
        # Target fields known to contain requirement-like text
        self.target_keys = {"summary", "title", "description", "body", "text", "message", "comments"}
        
        # Regex for cleaning noise
        self.jira_block_pattern = re.compile(r'\{(?:code|noformat)(?::[^}]*)?\}.*?\{(?:code|noformat)\}', re.DOTALL | re.IGNORECASE)
        self.jira_tag_pattern = re.compile(r'\{(?:code|noformat|quote|panel)(?::[^}]*)?\}|\{\{|\}\}', re.IGNORECASE)
        self.jira_heading_pattern = re.compile(r'(?:^|\s)h[1-6]\.\s*', re.IGNORECASE)
        self.jira_link_pattern = re.compile(r'\[([^\]|]+)\|([^\]]*)\]')
        self.jira_bare_link_pattern = re.compile(r'\[\s*https?://[^\]\s]+\s*\]')
        self.url_pattern = re.compile(r'https?://\S+')
        self.email_pattern = re.compile(r'\S+@\S+\.\S+')
        self.slack_mention_pattern = re.compile(r'<@[A-Z0-9]+>')
        self.dangling_brackets_pattern = re.compile(r'\(\s*\[\s*\)?|\[\s*(?=\s|$)|\{\s*\}')
        self.markdown_pattern = re.compile(r'[*_~`]')

        # Automated GitBox / GitHub PR notification & boilerplate line filters
        self.bot_line_patterns = [
            re.compile(r'^.*This is an automated message from the Apache Git Service\.?\s*$', re.IGNORECASE),
            re.compile(r'^.*For queries about this service,\s*please contact Infrastructure\b.*$', re.IGNORECASE),
            re.compile(r'^.*To unsubscribe,\s*e-mail:.*$', re.IGNORECASE),
            re.compile(r'^.*To respond to the message,\s*please log on to GitHub\b.*$', re.IGNORECASE),
            re.compile(r'^\s*\S+\s+(?:opened a new|closed|merged)\s+(?:pull request|PR)\b.*$', re.IGNORECASE),
            re.compile(r'^\s*Merge pull request\s+#\d+\s+from\s+\S+.*$', re.IGNORECASE),
            re.compile(r'^\s*Commit\s+[0-9a-f]{7,40}\s+in\s+\S+(?:\'s)?\s+branch\b.*$', re.IGNORECASE),
            re.compile(r'^.*\(cherry picked from commit\s+[0-9a-f]{7,40}\).*$', re.IGNORECASE),
            re.compile(r'^\s*(?:#{4,}.*|@@\s*[-+]\d+.*|[-=]{5,})\s*$'),
        ]
        # Strip automated PR comment prefixes while retaining the human review comment body
        self.pr_review_prefix_pattern = re.compile(
            r'\S+\s+commented on (?:code in )?(?:pull request|PR)\s*#\d+[^:\n]*:\s*'
            r'(?:URL:\s*)?(?:.*?\bReview Comment:\s*)?',
            re.IGNORECASE | re.DOTALL,
        )
        
        # We explicitly preserve urgency words and time constraints.
        # This is handled by replacing multiple whitespaces/newlines but ensuring
        # the text remains structurally intact so the downstream NER isn't broken.
        self.whitespace_pattern = re.compile(r'\s+')

    def _clean_text(self, text: str) -> str:
        """
        Normalize text: remove noise (URLs, emails, markdown, tags) while
        preserving critical semantic structure for the NLP pipeline.
        """
        if not text or not isinstance(text, str):
            return ""

        # Strip Jira code/noformat blocks, headings, and markup links before URLs/markdown
        text = self.jira_block_pattern.sub(' ', text)
        text = self.jira_tag_pattern.sub(' ', text)
        text = self.jira_heading_pattern.sub(' ', text)
        text = self.jira_link_pattern.sub(r'\1', text)
        text = self.jira_bare_link_pattern.sub(' ', text)
        text = self.url_pattern.sub('', text)
        text = self.email_pattern.sub('', text)
        text = self.slack_mention_pattern.sub('', text)

        # Strip PR review wrapper header while keeping human review comment text
        text = self.pr_review_prefix_pattern.sub(' ', text)

        # Filter automated GitBox / PR / commit bot lines & trailing footers before flattening
        filtered_lines = []
        for raw_line in text.splitlines():
            line = re.sub(
                r'(?:To unsubscribe,\s*e-mail:|For queries about this service,\s*please contact Infrastructure|'
                r'To respond to the message,\s*please log on to GitHub|'
                r'This is an automated message from the Apache Git Service).*$',
                '',
                raw_line,
                flags=re.IGNORECASE,
            ).strip()
            if not line:
                continue
            if any(pat.match(line) for pat in self.bot_line_patterns):
                continue
            filtered_lines.append(line)
        text = ' '.join(filtered_lines)

        text = self.dangling_brackets_pattern.sub(' ', text)
        text = self.markdown_pattern.sub('', text)

        # Normalize spacing
        text = self.whitespace_pattern.sub(' ', text)

        return text.strip()

    def _extract_text_fields(self, data: Any) -> list[str]:
        """
        Recursively extract target text fields from an arbitrary JSON structure.
        """
        extracted = []

        if isinstance(data, dict):
            for key, value in data.items():
                if key.lower() in self.target_keys:
                    if isinstance(value, str):
                        extracted.append(value)
                    elif isinstance(value, list) and all(isinstance(v, str) for v in value):
                        extracted.extend(value)
                else:
                    # Recurse into nested dicts/lists
                    extracted.extend(self._extract_text_fields(value))

        elif isinstance(data, list):
            for item in data:
                extracted.extend(self._extract_text_fields(item))

        return extracted

    def parse_to_text(self, json_input: str | dict | list) -> str:
        """
        Main entry point. Parse JSON (string or object) and return clean, flat text.
        """
        try:
            # Handle stringified JSON
            if isinstance(json_input, str):
                data = json.loads(json_input)
            else:
                data = json_input
                
            raw_texts = self._extract_text_fields(data)
            
            # Clean and append punctuation to ensure sentence segmentation works
            clean_texts = []
            for t in raw_texts:
                cleaned = self._clean_text(t)
                if cleaned:
                    if not cleaned.endswith(('.', '!', '?')):
                        cleaned += '.'
                    clean_texts.append(cleaned)
                    
            return " ".join(clean_texts)
            
        except json.JSONDecodeError as e:
            print(f"[JSONPreprocessor] Error parsing JSON string: {e}")
            return ""
        except Exception as e:
            print(f"[JSONPreprocessor] Unexpected error during extraction: {e}")
            return ""
