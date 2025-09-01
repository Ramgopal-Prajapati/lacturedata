
// import java.util.*;
// class today{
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




// ============== Encapsulation example ========

// class Car {
//     private int speed; // Encapsulated data

//     // Getter method
//     public int getSpeed() {
//         return speed;
//     }

//     // Setter method with validation
//     public void setSpeed(int newSpeed) {
//         if (newSpeed > 0 && newSpeed <= 200) {
//             speed = newSpeed;
//         } else {
//             System.out.println("Invalid speed! Must be between 1 and 200 km/h.");
//         }
//     }
// }
//     public class today{
//     // Main method to test encapsulation
//     public static void main(String[] args) {
//         Car myCar = new Car();
//         myCar.setSpeed(120); // Valid speed
//         System.out.println("Current Speed: " + myCar.getSpeed() + " km/h");
//         myCar.setSpeed(300); // Invalid speed
//     }
// }




//=============== All concept in one program =================
// Base class with encapsulation and data hiding
// class Device {
//     private String brand; // data hiding using private
//     private boolean powerStatus;

//     public void setBrand(String brand) {
//         this.brand = brand;
//     }

//     public String getBrand() {
//         return brand;
//     }

//     public void turnOn() {
//         powerStatus = true;
//         System.out.println("Device is now ON.");
//     }

//     public void turnOff() {
//         powerStatus = false;
//         System.out.println("Device is now OFF.");
//     }

//     public boolean isOn() {
//         return powerStatus;
//     }
// }

// // Inheritance: Fan is a Device
// class Fan extends Device {
//     @Override
//     public void turnOn() {
//         System.out.println("Fan (" + getBrand() + ") is spinning.");
//     }
// }

// // Inheritance: Light is a Device
// class Light extends Device {
//     @Override
//     public void turnOn() {
//         System.out.println("Light (" + getBrand() + ") is glowing.");
//     }
// }

// // Main class
// public class today {
//     public static void main(String[] args) {
//         // Object creation and encapsulation usage
//         Fan myFan = new Fan();
//         myFan.setBrand("Havells");
//         myFan.turnOn();  // Polymorphism

//         Light myLight = new Light();
//         myLight.setBrand("Philips");
//         myLight.turnOn(); // Polymorphism

//         // Accessing encapsulated data via getter
//         System.out.println("Fan Brand: " + myFan.getBrand());
//         System.out.println("Light Brand: " + myLight.getBrand());
//     }
// }
// This program demonstrates encapsulation, inheritance, and polymorphism in java.


// import java.io.*;
// import java.util.Scanner;

// public class StudentNoteApp {
//     public static void main(String[] args) {
//         Scanner sc = new Scanner(System.in);

//         try {
//             // Input from user
//             System.out.print("Enter student name: ");
//             String name = sc.nextLine();

//             // String Manipulation: Capitalize first letter
//             name = name.substring(0, 1).toUpperCase() + name.substring(1).toLowerCase();

//             System.out.print("Enter your note/message: ");
//             String message = sc.nextLine();

//             // File Handling: Write to file
//             FileWriter writer = new FileWriter("student_notes.txt", true); // true = append mode
//             writer.write("Student: " + name + "\nNote: " + message + "\n\n");
//             writer.close();

//             System.out.println(" Note saved successfully for " + name);

//         } catch (IOException e) {
//             // Exception Handling
//             System.out.println(" An error occurred while writing to file: " + e.getMessage());
//         } catch (Exception e) {
//             System.out.println(" Unexpected error: " + e.getMessage());
//         } finally {
//             sc.close();
//         }
//     }
// }

//========= file handling 


// import java.io.FileWriter;
// import java.io.IOException;

// public class FileExample {
//     public static void main(String[] args) {
//         try {
//             FileWriter writer = new FileWriter("note.txt", true); // append mode
//             writer.write("This is a simple note saved to the file.\n");
//             writer.close();
//             System.out.println(" Message written to file successfully.");
//         } catch (IOException e) {
//             System.out.println(" Error writing to file: " + e.getMessage());
//         }
//     }
// }





// public class ExceptionExample {
//     public static void main(String[] args) {
//         try {
//             int a = 10, b = 0;
//             int result = a / b; // will throw exception
//             System.out.println("Result: " + result);
//         } catch (ArithmeticException e) {
//             System.out.println(" Cannot divide by zero!");
//         } finally {
//             System.out.println(" Program completed with exception handling.");
//         }
//     }
// }







// public class StringExample {
//     public static void main(String[] args) {
//         String name = "ramgopal prajapati";
//         String email = "RamGopal.P@Gmail.COM";

//         // Capitalize name
//         String formattedName = name.substring(0, 1).toUpperCase() + name.substring(1);
        
//         // Convert email to lowercase
//         String formattedEmail = email.toLowerCase();

//         System.out.println("Formatted Name: " + formattedName);
//         System.out.println("Formatted Email: " + formattedEmail);
//     }
// }



class today{

    public static void main(String[] args) {

        System.out.println("Hello, I'M Ram sir...., java");
    }
}