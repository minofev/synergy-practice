const firstInput = document.querySelector("#first-number");
const secondInput = document.querySelector("#second-number");
const result = document.querySelector("#result");
const display = document.querySelector(".display");
const operationButtons = document.querySelectorAll("[data-operation]");

const NUMBER_PATTERN = /^[-+]?\d+(\.\d+)?$/;

const operations = {
  sum: (first, second) => first + second,
  subtract: (first, second) => first - second,
  multiply: (first, second) => first * second,
  divide: (first, second) => {
    if (second === 0) {
      throw new Error("На ноль делить нельзя");
    }
    return first / second;
  },
};

function readNumber(input) {
  const normalizedValue = input.value.trim().replace(",", ".");
  if (normalizedValue === "") {
    throw new Error("Введите оба числа");
  }

  if (!NUMBER_PATTERN.test(normalizedValue)) {
    throw new Error("В полях должны быть только числа");
  }
  return Number(normalizedValue);
}

function calculate(operationName) {
  try {
    const first = readNumber(firstInput);
    const second = readNumber(secondInput);
    const value = operations[operationName](first, second);

    result.textContent = Number.isInteger(value)
      ? String(value)
      : String(Number(value.toFixed(8)));
    display.classList.remove("display--error");
  } catch (error) {
    result.textContent = error.message;
    display.classList.add("display--error");
  }
}

operationButtons.forEach((button) => {
  button.addEventListener("click", () => calculate(button.dataset.operation));
});
