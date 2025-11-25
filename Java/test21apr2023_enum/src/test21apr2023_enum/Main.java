package test21apr2023_enum;


public class Main {
	enum God {
		Heculis,
		Zeus,
		Athena
	}
	public static void main(String[] args) {
		// TODO Auto-generated method stub
		God level = God.Athena;
		System.out.println(level);
		for (God j : God.values()) {
			System.out.println(j);
	}
	}

}
