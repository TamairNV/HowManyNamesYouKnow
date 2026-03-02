let currentNames = [];
let currentNameIndex = 0;

const nameLabel = document.getElementById('name');
const yesBTN = document.getElementById('Yes');
const noBTN = document.getElementById('No');

function getNames(count) {
  console.log("getting names");
  fetch(`/api/getNames?count=${count}`)
    .then(response => response.json())
    .then(data => {
      currentNames = data['names'];
      console.log(currentNames);
      currentNameIndex = 0;
      nameLabel.innerText = currentNames[currentNameIndex].name;
    });
}

function next(result) {
  console.log("next Names")
 
  if (currentNameIndex < currentNames.length) {
     sendData(result,currentNames[currentNameIndex])
     currentNameIndex++;
    nameLabel.innerText = currentNames[currentNameIndex].name;
    
  } else {
    nameLabel.innerText = "Loading Please Wait"
    getNames(50)
    console.log("getting more names")
  }
}

yesBTN.addEventListener('click', () => {
  next(true);
});

noBTN.addEventListener('click', () => {
  next(false);
});

getNames(50);

function sendData(result,nameData) {



    const data = {
      "result" : result,
      "name" : nameData.name,
      "linksNumber" : nameData.linksNumber,
      "index" : nameData.index

    };

    const csrfToken = document.querySelector('meta[name="csrf-token"]').getAttribute('content');

    fetch('/nameData', {
        method: 'POST',
        headers: {
            'Content-Type': 'application/json',
            'X-CSRFToken': csrfToken
        },
        body: JSON.stringify(data)
    })}