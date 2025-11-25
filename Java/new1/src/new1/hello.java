package new1;
import java.io.IOException;
import java.util.List;
import java.lang.ClassFormatError;
import com.cisco.swcoe.cck.elibrary.IELibraryServiceController;
import com.cisco.swcoe.cck.exception.CCKServiceException;
import com.cisco.swcoe.cck.exception.InvalidUserException;
import com.cisco.swcoe.cck.manager.CloudConnectionKitManager;
import com.cisco.swcoe.cck.manager.ICloudConnectionKit;
import javax.xml.bind.JAXBException;

public class hello {
	
	public static void main(String[] args) throws ClassFormatError, Exception, InvalidUserException, CCKServiceException, IOException, JAXBException {
		// TODO Auto-generated method stub
		String UN = "swsc-cck-ncb.gen";
		String Password = "password";
		String IPAddress = "10.69.216.202";
		
		ICloudConnectionKit cck = CloudConnectionKitManager.getCiscoConnection(UN, Password, IPAddress);
		IELibraryServiceController elibService = cck.getElibraryServices();
		
		List<String> list80Part = elibService.get80PartNumberList();
		for (String part : list80Part) 
		{
		System.out.println(part);
		}

	}

}
