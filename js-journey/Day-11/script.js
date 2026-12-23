/* let name="Santhosh"
let age=20
console.log(`My name is ${name} and i am ${age}`)
if (age%2==0){
    console.log("Even")
}
else{
    console.log("Odd")
}

for (i=1;i<=10;i++){
    console.log(i,"*7=",i*7)
}

for (i=1;i<=20;i++){
    if(i%3==0){
        console.log("Fizz")
    }
    else{
        console.log(i)
    }
}

console.log("5"==5,"5"===5) 
function isprime(n){
    if(n==0){
        console.log("Prime")
    }
    else if(n==1 || n==2){
        console.log("Prime")
    }
    else{
        for (i=2;i<n;i++){
            if(n%i==0){
                console.log("Not prime")
                return
            }
            else{
                console.log(n,"Prime")
                return
            }
        }
    }

}
console.log("santhosh")
function reverse(s){
    console.log(s.split("").reverse().join(""))
}
reverse("Santhosh")

function reversearr(list){
    let max=list[0]
    for (let i=list.length;i>0;i--){
        if (max<list[i]){
            max=list[i]
        }
    }
    console.log(max)
}
reversearr([99999999999,1,2,3,1,1,12,77,11,1,1212,1,1,1,19999999]) */

let marks = [1, 2, 3, 4, 5];
let total = 0;
for (let n of marks) {
  total += n;
}
console.log(total);

let student = {
  name: "santhosh",
  age: 20,
  marks: 100,
};
console.log(student.name);
console.log(student.age);
console.log(student.marks);
let students = [
  {
    name: "santhosh",
    age: 20,
    marks: 100,
  },
  {
    name: "sathiya",
    age: 20,
    marks: 100,
  },
  {
    name: "sathish",
    age: 20,
    marks: 100,
  },
];
for (let std of students){
    console.log(std.name)
}