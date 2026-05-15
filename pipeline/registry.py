import operations as ops

operations_registry = {
    "remove_duplicates": ops.remove_duplicates(),
    "drop_missing_values": ops.drop_missing_values(),
    "fix_types": ops.fix_types(column_name="column_name", new_type="new_type"),
    "remove_outliers": ops.remove_outliers(),
    "drop_columns": ops.DropColumns(),
    "binary_encoding": ops.BinaryEncoding(column_name="column_name"),
    "one_hot_encoding": ops.OneHotEncoding(column_name="column_name"),
    "ordinal_encoding": ops.OrdinalEncoding(column_name="column_name", categories=[]),
    "standardization": ops.Standardization(column_name="column_name"),
    "min_max_normalization": ops.MinMaxNormalization(column_name="column_name"),
    "train_test_split": ops.TrainTestSplit(),
    "train_validate_test_split": ops.TrainValidateTestSplit(),
    "to_csv": ops.to_csv(),
    "to_excel": ops.to_excel(),
    "to_json": ops.to_json(),

}