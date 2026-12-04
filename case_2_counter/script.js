const MIN_VALUE = -10;
const MAX_VALUE = 10;

const result = document.querySelector("#result");
const minusButton = document.querySelector("#minus");
const plusButton = document.querySelector("#plus");
const message = document.querySelector("#message");

let value = 0;

function render() {
  result.textContent = value;
  result.className = "result";

  if (value > 0) {
    result.classList.add("result--positive");
  } else if (value < 0) {
    result.classList.add("result--negative");
  } else {
    result.classList.add("result--zero");
  }

  plusButton.disabled = value === MAX_VALUE;
  minusButton.disabled = value === MIN_VALUE;
  message.textContent =
    value === MAX_VALUE || value === MIN_VALUE
      ? "Вы достигли экстремального значения"
      : "";
}

plusButton.addEventListener("click", () => {
  if (value < MAX_VALUE) {
    value += 1;
    render();
  }
});

minusButton.addEventListener("click", () => {
  if (value > MIN_VALUE) {
    value -= 1;
    render();
  }
});

render();
