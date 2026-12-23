from unittest.mock import MagicMock

import pytest

from cloud_governance.policy.ibm.ibm_cost_over_usage import IBMCostOverUsage


def _make_policy(email_alert, mail_result):
    policy = IBMCostOverUsage.__new__(IBMCostOverUsage)
    policy._IBMCostOverUsage__environment_variables_dict = {'EMAIL_ALERT': email_alert}
    policy._IBMCostOverUsage__maximum_threshold = 1000
    policy._IBMCostOverUsage__mail_message = MagicMock()
    policy._IBMCostOverUsage__mail_message.ibm_cost_over_usage.return_value = ('subject', 'body')
    policy._IBMCostOverUsage__mail = MagicMock()
    policy._IBMCostOverUsage__mail.send_email_postfix.return_value = mail_result
    policy._to_mail = []
    policy._cc_mail = []
    policy.get_current_usage = MagicMock(return_value=[{'Name': 'load balancer', 'Cost': 1001}])
    return policy


def test_check_cost_over_usage_raises_when_email_enabled_and_send_fails():
    policy = _make_policy(email_alert=True, mail_result=False)

    with pytest.raises(RuntimeError, match='alert email could not be delivered'):
        policy.check_cost_over_usage()


def test_check_cost_over_usage_does_not_fail_when_email_is_disabled():
    policy = _make_policy(email_alert=False, mail_result=None)

    policy.check_cost_over_usage()
