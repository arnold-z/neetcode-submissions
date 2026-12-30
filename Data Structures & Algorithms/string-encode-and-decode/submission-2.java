class Solution {

    public String encode(List<String> strs) {
        String encodedString = "";
        for (String str : strs) {
            encodedString += str;
            encodedString += "æ";
        }
        return encodedString;
    }

    public List<String> decode(String str) {
        List<String> result = new ArrayList<>();
        String delimiter = "æ";
        char delimiterChar = delimiter.charAt(0);
        String currentString = "";
        for (int i = 0; i < str.length(); i++) {
            if (str.charAt(i) == delimiterChar) {
                result.add(currentString);
                currentString = "";
            } else {
                currentString += str.charAt(i);
            }
        }
        return result;
    }
}
