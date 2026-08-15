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

async function loadServerStats() {
    try {
        const response = await fetch("/api/stats");

        if (!response.ok) {
            throw new Error(`HTTP ${response.status}`);
        }

        const data = await response.json();

        console.log("DefLab stats:", data);

        document.getElementById("serverStatus").textContent =
            data.network_status === "UP" ? "ONLINE" : "OFFLINE";

        document.getElementById("serverName").textContent =
            data.hostname;

        document.getElementById("serverIP").textContent =
            data.ip_address || "Unknown";

        document.getElementById("serverUptime").textContent =
            data.uptime;

        document.getElementById("ramUsage").textContent =
            data.memory;

        document.getElementById("serverRam").textContent =
            data.memory;

        document.getElementById("monitorRam").textContent =
            data.memory;

        document.getElementById("storageUsage").textContent =
            data.disk;

        document.getElementById("serverStorage").textContent =
            data.disk_total;

        document.getElementById("serverDiskUsed").textContent =
            data.disk_used;

        document.getElementById("serverDiskFree").textContent =
            data.disk_free;

        document.getElementById("monitorDisk").textContent =
            data.disk;

        document.getElementById("networkSpeed").textContent =
            `${data.network_speed_mbps} Mbps`;

        document.getElementById("monitorNetwork").textContent =
            `${data.network_speed_mbps} Mbps`;

        document.getElementById("serverNetwork").textContent =
            `${data.network_interface} — ${data.network_status}`;

    } catch (error) {
        console.error("Failed to load DefLab stats:", error);
    }
}

loadServerStats();

setInterval(loadServerStats, 5000);

  
