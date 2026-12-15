
import os.path
from unittest.mock import patch

from cloud_governance.policy.ibm.tag_vm import TagVM
from tests.unittest.cloud_governance.common.clouds.ibm.ibm_mock import ibm_mock


@ibm_mock
def test_tag_update_virtual_machine():
    """
    This method  tests update the tags of the virtual machine
    @return:
    """
    os.environ['tag_operation'] = 'update'
    tags = ['test_tags:vm', 'user:athiuma']
    tag_vm = TagVM()
    assert len(tag_vm.tag_update_virtual_machine(user_tags=tags, vm_tags=[], vm_id='', vm_name='')) == 2


@ibm_mock
def test_tag_remove_virtual_machine():
    """
    This method tests removes the tags of the virtual machine
    @return:
    """
    tags = ['test_tags:vm', 'user:athiuma']
    os.environ['tag_operation'] = 'update'
    tag_vm = TagVM()
    tag_vm.tag_update_virtual_machine(user_tags=tags, vm_tags=[], vm_id='', vm_name='')
    tag_vm._tag_operation = 'remove'
    remove_tags = ['test_tags:vm']
    assert len(tag_vm.tag_remove_virtual_machine(user_tags=remove_tags, vm_tags=tags, vm_id='', vm_name='')) == 1


@ibm_mock
def test_tag_virtual_machine_skips_missing_billing_item():
    tag_vm = TagVM()
    vm_data = {
        'hostname': 'vm-1',
        'domain': 'example.com',
        'billingItem': None,
    }

    with patch.object(tag_vm._classic_operations, 'get_virtual_machine_data', return_value=vm_data), \
            patch.object(tag_vm._classic_operations, 'get_virtual_machine_tags') as get_virtual_machine_tags, \
            patch.object(tag_vm._ibm_client, 'get_user_tags_from_gsheet') as get_user_tags:
        assert tag_vm.tag_virtual_machine('123') == []
        get_virtual_machine_tags.assert_not_called()
        get_user_tags.assert_not_called()
