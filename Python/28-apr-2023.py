def return_first_sequence():
    userdict = lib.apdicts.userdict
    stepdata = lib.getstepdata()
    stepdata = stepdata['stepdict']['data']['stepdata']
    LOG.info(stepdata)
    mode = lib.get_apollo_mode()
    if 'PROD' in mode:
        sn = userdict['SerNum']

    else:
        if 'MARGIN' in userdict['SerNum'].upper():
            sn = 'TESTMARGIN'
        else:
            sn = 'TEST{}'.format(userdict['SerNum'])

    for key in stepdata:
        result_pass_fail = str(stepdata[key][sn]['result_pass_fail'])
        if 'FAIL' in result_pass_fail:
            test_step_id = str(stepdata[key][sn]['test_step_id'])
            LOG.debug('Fail at step "{}" Status : {}'.format(key, str(stepdata[key][sn]['result_pass_fail'])))
            data_split = test_step_id.split('.')
            name_sequence_main_in_sequence = data_split[-2]
            userdict['Sequence_main_before'] = name_sequence_main_in_sequence
