function loadClientFeature(feature) {
    const xhr = new XMLHttpRequest();
    xhr.open("GET", "/client/load/" + feature, true);

    xhr.onreadystatechange = function() 
	{
        if (xhr.readyState === 4) 
		{
            const contentArea = document.getElementById("client-content-area");

            if (xhr.status === 200) 
			{
                contentArea.innerHTML = xhr.responseText;

                if (feature === "command_shell") 
				{
                    bindShellLogic();
                    bindCommandSuggester();
                }
                if (feature === "script_execution") 
					bindScriptExecutor();
                if (feature === "file_upload") 
					bindFileUploader();
            } 
			else 
                contentArea.innerHTML = `<p style="color:red;"><strong>${xhr.responseText}</strong></p>`;
        }
    };

    xhr.send();
}

function bindShellLogic() 
{
	const socket = io({secure : true});
	const input = document.getElementById("input");
	const output = document.getElementById("output");

	input.addEventListener("keydown", function(event)
		{
			if(event.key === "Enter")
			{
				let command = input.value;
				socket.emit("command", command);
				output.innerText = output.innerText + "$ " + command + "\n";
				input.value = "";
			}
		}
	);

	socket.on("response", function(message)
		{
			output.innerText = output.innerText + message + "\n";
			output.scrollTop = output.scrollHeight;
		}
	);

	socket.on("exit", function()
		{
			output.innerText = output.innerText + "\n[SESSION ENDED]\n";
			input.disabled = true;
		}
	);
}

function bindScriptExecutor() 
{
    const form = document.getElementById("script-form");
    const output = document.getElementById("scriptOutput");
    if (!form || !output) return;

    form.onsubmit = function(event) 
	{
        event.preventDefault();

        const formData = new FormData(form);

        const xhr = new XMLHttpRequest();
        xhr.open("POST", "/client/execute-script", true);  // ✅ updated route

        xhr.onreadystatechange = function() 
		{
            if (xhr.readyState === 4) 
			{
                if (xhr.status === 200) 
				{
                    try 
					{
                        const response = JSON.parse(xhr.responseText);
                        output.innerText = response.output;
                    } 
					catch (err) 
					{
                        output.innerText = "Invalid response format.";
                    }
                } 
				else 
				{
                    output.innerText = "Error: " + xhr.statusText;
                }
            }
        };

        xhr.send(formData);
    };
}

function bindFileUploader() 
{
    const form = document.getElementById("uploadFile");
    const status = document.getElementById("status");
    if (!form || !status) return;

    form.onsubmit = function(event) 
	{
        event.preventDefault();

        const formData = new FormData(form);
        const xhr = new XMLHttpRequest();
        xhr.open("POST", "/client/upload-file", true);

        xhr.onload = function() 
		{
            if (xhr.status === 200) 
			{
                status.innerText = xhr.responseText;
            } 
			else 
			{
                status.innerText = "UPLOAD FAILED! ERROR: " + xhr.status;
            }
        };

        xhr.send(formData);
    };
}

function bindCommandSuggester() 
{
    const form = document.getElementById("suggest-form");
    const input = document.getElementById("suggest-input");
    const output = document.getElementById("suggest-output");
    if (!form || !input || !output) 
		return;

    form.onsubmit = function(event) 
	{
        event.preventDefault();

        const query = input.value.trim();
        if (!query) return;

        const xhr = new XMLHttpRequest();
        xhr.open("POST", "/client/suggest-command", true);
        xhr.setRequestHeader("Content-Type", "application/json");

        xhr.onreadystatechange = function() 
		{
            if (xhr.readyState === 4) 
			{
                if (xhr.status === 200) 
				{
                    try 
					{
                        const response = JSON.parse(xhr.responseText);
                        output.innerText = response.command || "No suggestion found.";
                    } 
					catch (err) 
					{
                        output.innerText = "Invalid response format.";
                    }
                } 
				else 
				{
                    output.innerText = "Error: " + xhr.statusText;
                }
            }
        };

        xhr.send(JSON.stringify({ query }));
    };
}
