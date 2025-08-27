// Kata 053: Treesitter sample code

function greet(name: string) {
  const message = `Hello, ${name}!`;
  console.log(message);
}

function sum(arr: number[]): number {
  return arr.reduce((a, b) => a + b, 0);
}

export function main() {
  const users = ["Alice", "Bob", "Charlie"];
  for (const u of users) {
    greet(u);
  }
  console.log("Total letters:", sum(users.map((u) => u.length)));
}
