
//=================================================================================================================
// binary search program , best conplexcity and best program hai  
//import java.util.*;
// class text2{
//     public static int fun(int a[], int e){
//         int low=0; int high=a.length-1;
//         while(low<=high){
//             int mid = low+(high-low)/2;
//             if(a[mid]==e){
//                 return mid;
//             }
//              if (a[low] == a[mid] && a[mid] == a[high]) {
//                 low++;
//                  high--;
//              }
//              else if(a[low]<=a[mid]){
//                 if(e>=a[low]&& e<a[mid]){
//                     high=mid-1;
//                 }
//                 else{
//                     low=mid+1;
//                 }
//             }
//             else{
//                 if(e>a[mid]&& e<=a[high]){
//                     low=mid+1;
//                 }
//                 else{
//                     high=mid-1;
//                 }
//             }

//         }
//          return -1;
//     }
//     public static void main(String args[]){
//         int a[]={7,8,9,1,2,3,4,5,6};
//         Scanner sa=new Scanner(System.in);
//         System.out.println("Enter element you want to search");
//         int n=sa.nextInt();
//         int result=fun(a,n);
//         if(result==-1){
//             System.out.println("Element "+n+" is not  present in array");
//         }
//         else{
//             System.out.println("Element "+n+" is  present in array at a index of : "+result);

//         }
//     }
// }












//==================================================================================================================
// // peek element in array sorted or rotated array 
// class text2{
//     public static int fun(int a[]){
//         int low=0; int high=a.length-1;
//         while(low<=high){
//             int mid=low+(high-low)/2;
//             if((mid==0|| a[mid-1]<=a[mid])&&
//             (mid==a.length-1||a[mid+1]<=a[mid])){
//                 return a[mid];
//             }
//             else if(mid>0 && a[mid-1]>a[mid]){
//                 high=mid-1;
//             }
//             else{
//                 low=mid+1;
//             }
//         }
//         return -1;
//     }
//     public static void main(String args[]){
//         int a[]={5,6,7,8,1,2,3,4};
//         int ans=fun(a);
//         System.out.print("Orignal array is :");
//         for(int i=0; i<a.length; i++){
//             System.out.print(a[i]+" ");
//         }
//         System.out.println();
//         System.out.println("Peek element in the array is :"+ans);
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




//////////////////// check array sort or not ============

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





// largest / smallest multiple number in array 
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
