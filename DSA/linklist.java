import java.util.Arrays;

class linklist{
    public static int[] fun(int arr[], int k){
   int n=arr.length;
   Arrays.sort(arr);
     int result []=new int[k];
     for(int i=0; i<k; i++){
        result[i]=arr[n-1-i];
     }
     return result;
    }
    public static void main(String args[]){
        int a[]={2,3,6,4,5,9,8,7};
        int k=2;
        System.out.println(Arrays.toString(fun(a, k)));
    }
}