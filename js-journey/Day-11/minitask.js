students=[
    {
        "name":"santhosh",
        "mark":50
    },
    {
        "name":"sathish",
        "mark":74
    },
    {
        "name":"sathiya",
        "mark":95
    },
    {
        "name":"singaram",
        "mark":40
    }
    
]

function getgrade(n){
    if(n>=90){
        return "A"
    }
    else if(n>=75){
        return "B"
    }
    else if(n>=50){
        return "c"
    }
    else{
        return "Fail"
    }
}

for(let student of students){
    console.log(`Name:${student.name} | Marks:${student.mark} | Grade:${getgrade(student.mark)}`)

}