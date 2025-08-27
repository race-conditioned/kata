// Kata 038: tags sample file

export function add(a: number, b: number): number {
  return a + b;
}

export function multiply(a: number, b: number): number {
  return a * b;
}

export function greet(name: string): string {
  return `Hello, ${name}!`;
}

function main() {
  console.log(add(2, 3));
  console.log(multiply(4, 5));
  console.log(greet("Alice"));
}

main();
