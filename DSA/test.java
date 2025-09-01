//  largest / smallest multiple number in array 
// i can find k number of smalest / larges element in array 
// a={9,5,2,3,7,6,8,1}
// k=2
// output: [1,2] or [8,9]
// a={56,45,89,67,54,23,87,55}
// k=2
// output :[23,45] , [89,87]

// import java.util.*;
// class main {
//     public static int[] kthelement(int[] a, int k) {
//         int n = a.length;
//         Arrays.sort(a);
//         int[] result = new int[k];
//         for (int i = 0; i < k; i++) {
//             result[i] = a[n - 1 - i];
//         }
//         return result;
//     }

//     public static void main(String args[]) {
//         int[] a = {4, 6, 8, 2, 9, 5, 1, 3};
//         int k = 2;
//         System.out.println(Arrays.toString(kthelement(a, k)));
//     }
// }

//===========================================================================================================
// second solution


// import java.util.*;

// class Main {
//     public static int[] kthelement(int[] a, int k) {
//         // Step 1: Remove duplicates by using a TreeSet (which keeps elements sorted)
//         Set<Integer> uniqueElements = new TreeSet<>(Collections.reverseOrder());
//         for (int num : a) {
//             uniqueElements.add(num);
//         }

//         // Step 2: Convert the set to a list and get the top k elements
//         List<Integer> uniqueList = new ArrayList<>(uniqueElements);
//         int[] result = new int[k];
//         int [] result = new int[Math.min(k, uniqueList.size())];
//         for (int i = 0; i < result.length; i++) {
//             result[i] = uniqueList.get(i);
//         }
//         return result;
//     }

//     public static void main(String args[]) {
//         int[] a = {4, 6, 8, 2, 9, 5, 1, 3, 6, 8, 2, 9,9,9};
//         int k = 3;
//         System.out.println(Arrays.toString(kthelement(a, k)));
//     }
// }


// Sorting an array requires 𝑂(𝑛log⁡𝑛)O(nlogn) time for comparison-based sorts (like quicksort or mergesort used by Arrays.sort for primitive types).Extracting 𝑘 k elements in 𝑂(𝑘)O(k) is much less significant when 𝑛n grows large, as 𝑂(𝑛log⁡𝑛)O(nlogn) grows faster than 𝑂(𝑘)O(k). Thus, 𝑂(𝑛log⁡𝑛)O(nlogn) is the upper bound of the program's time complexity.



//===============================================================================================

// check array are equal or not

// import java.util.Arrays;

// class Main {
//     public static boolean areArraysEqual(int[] arr1, int[] arr2) {
//         // Use Arrays.equals() to check if arrays are equal
//            Arrays.sort(arr1);
//            Arrays.sort(arr2);
//         return Arrays.equals(arr1, arr2);
//     }

//     public static void main(String[] args) {
//         int[] array1 = {1, 2, 3, 4, 5};
//         int[] array2 = {1, 2, 3, 4, 5};
//         int[] array3 = {1, 2, 3, 5, 4};

//         System.out.println("array1 and array2 are equal: " + areArraysEqual(array1, array2)); // true
//         System.out.println("array1 and array3 are equal: " + areArraysEqual(array1, array3)); // false
//     }
// }


//===========================================================================================================
// second solution

// import java.util.Arrays;
// class main{
//     public static boolean checkarrayequalornot(int a1 [],int a2[]){
//         Arrays.sort(a1);
//         Arrays.sort(a2);
//         for(int i=0; i<a1.length;i++){
//             if(a1[i]!=a2[i]){
//                 return false;
//             }
//         }
//         return true;

//     }
//     public static void main(String args []){
//         int []a1 ={3,5,2,7,9,8};
//         int [] a2 ={5,2,8,3,7,7,9};
//         int []a3={1,4,3,7,8};
//         System.out.println(checkarrayequalornot(a1,a2)); // true
//         System.out.println(checkarrayequalornot(a1,a3)); // false

//     }
// }


//===============================================================================================
//  single missing number in array

// class Main {
//     public static int findMissingNumber(int[] a) {
//         int n = a.length + 1; // Total numbers should be n if one is missing

//         // Find the minimum and maximum values in the array
//         int min = Integer.MAX_VALUE, max = Integer.MIN_VALUE;
//         int actualSum = 0;
        
//         for (int num : a) {
//             min = Math.min(min, num);
//             max = Math.max(max, num);
//             actualSum += num;
//         }

//         // Calculate the expected sum from min to max
//         int expectedSum = (max * (max + 1) / 2) - ((min - 1) * min / 2);

//         // The difference is the missing number
//         return expectedSum - actualSum;
//     }

//     public static void main(String[] args) {
//         int[] a = {5, 6, 3, 2, 1};
//         System.out.println("Missing number: " + findMissingNumber(a)); // Output should be 4
//     }
// }

//===========================================================================================================
//  single or multiple  missing number in array

// import java.util.*;

