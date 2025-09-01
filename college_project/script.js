// All javascript program example 
//     let a = prompt("Enter first number ")
//     let b = prompt("Enter Second number ")
//       if(a>b){
//      document.write(" <h1> ",a,"is grater then ",b," </h1> ");
//      }
//       else{
//      document.write("<h1> ",a,"is less then ",b," </h1>");
//         }
// Above code is to take input from user , check condition and print message on a html page or screen , not a console 


//<br>


// How to write a new html file and write a data on it - Using FS module of node js 
// const fs=require("fs")
// fs.writeFileSync("hell.html","<h1>Hello this is a new file created by write file function ",function(err){
//     if(err) console.error(err)
//     else console.log("done")
// })


//<br>


 //  const fs=require("fs") 
// fs.appendFileSync("hell.html","<h1>How this is a new message  new file created by write file 
 // ",function(err){
    //if(err) console.error(err)
    //     else console.log("done")
    // })
// 


//<br>


// const fs=require("fs")
// fs.rename("index.html","indexx.html",function(err){
//     if(err) console.error(err)
//     else document.write("This is done")
// })


//<br>



// This is a foreach loop example 
// var a=[1,2,3,4,5,6,7,8]
// a.forEach(function(val){
//     a.map(function(val){
//         document.write("this is a number of array "+val+"  <br>")
//     })
// })

//<br>


// Table of any number using loop
// let n=prompt("Enter number you want to print Table")
// for(let i=1; i<11; i++){
//     document.write(n+" * "+i+" = "+"        "+n*i+" <br>");
// }


//<br>



// Switch case example 
//  let num= number(prompt(" Enter your choice What you want"))
// switch(num){
//     case num==1:
//         document.write("Today is monday")
//         break;
        
//     case num==2:
//         document.write("Today is tuasday")
//         break;

//     case num==3:
//         document.write("Today is wendasday")
//          break 
    
//     case num==4:
//          document.write("Today is thursday")
//          break 

//     case num==5:
//         document.write("Today is friday")
//          break 

//     case num==6:
//         document.write("Today is sarurday")
//          break  

//     default:
//         document.write("Invalid Input")         
// }



//<br>



// While loop example ---
// let num=prompt("Enter Your Name")
// let i=1
// while(i<=10){
//     document.write("  My name is - "+num+"<br> ")
//     i++
// }
 

//<br>



// This is a express route example 
// const express =require("express")
// const app=express()

// app.get("/", function(req,res){
//     res.send("index hai ye ")
// })
// app.listen(3000)
// To run --- With nodemon package--" npx nodemon script.js run" ismain bar bar new run kerne ki jarurat nhi hoti hai 



//<br>



// middleware hai - ye is liye lagate hai ki aapki request server ke pass jane se phele , kuch kam kerwana hoo to use kerte hai middlware ka , ye aap kitne bhi laga sakte hai 
// 

//app.use(function(req,res,next){
    //     console.log("Middle ware chal hai bhia shab")
    //     next();
    // })

//This line is for coolies& sassion -to read data into json formate
 //app.use(express.json)
 //app.use(express.urlencoded({extended:true}));



//<br>



// this is a example of express js or how to create route 
//     const express =require("express")
//     const app=express()
// app.get("/", function(req,res){
//     res.send("Ab ismain kuch new changes kiye hai hamne bhai")
// })
// app.listen(3000)



//<br>





// const express =require("express")
// const app=express()
// const path =require("path")
// app.use(express.json());
// app.use(express.urlencoded({extended: true}));
// app.use(express.static(path.join(__dirname,'public')));
// app.set('view engine', 'ejs');

// app.get("/", function(req,res){
// res.render("index")
// })

// app.get("/page", function(req,res){
//     res.render("page")
//     })
    // Below example is dynamic route - username ki jagha per kuch bhi likh sakte hai per / ke bad : lagana jaruri hai or is route per jo bhi open hoga wo her new ke liye hoga matalab ki ispe jo bhi file open hogi wo shirf ik hogi jo ki " index" hai 
    // app.get("/:username", function(req,res){
    //     res.send(`<h1>welcome dear - ${req.params.username}</h1>`);
    //     })

    //     app.get("/page/:username", function(req,res){
    //         res.send(`<h1>welcome dear - ${req.params.username}</h1>`);
    //         })
    //         app.get("/page/ok/:username", function(req,res){
    //             res.send(`<h1>welcome dear - ${req.params.username}</h1>`);
    //             })

// app.listen(3000, function(){
//     console.log("Server is running on port number");
// })




// //<br>

// const fs=require("fs")
// const express=require("express")
// const app=express();
// const path=require("path")
// app.use(express.json())
// app.use(express.urlencoded({extended:true}))
// app.use("view engine", "ejs")
// app.use(express.static(path.join(__dirname,"public")))




// app.get("/", function(req,res){
//     res.render("index")
// })
// app.get("/profile", function(req,res){
//     res.render("page")
// })
// app.get("/page/:hai", function(req,res){
//     res.send(req.params.hai)
// })

// app.listen(3000,function(){
//     console.log("Server chal rha hai ")

// })





// app.get("/", function(req,res){
//     fs.readdir(`./files`, function(err, files){
    //      res.render("index", {files:files})
    //     })
    // })
    // app.post('/p', function(req,res){
        // fs.writeFileSync(`./files/${req.body.title.split(' ').join('')}.txt`, req.body.task, function(err){
//     if (err) throw err;
//     else{
    //         res.redirect("/")
    //     }
    
    // })
// })

//     const express =require("express")
//     const app=express()
//     const fs=require("fs")
//     const path =require("path")
//     app.use(express.json());
//     app.use(express.urlencoded({extended: true}));
//     app.use(express.static(path.join(__dirname,'public')));
//     app.set('view engine', 'ejs');

    
// app.listen(3000)


// let size=prompt("Enter the size of an Array")
// let num=prompt("Enter the number of an Array or Elements")
// let arr=[];
// for(let i=0; i<size; i++){
// arr.append[num]
// }






// const mongoose=require("mongoose")

// mongoose.connect("monogodb://127.0.0.1/27017:/mynongoname")

// const userSchema =mongoose.schema ({
// name:string,
// email:string,
// age:number 

// })
// module.exports=mongoose.model("user",userSchema)


// const modules=require("./mymodule.js")

// app.get("/page", async function(req,res){
//     let  userdata  = await modulec.create({
//         name:"Ram",
//         email:"ramgopal ji",
//         age:39

//     })
//     document.write(`Now user is : ${userdata}`)
// })







//<br>



