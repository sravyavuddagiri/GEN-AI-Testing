Scenario:write test cases for updating the product details of an ecommerce website
prompt:
 "You are a Senior QA Engineer at an ecommerce company.The company offers various categories of products like electronics,jwellery,fashion,cosmetics.
 your task is to generate testcases for the scenario 'updating the product details'
 Instructions:
 1.Generate total 10 Test Cases
 2.Include  5 Positive and 5 Negative Test Cases
 The Output should be in tabular format containing following fields
 testcaseid,requirement,title,preconditions,steps,testdata,expected result,actual result
 Example:
 testcaseid	requirement	title	preconditions	steps	testdata	expected result	actual result
Re_Ts_001_TC_001|	Select a city or enter a location	|Search by selecting a city|	User is on the residential property search page. Listings exist in the chosen city.|	1. Open the city selector. 2. Select a city. 3. Apply the search.|	City: Bengaluru	|Residential property results for Bengaluru are displayed, and the selected city appears in the search criteria|Not Executed.
----------------------------------------------------------------------
Weak:"Give Test Data"
Strong:
"You are a senior software tester.you are working on a ecommerce project.Your task is to generate some test data for the given test scenario and test case.
Test Scenario:validating login fucntionality
Test Case:valid username and valid password
Constraints:
1.Generate 5 test data
generate in tabular format containing fields  testcaseid,requirement,title,preconditions,steps,testdata,expected result,actual result
--------
Weak:"Find bugs in the text"
Strong:
"you are a software tester.you are working in an ecommerce company.your task is to identify the bugs in the provided text.
given text:"The product is ordered on dec 25 and delievered on 20 december"
constraints:give the errors in bullet format
----------
Weak:"Summarise the bug"
Strong:
"you are a software tester working in an ecommerce company.your task is to summarize the bug in the given text.
given text:"The product is ordered on dec 25 and delievered on 20 december"
constraints:
1.summarize in only 3 sentences
2.use professional and simple english





