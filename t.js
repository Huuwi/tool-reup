const fs = require('fs');
const data = require('./a.json');

let value = data.value;

value = value.map(v => v.name);

fs.writeFileSync('output.json', JSON.stringify(value, null, 2));

//b!2aDrYq79w0uir-vtNwcedlz0sGXQDw5JkrKj-lVWiE2nOXJePfmeQ5S-dnRRnewe