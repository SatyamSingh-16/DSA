/**
 * Definition for a binary tree node.
 * public class TreeNode {
 *     int val;
 *     TreeNode left;
 *     TreeNode right;
 *     TreeNode() {}
 *     TreeNode(int val) { this.val = val; }
 *     TreeNode(int val, TreeNode left, TreeNode right) {
 *         this.val = val;
 *         this.left = left;
 *         this.right = right;
 *     }
 * }
 */
public class Solution {
    int count = 0;
    int answer = -1;
    public int kthSmallest(TreeNode A, int B) {
        inorder(A, B);
        return answer;
    }
    public void inorder(TreeNode root, int k) {
        if (root == null || count >= k) {
            return;
        }
        inorder(root.left, k);
        count++;
        if (count == k) {
            answer = root.val;
            return;
        }
        inorder(root.right, k);
    }
}