pre_p = ['800-49891-01', '800-50006-01', '800-50007', '800-50008', '800-50010',
         '800-50011-01', '800-50012-01', '800-50339']
         
rev_p = ['C0D000000', 'A0D000000', '', '', '', 'A0D000000', 'A0D000000', '']

new_dict = {}
for key, value in dict(zip(pre_p, rev_p)).items():
    new_dict[key] = "{} {}".format(key, value)

print(new_dict['800-49891-01'])
data ='800-49891-01'
answer_pn = data.split('-')[1]
print(answer_pn)
print(new_dict.keys)
if answer_pn in new_dict.keys:
    pn = new_dict.values()

print(pn)
        