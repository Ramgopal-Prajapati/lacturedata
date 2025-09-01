
// binary tree functions 
// import java.util.*;

// class bt {
//     static class Node {
//         int data;
//         Node left;
//         Node right;

//         Node(int data) {
//             this.data = data;
//             this.left = null;
//             this.right = null;
//         }
//     }

//     public static class binaryTree {
//         static int ind = -1;

//         // Method to build the binary tree
//         public static Node buildTree(int nodes[]) {
//             ind++;
//             if (ind >= nodes.length || nodes[ind] == -1) {
//                 return null;
//             }
//             Node newnode = new Node(nodes[ind]);
//             newnode.left = buildTree(nodes);
//             newnode.right = buildTree(nodes);
//             return newnode;
//         }

//         // In-order Traversal
//         public static void inorder(Node root) {
//             if (root == null) {
//                 return;
//             }
//             inorder(root.left);
//             System.out.print(root.data + " ");
//             inorder(root.right);
//         }

//         // Pre-order Traversal
//         public static void preorder(Node root) {
//             if (root == null) {
//                 return;
//             }
//             System.out.print(root.data + " ");
//             preorder(root.left);
//             preorder(root.right);
//         }

//         // Post-order Traversal
//         public static void postorder(Node root) {
//             if (root == null) {
//                 return;
//             }
//             postorder(root.left);
//             postorder(root.right);
//             System.out.print(root.data + " ");
//         }

//         // Search method
//         public static boolean search(Node root, int k) {
//     if (root == null) {
//         return false; // Base case: Node is null, return false
//     }
//     if (root.data == k) {
//         return true; // Found the value
//     }
//     // Recursively search in the left and right subtrees
//     boolean foundInLeft = search(root.left, k);
//     boolean foundInRight = search(root.right, k);
    
//     // Return true if found in either subtree
//     return foundInLeft || foundInRight;
// }

//     }

//     public static void main(String args[]) {
//         int nodes[] = {1, 2, 4, -1, -1, 5, -1, -1, 9};
//         binaryTree.ind = -1; // Reset index before building tree
//         Node root = binaryTree.buildTree(nodes);

//         // Search for an element in the binary tree
//         System.out.println("Enter element you want to search:");
//         Scanner sa = new Scanner(System.in);
//         int k = sa.nextInt();
//         sa.close(); // Closing scanner to avoid resource leak

//         if (binaryTree.search(root, k)) {
//             System.out.println("Element " + k + " is present in the tree.");
//         } else {
//             System.out.println("Element " + k + " is not present in the tree.");
//         }

//         // Display root, left, and right node data
//        System.out.println("Root data: " + root.data);
//         System.out.println("Left data: " + root.left.data);
//         System.out.println("Right data: " + root.right.data);

//         // Traversals
//         System.out.println("\nIn-Order traversal is:");
//         binaryTree.inorder(root);
//         System.out.print("\n");

//         System.out.println("Pre-Order traversal is:");
//         binaryTree.preorder(root);
//         System.out.print("\n");

//         System.out.println("Post-Order traversal is:");
//         binaryTree.postorder(root);
//         System.out.print("\n");
//     }
// }








// Searching in binary search tree 
// searching in BST
// Insert in BST
//Inorder , Pre-order , Post-order in BSR

// import java.util.*;
// class bst {
//     static class Node {
//         int data;
//         Node left;
//         Node right;

//         Node(int data) {
//             this.data = data;
//             this.left = null;
//             this.right = null;
//         }
//     }

//     // Corrected insert method
//     public static Node insert(Node root, int val) {
//         if (root == null) {
//             root = new Node(val);
//             return root;
//         }
//         if (root.data > val) {
//             root.left = insert(root.left, val); // Update root.left
//         } else {
//             root.right = insert(root.right, val); // Update root.right
//         }
//         return root; // Ensure to return the root
//     }


//     public static void printRootChildren(Node root) {
//         if (root != null) {
//             System.out.println("Root: " + root.data);
//             if (root.left != null) {
//                 System.out.println("Root Left: " + root.left.data);
//             } else {
//                 System.out.println("Root Left: null");
//             }
            
//             if (root.right != null) {
//                 System.out.println("Root Right: " + root.right.data);
//             } else {
//                 System.out.println("Root Right: null");
//             }
//         }
//     }
// public static void inorder(Node root){
//     if(root==null){
//         return;
//     }
//     inorder(root.left);
//     System.out.print(root.data+" ");
//     inorder(root.right);
// }
// public static void preorder(Node root){
//     if(root==null){
//         return;
//     }
//     System.out.print(root.data+" ");
//     preorder(root.left);
//     preorder(root.right);
// }
// public static void postorder(Node root){
//     if(root==null){
//         return;
//     }
//     postorder(root.left);
//     postorder(root.right);
//     System.out.print(root.data+" ");
// }
// public static boolean search(Node root, int k){
    
//     if(root.data>k){
//         return search(root.left,k);
//     }
//     else if(root.data== k){
//                  return true;
//         }
//     else{
//         return search(root.right,k);
//     }

// }
//     public static void main(String args[]) {
//         int values[] = {3, 5, 6, 8, 9, 2, 1};
//         Node root = null;
//         for (int i = 0; i < values.length; i++) {
//             root = insert(root, values[i]);
//         }
//          System.out.println("Enter element you want to search :");
//           Scanner sa=new Scanner(System.in);
//           int k=sa.nextInt();
//            if(search(root,k)){
//                 System.out.println("Element "+k+" is present in the tree");
//             }
//             else{
//                 System.out.println("Element "+k+" is not present in the tree");
//             }
//         System.out.println("Root of BST: " + root.data);
//         System.out.println("Left of BST: " + root.left.data);
//         System.out.println("Right of BST: " + root.right.data);


//           printRootChildren(root);
//           System.out.println("\n");
//           System.out.println("Inorder Traversal: ");
//           inorder(root);
//           System.out.println("\n");
//           System.out.println("Pre order traversal :");
//           preorder(root);
//           System.out.println("\n");
//           System.out.println("Post order traversal :");
//           postorder(root);
         

//     }
//     }
