# LocalisedErrorDTOKey


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------

## Example

```python
from billing_client.models.localised_error_dto_key import LocalisedErrorDTOKey

# A string key is shown; integer keys are accepted too.
json = '"UBL_VATNUMBER_REQUIRED_CUSTOMER"'
# create an instance of LocalisedErrorDTOKey from a JSON string
localised_error_dto_key_instance = LocalisedErrorDTOKey.from_json(json)
# print the JSON string representation of the object
print(localised_error_dto_key_instance.to_json())

# convert the object into a dict
localised_error_dto_key_dict = localised_error_dto_key_instance.to_dict()
# create an instance of LocalisedErrorDTOKey from a dict
localised_error_dto_key_from_dict = LocalisedErrorDTOKey.from_dict(localised_error_dto_key_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)
