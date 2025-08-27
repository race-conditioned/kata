// Kata 031: folding practice

function outer() {
  console.log("Start outer");

  function innerA() {
    console.log("Inside inner A");
    if (true) {
      console.log("Deep nested A");
    }
  }

  function innerB() {
    console.log("Inside inner B");
    for (let i = 0; i < 3; i++) {
      console.log("Loop B", i);
    }
  }

  innerA();
  innerB();
  console.log("End outer");
}
