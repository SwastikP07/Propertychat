from fastapi import APIRouter
from fastapi.responses import HTMLResponse
from app.models.lead_model import SessionLocal, Lead

router = APIRouter()


# ==========================
# ADMIN DASHBOARD
# ==========================

@router.get("/dashboard")
def dashboard():

    db = SessionLocal()

    leads = db.query(Lead).all()

    db.close()

    rows = ""

    for l in leads:

        status = l.category or "-"

        color = "white"

        if status == "HOT":
            color = "#ef4444"

        elif status == "WARM":
            color = "#f59e0b"

        elif status == "COLD":
            color = "#22c55e"


        rows += f"""

        <tr>

        <td>{l.id}</td>

        <td>{l.name or "-"}</td>

        <td>{l.phone or "-"}</td>

        <td>{l.email or "-"}</td>

        <td>{l.location or "-"}</td>

        <td>{l.property_type or "-"}</td>

        <td>{l.budget or "-"}</td>

        <td>{l.timeline or "-"}</td>

        <td style="color:{color};font-weight:bold">

        {status}

        </td>

        </tr>

        """


    html = f"""

<html>

<head>

<title>CRM Dashboard</title>

<style>

body {{

background:#0f172a;

font-family:Arial;

color:white;

padding:20px;

}}

h1 {{

margin-bottom:20px;

}}

table {{

width:100%;

border-collapse:collapse;

background:#111827;

border-radius:10px;

overflow:hidden;

}}

th,td {{

padding:14px;

border-bottom:1px solid #374151;

text-align:center;

}}

th {{

background:#1e293b;

}}

tr:hover {{

background:#1f2937;

}}

</style>

</head>


<body>

<h1>📊 CRM Dashboard</h1>

<table>

<tr>

<th>ID</th>

<th>Name</th>

<th>Phone</th>

<th>Email</th>

<th>Location</th>

<th>Property</th>

<th>Budget</th>

<th>Timeline</th>

<th>Status</th>

</tr>


{rows}

</table>


</body>

</html>

"""

    return HTMLResponse(content=html)



# ==========================
# CUSTOMER CHAT PAGE
# ==========================

@router.get("/app")
def app():

    html = """
<!DOCTYPE html>
<html>
<head>

<title>PBinny Kakkar & Associates</title>

<style>

body{
margin:0;
background:#0f172a;
font-family:Arial;
display:flex;
justify-content:center;
align-items:center;
height:100vh;
}

.container{
width:420px;
height:700px;
background:#111b21;
display:flex;
flex-direction:column;
border-radius:20px;
overflow:hidden;
box-shadow:0 0 20px black;
}

.header{
background:#202c33;
padding:20px;
font-size:25px;
font-weight:bold;
color:white;
}

.chat{
flex:1;
padding:20px;
overflow-y:auto;
display:flex;
flex-direction:column;
gap:15px;
background:#0b141a;
}

.bot{
align-self:flex-start;
background:#2a3942;
color:white;
padding:12px;
border-radius:15px;
max-width:75%;
white-space:pre-line;
}

.user{
align-self:flex-end;
background:#005c4b;
color:white;
padding:12px;
border-radius:15px;
max-width:75%;
}

.bottom{
display:flex;
padding:10px;
background:#202c33;
}

input{
flex:1;
padding:10px;
border:none;
border-radius:20px;
outline:none;
}

button{
margin-left:10px;
padding:10px 20px;
background:#00a884;
border:none;
border-radius:20px;
color:white;
cursor:pointer;
}

</style>

</head>

<body>

<div class="container">

<div class="header">

Binny Kakkar & Associates

</div>

<div id="chat" class="chat"></div>

<div class="bottom">

<input
id="msg"
placeholder="Type message..."
onkeydown="if(event.key==='Enter'){sendMessage()}"
>

<button onclick="sendMessage()">

Send

</button>

</div>

</div>


<script>

let chat=document.getElementById("chat");


// BOT STARTS IMMEDIATELY
window.addEventListener(
"load",
async ()=>{

try{

let response=await fetch(
"/start-chat"
);

let data=await response.json();

addBot(
data.response
);

}

catch(err){

addBot(
"Server connection error"
);

}

}
);



function addBot(text){

chat.innerHTML +=
"<div class='bot'>"+
text+
"</div>";

chat.scrollTop=
chat.scrollHeight;

}


function addUser(text){

chat.innerHTML +=
"<div class='user'>"+
text+
"</div>";

chat.scrollTop=
chat.scrollHeight;

}



async function sendMessage(){

let input=
document.getElementById(
"msg"
);

let message=
input.value.trim();

if(!message)
return;


addUser(
message
);

input.value="";


let response=
await fetch(

"/webhook",

{

method:"POST",

headers:{
"Content-Type":
"application/json"
},

body:JSON.stringify({

message:message

})

}

);


let data=
await response.json();


addBot(
data.response
);

}

</script>

</body>
</html>

"""

    return HTMLResponse(content=html)