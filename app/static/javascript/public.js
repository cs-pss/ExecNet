function bindAcceptForm() 
{
    var form = document.getElementById("accept-form");
    if (form) 
	{
        form.onsubmit = function(e) 
		{
            e.preventDefault();
            var xhr = new XMLHttpRequest();
            xhr.open("POST", "/accept-invite", true);
            xhr.setRequestHeader("Content-Type", "application/x-www-form-urlencoded");

            xhr.onreadystatechange = function() 
			{
				if(xhr.readyState === 4) 
				{
					if(xhr.status === 200 && xhr.responseText.includes("Account activated")) 
					{
						alert("Account activated!");
						window.location.href = "/login";
					} 
					else 
						document.getElementById("accept-response").innerHTML = xhr.responseText;
				}
            };

            var data = [];
            var inputs = form.querySelectorAll("input");
            inputs.forEach(function(input) 
			{
                data.push(encodeURIComponent(input.name) + "=" + encodeURIComponent(input.value));
            });

            xhr.send(data.join("&"));
        };
    }
}
