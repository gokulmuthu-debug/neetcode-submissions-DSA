/**
 * Definition for singly-linked list.
 * struct ListNode {
 *     int val;
 *     ListNode *next;
 *     ListNode() : val(0), next(nullptr) {}
 *     ListNode(int x) : val(x), next(nullptr) {}
 *     ListNode(int x, ListNode *next) : val(x), next(next) {}
 * };
 */

class Solution {
public:
    ListNode* add(ListNode* l1, ListNode* l2, int& carry)
    {
        if(!l1 && !l2)
        {
            if(!carry) return NULL;
            ListNode* res=new ListNode(1); carry=0;
            return res;
        }
        ListNode* res=new ListNode();
        if(l1) res->val+=l1->val;
        if(l2) res->val+=l2->val;
        if(carry){res->val+=carry; carry=0;}
        if(res->val>9){carry=1; res->val=res->val%10;}
        if(l1 && !l2) res->next=add(l1->next, l2, carry);
        else if(!l1 && l2) res->next=add(l1, l2->next, carry);
        else res->next=add(l1->next, l2->next, carry);
        return res;
    }
    ListNode* addTwoNumbers(ListNode* l1, ListNode* l2) {
        int carry=0;
        return add(l1, l2, carry);
    }
};
