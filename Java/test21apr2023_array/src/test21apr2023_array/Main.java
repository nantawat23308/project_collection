package test21apr2023_array;
import java.util.ArrayList;
public class Main {

	public static void main(String[] args) {
		// TODO Auto-generated method stub
		ArrayList myA = new ArrayList<String>();
		myA.add("fuck");
		myA.add("BMW");
		myA.add(5);
		System.out.println(myA);
		System.out.println(myA.get(0));
		myA.set(0, "Benz");
		System.out.println(myA);
		myA.set(1, "Ford");
		System.out.println(myA);
		myA.remove(0);
		System.out.println(myA);
		System.out.println(myA.get(0));
		myA.add("GG");
		System.out.println(myA);
		myA.clear();
		System.out.println(myA);
		System.out.println(myA.size());
		for (int i =0; i<5; i++) {
			myA.add(i);
		}
		System.out.println(myA);
		System.out.println(myA.size());
		for (int i = 0;i<myA.size(); i++) {
			System.out.println(myA.get(i));
		}
		ArrayList myB = new ArrayList<>();
		myB.add(2);
		System.out.println(myB);
	}

}
