package connectAPI;
import java.io.IOException;
import java.util.List;
import java.lang.ClassFormatError;
import com.cisco.swcoe.cck.elibrary.IELibraryServiceController;
import com.cisco.swcoe.cck.exception.CCKServiceException;
import com.cisco.swcoe.cck.exception.InvalidUserException;
import com.cisco.swcoe.cck.manager.CloudConnectionKitManager;
import com.cisco.swcoe.cck.manager.ICloudConnectionKit;
import javax.xml.bind.JAXBException;

public class Hello {
	
	public static void main(String[] args) throws ClassFormatError, Exception, InvalidUserException, CCKServiceException, IOException, JAXBException {
		// TODO Auto-generated method stub
		String UN = "...";
		String Password = "...";
		String IPAddress = "...";
		
		ICloudConnectionKit cck = CloudConnectionKitManager.getCiscoConnection(UN, Password, IPAddress);
		IELibraryServiceController elibService = cck.getElibraryServices();
		
		List<String> list80Part = elibService.get80PartNumberList();
		for (String part : list80Part) 
		{
		System.out.println(part);
		}

	}

}