// class Main {
//     public static List<Integer> findMissingNumbers(int[] a, int min, int max) {
//         Set<Integer> numbersSet = new HashSet<>();
//         for (int num : a) {
//             numbersSet.add(num);
//         }

//         List<Integer> missingNumbers = new ArrayList<>();
//         for (int i = min; i <= max; i++) {
//             if (!numbersSet.contains(i)) {
//                 missingNumbers.add(i);
//             }
//         }
//         return missingNumbers;
//     }

//     public static void main(String[] args) {
//         int[] a = {5, 6, 2, 1}; // Let's say numbers are in the range from 1 to 7
//         int min = 1;
//         int max = 7;
//         System.out.println("Missing numbers: " + findMissingNumbers(a, min, max)); // Output should be [4, 7]
//     }
// }
//==========================================================================================================

//

//===============================================================================================
 /// merge two sorted or unsorted Arrays


// import java.util.*;
// class text1{

// public static int [] mergetwoarray(int []a1 , int a2 []){
//     int n1=a1.length, n2=a2.length;
//     int i=0,j=0,k=0;
//     int merged[]=new int[n1+n2];
//     while(i<n1 && j<n2){
//         if (a1[i]<=a2[j]){
//             merged[k++]=a1[i++];
//         }
//         else{
//             merged[k++]=a2[j++];
//         }
//     }
//     while(i<n1){
//         merged[k++]=a1[i++];
//     }
//     while(j<n2){
//         merged[k++]=a2[j++];
//     }
    
//     return merged;
// }
// public static void main(String args[]){
//     int a1[]={5,6,1,2,4,5};
//     int a2[]={3,6,7,8,1,3};
//     Arrays.sort(a1);
//     Arrays.sort(a2);
//     System.out.println(Arrays.toString(mergetwoarray(a1,a2)));
// }
// }



//===========================================================================================================

// second solution

// import java.util.Arrays;

// public class MergeSortedArrays {
//     public static int[] merge(int[] arr1, int[] arr2) {
//         int n1 = arr1.length, n2 = arr2.length;
//         int[] merged = new int[n1 + n2];
//         int i = 0, j = 0, k = 0;

//         // Merge the arrays until one of them is exhausted
//         while (i < n1 && j < n2) {
//             if (arr1[i] <= arr2[j]) {
//                 merged[k++] = arr1[i++];
//             } else {
//                 merged[k++] = arr2[j++];
//             }
//         }

//         // Copy any remaining elements from arr1
//         while (i < n1) {
//             merged[k++] = arr1[i++];
//         }

//         // Copy any remaining elements from arr2
//         while (j < n2) {
//             merged[k++] = arr2[j++];
//         }

//         return merged;
//     }

//     public static void main(String[] args) {
//         int[] arr1 = {1, 3, 5, 7};
//         int[] arr2 = {2, 4, 6, 8};

//         int[] mergedArray = merge(arr1, arr2);
//         System.out.println("Merged array: " + Arrays.toString(mergedArray));
//     }
// }


//==============================================================================================

// Linear search in Array

// import java.util.*;
// class text1{
//     public static int func(int arr[] , int k){
//         for(int i=0; i<arr.length; i++){
//             if(arr[i]==k){
//                 return i;
//             }
//         }
//         return -1;
//     }
//     public static void main(String args[]){
//         int arr[]={3,6,8,4,5,2,1};
// Scanner sa= new Scanner(System.in);
// System.out.println("Enter element You want to search in Array :");
// int k=sa.nextInt();
// int result=func(arr,k);
// if(result==-1){
//     System.out.println("Element not  Present in Array ");

// }
// else{
//     System.out.println("Element  "+arr[result]+" is Found at index :"+result);
//     System.out.println("Remember Indexing start with 0");
// }
//     }
// } 



//=============================================================================================
// Binary Search in Array

// import java.util.*;
// class text1{
//     public static int func(int arr[], int ele,int low,int high){
       
//         while(low<=high){
//             int mid=low+(high-low)/2;
//             if(arr[mid]==ele){
//                 return mid;
//             }
//             else if(arr[mid]<ele){
//                 low=mid+1;
//             }
//             else{
//                 high=mid-1;
//             }
//         }
//         return -1;
//     }
//     public static void main(String args[]){
//         int arr[]={2,3,4,5,6,8,9};
//         int low=0;
//         int high=arr.length;
//         Scanner sa=new Scanner(System.in);
//         System.out.println("Enter number you want to search");
//         int n=sa.nextInt();
//         int result=func(arr,n,low,high);
//         if(result==-1){
//             System.out.println("Element"+n+" is not present in Array");
//         }
//         else{
//             System.out.println("Element  "+n+" is found at Index :"+result);
//         }
//     }
// }


// ==============================================================================================
// Binary Search in Roted shorted Array

// import java.util.*;

// class text2 {
//     public static int func(int[] a, int low, int high, int k) {
//         while (low <= high) {
//             int mid = low + (high - low) / 2;

//             // Check if the mid element is the target
//             if (a[mid] == k) {
//                 return mid;
//             }

