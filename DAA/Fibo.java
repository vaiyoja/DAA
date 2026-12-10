// Non-recursive Fibonacci program

import java.util.Scanner;

public class FibonacciIterative {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);

        System.out.print("Enter the number of terms: ");
        int n = sc.nextInt();

        int a = 0, b = 1;

        System.out.println("Fibonacci Series:");

        for (int i = 0; i < n; i++) {
            System.out.print(a + " ");
            int next = a + b;
            a = b;
            b = next;
        }

        sc.close();
    }
}

// Time complexity:O(n).
// Auxiliary space complexity:O(1)

// Recursive Fibonacci program

// import java.util.Scanner;

// public class FibonacciRecursive {

//     static int fibonacci(int n) {
//         if (n <= 1) {
//             return n;
//         }

//         return fibonacci(n - 1) + fibonacci(n - 2);
//     }

//     public static void main(String[] args) {
//         Scanner sc = new Scanner(System.in);

//         System.out.print("Enter the number of terms: ");
//         int n = sc.nextInt();

//         System.out.println("Fibonacci Series:");

//         for (int i = 0; i < n; i++) {
//             System.out.print(fibonacci(i) + " ");
//         }

//         sc.close();
//     }
// }

// Time complexity:O(2^n)
// Auxiliary space complexity:O(n)