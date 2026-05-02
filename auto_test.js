const example = require("./debug/jsdir/example.node");

example.foo_int = 2;
example.foo_double = 3;
let sum = example.foo_int + example.foo_double;
console.log("   javascript foo_int:    " + example.foo_int.toString());
console.log("   javascript foo_double: " + example.foo_double.toString());
console.log("   javascript sum:        " + sum.toString());
