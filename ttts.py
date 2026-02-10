spcmcountry_code = {'india': '0091','australia':"0025" , 'nepal':'00977'}
print("Country code for india - ")
print(spcmcountry_code.get('india ', 'error 404'))
print("country code for japan - ")
print(spcmcountry_code.get('japan','error 606'))