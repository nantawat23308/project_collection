package test21apr2023_time;
import java.time.LocalDate;
import java.time.LocalTime;
import java.time.LocalDateTime;
import java.time.format.DateTimeFormatter;
public class Main {
	

	public static void main(String[] args) {
		// TODO Auto-generated method stub
		LocalDate myDate = LocalDate.now();
		LocalTime myTime = LocalTime.now();
		LocalDateTime myDateTime = LocalDateTime.now();
		System.out.println(myDateTime);
		System.out.println(myDate);
		System.out.println(myTime);
		
		DateTimeFormatter myForm = DateTimeFormatter.ofPattern("E, MMM dd yyyy"); 
		String formatte = myDateTime.format(myForm);
		System.out.println(formatte);
		
	
	}

}
