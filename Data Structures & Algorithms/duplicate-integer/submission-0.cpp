#include <vector>
#include <unordered_set>
using namespace std;

class Solution
{
public:
  bool
  hasDuplicate (vector<int> &nums)
  {
    unordered_set<int> seen;
    for (auto &n : nums)
      {
        if (seen.find (n) != seen.end ())
          return true;
        seen.insert (n);
      }
    return false;
  }
};