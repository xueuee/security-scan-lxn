async function calculate(operation) {
  const num1 = document.getElementById("num1").value;
  const num2 = document.getElementById("num2").value;
  const resultDiv = document.getElementById("result");

  if (num1 === "" || num2 === "") {
    resultDiv.className = "error";
    resultDiv.textContent = "Please enter both numbers";
    return;
  }

  try {
    const response = await fetch("/calculate", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({
        num1: parseFloat(num1),
        num2: parseFloat(num2),
        operation: operation
      })
    });
    const data = await response.json();

    if (response.ok) {
      resultDiv.className = "";
      resultDiv.textContent = "Result: " + data.result;
    } else {
      resultDiv.className = "error";
      resultDiv.textContent = "Error: " + data.error;
    }
  } catch (error) {
    resultDiv.className = "error";
    resultDiv.textContent = "Connection error";
  }
}

document.querySelectorAll("button[data-operation]").forEach(function (button) {
  button.addEventListener("click", function () {
    calculate(button.dataset.operation);
  });
});
