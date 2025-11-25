package test21apr2023_userIn;
import java.util.Scanner;
public class Main {

	public static void main(String[] args) {
		// TODO Auto-generated method stub
		Scanner inP = new Scanner(System.in);
		System.out.print("En: ");
		String userI = inP.nextLine();
		System.out.println("User :"+ userI);
		int userI2 = inP.nextInt();
		double userI3 = inP.nextDouble();
		System.out.println("Out: "+ userI2 + userI3);
	}

}
