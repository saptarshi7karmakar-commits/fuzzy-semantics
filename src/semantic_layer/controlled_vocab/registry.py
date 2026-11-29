"""
Controlled Vocabulary Registry providing deterministic normalization, lookup, and synonym resolution.
"""

import re
from typing import Dict, List, Optional, Tuple
from .models import VocabularyTerm, ControlledVocabulary, TermStatus


def normalize_text_token(text: str) -> str:
    """Deterministic token normalization: lowercase, strip, collapse whitespace & punctuation."""
    text = text.strip().lower()
    text = re.sub(r"[\s\-_]+", "_", text)
    return text


class VocabularyRegistry:
    """Central deterministic registry for controlled vocabularies."""

    def __init__(self):
        self._vocabularies: Dict[str, ControlledVocabulary] = {}
        # Lookup table: (domain, normalized_token) -> VocabularyTerm
        self._lookup_index: Dict[Tuple[str, str], VocabularyTerm] = {}
        # Global lookup table across all domains: normalized_token -> List[VocabularyTerm]
        self._global_index: Dict[str, List[VocabularyTerm]] = {}

    def register_vocabulary(self, vocab: ControlledVocabulary) -> None:
        self._vocabularies[vocab.domain] = vocab
        for term in vocab.terms.values():
            self._index_term(term)

    def register_term(self, term: VocabularyTerm) -> None:
        if term.domain not in self._vocabularies:
            self._vocabularies[term.domain] = ControlledVocabulary(
                domain=term.domain,
                description=f"Vocabulary for domain {term.domain}"
            )
        self._vocabularies[term.domain].add_term(term)
        self._index_term(term)

    def _index_term(self, term: VocabularyTerm) -> None:
        keys_to_index = {
            normalize_text_token(term.canonical_name),
            normalize_text_token(term.preferred_label)
        }
        for syn in term.synonyms:
            keys_to_index.add(normalize_text_token(syn))

        for key in keys_to_index:
            if not key:
                continue
            self._lookup_index[(term.domain, key)] = term
            if key not in self._global_index:
                self._global_index[key] = []
            if term not in self._global_index[key]:
                self._global_index[key].append(term)

    def resolve(self, text: str, domain: Optional[str] = None) -> Optional[VocabularyTerm]:
        """
        Deterministically resolve an input token to its canonical VocabularyTerm.
        If domain is specified, checks that domain first.
        """
        norm_key = normalize_text_token(text)
        if not norm_key:
            return None

        if domain:
            term = self._lookup_index.get((domain, norm_key))
            if term:
                return term

        # Fallback to global index
        candidates = self._global_index.get(norm_key, [])
        if candidates:
            # Deterministic selection: pick first active term, or first candidate alphabetically by id
            active_candidates = [c for c in candidates if c.status == TermStatus.ACTIVE]
            target_list = active_candidates if active_candidates else candidates
            return sorted(target_list, key=lambda t: t.id)[0]

        return None

    def canonicalize(self, text: str, domain: Optional[str] = None) -> str:
        """Returns the canonical name if resolved, else normalized text."""
        resolved = self.resolve(text, domain=domain)
        if resolved:
            return resolved.canonical_name
        return normalize_text_token(text)

    def get_terms_for_domain(self, domain: str) -> List[VocabularyTerm]:
        vocab = self._vocabularies.get(domain)
        if not vocab:
            return []
        return sorted(list(vocab.terms.values()), key=lambda t: t.canonical_name)

    def export_all(self) -> Dict[str, Dict]:
        return {domain: vocab.model_dump() for domain, vocab in self._vocabularies.items()}
