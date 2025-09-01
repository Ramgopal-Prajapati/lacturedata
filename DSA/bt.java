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

//     public static class binaryTree1 {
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
//         binaryTree1.ind = -1; // Reset index before building tree
//         Node root = binaryTree1.buildTree(nodes);

//         // Search for an element in the binary tree
//         System.out.println("Enter element you want to search:");
//         Scanner sa = new Scanner(System.in);
//         int k = sa.nextInt();
//         sa.close(); // Closing scanner to avoid resource leak

//         if (binaryTree1.search(root, k)) {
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
//         binaryTree1.inorder(root);
//         System.out.print("\n");

//         System.out.println("Pre-Order traversal is:");
//         binaryTree1.preorder(root);
//         System.out.print("\n");

//         System.out.println("Post-Order traversal is:");
//         binaryTree1.postorder(root);
//         System.out.print("\n");
//     }
// }








import java.util.*;

class bt {
    static class Node {
        int data;
        Node left;
        Node right;

        Node(int data) {
            this.data = data;
            this.left = null;
            this.right = null;
        }
    }

    public static class BinaryTree1 {
        static int ind = -1;

        // Method to build the binary tree
        public static Node buildTree(int nodes[]) {
            ind++;
            if (ind >= nodes.length || nodes[ind] == -1) {
                return null;
            }
            Node newnode = new Node(nodes[ind]);
            newnode.left = buildTree(nodes);
            newnode.right = buildTree(nodes);
            return newnode;
        }

        // In-order Traversal
        public static void inorder(Node root) {
            if (root == null) {
                return;
            }
            inorder(root.left);
            System.out.print(root.data + " ");
            inorder(root.right);
        }

        // Pre-order Traversal
        public static void preorder(Node root) {
            if (root == null) {
                return;
            }
            System.out.print(root.data + " ");
            preorder(root.left);
            preorder(root.right);
        }

        // Post-order Traversal
        public static void postorder(Node root) {
            if (root == null) {
                return;
            }
            postorder(root.left);
            postorder(root.right);
            System.out.print(root.data + " ");
        }

        // Search method
        public static boolean search(Node root, int k) {
            if (root == null) {
                return false;
            }
            if (root.data == k) {
                return true;
            }
            return search(root.left, k) || search(root.right, k);
        }
    }

    public static void main(String args[]) {
        // Corrected tree structure with proper -1 markers
        int nodes[] = {1, 2, 4, -1, -1, 5, -1, -1, 3, -1, 9, -1, -1};
        BinaryTree1.ind = -1;
        Node root = BinaryTree1.buildTree(nodes);

        // Search for an element
        System.out.println("Enter element you want to search:");
        Scanner sa = new Scanner(System.in);
        int k = sa.nextInt();

        if (BinaryTree1.search(root, k)) {
            System.out.println("Element " + k + " is present in the tree.");
        } else {
            System.out.println("Element " + k + " is not present in the tree.");
        }

        // Display root, left, and right node data (with null checks)
        System.out.println("Root data: " + root.data);
        if (root.left != null) {
            System.out.println("Left data: " + root.left.data);
        } else {
            System.out.println("Left child: null");
        }
        if (root.right != null) {
            System.out.println("Right data: " + root.right.data);
        } else {
            System.out.println("Right child: null");
        }

        // Traversals
        System.out.println("\nIn-Order traversal is:");
        BinaryTree1.inorder(root);
        System.out.println();

        System.out.println("Pre-Order traversal is:");
        BinaryTree1.preorder(root);
        System.out.println();

        System.out.println("Post-Order traversal is:");
        BinaryTree1.postorder(root);
        System.out.println();

        sa.close();
    }
}




