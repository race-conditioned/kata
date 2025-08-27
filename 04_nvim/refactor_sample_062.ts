// Kata 062: manual refactoring in TypeScript

var userId = 1;

function getUserData(id: number): string {
  return `User data for ${id}`;
}

console.log(getUserData(userId));

var anotherId = 2;
console.log(getUserData(anotherId));
