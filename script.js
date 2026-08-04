const textOpening = document.getElementById('textOpening');

const TEXT = "Welcome back, Phillip!";
const secondaryText = "Everything is running smoothly!"; 


const textArray = TEXT.split('');
const secondaryTextArray = secondaryText.split('');



textOpening.textContent = '';


let typewrittenText = '';
textArray.forEach((char,index)=>{
	setTimeout(() => {
		typewrittenText += char;
    textOpening.textContent = typewrittenText;  

  }, 100 * index);  

});

let typewrittenSecondaryText = '';
secondaryTextArray.forEach((char,index)=>{
    setTimeout(() => {
        typewrittenSecondaryText += char;
    document.getElementById('secondaryText').textContent = typewrittenSecondaryText;    
    }, 100 * index + (textArray.length * 100));
});

