
function open_header()
{

    let header = document.querySelector("header");

    let currentWidth;

    if (innerWidth > 400) {
        currentWidth = 35;
    }
    else
    {
        currentWidth = 23;
    }
    
    let expandedWidth = (currentWidth + 300) + "px";    
    currentWidth += "px"
    header.addEventListener("mouseenter", function add_width(event){
        //this.style.width = expandedWidth


        /*this.style.minWidth = expandedWidth*/
        this.style.width = expandedWidth
    });

    header.addEventListener("mouseleave", function add_width(event){
        this.style.maxWidth = currentWidth
    })
};

function add_task() {
    let addTaskButton = document.querySelector(".home-container__item__add-task");
    let submitTask = document.querySelector(".submit-task")
    let closeTaskButton =  submitTask.querySelector(".submit-task__close");
    let form = submitTask.querySelector(".submit-task__form");

    addTaskButton.addEventListener("click", function show_popup(event){
        submitTask.style.opacity = 1;
        submitTask.style.zIndex = 0;

    })

    form.addEventListener("submit", function show_popup(event){
        submitTask.style.opacity = 0;
        submitTask.style.zIndex = -1;
        console.log("clicked")
    })
    closeTaskButton.addEventListener("click", function show_popup(event){
        submitTask.style.opacity = 0;
        submitTask.style.zIndex = -1;
    })

}

async function update_task(event) {
    event.stopPropagation()

    let submitTask = document.querySelector(".submit-task-update")

    submitTask.style.opacity = 1;
    submitTask.style.zIndex = 0;

    let closeTaskButton =  submitTask.querySelector(".submit-task__close");
    let form = submitTask.querySelector(".submit-task__form");

    form.addEventListener("submit", function show_popup(event){
        submitTask.style.opacity = 0;
        submitTask.style.zIndex = -1;
        console.log("clicked")
    })
    closeTaskButton.addEventListener("click", function show_popup(event){
        submitTask.style.opacity = 0;
        submitTask.style.zIndex = -1;
    })

    task = this.closest(".tasklist__li")
    taskid = task.id

    taskData = await fetch("/api/get_task", {
        "method": "POST",
        "headers": {
            "content-type": "application/json"
        },
        "body": JSON.stringify({
            "taskid": taskid
        })
    })
    taskData = await taskData.json()

    listItem = this.parentElement.parentElement.parentElement
    console.log(taskData)

    submitTask.querySelector("#tasklabel").value = taskData["taskname"]
    submitTask.querySelector("#taskdesc").value = taskData["taskdesc"]
    submitTask.querySelector("#taskstart").value = taskData["startdate"]
    submitTask.querySelector("#taskend").value = taskData["enddate"]
    submitTask.querySelector("#tasktimestart").value = taskData["starttime"]
    submitTask.querySelector("#tasktimeend").value = taskData["endtime"]
    submitTask.querySelector("#tasktags").value = taskData["tags"].trim("^").replace("^", ",")
    submitTask.querySelector("#taskid").value = taskData["taskid"]
}

async function delete_task(event) {
    event.stopPropagation()

    task = this.closest(".tasklist__li")
    taskid = task.id

    response = await fetch("/api/delete_task", {
        "method": "POST",
        "headers": {
            "content-type":"application/json"
        },
        "body": JSON.stringify({
            "taskid": taskid
        })
    })

    task.remove()
}

function showTaskMenu(event)
{
    this.querySelector(".li__task-tagslist__menu").style.opacity = 1;
}

function hideTaskMenu(event)
{
    this.querySelector(".li__task-tagslist__menu").style.opacity = 0;
}

function add_listeners() {
    let tasklistItems = document.querySelectorAll(".tasklist__li");

    for (item of tasklistItems)
    {
        item.addEventListener("mouseover",showTaskMenu);
        
        item.addEventListener("mouseout",hideTaskMenu);

        item.addEventListener("click", change_status);

        editButton = item.querySelector(".edit")

        editButton.addEventListener("click", update_task)

        deleteButton = item.querySelector(".delete")

        deleteButton.addEventListener("click", delete_task)
    }
}

async function change_status(event) {
    let statusElement = this.querySelector(".status");
    let status = statusElement.innerText;



    if (status == "Incompleto")
    {
        status = "Complete";
        statusElement.innerText = "Completo";
        statusElement.classList.remove("task-incomplete")
        statusElement.classList.add("task-complete")
    }
    else 
    {
        status = "Incomplete";
        statusElement.innerText = "Incompleto";
        statusElement.classList.remove("task-complete")
        statusElement.classList.add("task-incomplete")
        
    };

    let response = await fetch("/api/change_status", {
        "method": "POST",
        headers: {
        "Content-Type": "application/json"  // importante!
        },
        "body":JSON.stringify({
            "taskid": this.id,
            "new_status": status,
        })
    });



}

async function main ()
{
    console.log("opa")
    //open_header()
    add_task()
    add_listeners()
}

document.addEventListener("DOMContentLoaded", main)