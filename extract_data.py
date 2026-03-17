from lxml import html, etree
import os
from parse_using_xpath import xpath_data
from parsel import Selector
import json

## get html content using url

# def read_html_content(url):
#     headers = {
#         "User-Agent": "Mozilla/5.0"
#     }
#     response = requests.get(url, headers=headers)
#     tree = html.fromstring(response.text)

#     # convert to formatted HTML
#     formatted_html = etree.tostring(tree, pretty_print=True, encoding="unicode")
#     with open("wendys_html_content.html", "w", encoding="utf-8") as f:
#         f.write(formatted_html)
#     return formatted_html


## get html content using direct file

def read_html_content(file_name):
    current_working_dir = os.getcwd()
    file_path = f"{current_working_dir}/{file_name}"
    with open(file_path, "r", encoding='utf-8') as f :
        html_content = f.read()
    return html_content

def extract_data_from_html(html_content):
    product_list = []
    tree = html.fromstring(html_content)
    milk_data = tree.xpath(xpath_data.get("amul_gold_data"))
    milk_data_dict = json.loads(milk_data)
    data = Selector(json.dumps(milk_data_dict))
    amul_gold_data={}
    amul_gold_data["Product_Name"]=data.jmespath("[0].name").get()

    amul_gold_data["Brand_Name"]=data.jmespath("[0].brand.name").get()

    amul_gold_data["Product_Id"]=data.jmespath("[0].sku").get()

    amul_gold_data["Description"]=data.jmespath("[0].description").get()

    img= data.jmespath("[0].image").getall()
    amul_gold_data["Images"]=json.dumps(img)

    amul_gold_data["Category"]=data.jmespath("[0].category").get()   

    amul_gold_data["Rating"]=data.jmespath("[0].aggregateRating.ratingValue").get()

    amul_gold_data["Review_Count"]=data.jmespath("[0].aggregateRating.reviewCount").get()

    amul_gold_data["Rating_Count"]=data.jmespath("[0].aggregateRating.ratingCount").get()

    amul_gold_data["Price"]=data.jmespath("[0].offers.price").get()

    amul_gold_data["Currency"]=data.jmespath("[0].offers.priceCurrency").get()

    amul_gold_data["Avl_Url"]=data.jmespath("[0].offers.availability").get()

    amul_gold_data["Item_Condition"]=data.jmespath("[0].offers.itemCondition").get()
    return_policies_data={
        "Url":data.jmespath("[0].offers.hasMerchantReturnPolicy.url").get(),
        "Descrition":data.jmespath("[0].offers.hasMerchantReturnPolicy.description").get(),
        "Applicable_Country":data.jmespath("[0].offers.hasMerchantReturnPolicy.applicableCountry").get(),
        "Return_Category":data.jmespath("[0].offers.hasMerchantReturnPolicy.returnPolicyCategory").get()
    }

    amul_gold_data["Return_Policy"]=json.dumps(return_policies_data)
    product_list.append(amul_gold_data)
    return product_list
    