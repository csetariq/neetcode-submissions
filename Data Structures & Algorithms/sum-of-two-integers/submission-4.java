class Solution {
    public int getSum(int a, int b) {
        int sum = a ^ b;
        int carry = (a & b) << 1;
        while (carry != 0) {
            int temp = sum ^ carry;
            carry = (sum & carry) << 1;
            sum = temp;
        }

        return sum;
    }
}
