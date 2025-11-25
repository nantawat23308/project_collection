package test19apr2023;

public class Hello {

	public static void main(String[] args) {
		// TODO Auto-generated method stub
		int x = 10, y = 2;
		String inputFromMe = "Hello world";
		String result = ( x < 2)?"Good":"BAD";
		
		System.out.println(inputFromMe.toLowerCase());
		System.out.println(inputFromMe.length());
		System.out.println(Math.max(0,625));
		System.out.println(result);
		do {
			System.out.println("fuck");
			x++;
		}
		while (x < 30);
		for (int b =0;  b<20; b++ ) {
			System.out.println("go");
		}
		String[] car = {"g", "a", "b"};
		for (String i : car) {
			System.out.println(i);
		}
		for (int c =0; c<10; c++){
			if (c ==2) {
				break;
			}
			System.out.println("GG");
			}
		for (int c =0; c<10; c++){
			if (c ==2) {
				continue;
			}
			System.out.println("BG");
			}
		int d = 0;
		while (d<10) {
			System.out.println(d);
			d++;
			if (d==3) {
				break;
			}
		System.out.print("Continue while loop");
		}
		int[] numberOther = {4 ,8 ,16, 32};
		for (int g = 0; g < numberOther.length; g++) {
			System.out.println(numberOther[g]);
			}
		System.out.println("end of for loop");
		for (int h : numberOther) {
			System.out.println(h);
		}
		System.out.println(numberOther[1]);
		numberOther[1] = 2;
		System.out.println(numberOther[1]);
		System.out.println(numberOther.length);
		String element = "element";
		System.out.println(element.length());
		double f = 512d;
		System.out.println(f);
		System.out.println("end of 1 dimension");
		int [][] myTwoDim = {{0,1,2}, {3,4,5}};
		System.out.println(myTwoDim[1][1]);
		System.out.println(sum(10));
	}
	public static int sum(int k) {
		if (k >0) {
			return k + sum(k-1);
		}
		else {
			return 0;
		}
	}
}


