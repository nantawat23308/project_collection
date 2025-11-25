var myHeaders = new Headers();
myHeaders.append("x-rapidapi-key", "" +
    "...");
myHeaders.append("x-rapidapi-host", "api-nba-v1.p.rapidapi.com");

var requestOptions = {
  method: 'GET',
  headers: myHeaders,
  redirect: 'follow'
};

fetch("https://api-nba-v1.p.rapidapi.com/seasons", requestOptions)
  .then(response => response.json())
  .then(result => console.log(result))
  .catch(error => console.log('error', error));