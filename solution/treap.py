import random

class TreapNode:
    __slots__ = 'value', 'unique_id', 'priority', 'subtree_size', 'subtree_sum', 'left', 'right'
    
    def __init__(self, value, unique_id):
        self.value = value
        self.unique_id = unique_id
        self.priority = random.random()
        self.subtree_size = 1
        self.subtree_sum = value
        self.left = None
        self.right = None

def update_node_stats(node):
    """
    Recalculates the size and sum of a node based on its children.
    Should be called whenever a node's children change.
    """
    if not node:
        return

    current_sum = node.value
    current_size = 1
    
    if node.left:
        current_sum += node.left.subtree_sum
        current_size += node.left.subtree_size
    
    if node.right:
        current_sum += node.right.subtree_sum
        current_size += node.right.subtree_size
        
    node.subtree_sum = current_sum
    node.subtree_size = current_size

def split(root, value, unique_id):
    """
    Splits the treap into two subtrees based on the key (value, unique_id).
    """
    if not root:
        return None, None
    
    is_less_or_equal = (root.value < value) or (root.value == value and root.unique_id <= unique_id)
    
    if is_less_or_equal:
        right_part_of_left, remainder_right = split(root.right, value, unique_id)
        
        root.right = right_part_of_left
        update_node_stats(root)
        return root, remainder_right
    else:
        remainder_left, left_part_of_right = split(root.left, value, unique_id)
        
        root.left = left_part_of_right
        update_node_stats(root)
        return remainder_left, root

def merge(left_tree, right_tree):
    """
    Merges two treaps into one.
    """
    if not left_tree:
        return right_tree
    if not right_tree:
        return left_tree
    if left_tree.priority > right_tree.priority:
        left_tree.right = merge(left_tree.right, right_tree)
        update_node_stats(left_tree)
        return left_tree
    else:
        right_tree.left = merge(left_tree, right_tree.left)
        update_node_stats(right_tree)
        return right_tree

def insert(root, value, unique_id):
    """
    Inserts a new value into the treap.
    """
    smaller_part, larger_part = split(root, value, unique_id - 1)
    new_node = TreapNode(value, unique_id)
    temp_tree = merge(smaller_part, new_node)
    return merge(temp_tree, larger_part)

def remove(root, value, unique_id):
    """
    Removes a specific node (identified by value and unique_id) from the treap.
    """
    upto_target, larger_part = split(root, value, unique_id)
    smaller_part, target_node = split(upto_target, value, unique_id - 1)
    return merge(smaller_part, larger_part)

def query_trimmed_sum(root, ignore_smallest_count, ignore_largest_count):
    """
    Calculates the sum of values in the treap, ignoring the k smallest 
    and l largest values.
    """
    if not root:
        return 0.0
    total_count = root.subtree_size
    start_index = ignore_smallest_count
    end_index = total_count - ignore_largest_count - 1
    
    if start_index > end_index:
        return 0.0
        
    return _query_range_sum(root, start_index, end_index)

def _query_range_sum(node, target_start, target_end):
    """
    Internal helper to sum values within a specific rank range [target_start, target_end].
    Ranks are relative to the current subtree (0-indexed).
    """
    if not node or target_start > target_end:
        return 0.0
    if target_start <= 0 and target_end >= node.subtree_size - 1:
        return node.subtree_sum
    current_sum = 0.0
    left_size = node.left.subtree_size if node.left else 0
    current_node_rank = left_size
    
    if target_start < left_size:
        current_sum += _query_range_sum(node.left, target_start, min(target_end, left_size - 1))
    if target_start <= current_node_rank <= target_end:
        current_sum += node.value
    if target_end > current_node_rank:
        new_start = target_start - (left_size + 1)
        new_end = target_end - (left_size + 1)
        current_sum += _query_range_sum(node.right, new_start, new_end)
    return current_sum
