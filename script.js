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


async function addTask() {
    const taskInput = document.querySelector('.task-Input');
    const taskList = document.querySelector('.to-do-list');

    const title =taskInput.value.trim();

    //stop empty tasks
    if(title === '')return

    try{
        //send tasks to Flask
        const response = await fetch("/api/tasks", {
            method:"POST",
            headers: {
                "Content-Type": "application/Json"
            },
            body: JSON.stringify({
                title: title
            })

        });

        if (!response.ok) {
            throw new Error(`HTTP ${response.status}`);
        }

        const  task = await response.json();

        console.log("Task saved:", task);

        // Create the task on the page
        const newTask = document.createElement("li");

        newTask.innerHTML = `
            ${task.title}
            <button onclick="removeTask(this)">Remove</button>
        `;

        taskList.insertBefore(newTask, taskInput);

        // Clear input
        taskInput.value = "";

    } catch (error) {
         console.error("Failed to save task:", error);
    }

}

async function loadTasks() {
    const taskList = document.querySelector('.to-do-list');

    try {
        const response = await fetch("/api/tasks");

        if (!response.ok) {
            throw new Error(`HTTP ${response.status}`);
        }

        const tasks = await response.json();

        console.log("Tasks loaded:", tasks);

        // Remove old dynamically-created tasks
        taskList.querySelectorAll(".database-task").forEach(task => {
            task.remove();
        });

        // Add saved tasks to the page
        tasks.forEach(task => {
          const newTask = document.createElement("li");

            newTask.classList.add("database-task");
            newTask.dataset.id = task.id;

            newTask.innerHTML = `
                ${task.title}
                <button onclick="removeTask(this)">Remove</button>
            `;

            taskList.insertBefore(
                newTask,
                taskList.querySelector(".task-Input")
            );
        });

    } catch (error) {
        console.error("Failed to load tasks:", error);
    }
}

async function removeTask(button) {
    const taskItem = button.parentElement;
    const taskId = taskItem.dataset.id;

    try {
        const response = await fetch(`/api/tasks/${taskId}`, {
            method: "DELETE"
        });

        if (!response.ok) {
            throw new Error(`HTTP ${response.status}`);
        }

        console.log("Task deleted:", taskId);

        taskItem.remove();

    } catch (error) {
        console.error("Failed to delete task:", error);
    }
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
        
        document.getElementById("cpuUsage").textContent =
            data.cpu;
        
        document.getElementById("serverRam").textContent =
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
        
        document.getElementById("serverNetwork").textContent =
            `${data.network_interface} — ${data.network_status}`;

    } catch (error) {
        console.error("Failed to load DefLab stats:", error);
    }
}

loadServerStats();
loadTasks();


setInterval(loadServerStats, 5000);

  
