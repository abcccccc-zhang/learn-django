 function toggleElementDisplay(elementId) {
    var element = document.getElementById(elementId);
    if (element.style.display === "none" || element.style.display === "") {
        element.style.display = "block";
    } else {
        element.style.display = "none";
    }
}
document.getElementById("harwardtoggleBusiness").addEventListener("click", function() {
    toggleElementDisplay("harwardcollapseBusiness");
});
// 获取设备类型选择框和字段容器
// 获取后端返回的设备类型，假设在后端将其存储在变量deviceType中



function resetpass(assetId,selectedValue){
    var elementsToCheck = ["server", "networkdevice", "storagedevice", "securitydevice"];
    var form = document.getElementById("serverForm");
    var elements = new Array();
    var map1 = new Map();
    var tagElements = form.getElementsByTagName('input');
    // var tagElements = document.querySelector('div[name="123"]');
    for (var j = 0; j < tagElements.length; j++) {
        if (tagElements[j].getAttribute("name") != "csrfmiddlewaretoken" && tagElements[j].getAttribute("id") != "submit-button"
       ) {
            elements.push(tagElements[j].value);
            map1.set(tagElements[j].getAttribute("id"), tagElements[j].value)
        }
    }
    // 获取<select>元素

console.log("选定的资产类型值: " + selectedValue);
    // console.log(map1)
        var sn=document.getElementById("asset_sn").value
        var submit_flag=1
        //判空
        if((sn.length==0)){
            submit_flag=0
            alert("请把信息填写完整！")
        }
        //发起请求
            if(submit_flag==1)
        {
            $.ajax({
                alert(message) {
                    alert("asdasd")
                },
                type: "POST",
                url:"update/"+assetId,
                contentType: "application/json", // 设置请求头的 Content-Type
                data: JSON.stringify({settype:selectedValue,map1:Object.fromEntries(map1) }), // 将 map 转换为键值对对象，并转换为 JSON 字符串
                success: function (data) {
                    if (data.success==true)
                    {
                        alert("添加成功！")
                        window.open("/hardware",'_self')
                    }
                    else
                    {

                        alert(data.data)
                        console.log(data.data)
                        window.open("/hardware/add/",'_self')
                    }
                },
                error: function (xhr, type, errorThrown) {
                    // print("ajax请求失败！")
                }
            })
        }
        // alert(submit_flag)
    }
