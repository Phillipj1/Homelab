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


function addTask() {
    const taskInput = document.querySelector('.task-Input');
    const taskList = document.querySelector('.to-do-list');

    if (taskInput.value.trim() === '') return; // Prevent adding empty tasks
    
    const newTask = document.createElement('li');
    
    newTask.innerHTML = taskInput.value + ' <button onclick="removeTask(this)">Remove</button>'; // Add a remove button to the task
    removeTask = (button) => {
        const taskItem = button.parentElement; // Get the parent <li> element
        taskItem.remove(); // Remove the task item from the list
    };
    taskList.insertBefore(newTask, taskInput); // Add the new task to the list
    taskInput.value = ''; // Clear the input field  
}







  
