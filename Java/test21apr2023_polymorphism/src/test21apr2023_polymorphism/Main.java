package test21apr2023_polymorphism;
class Animal {
	int leg = 4;
	public void main() {
		System.out.println(leg);
	}
	}
class Dog extends Animal{
	public void main() {
		System.out.println("I got 2 leg");
	}
	}
class Cat extends Animal{
	public void main() {
		System.out.println("I got 4 leg");
	}
}
public class Main {
	public static void main(String[] args) {
		// TODO Auto-generated method stub
		Animal newAnimal = new Animal();
		newAnimal.main();
		Dog newCat = new Dog();
		newCat.main();
		

	}

}
