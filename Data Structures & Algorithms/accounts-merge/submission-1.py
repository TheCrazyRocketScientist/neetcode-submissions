class Solution:
    def accountsMerge(self, accounts: List[List[str]]) -> List[List[str]]:
        # 1. Initialize DSU where each account points to itself
        parent = list(range(len(accounts)))

        # Find with Path Compression (The 'Grand Boss' logic)
        def find(i):
            if parent[i] == i:
                return i
            parent[i] = find(parent[i]) # This flattens the tree
            return parent[i]

        # Union (The 'Merge' logic)
        def union(i, j):
            root_i, root_j = find(i), find(j)
            if root_i != root_j:
                parent[root_i] = root_j

        # 2. Map emails to account IDs to find connections
        email_to_acc = {}
        for i, acc in enumerate(accounts):
            for email in acc[1:]:
                if email in email_to_acc:
                    # Connection found! Union current account with previous one
                    union(i, email_to_acc[email])
                else:
                    email_to_acc[email] = i

        # 3. Group emails by their root parent
        # (This is where the actual merging happens)
        merged_groups = defaultdict(list)
        for email, acc_idx in email_to_acc.items():
            root = find(acc_idx)
            merged_groups[root].append(email)

        # 4. Format the final output
        result = []
        for root_idx, emails in merged_groups.items():
            name = accounts[root_idx][0]
            result.append([name] + sorted(emails))
            
        return result