

Robot Framework ek keyword-driven, open-source automation framework

Test Case
   ↓
Keywords
   ↓
Python Library / Robot Library
   ↓
Actual action
   ↓
System / API / CLI / Browser / Device

Robot Framework + Libraries = Automation solution

Robot Framework
      |
      +--- SeleniumLibrary → Web automation
      |
      +--- RequestsLibrary → REST API
      |
      +--- SSHLibrary → SSH
      |
      +--- DatabaseLibrary → Database
      |
      +--- Custom Python Library → Your own automation


*** Settings ***
    Yahan libraries, resources, setup/teardown etc. define kar sakte ho.
    Library
    = functionality/implementation
    → external/implemented functionality

    Resource
    = reusable Robot-level keywords/variables
    -> apne project ke reusable keywords/variables

    Library    SeleniumLibrary
    Library    RequestsLibrary
    Library    MyLibrary.py       
     #custom library Robot automatically snake_case → #space-separated keyword samajh leta hai.
    Resource    common.resource    #.resource ya .robot
    Resource    keywords.robot

*** Variables ***
${var}       → Scalar      → single value
@{list}      → List        → multiple values
&{dict}      → Dictionary  → key-value pairs
${var}[0]    → List/Dict item access

@{fruits}    apple  banana  mango  orange   pear   grape
&{person}    name=shashwat  age=25  city=indore
${name}    shashwat

*** Test Cases ***
Login Test
    [Tags]    smoke    regression

*** Keywords ***

Keyword ek reusable action hai.

Should Be Equal As Integers    ${result}    30


================

from robot.api.deco import keyword

Public Python methods automatically become Robot keywords by default; @keyword is used when we need explicit keyword naming or additional keyword metadata.

class MyLibrary:

    @keyword("Check Kubernetes Pod")
    def get_pod_status(self, pod_name):
        return "Running"


from robot.api import logger

def check_pod():
    logger.info("Checking Kubernetes pod")
    return "Running"



RUN :
robot --include smoke tests/


parallel execution
Robot Framework ke core execution mein parallel execution built-in nahi hai. Commonly Pabot use kiya jata hai.
pabot --processes 4 tests/



#
fixtures:
provides a defined, reliable and consistent context for the tests. This could include environment (for example a database configured with known parameters) or content (such as a dataset). 