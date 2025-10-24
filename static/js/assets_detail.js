 function showDetails() {
    // 发起 Ajax 请求获取数据
    $.ajax({
        url: "{% url 'assets:hardware_detail' %}", // 后端处理数据的URL
        method: "GET", // 使用GET请求
        dataType: "json", // 指定预期的数据类型为JSON
        success: function (data) {
            // 数据已经是JSON对象，不需要再解析
            var modalContentPlaceholder = document.getElementById("modalContentPlaceholder");
            // modalContentPlaceholder.innerHTML = "<p>资产类型: " + data.data.asset_id + "</p>" +
            //                                     "<p>名字: " + data.data.asset_name + "</p>" +
            //                                     "<p>序列号sn: " + data.data.asset_type + "</p>" +
            //                                     "<p>管理ip: " + data.data.purchase_date + "</p>" +
            //                                     "<p>购买日期: " + data.data.purchase_date + "</p>" +
            //                                     "<p>过保日期: " + data.data.purchase_date + "</p>" +
            //                                     "<p>价格: " + data.data.purchase_date + "</p>" +
            //                                     "<p>CPU型号: " + data.data.purchase_date + "</p>" +
            //                                     "<p>物理CPU个数: " + data.data.purchase_date + "</p>" +
            //                                     "<p>CPU核数: " + data.data.purchase_date + "</p>" +
            //                                     "<p>RAM_sn: " + data.data.purchase_date + "</p>" +
            //                                     "<p>RAM制造厂商: " + data.data.purchase_date + "</p>" +
            //                                     "<p>RAM插槽: " + data.data.purchase_date + "</p>" +
            //                                     "<p>RAM大小: " + data.data.purchase_date + "</p>" +
            //                                     "<p>RAM大小: " + data.data.purchase_date + "</p>" +
            //                                     "<p>RAM大小: " + data.data.purchase_date + "</p>" +
            //                                     "<p>RAM大小: " + data.data.purchase_date + "</p>" +
            //                                     "<p>RAM大小: " + data.data.purchase_date + "</p>" +
            //                                     "<p>RAM大小: " + data.data.location + "</p>";
            var html = "<h2>详情</h2>";

            for (var key in data.data) {
                if (data.data.hasOwnProperty(key)) {
                    html += "<p>" + key + ": " + data.data[key] + "</p>";
                }
            }

            modalContentPlaceholder.innerHTML = html;
            // 显示遮罩层
            $('#modal').css('display', 'block');
        },
        error: function () {
            // 处理错误情况
            alert("无法获取数据。");
        }
    });
}
        // JavaScript 直接嵌入到 <script> 标签中
        const showDetailsBtn = document.getElementById('showDetailsBtn');
        const modal = document.getElementById('modal');
        const closeBtn = document.getElementById('closeBtn');

        showDetailsBtn.addEventListener('click', showDetails);

        closeBtn.addEventListener('click', () => {
            modal.style.display = 'none';
        });

        window.addEventListener('click', (event) => {
            if (event.target == modal) {
                modal.style.display = 'none';
            }
        });