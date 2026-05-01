var fs = require('fs');


"myrenamedfile.txt":
fs.rename('file.txt', 'myrenamedfile.txt', function
(err) {
    if (err) throw err;
    console.log('File Renamed!');
});