//             // If the left half is sorted
//             if (a[low] <= a[mid]) {
//                 // Check if the target is in the left half
//                 if (k >= a[low] && k < a[mid]) {
//                     high = mid - 1;
//                 } else {
//                     low = mid + 1;
//                 }
//             }
//             // Otherwise, the right half must be sorted
//             else {
//                 // Check if the target is in the right half
//                 if (k > a[mid] && k <= a[high]) {
//                     low = mid + 1;
//                 } else {
//                     high = mid - 1;
//                 }
//             }
//         }
//         return -1; // Target not found
//     }

//     public static void main(String[] args) {
//         int[] a = {5, 6, 7, 8, 1, 2, 3, 4};
//         int low = 0; // Start index
//         int high = a.length - 1; // End index

//         System.out.println("Enter Element you want to search:");
//         Scanner sa = new Scanner(System.in);
//         int n = sa.nextInt();
//         int result = func(a, low, high, n);
//         sa.close(); // Close the Scanner

//         if (result == -1) {
//             System.out.println("Element "+n+" not found in Array");
//         } else {
//             System.out.println("Element " + n + " is found at Index: " + result);
//         }
//     }
// }

//==============================================================================================
// Search in Roted sorted dublicates element content Arrays

// import java.util.*;

// class text2 {
//     public static int func(int[] a, int low, int high, int k) {
//         while (low <= high) {
//             int mid = low + (high - low) / 2;

//             // Check if the mid element is the target
//             if (a[mid] == k) {
//                 return mid;
//             }

//             // If duplicates are found at low, mid, and high, shrink the range
//             if (a[low] == a[mid] && a[mid] == a[high]) {
//                 low++;
//                 high--;
//             }
//             // If the left half is sorted
//             else if (a[low] <= a[mid]) {
//                 // Check if the target is in the left half
//                 if (k >= a[low] && k < a[mid]) {
//                     high = mid - 1;
//                 } else {
//                     low = mid + 1;
//                 }
//             }
//             // Otherwise, the right half must be sorted
//             else {
//                 // Check if the target is in the right half
//                 if (k > a[mid] && k <= a[high]) {
//                     low = mid + 1;
//                 } else {
//                     high = mid - 1;
//                 }
//             }
//         }
//         return -1; // Target not found
//     }

//     public static void main(String[] args) {
//         int[] a = {5, 6, 6, 7, 8, 1, 2, 2, 3,4};
//         int low = 0; // Start index
//         int high = a.length - 1; // End index

//         System.out.println("Enter Element you want to search:");
//         Scanner sa = new Scanner(System.in);
//         int n = sa.nextInt();
//         int result = func(a, low, high, n);
//         sa.close(); // Close the Scanner

//         if (result == -1) {
//             System.out.println("Element "+n+" not found in Array");
//         } else {
//             System.out.println("Element " + n + " is found at Index: " + result);
//         }
//     }
// }






//===========================================================================================================

// find equilibriamIndex in array

// public class EquilibriumIndex {

//     public static int findEquilibriumBruteForce(int[] arr) {
//         int n = arr.length;
//         for (int i = 0; i < n; i++) {
//             int leftSum = 0;
//             int rightSum = 0;

//             // Calculate left sum
//             for (int j = 0; j < i; j++) {
//                 leftSum += arr[j];
//             }

//             // Calculate right sum
//             for (int j = i + 1; j < n; j++) {
//                 rightSum += arr[j];
//             }

//             if (leftSum == rightSum) {
//                 return i + 1; // Return 1-based index
//             }
//         }
//         return -1; // No equilibrium index found
//     }

//     public static void main(String[] args) {
//         int[] arr1 = {-7, 1, 5, 2, -4, 3, 0};
//         System.out.println(findEquilibriumBruteForce(arr1)); // Output: 4

//         int[] arr2 = {1, 2, 3};
//         System.out.println(findEquilibriumBruteForce(arr2)); // Output: -1
//     }
// }


// public class EquilibriumIndex {

//     public static int findEquilibriumOptimal(int[] arr) {
//         int totalSum = 0;
//         for (int num : arr) {
//             totalSum += num; // Calculate total sum
//         }

//         int leftSum = 0; // Initialize left sum
//         for (int i = 0; i < arr.length; i++) {
//             totalSum -= arr[i]; // Subtract current element from total sum
//             if (leftSum == totalSum) {
//                 return i + 1; // Return 1-based index
//             }
//             leftSum += arr[i]; // Update left sum
//         }
//         return -1; // No equilibrium index found
//     }

//     public static void main(String[] args) {
//         int[] arr1 = {-7, 1, 5, 2, -4, 3, 0};
//         System.out.println(findEquilibriumOptimal(arr1)); // Output: 4

//         int[] arr2 = {1, 2, 3};
//         System.out.println(findEquilibriumOptimal(arr2)); // Output: -1
//     }
// }









//===========================================================================================================

// Java program to convert a tree into its sum tree

