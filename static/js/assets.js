 function showInputField() {
    var selectedValue = document.getElementById("setstype-select").value;
    var assetInputs = {
        "server": document.getElementById("server"),
        "networkdevice": document.getElementById("networkdevice"),
        "storagedevice": document.getElementById("storagedevice"),
        "securitydevice": document.getElementById("securitydevice")
    };
    // 遍历对象并显示或隐藏相应的输入框
    for (var assetType in assetInputs) {
        if (assetType === selectedValue) {
            assetInputs[assetType].style.display = "block";

        } else {
            assetInputs[assetType].style.display = "none";
        }
    }
}
 function toggleElementDisplay(elementId) {
    var element = document.getElementById(elementId);
    if (element.style.display === "none" || element.style.display === "") {
        element.style.display = "block";
    } else {
        element.style.display = "none";
    }
}

// document.getElementById("toggleBusiness").addEventListener("click", function() {
//     toggleElementDisplay("collapseBusiness");
// });
document.getElementById("harwardtoggleBusiness").addEventListener("click", function() {
    toggleElementDisplay("harwardcollapseBusiness");
});
document.getElementById("server_toggle").addEventListener("click", function() {
    toggleElementDisplay("server_collapse");
});
document.getElementById("net_toggle").addEventListener("click", function() {
    toggleElementDisplay("net_collapse");
});
document.getElementById("storage_toggle").addEventListener("click", function() {
    toggleElementDisplay("storage_collapse");
});
document.getElementById("secur_toggle").addEventListener("click", function() {
    toggleElementDisplay("secur_collapse");
});
function resetpass(){
    var cpu = {
   cpu_model:document.getElementById('cpu_model').value,
   cpu_count:document.getElementById('cpu_count').value,
   cpu_logic_count:document.getElementById('cpu_logic_count').value
}
var disk = {
    disk_sn:document.getElementById('disk_sn').value,
    disk_slot:document.getElementById('disk_slot').value,
    disk_model:document.getElementById('disk_model').value,
    disk_manufacturer:document.getElementById('disk_manufacturer').value,
    disk_size:document.getElementById('disk_size').value,
    disk_interface_type:document.getElementById('disk_interface_type').value

}
var nic={
    nic_name:document.getElementById('nic_name').value,
    nic_model:document.getElementById('nic_model').value,
    nic_mac:document.getElementById('nic_mac').value,
    nic_ip:document.getElementById('nic_ip').value,
    nic_mask:document.getElementById('nic_mask').value,
    nic_bonding:document.getElementById('nic_bonding').value,
}
var ram={
        ram_sn:document.getElementById('ram_sn').value,
        ram_model:document.getElementById('ram_model').value,
        ram_manufacturer:document.getElementById('ram_manufacturer').value,
        ram_slot:document.getElementById('ram_slot').value,
        ram_size:document.getElementById('ram_size').value,

}
// 创建厂商信息对象
var manufacturerData = {
  manu_name: document.getElementById('manu_name').value,
  support_phone: document.getElementById('support_phone').value
};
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
var selectElement = document.getElementById("setstype-select");
// 获取选定的值
var selectedValue = selectElement.value;
console.log("选定的资产类型值: " + selectedValue);
    // console.log(map1)
        var sn=document.getElementById("asset_sn").value
        var manage_ip=document.getElementById("manage_ip").value
        var manage_passwd=document.getElementById("manage_passwd").value
        var submit_flag=1
        //判空
        if((sn.length==0)){
            submit_flag=0
            alert("请把信息填写完整！")
        }
        if (manage_ip.trim() === "") {
    submit_flag = 0;
    alert("管理IP不能为空！");
}

if (manage_passwd.trim() === "") {
    submit_flag = 0;
    alert("管理密码不能为空！");
}
        //发起请求
            if(submit_flag==1)
        {
            $.ajax({
                alert(message) {
                    alert("asdasd")
                },
                type: "POST",
                url:"/hardware/add/",
                contentType: "application/json", // 设置请求头的 Content-Type
                data: JSON.stringify({settype:selectedValue,map1:Object.fromEntries(map1)}), // 将 map 转换为键值对对象，并转换为 JSON 字符串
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
