from PIL import Image
Image.open('/testbed/data/company_budget.jpg').convert('RGB').save('/testbed/data/company_budget_rgb.png')
Image.open('/testbed/data/company_trading_records.jpg').convert('RGB').save('/testbed/data/company_trading_records_rgb.png')
print('done')