// A binary tree node
// class Node 
// {
// 	int data;
// 	Node left, right;

// 	Node(int item) 
// 	{
// 		data = item;
// 		left = right = null;
// 	}
// }

// class BinaryTree 
// {
// 	Node root;

// 	// Convert a given tree to a tree where every node contains sum of
// 	// values of nodes in left and right subtrees in the original tree
// 	int toSumTree(Node node) 
// 	{
// 		// Base case
// 		if (node == null)
// 			return 0;

// 		// Store the old value
// 		int old_val = node.data;

// 		// Recursively call for left and right subtrees and store the sum
// 		// as new value of this node
// 		node.data = toSumTree(node.left) + toSumTree(node.right);

// 		// Return the sum of values of nodes in left and right subtrees
// 		// and old_value of this node
// 		return node.data + old_val;
// 	}

// 	// A utility function to print inorder traversal of a Binary Tree
// 	void printInorder(Node node) 
// 	{
// 		if (node == null)
// 			return;
// 		printInorder(node.left);
// 		System.out.print(node.data + " ");
// 		printInorder(node.right);
// 	}

// 	/* Driver function to test above functions */
// 	public static void main(String args[]) 
// 	{
// 		BinaryTree tree = new BinaryTree();

// 		/* Constructing tree given in the above figure */
// 		tree.root = new Node(10);
// 		tree.root.left = new Node(-2);
// 		tree.root.right = new Node(6);
// 		tree.root.left.left = new Node(8);
// 		tree.root.left.right = new Node(-4);
// 		tree.root.right.left = new Node(7);
// 		tree.root.right.right = new Node(5);

// 		tree.toSumTree(tree.root);

// 		// Print inorder traversal of the converted tree to test result 
// 		// of toSumTree()
// 		System.out.println("Inorder Traversal of the resultant tree is:");
// 		tree.printInorder(tree.root);
// 	}
// }






















// Input: arr[] = {12, 1, 12, 3, 12, 1, 1, 2, 3, 3} Output: 2 In the given array all element appear three times except 2 which appears once.

// Input: arr[] = {10, 20, 10, 30, 10, 30, 30} Output: 20 In the given array all element appear three times except 20 which appears once.

// Input: arr[] = {10} Output: 10
// public class UniqueElement {

//     public static int findUnique(int[] arr) {
//         int ones = 0, twos = 0;

//         for (int num : arr) {
//             // Update 'twos' with bits that have appeared twice
//             twos |= (ones & num);
//             // Update 'ones' with bits that have appeared once
//             ones ^= num;
//             // Mask to remove bits that have appeared three times
//             int mask = ~(ones & twos);
//             ones &= mask;
//             twos &= mask;
//         }

//         return ones; // 'ones' will hold the unique element
//     }

//     public static void main(String[] args) {
//         int[] arr1 = {12, 1, 12, 3, 12, 1, 1, 2, 3, 3};
//         System.out.println(findUnique(arr1)); // Output: 2

//         int[] arr2 = {10, 20, 10, 30, 10, 30, 30};
//         System.out.println(findUnique(arr2)); // Output: 20

//         int[] arr3 = {10};
//         System.out.println(findUnique(arr3)); // Output: 10
//     }
//}





//kruskal for minimum tree 
// import java.util.*;

// class Edge implements Comparable<Edge> {
//     int src, dest, weight;

//     public Edge(int src, int dest, int weight) {
//         this.src = src;
//         this.dest = dest;
//         this.weight = weight;
//     }

//     @Override
//     public int compareTo(Edge other) {
//         return this.weight - other.weight;
//     }
// }

// class DisjointSet {
//     int[] parent, rank;

//     public DisjointSet(int n) {
//         parent = new int[n];
//         rank = new int[n];
//         for (int i = 0; i < n; i++) {
//             parent[i] = i;
//             rank[i] = 0;
//         }
//     }

//     public int find(int u) {
//         if (parent[u] != u) {
//             parent[u] = find(parent[u]); // Path compression
//         }
//         return parent[u];
//     }

//     public void union(int u, int v) {
//         int rootU = find(u);
//         int rootV = find(v);
//         if (rootU != rootV) {
//             if (rank[rootU] > rank[rootV]) {
//                 parent[rootV] = rootU;
//             } else if (rank[rootU] < rank[rootV]) {
//                 parent[rootU] = rootV;
//             } else {
//                 parent[rootV] = rootU;
//                 rank[rootU]++;
//             }
//         }
//     }
// }

// public class KruskalMST {
//     public static void kruskalMST(int vertices, Edge[] edges) {
//         Arrays.sort(edges);
//         DisjointSet ds = new DisjointSet(vertices);
//         List<Edge> mst = new ArrayList<>();

//         for (Edge edge : edges) {
//             int u = edge.src;
//             int v = edge.dest;

//             if (ds.find(u) != ds.find(v)) {
//                 ds.union(u, v);
//                 mst.add(edge);
//             }
//         }

