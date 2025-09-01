
// This is a TCS  NQT Program in this , given a array and sum of targe , matalb ki ik array rehega or ik target sum rehega , to hame array me se subarray nikalna hai , jiske element ka sum mere target sum ke baraber hona chaiye to ese kitne subarray niklenge wo sare nikalne ha 
// int arr[]={3,4,1,-7,1,1,3,3,1,1,-4};
//   int target=7;

// output honge 
// [3,4]---7
//[3,4,-7,1,3,3]---7
// [1,3,3]----7


// import java.util.ArrayList;
// import java.util.Arrays;
// import java.util.HashMap;

// public class tcs_nqt {
//     public static List<List<Integer>> findsubarraywithsum(int arr[], int target){
//         List<List<Integer>> result=new ArrayList<>();
//         Map<Integer , List<Integer>> prefixSumMap=new HashMap<>();
//         int sum=0;
//         prefixSumMap.put(0, new ArrayList<>(Arrays.asList(-1)));
//         for(int i=0; i<arr.length; i++){
//             sum+=arr[i];

//             if(prefixSumMap.containsKey(sum-target)){
//                 for(int startIndex: prefixSumMap.get(sum=target)){
//                     result.add(Arrays.asList(Arrays.copyOfRange(arr, startIndex+1, i+1)));
//                 }
//             }
//             prefixSumMap.putIfAbsent(sum,new ArrayList<>());
//             prefixSumMap.het(sum).add(i);
//         }
//         return result;
//     }
//     public static void Main (String args[]){
//         int arr[]={3,4,1,-7,1,1,3,3,1,1,-4};
//         int target=7;
//         List<List<Integer>> subarrays=findsubarraywithsum(arr, target);
//         for(List<Integer> subarray:subarrays){
//             System.out.println(subarray);
//         }

//     }
// }




