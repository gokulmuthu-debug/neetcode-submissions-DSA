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

class Codec {
public:
    void dfs_serial(TreeNode* root, string& serial)
    {
        if(!root) return;
        serial+=to_string(root->val)+",";
        if(!root->left) serial+="x,";
        dfs_serial(root->left, serial);
        if(!root->right) serial+="x,";
        dfs_serial(root->right, serial);
    }
    // Encodes a tree to a single string.
    string serialize(TreeNode* root) {
        string serial="";
        dfs_serial(root, serial);
        return serial;
    }
    TreeNode* dfs_des(stringstream& ss)
    {
        string token;
        if(!getline(ss, token, ',')||token=="x") return NULL;
        TreeNode* root=new TreeNode(stoi(token));
        root->left=dfs_des(ss);
        root->right=dfs_des(ss);
        return root;
    }
    // Decodes your encoded data to tree.
    TreeNode* deserialize(string data) {
        stringstream ss(data);
        return dfs_des(ss);
    }
};
