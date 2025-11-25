package test21apr2023_interface;

//cannot use animal class directly
interface Animal {
	int leg = 4;
	public void main(); 
	}
class Dog implements Animal{
	public void main() {
		System.out.println("I got 2 leg");
	}
	}
class Cat implements Animal{
	public void main() {
		System.out.println("I got 4 leg");
	}
}
public class Main {
	public static void main(String[] args) {
		// TODO Auto-generated method stub
		Dog newCat = new Dog();
		newCat.main();
		Cat newDog = new Cat();
		newDog.main();

	}

}
