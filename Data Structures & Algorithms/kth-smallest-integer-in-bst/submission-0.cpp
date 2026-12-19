/**
 * Definition for a binary tree node.
 * struct TreeNode {
 *     int val;
 *     TreeNode *left;
 *     TreeNode *right;
 *     TreeNode() : val(0), left(nullptr), right(nullptr) {}
 *     TreeNode(int x) : val(x), left(nullptr), right(nullptr) {}
 *     TreeNode(int x, TreeNode *left, TreeNode *right) : val(x), left(left), right(right) {}
 * };
 */

class Solution {
public:
    int dfs(TreeNode* root, int& count, int k)
    {
        if(!root) return -1;
        int val=dfs(root->left, count, k);
        if(val!=-1) return val;
        count++;
        if(count==k) return root->val;
        val=dfs(root->right, count, k);
        return val;
    }
    int kthSmallest(TreeNode* root, int k) {
        int count=0;
        return dfs(root, count, k);
    }
};
