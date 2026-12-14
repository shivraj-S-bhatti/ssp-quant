const bs=require('black-scholes'),r=require('./results.json')
const value=s=>bs.blackScholes(s,95,.25,.2,0,'put')
const shares=(value(100.001)-value(99.999))/.002*100000
console.log("Price and hedge in shares",value(100),shares)
if(Math.abs(value(100)-r.put)>1e-7||Math.abs(shares-r.shares)>.01)throw Error('mismatch')