//         System.out.println("Edges in the Minimum Spanning Tree:");
//         for (Edge edge : mst) {
//             System.out.println(edge.src + " -- " + edge.dest + " == " + edge.weight);
//         }
//     }

//     public static void main(String[] args) {
//         int vertices = 4;
//         Edge[] edges = {
//             new Edge(0, 1, 10),
//             new Edge(0, 2, 6),
//             new Edge(0, 3, 5),
//             new Edge(1, 3, 15),
//             new Edge(2, 3, 4)
//         };

//         kruskalMST(vertices, edges);
//     }
// }



// prims algo 
// import java.util.*;

// public class PrimMST {
//     public static void primMST(int[][] graph) {
//         int vertices = graph.length;
//         boolean[] inMST = new boolean[vertices];
//         int[] key = new int[vertices];
//         int[] parent = new int[vertices];

//         Arrays.fill(key, Integer.MAX_VALUE);
//         Arrays.fill(parent, -1);
//         key[0] = 0; // Start from the first vertex

//         PriorityQueue<Integer> pq = new PriorityQueue<>(vertices, Comparator.comparingInt(i -> key[i]));
//         pq.add(0); // Add the first vertex to the priority queue

//         while (!pq.isEmpty()) {
//             int u = pq.poll();
//             inMST[u] = true;

//             for (int v = 0; v < vertices; v++) {
//                 if (graph[u][v] != 0 && !inMST[v] && graph[u][v] < key[v]) {
//                     key[v] = graph[u][v];
//                     parent[v] = u;
//                     pq.add(v);
//                 }
//             }
//         }

//         System.out.println("Edges in the Minimum Spanning Tree:");
//         for (int i = 1; i < vertices; i++) {
//             System.out.println(parent[i] + " -- " + i + " == " + graph[i][parent[i]]);
//         }
//     }

//     public static void main(String[] args) {
//         int[][] graph = {
//             {0, 10, 6, 5},
//             {10, 0, 0, 15},
//             {6, 0, 0, 4},
//             {5, 15, 4, 0}
//         };

//         primMST(graph);
//     }
// }
// ``



// Java Program to find ith 
// character in a binary String.
// import java.io.*;
// import java.util.Arrays;

// class GFG
// {
// static String s = "";
// static String ReverseString(String s)
// {
// 	char[] arr = s.toCharArray();
// 	for(int i = 0;
// 			i < arr.length / 2; i++)
// 	{
// 		char temp = arr[i]; 
// 		arr[i] = arr[arr.length - i -1]; 
// 		arr[arr.length - i - 1] = temp; 
// 	}
// 	return new String(arr);
// }

// // Function to store
// // binary Representation
// static void binary_conversion(int m) 
// {
// 	while (m != 0) 
// 	{
// 		int tmp = m % 2;
// 		s += Integer.toString(tmp);
// 		m = (int)(m / 2);
// 	}
	
// 	s = ReverseString(s);
// }

// // Function to find 
// // ith character
// static int find_character(int n, 
// 						int m, 
// 						int i) 
// {	 
// 	// Function to change
// 	// decimal to binary
// 	binary_conversion(m);

// 	String s1 = "";
// 	for (int x = 0; x < n; x++) 
// 	{
// 		for (int y = 0; 
// 				y < s.length(); y++) 
// 		{
// 			if (s.charAt(y) == '1') 
// 			s1 += "10";
// 			else
// 			s1 += "01";	 
// 		}
		
// 		// Assign s1 String 
// 		// in s String
// 		s = s1;
// 		s1 = "";
// 	}
	
// 	return s.charAt(i) - '0';
// }

// // Driver Code
// public static void main(String args[])
// {
// 	int m = 5, n = 2, i = 8;
// 	System.out.print(
// 			find_character(n, m, i));
// }
// }

// // This code is contributed by 
// // Manish Shaw(manishshaw1)












// Input: stream[] = {10, 20, 11, 70, 50, 40, 100, 5, . . .}, K = 3 Output: {_, _, 10, 11, 20, 40, 50, 50, . . .}

// Input: stream[] = {2, 5, 1, 7, 9, . . .}, K = 2 Output: {_, 2, 2, 5, 7, . . .}


// To solve the problem of maintaining the Kth largest element in a stream of integers, we can use a min-heap (priority queue) to efficiently keep track of the largest K elements seen so far.

// Problem Explanation
// We need to output the Kth largest element from the stream as it is being processed.
// If there are fewer than K elements in the stream, we will output a placeholder (e.g., _).
// Approach
// Use a min-heap to store the largest K elements.
// As we process each element in the stream:
// If the size of the heap is less than K, we add the current element.
// If the size of the heap is equal to K, we compare the current element with the smallest element in the heap (the root). If the current element is larger, we remove the smallest element and add the current element.
// The root of the min-heap will always be the Kth largest element.
// If there are fewer than K elements processed, output _.
// Java Implementation
// Here is a Java implementation of the above approach:

// java
// Insert Code
// Edit
// Copy code
// import java.util.*;

