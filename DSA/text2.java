// // import java.util.*;
// // class text2{
// //     public static int binary_search(int a[], int v){
// //         int low=0; int high=a.length-1;
// //         while(low<=high){
// //             int mid= low+(high-low)/2;
// //             if(a[mid]==v){
// //                 return mid;
// //             }
// //             else if(a[low]<=a[mid]){
// //                 if(v>=a[low]&& v<a[mid]){
// //                     high=mid-1;
// //                 }
// //                 else{
// //                     low=mid+1;
// //                 }
// //             }
// //             else if(a[low]==a[mid]&& a[mid]==a[high]){
// //                 low++;
// //                 high--;
// //             }
// //             else{
// //                 if(v>a[mid]&& v<=a[high]){
// //                     low=mid+1;
// //                 }
// //                 else{
// //                     high=mid-1;
// //                 }
// //             }
// //         }
// //         return -1;
// //     }

// //         public static int linear_search(int a[], int v){
// //             int n=a.length-1;
// //             for(int i=0; i<n; i++){
// //                 if(a[i]==v){
// //                     return i;
// //                 }
// //                 else{
// //                     return 0;
// //                 }
// //             }
// //             return -1;
// //         }
// //         public static void max_element_using_linear(int a[]){
// //             int n=a.length;
// //             int max=a[0];
// //             for(int i=0; i<n; i++){
// //                if(max<=a[i]){
// //                 max=a[i];
// //                }
// //             }
// //             System.out.println("Maximum element is (using linear search) : "+max);
// //         }

// //         public static void min_element_using_linear(int a[]){
// //             int n=a.length;
// //             int min=a[0];
// //             for(int i=0; i<n; i++){
// //                if(min>a[i]){
// //                 min=a[i];
// //                }
// //             }
// //             System.out.println("Minimum element is (using linear search) : "+min);
// //         }
     
// //      public static int max_element_using_binary_search(int a[]){
// //         int low=0; int high=a.length-1;
// //         while(low<high){
// //             int mid=low+(high-low+1)/2;

// //             if(a[mid]>a[low]){
// //                 low=mid;
// //             }
// //             else if(a[mid]<a[low]){
// //                 high=mid-1;
// //             }
//                 else{
//                        low++
//                      }
// //         }
// //         return a[low];

// //      }
// //      public static int min_element_using_binary_search(int a[]){
// //         int low=0; int high=a.length-1;
// //         while(low<high){
// //             int mid=low+(high-low)/2;

// //             if(a[mid]>a[high]){
// //                 low=mid+1;
// //             }
// //             else if(a[mid]<a[high]){
// //                 high=mid;
// //             }
// //             else{
// //                 high--;;
// //             }
// //         }
// //         return a[low];
        
// //      }

// //     public static void main(String args[]){
// //         Scanner sa=new Scanner(System.in);
// //         int a[]={4,5,6,7,8,9,1,2,3};
// //         System.out.println("Enter Element you want to search");
// //         int n=sa.nextInt();
// //         int result=binary_search(a,n);
// //         if(result==-1){
// //             System.out.println("Number "+n+" is not  present in array");
// //         }
// //         else{
// //             System.out.println("Number "+n+" is present in array (using binary search) at a index "+result);

// //         }


// //         int result1= linear_search(a,n);
// //         if(result1==-1){
// //             System.out.println("Number "+n+" is not present in array at a index ");

// //         }
// //         else{
// //             System.out.println("Number "+n+" is present in array (using linear search) at a index "+result);

// //         }
// //         max_element_using_linear(a);
// //         min_element_using_linear(a);

// //         int result2=max_element_using_binary_search(a);
// //         System.out.println("Maximum element is (using binary search) : "+result2);
// //         int result3=min_element_using_binary_search(a);
// //         System.out.println("Minimum element is (using binary search) : "+result3);
        
// //     }
// // }

















// import java.util.*;
// class text2{
//     public static int []fun(int a[], int b[]){
//         Set<Integer> set=new HashSet<>();
//         for(int i=1; i<a.length; i++){
//             set.add(i);
//         }
//         for(int i=1; i<b.length; i++){
//             set.add(i);
//         }
//         int result []= new int[set.size()];
//         int index=0;
//         for(int value:set){
//             result[index++]=value;
//         }
//         return result;
//     }
//     public static void main(String args[]){
//         int a[]={1,2,3,4,5,6};
//         int b[]={3,4,5,6,7,8,9};
//         int ans[]= fun(a,b);
//         System.out.println("Union of the two array is :"+Arrays.toString(ans));
//     }
// }




// // write a program to make union of two arrays
// // use best method to solve it , it will be best complexity to minimize this code ?
// import java.util.*;
// class text2{
//     public static int[] fun(int a[], int b[]){
//         // create set for store element of both array
//         Set<Integer>my_set=new HashSet<>();
//         for(int i=0; i<a.length; i++){
//             set.add(i);
//         }
//         for(int i=0; i<b.length; i++){
//             set.add(i);
//         }
//         int result []= new int[set.size()];
//         int index=0; 
//         for(int value:set){
//             result[index++]=value;
//         }
//         return result;
//     }
//     public static void main(String args){
//         int a[]={1,2,3,4,5};
//         int b[]={5,6,7,8,9};
//         int result[]= fun(a,b);
//         System.out.println("Now Union of Two array is : "+Arrays.toString(result));
//     }
// }


// class text2{
//     public static int fun(int a[]){
//         int low=0; int high=a.length-1;
//         while(low<=high){
//             int mid=low+(high-low)/2;
//             if((mid==0 || a[mid-1]<= a[mid])&&
//             (mid==a.length-1 || a[mid+1]<=a[mid])){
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

//         int a[]={5,6,7,8,9,1,2,3,4};
//         int ans=fun(a);
//         if(ans==-1){
//             System.out.println("There is no any peek element");
//         }
//         else{
//             System.out.println("peek element in Array is :"+ans);

//         }

//     }
// }







// import java.util.*;
// class test2{

//     public static int[] fun(int a[], int b[]){
//         int n1=a.length;
//         int n2=b.length;

//         for(int i=0;  i<n1; i++){
//             if(a[i] !=b[i]){
//                 return false
//             }
//         }
//             return true;
//     }
//     public static void main(String args[]){
//         int arr[]={2,5,5,7,2,4,4,4,7,9,6,1};
//         int k[]={4,6,8,2,4,1,9,6,7};
//         System.out.println(fun(arr,k))

//     }
// }


// class text2{
//     public static void fun(int arr[]){
//         int sum=0;
//         int av=0;
//         for(int i=0; i<arr.length;i++){
//             sum=sum+arr[i];
//         }
//         System.out.println("this is sum : "+sum);
    
//     av=sum/arr.length;
//     System.out.println("this is avrage : "+av);

//     }
//     public static void main(String args[]){
//         int arr[]={10,11,12,13,14,15,16};
//         fun(arr);
//     }

// }