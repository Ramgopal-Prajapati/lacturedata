// reverse string in java
// using string builder

// import java.util.*;
// class string{
// public static String reverse(String s){
//     StringBuilder reversed =new StringBuilder(s);
//     return reversed.reverse().toString();
    
// }
// public static void main(String args[]){
//     System.out.println(reverse("Ramgopal Ji Prajapati"));
// }
// }


// Reverse string using logical function (character array)
// class string{
//     public static String reverse(String s){
//         char[] chars= s.toCharArray();
//         int start=0; 
//         int end =chars.length-1;
//         while(start<end){
//             char temp=chars[start];
//             chars[start]=chars[end];
//             chars[end]=temp;
//             start++;
//             end--;
//         }
//         return new String(chars);
//     }
//     public static void main(String args[]){
//         String s= "Hello Ramgopal ji kese hoo";
//         System.out.println("Reversed string is :"+reverse(s));
//     }
// }



// revers string using loop

// class string{
//     public static String reverse(String s){
//         String rs="";
//         for(int i=s.length()-1; i>=0; i--){
//             rs+=s.charAt(i);
//         }
//         return rs;
//     }
//     public static void main(String args[]){
//         String s= "Hello ram ji";
//         System.out.println("Reversed string is :"+reverse(s));
//     }
// }



// reverse string word only(Words reverse)

// class string{
//     public static String reversewords(String s){
//         String[] word=s.split(" ");
//         StringBuilder rs= new StringBuilder();

//         for(int i=word.length-1; i>=0; i--){
//             rs.append(word[i]);
//             if(i !=0){
//                 rs.append(" ");
//             }
//         }return rs.toString();
//     }

//     public static void main(String args[]){
//         String s= "Ramgopal je aap kese hoo";
//         System.out.println("Reversed string is:"+reversewords(s));
//     }
// }


// string permutations in java

// class string{
//     public static void permutations(String s, String result){
//         if(s.isEmpty()){
//             System.out.println(result);
//             return;
//         }
//         for(int i=0; i<s.length(); i++){
//            char ch=s.charAt(i);
//            String remaining=s.substring(0,i)+s.substring(i+1);
//            permutations(remaining, result+ch);
//         }
//     }
//     public static void main(String args[]){
//         String s="Ram";
//         permutations(s," ");
//     }
// }


