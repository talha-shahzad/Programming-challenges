# Educative.io Challenges

## Two Sum
- [Solution (Python)](two_sum.py)
The approach is use in this is different for what is available online
- They are either using dictionary and providing the swaps for each such as
  {1:1, 6:9, 9:6, 8:8, 0:0}
- They are generating all the numbers in that range for exmaple in hundereds or in thousands or so
### Soltion
I used a different technique form them and keep and simple and easy to understand.
- Filter the string based on the non strobogrammatic numbers such as 23457.
- Circularly swap the numbers starting from both extremes (first one and last one) till the middle one.
- Reverse the string it must be same to be a strobogrammatic number.
