package test21apr2023_2;

class RuningMan {
	String waterBottle = "20lt";
	
	public void attrb() {
		System.out.println("I will walking trough the mountain");
	}
}
class Main extends RuningMan {
	String jogging = "Pass";
	int distance = 20;
	
	public static void main(String[] args) {
		// TODO Auto-generated method stub
		Main newMan = new Main();
		newMan.attrb();
		System.out.println("I drinked the water for "+ newMan.waterBottle);
		System.out.println("I "+ newMan.jogging);
		System.out.println(newMan.distance);

	}
}
