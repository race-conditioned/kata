// Kata 065: LSP refactor demo

function greet(name: string): string {
  return `Hello, ${name}!`;
}

export function run() {
  console.log(greet("Alice"));
  console.log(greet("Bob"));
  console.log(greet("Charlie"));
}
