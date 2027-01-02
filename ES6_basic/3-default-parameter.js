export default function getSumOfArguments(...args) {
  let total = 0;

  for (const arg of args) {
    total += arg;
  }

  return total;
}
