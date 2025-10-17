function one(){
    console.log("the one is working");
}

var second= function(){
    console.log("the second one is working");
}

var three= ()=>{
    console.log("the three is working");
}
var four = () =>console.log("the four is working..");
//above the defination and below is function calling
one();
second();
three();
four();