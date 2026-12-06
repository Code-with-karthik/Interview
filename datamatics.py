"""
class A:
    def method1(self):
        print("Method 1 in class A")
 
    def common_method(self):
        print("Common method in class A")
 
class B():
    def method1(self):
        print("Method 1 in class B")
 
    def common_method(self):
        print("Common method in class B")
 
class C(A, B):
    def __init__(self):
        super().__init__()
        print("Initializing class C")
 
    def specific_method(self):
        print("Specific method in class C")
 
c_instance = C()
c_instance.method1() 
c_instance.common_method()     
c_instance.specific_method()

Write a function which takes start and end number. returns a number whose summation of factorial of integers equals to same number. 
Example 145 --> 1! + 4! + 5!= 145
User Recursion.
 
Formula for the factorial of n:
n!= n x (n-1) x (n-2) ... x 1

Check the number is greater than 9
Split the number 
Find factorial for each number
Sum up the factorials of all number
Compare it with the initial  number
Check  for the equality

def split_i(i):
    split_value = i % 10
    if split_value:
        yeild split_value

def find_valid_fact(start, end):
    for i in range(start, end+1):
        if i > 9:
            integer = split_i(i)
            sum_factorials += fact(integer)
            if i == sum_factorials:
                return True
            return False
    

UserTypes: Buyer, Seller
 
A Buyer can purchase products from a Seller.
Each order can contain multiple product with different quantity.
Buyer can leave rating and review for the purchased products, attaching multiple images with each review.
Additionally, Sellers can respond to these reviews.
 
Design the database schema to support these requirements, considering scalability, efficiency, and data integrity.

Write ORM Queries for:
1. List all reviews for a particular product, including the buyer's username, review content, and attached images.
    product = Product.objects.get(id=product_id)
    customer_reviews = Customer_review.objects.filter(product=product)
    for customer_review in customer_reviews:
        
2. Find the average rating of a product based on its reviews.
    prod_rat = customer_reviews.annotate(avg_rating=AVG(rating))
    prod_rat.__avg_rating

3. Find the highest-rated product sold

User()
    FN
    LN
    EMAIL
    PHONE
    ROLE=(Buyer, Seller)

Product():
    Name
    Price
    Company
    seller -> Foriegnkey(User)

Order():
    Buyer -> Foriegnkey(User)
    Product -> Foriegnkey(Product)
    quantity->Integer
    order_placed_date

Purchase():
    order -> Foriegnkey(Order)
    tranaction_status -> Paid, incompelete, failed
    purchased_date

Customer_review():
    Buyer -> Foriegnkey(User)
    customer_comments
    rating -> integer
    images -> image_field(path)
    comment_date

review_images():
    Customer_review -> Foriegnkey(Customer_review)
    images -> image_field(path)

Sellers_Comments():
    Seller -> Foriegnkey(User)
    Customer_review -> Foriegnkey(Customer_review)
    seller_response 
    response_date
        

Write ORM Queries for:
1. List all reviews for a particular product, including the buyer's username, review content, and attached images.
2. Find the average rating of a product based on its reviews.
3. Find the highest-rated product sold by a particular seller.
"""

