function loadContent(section) 
{
    var xhr = new XMLHttpRequest();
    xhr.open("GET", "/admin/load/" + section, true);

    xhr.onreadystatechange = function() {
        if (xhr.readyState === 4 && xhr.status === 200) {
            document.getElementById("content-area").innerHTML = xhr.responseText;
			if (section === "invite_user") {
                bindInviteForm();
            }
			else if (section === "service_access") {
				bindServiceAccessForm();
			}
        }
    };

    xhr.send();
}

function bindInviteForm() {
    var form = document.getElementById("invite-form");
    if (form) {
        form.onsubmit = function(e) {
            e.preventDefault();

            var xhr = new XMLHttpRequest();
            xhr.open("POST", "/admin/invite", true);
            xhr.setRequestHeader("Content-Type", "application/x-www-form-urlencoded");

            xhr.onreadystatechange = function() {
                if (xhr.readyState === 4) {
                    var responseBox = document.getElementById("invite-response");
                    if (xhr.status === 200) {
                        responseBox.innerHTML = xhr.responseText;
                    } else {
                        responseBox.innerHTML = "<p style='color:red;'>Error: " + xhr.responseText + "</p>";
                    }
                }
            };

            var data = [];
            var inputs = form.querySelectorAll("input, select");
            inputs.forEach(function(input) {
                data.push(encodeURIComponent(input.name) + "=" + encodeURIComponent(input.value));
            });

            xhr.send(data.join("&"));
        };
    }
}

function bindServiceAccessForm() {
    var form = document.getElementById("service-access-form");
    if (form) {
        form.onsubmit = function(e) {
            e.preventDefault();

            var xhr = new XMLHttpRequest();
            xhr.open("POST", "/admin/service-access", true);
            xhr.setRequestHeader("Content-Type", "application/x-www-form-urlencoded");

            xhr.onreadystatechange = function() {
                if (xhr.readyState === 4) {
                    var responseBox = document.getElementById("service-access-response");
                    if (xhr.status === 200) {
                        responseBox.innerHTML = xhr.responseText;
                    } else {
                        responseBox.innerHTML = "<p style='color:red;'>Error: " + xhr.responseText + "</p>";
                    }
                }
            };

            var data = [];
            var inputs = form.querySelectorAll("input");
            inputs.forEach(function(input) {
                if (input.type === "checkbox") {
                    if (input.checked) {
                        data.push(encodeURIComponent(input.name) + "=on");
                    }
                } else {
                    data.push(encodeURIComponent(input.name) + "=" + encodeURIComponent(input.value));
                }
            });

            xhr.send(data.join("&"));
        };
    }
}
