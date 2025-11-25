package testGoogle;
import java.net.URL;
import java.net.URLEncoder;
import javax.xml.parsers.DocumentBuilder;
import javax.xml.parsers.DocumentBuilderFactory;
import org.w3c.dom.Document;
import org.w3c.dom.NodeList;
import org.w3c.dom.Node;

public class MapsAPI {

	public static void main(String[] args) {
		// TODO Auto-generated method stub
		String address = "google";

        try {
            String url = "http://maps.googleapis.com/maps/api/geocode/xml?address=" +
                    URLEncoder.encode(address, "UTF-8") + "&sensor=false";

            DocumentBuilderFactory dbf = DocumentBuilderFactory.newInstance();
            DocumentBuilder db = dbf.newDocumentBuilder();
            Document doc = db.parse(new URL(url).openStream());

            NodeList latNodes = doc.getElementsByTagName("lat");
            NodeList lngNodes = doc.getElementsByTagName("lng");

            if (latNodes.getLength() > 0 && lngNodes.getLength() > 0) { 
                Node latNode = latNodes.item(0);
                Node lngNode = lngNodes.item(0);

                String lat = latNode.getTextContent();
                String lng = lngNode.getTextContent();

                System.out.println("Latitude: " + lat);
                System.out.println("Longitude: " + lng);
            } else {
                System.out.println("Unable to find coordinates for address: " + address);
            }

        } catch (Exception e) {
            e.printStackTrace();
        }
    }
}