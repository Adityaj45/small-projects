// Simple Calculator App
// Author: Aditya Jha

import java.util.Scanner;

public class calculator {
    public static void main(String[] args) {
        Scanner scanner = new Scanner(System.in);
        System.out.println("╔══════════════════════════╗");
        System.out.println("║    SIMPLE CALCULATOR      ║");
        System.out.println("╚══════════════════════════╝");
        while (true) {
            System.out.println("\n📋 Choose Operation:");
            System.out.println("1. ➕ Addition");
            System.out.println("2. ➖ Subtraction");
            System.out.println("3. ✖️  Multiplication");
            System.out.println("4. ➗ Division");
            System.out.println("5. ❌ Exit");
            System.out.print("Enter choice: ");
            int choice = scanner.nextInt();

            if (choice == 5) {
                System.out.println("\n👋 Goodbye!");
                break;
            }

            System.out.print("Enter first number: ");
            double a = scanner.nextDouble();
            System.out.print("Enter second number: ");
            double b = scanner.nextDouble();
            switch (choice) {
                case 1:
                    System.out.println("✅ Result: " + a + " + " + b + " = " + (a + b));
                    break;
                case 2:
                    System.out.println("✅ Result: " + a + " - " + b + " = " + (a - b));
                    break;
                case 3:
                    System.out.println("✅ Result: " + a + " x " + b + " = " + (a * b));
                    break;
                case 4:
                    if (b == 0) {
                        System.out.println("❌ Error: Cannot divide by zero!");
                    } else {
                        System.out.println("✅ Result: " + a + " / " + b + " = " + (a / b));
                    }
                    break;
                default:
                    System.out.println("❌ Invalid choice! Please try again.");
            }
        }
        scanner.close();
    }
}