// public class KthLargestInStream {
//     public static void printKthLargest(int[] stream, int K) {
//         // Min-heap to store the largest K elements
//         PriorityQueue<Integer> minHeap = new PriorityQueue<>(K);
//         List<String> output = new ArrayList<>();

//         for (int i = 0; i < stream.length; i++) {
//             // Add the current element to the heap
//             minHeap.add(stream[i]);

//             // If the heap exceeds size K, remove the smallest element
//             if (minHeap.size() > K) {
//                 minHeap.poll();
//             }

//             // If we have fewer than K elements, output "_"
//             if (minHeap.size() < K) {
//                 output.add("_");
//             } else {
//                 // The root of the min-heap is the Kth largest element
//                 output.add(String.valueOf(minHeap.peek()));
//             }
//         }

//         // Print the output
//         System.out.println("Output: " + output);
//     }

//     public static void main(String[] args) {
//         int[] stream1 = {10, 20, 11, 70, 50, 40, 100, 5};
//         int K1 = 3;
//         printKthLargest(stream1, K1); // Output: {_, _, 10, 11, 20, 40, 50, 50}

//         int[] stream2 = {2, 5, 1, 7, 9};
//         int K2 = 2;
//         printKthLargest(stream2, K2); // Output: {_, 2, 2, 5, 7}
//     }
// }
// Explanation of the Code
// PriorityQueue: We use a min-heap to keep track of the largest K elements.
// Loop through the stream: For each element in the stream:
// We add the element to the min-heap.
// If the size of the heap exceeds K, we remove the smallest element (which is at the root of the heap).
// We check the size of the heap:
// If it's less than K, we add _ to the output.
// If it's K or more, we add the root of the heap (the Kth largest element) to the output.
// Finally, we print the output list, which contains the Kth largest elements as the stream is processed.
// Example Outputs
// For the provided inputs:

// For the first stream, the output will be {_, _, 10, 11, 20, 40, 50, 50}.
// For the second stream, the output will be {_, 2, 2, 5, 7}.



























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
























// Union of two array
// import java.util.*;
// class Uni{
//     public static int[] unionOfTwoArrays(int a1[], int a2[]) {
//         HashSet<Integer> set = new HashSet<>();
//         for (int i = 0; i < a1.length; i++) {
//             set.add(a1[i]);
//         }
//         for (int i = 0; i < a2.length; i++) {
//             set.add(a2[i]);
//         }
        
//         // Converting HashSet to an array
//         int result[] = new int[set.size()];
//         int index = 0;
//         for (int value : set) {
//             result[index++] = value;
//         }
//         return result;
//     }

//     public static void main(String args[]) {
//         int a1[] = {7, 3, 9};
//         int a2[] = {6, 3, 9, 2, 9, 4};

//         int[] unionResult = unionOfTwoArrays(a1, a2);

//         // Print the union array
//         System.out.println("Union of two arrays: " + Arrays.toString(unionResult));
//     }
// }


// intersection of two arrays
// import java.util.*;

// class n {
//     public static int[] intersectionoftwoarray(int a[], int b[]) {
//         // HashSet to store the elements from the first array
//         HashSet<Integer> set = new HashSet<>();
//         List<Integer> intersection = new ArrayList<>();

//         // Add all elements of array 'a' into the HashSet
//         for (int i = 0; i < a.length; i++) {
//             set.add(a[i]);
//         }

//         // Check each element in 'b' to see if it exists in the HashSet
//         for (int j = 0; j < b.length; j++) {
//             if (set.contains(b[j])) {
//                 intersection.add(b[j]);  // Add to the intersection list
//                 set.remove(b[j]);  // Remove it to avoid duplicates in intersection
//             }
//         }

//         // Convert the intersection list to an array
//         int[] result = new int[intersection.size()];
//         for (int i = 0; i < intersection.size(); i++) {
//             result[i] = intersection.get(i);
//         }
//         return result;
//     }

//     public static void main(String args[]) {
//         int a[] = {3, 4, 5, 6};
//         int b[] = {9, 7, 1, 2, 6, 9,3,4};
//         int ans[] = intersectionoftwoarray(a, b);

//         // Print the intersection
//         System.out.println(Arrays.toString(ans));  // Output should be [6]
//     }
// }













