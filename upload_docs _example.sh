subscription_id="93ac823........."
azure_storage_account="....."
azure_storage_key="1mdxi..............................."

echo "Creating container..."
az storage container create \
  --account-name "$azure_storage_account" \
  --subscription "$subscription_id" \
  --name maash-docs \
  --auth-mode key \
  --account-key "$azure_storage_key"

echo "Uploading files..."
az storage blob upload-batch \
  -d maash-docs \
  -s KB_Data \
  --account-name "$azure_storage_account" \
  --auth-mode key \
  --account-key "$azure_storage_key" \
  --output none