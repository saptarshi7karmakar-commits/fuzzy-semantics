"""
Taxonomy service for hierarchical traversal, path calculation, and validation.
"""

from typing import List, Optional, Dict, Set, Tuple
from .models import TaxonomyNode, TaxonomyTree


class TaxonomyService:
    """Manages one or more taxonomies with deterministic graph traversal and indexing."""

    def __init__(self):
        self._trees: Dict[str, TaxonomyTree] = {}
        # Global node index across all trees: node_id -> (tree_id, TaxonomyNode)
        self._nodes: Dict[str, Tuple[str, TaxonomyNode]] = {}
        # Name index: normalized_name -> node_id
        self._name_index: Dict[str, str] = {}

    def register_tree(self, tree: TaxonomyTree) -> None:
        self._trees[tree.id] = tree
        for node in tree.nodes.values():
            self._nodes[node.id] = (tree.id, node)
            norm_name = node.name.strip().lower()
            norm_label = node.label.strip().lower()
            self._name_index[norm_name] = node.id
            self._name_index[norm_label] = node.id

    def get_node(self, node_id: str) -> Optional[TaxonomyNode]:
        entry = self._nodes.get(node_id)
        return entry[1] if entry else None

    def find_node_by_name(self, name: str) -> Optional[TaxonomyNode]:
        norm = name.strip().lower()
        node_id = self._name_index.get(norm)
        if node_id:
            return self.get_node(node_id)
        return None

    def get_ancestors(self, node_id: str) -> List[TaxonomyNode]:
        """Returns ordered list of ancestors from immediate parent up to the root."""
        ancestors: List[TaxonomyNode] = []
        curr = self.get_node(node_id)
        visited: Set[str] = set()

        while curr and curr.parent_id and curr.parent_id not in visited:
            visited.add(curr.id)
            parent = self.get_node(curr.parent_id)
            if parent:
                ancestors.append(parent)
                curr = parent
            else:
                break
        return ancestors

    def get_descendants(self, node_id: str) -> List[TaxonomyNode]:
        """Returns all descendants below this node (breadth-first, deterministic)."""
        descendants: List[TaxonomyNode] = []
        queue = [node_id]
        visited: Set[str] = {node_id}

        while queue:
            curr_id = queue.pop(0)
            node = self.get_node(curr_id)
            if not node:
                continue
            for child_id in sorted(node.children_ids):
                if child_id not in visited:
                    visited.add(child_id)
                    child = self.get_node(child_id)
                    if child:
                        descendants.append(child)
                        queue.append(child_id)
        return descendants

    def get_path_string(self, node_id: str, separator: str = " > ") -> str:
        """Returns hierarchical path string, e.g., 'Root > Category > Subcategory'."""
        node = self.get_node(node_id)
        if not node:
            return ""
        ancestors = self.get_ancestors(node_id)
        path_nodes = list(reversed(ancestors)) + [node]
        return separator.join(n.label for n in path_nodes)

    def validate_acyclic(self, tree_id: str) -> bool:
        """Verifies that the taxonomy tree has no cycles."""
        tree = self._trees.get(tree_id)
        if not tree:
            return True

        for node_id in tree.nodes:
            visited = set()
            curr = tree.nodes.get(node_id)
            while curr:
                if curr.id in visited:
                    return False
                visited.add(curr.id)
                curr = tree.nodes.get(curr.parent_id) if curr.parent_id else None
        return True

    def export_all(self) -> Dict[str, Dict]:
        return {tree_id: tree.model_dump() for tree_id, tree in self._trees.items()}