// binary tree functions 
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

    public static class binaryTree {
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
        return false; // Base case: Node is null, return false
    }
    if (root.data == k) {
        return true; // Found the value
    }
    // Recursively search in the left and right subtrees
    boolean foundInLeft = search(root.left, k);
    boolean foundInRight = search(root.right, k);
    
    // Return true if found in either subtree
    return foundInLeft || foundInRight;
}

    }

    public static void main(String args[]) {
        int nodes[] = {1, 2, 4, -1, -1, 5, -1, -1, 9};
        binaryTree.ind = -1; // Reset index before building tree
        Node root = binaryTree.buildTree(nodes);

        // Search for an element in the binary tree
        System.out.println("Enter element you want to search:");
        Scanner sa = new Scanner(System.in);
        int k = sa.nextInt();
        sa.close(); // Closing scanner to avoid resource leak

        if (binaryTree.search(root, k)) {
            System.out.println("Element " + k + " is present in the tree.");
        } else {
            System.out.println("Element " + k + " is not present in the tree.");
        }

        // Display root, left, and right node data
       System.out.println("Root data: " + root.data);
        System.out.println("Left data: " + root.left.data);
        System.out.println("Right data: " + root.right.data);

        // Traversals
        System.out.println("\nIn-Order traversal is:");
        binaryTree.inorder(root);
        System.out.print("\n");

        System.out.println("Pre-Order traversal is:");
        binaryTree.preorder(root);
        System.out.print("\n");

        System.out.println("Post-Order traversal is:");
        binaryTree.postorder(root);
        System.out.print("\n");
    }
}





// class n {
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

//     static class binarytree {
//         static int ind = -1;  // Make ind static so it can be used in static methods

//         // Static method to build the tree
//         public static Node buildtree(int nodes[]) {
//             ind++;  // Increment index for each node
//             if (nodes[ind] == -1) {
//                 return null;
//             }
//             Node newnode = new Node(nodes[ind]);
//             newnode.left = buildtree(nodes);  // Recursively build left subtree
//             newnode.right = buildtree(nodes);  // Recursively build right subtree
//             return newnode;
//         }

//         // Static method to find the height of the tree
//         public static int hightoftree(Node root) {
//             if (root == null) {
//                 return 0;  // Height of an empty tree is 0
//             }
//             int lefthight = hightoftree(root.left);  // Recursively find height of left subtree
//             int righthight = hightoftree(root.right);  // Recursively find height of right subtree
//             return Math.max(lefthight, righthight) + 1;  // Return the height of the current node
//         }
//         public static int coundtnode(Node root){
//             if(root==null){
//                 return 0;
//             }
//             int leftnode=coundtnode(root.left);
//             int rightnode=coundtnode(root.right);
//             return leftnode+rightnode+1;
//         }
//         public static int sumoftree(Node root){
//             if(root==null){
//                 return 0;
//             }
//             int leftsum=sumoftree(root.left);
//             int rightsum=sumoftree(root.right);
//             return leftsum+rightsum+root.data;
//         }
//     }

//     public static void main(String args[]) {
//         // Input array to build the tree
//         int nodes[] = {1, 2, 4, -1, -1, 5, -1, -1, 9, -1, -1};

//         // Build the tree and find its height
//         binarytree.ind = -1;  // Reset the index before building the tree
//         Node root = binarytree.buildtree(nodes);  // Build the tree using the input array

//         // Calculate and print the height of the tree
//         int height = binarytree.hightoftree(root);
//         System.out.println("Height of the tree: " + height);
//         System.out.println("Number of Node in tree : "+binarytree.coundtnode(root));
//         System.out.println("Sum of Nodes in tree : "+binarytree.sumoftree(root));

//     }
// }





























// class RotatedArray {
    
//     // Function to find the peak element in a rotated sorted array
//     public static int findPeakElement(int[] nums) {
//         int low = 0, high = nums.length - 1;
        
//         while (low <= high) {
//             int mid = low + (high - low) / 2;
            
//             // Check if mid element is the peak element
//             if ((mid == 0 || nums[mid - 1] <= nums[mid]) && 
//                 (mid == nums.length - 1 || nums[mid + 1] <= nums[mid])) {
//                 return nums[mid];
//             }
//             // If the left neighbor is greater, the peak must be on the left half
//             else if (mid > 0 && nums[mid - 1] > nums[mid]) {
//                 high = mid - 1;
//             }
//             // If the right neighbor is greater, the peak must be on the right half
//             else {
//                 low = mid + 1;
//             }
//         }
        
//         return -1;  // If no peak is found, though this case won't occur with a valid rotated sorted array
//     }

//     public static void main(String[] args) {
//         int[] rotatedArray = {3, 4, 5, 6, 7,8,9, 1, 2};
//         int peak = findPeakElement(rotatedArray);
//         System.out.println("Peak element: " + peak);  // Output should be 7
//     }
// }

//===========================================================================================================
// count sort optimal solution 

//import java.util.*;
// class text2{
//     public static int []fun(int a[]){
//         if(a.length==0){
//         return a;
//         }
//         int maxv=Arrays.stream(a).max().getAsInt();
//         int count[]=new int[maxv+1];
//         for(int num:a){
//             count[num]++;
//         }
//         int sorta[]=new int[a.length];
//         int index=0;
//         for(int i=0; i<a.length; i++){
//             while(count[i]>0){
//                 sorta[index++]=i;
//                 count[i]--;
//             }
//         }
//         return sorta;
//     }
//     public static void main(String args[]){
//         int a[]={4,2,2,6,3,3,1};
//         System.out.println("Orignal arrays is :"+Arrays.toString(a));

//         int ans[]=fun(a);
//         System.out.println("Sorted arrays is :"+Arrays.toString(ans));
//     }
// }





