let video_id
const form=document.getElementById("url-form")

form.addEventListener("submit",async function(event){
    event.preventDefault()

    const url=document.getElementById("url").value
    const data={
        url:url
    }
    const response = await fetch("/chat",{
        method:"POST",

        headers: {
            "Content-Type": "application/json"
        },
        body:JSON.stringify(data)
    })
    const result=await response.json()
    video_id=result.video_id
    console.log(video_id)
    window.location.href=`/chat/${video_id}`
})