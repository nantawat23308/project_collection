def test_status():
    userdict = lib.apdict.userdict
    
    try:
        userdict['test_status'] = []
        all_status = True
        stepdata = lib.getstepdata()
        log.debug("{}".format(stepdata))
        for key, value in stepdata['stepdict']['data']['stepdata'].iteritems():
            status = str(value[userdict['runtime.SERNUM_NO_TEST.']]['result_pass_fail'])
            if status == 'FAIL':
                all_status &= False
                log.debug('Fail at step "{}" Status : {}'.format(key, status))
            userdict['test_status'].append(status)
        userdict["Sequence_PASS"] = all_status