//===================================================================================================================

// This is a program for find maximum element in Array using brust First Solution 
// import java.util.*;
// class text2{
//     public static void main(String args[]){
//         int arr[]={1,2,3,4,5,6,7,8,9};
//         int n=arr.length;
//         int max=arr[0];
//         for(int i=0; i<n; i++){
//             if(arr[max]<arr[i]){
//                 max=arr[i];
//             }
            
//         }
//             System.out.println("Maximum Element is :"+max);
        
// }
// }
//===================================================================================================================
// Rotate Array by Kth Position -

// import java.util.*;
//  class text2{
//     public static void func(int arr[],int k){
//         k%=arr.length;
//         int n = arr.length;
//         reversfun(arr, 0,n-1);
//         reversfun(arr, 0,k-1);
//         reversfun(arr,k,n-1);
//  }
//  public static void reversfun(int arr[], int s, int e){
//     while(s<e){
//         int temp=arr[s];
//         arr[s]= arr[e];
//         arr[e]=temp;
//         s++;
//         e--;
//     }
//  }
//  public static void main(String args[]){
//     int arr[]={1,2,3,4,5,6,7,8,9};
//     int k=11;
// System.out.print("Orignal Array is:");
//      for(int i=0; i<arr.length; i++){
//         System.out.print(arr[i]+" ");
//     }
// func(arr,k);
// System.out.println();
// System.out.print("Rotate Array is:");

//     for(int i=0; i<arr.length; i++){
//         System.out.print(arr[i]+" ");
//     }
//  }
//  }


//====================================================================================================================
//  function for max element in array
    // public static int func(int arr[]){
// int max=arr[0];
// int n=arr.length-1;
// for(int i=0; i<n; i++){
//     if(max<arr[i]){
//         max=arr[i];
//     }
// }
// System.out.println("Answer is : "+max);
//     }




//===================================================================================================================

// class text2{
//     public static void main(String args[]){
//         int a[]={1,2,3,4,5};
//         int n=a.length;
//         int max=a[0];
//         System.out.print("Array elements is : ");
//         for(int i=0; i<n; i++){
//             System.out.print(a[i]+" ");
//         }
//         System.out.println();
//         for(int i=0; i<n; i++){
//             if(max<a[i]){
//                 max=a[i];
//             }
//         }
//             System.out.println("Maximum Element in Array is : "+max);
//             for(int i=0; i<n; i++){
//                 if(max>a[i]){
//                     max=a[i];
//                 }
//             }
//             System.out.println("Minimum Element in Array is : "+max);

//     }

// }


//===================================================================================================================
// Rotated Array in kth positions 

// class text2{
//     public static void fun(int a[], int k){
//         k%=a.length;
//         int n=a.length;
//         reverse(a,0,n-1);
//         reverse(a,0,k-1);
//         reverse(a,k,n-1);

//     }
//     public static void reverse(int a[], int s, int e){
//         while(s<e){
//             int temp=a[s];
//             a[s]=a[e];
//             a[e]=temp;
//             s++;
//             e--;
//         }
//     }
//     public static void main(String args[]){
//         int a[]={1,2,3,4,5,6,7};
//         int k=2;
//         System.out.print("Orignal Array is : ");
//         for(int i=0; i<a.length; i++){
//             System.out.print(a[i]+" ");
//         }
//         fun(a,k);
//         System.out.println();

//         System.out.print("Rotated Array is : ");
//         for(int i=0; i<a.length; i++){
//             System.out.print(a[i]+" ");
//         }
        
//     }
// }








// ==================================================================================================================
// Factorial of a number 

// import java.util.*;
// class text{
//     public static  void fun(int num){
//         int fact=1;
//         if(num==0){
//             System.out.println("Number is Zero");
//         }
//         if(num==1){
//             System.out.println("Number is One");

//         }
//         else{
//       for(int i=1; i<=num; i++){
//            fact=fact*i;
// }
// System.out.println("Factorial of "+ num+" is  : "+fact);
//         }
      
//     }
//     public static void main( String args[]){
//         Scanner sa= new Scanner(System.in);
//         System.out.print("Enter number . Whose factorial you want to know :");
//         int k=sa.nextInt();
//         fun(k);
//     }
// }






// //==================================================================================================================
// //Febonachii series program ! 

// import java.util.*;
// class text2{
//     public static  void fun(int num){
//         if(num<=0){
//             System.out.println("Number is Zero or Negative !");
//         }
//         else{
//             int a=0, b=1;
//             System.out.print(a+" "+b+" ");
//             for(int i=3; i<=num; i++){
//                 int c=a+b;
//                 System.out.print(c+" ");
//                 a=b;
//                 b=c;
//             }
       
//             System.out.println();
//         }
// }

    
//     public static void main( String args[]){
//         Scanner sa= new Scanner(System.in);
//         System.out.print("Fabonaci Series is  :");
//         int k=sa.nextInt();
//         fun(k);
//     }
// 
