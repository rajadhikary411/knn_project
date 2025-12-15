const person={
    name:"hena",
    age:10,
    friends:["hero alom","korim"],

}
const newperson=JSON.stringify(person);
console.log(typeof(person));
console.log( typeof(newperson));
const pa=JSON.parse(newperson);
console.log(typeof(pa));