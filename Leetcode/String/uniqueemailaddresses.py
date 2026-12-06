import re

class Solution(object):
    def numUniqueEmails(self, emails):
        """
        :type emails: List[str]
        :rtype: int
        """
        unique_emails = {}

        for email in emails:
            [localname, domain_name] = email.split('@')
            if '.' in localname:
                localname = re.sub('[.]', '', localname)
            if '+' in localname:
                localname = localname.split('+')[0]
                email = f'{localname}@{domain_name}'
                unique_emails.setdefault(email, 1)
            unique_emails.setdefault(email, 1)
        return len(unique_emails)


emails = ["a@leetcode.com","b@leetcode.com","c@leetcode.com"]
solution = Solution()
count = solution.numUniqueEmails(emails)
print(count)
