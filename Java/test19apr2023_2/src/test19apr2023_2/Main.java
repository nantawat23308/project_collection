package test19apr2023_2;

public class Main {
	private String name = "Mr Bornd";
	int x;
	String year;
	public Main() {
		x = 20000;
	}
	public String getName() {
		return name;
	}
	public void setName(String newName) {
		name = newName;
	}
	public void check(String yearBorn) {
		year = yearBorn;
		System.out.println("Born year :"+ year);
	}
	public void run(int y) {
		x = y;
		System.out.println("Check2" + x);
	}
	public static void main(String[] args) {
		// TODO Auto-generated method stub
		Main test1 = new Main();
		System.out.println(test1.x);
		test1.check("1999");
		test1.run(10000000);
		Main2 test3 = new Main2();
		test3.test5("blue");
	}

}
