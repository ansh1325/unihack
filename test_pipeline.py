import pandas as pd
from enrichment_pipeline import run_enrichment_pipeline, decimal_to_fraction, clean_uom

def test_pipeline_schema():
    print("--- Test 1: Column Schema Match ---")
    df_expected = pd.read_csv("d:/unihack/Unihack_ Expected Output - Delivery Format.csv")
    expected_cols = list(df_expected.columns)
    print(f"Expected schema has {len(expected_cols)} columns.")
    
    # Create test input
    test_input = pd.DataFrame([{
        "Mfg_Part_Num": "PDSH4816AF",
        "Part_Desc": "PDSH4816AF Dishwasher SS - Display Only",
        "E1_Brand": "-- Unbranded --",
        "Unilog_Brand": "-- No Unilog Brand --",
        "DIB_Brand": "-- No DIB Brand --",
        "Part_Manuf": "Appliance Dealers Cooperative (APPDE)"
    }])
    
    enriched_df, _ = run_enrichment_pipeline(test_input)
    enriched_cols = list(enriched_df.columns)
    print(f"Enriched schema has {len(enriched_cols)} columns.")
    
    # Asserts
    assert len(expected_cols) == len(enriched_cols), "Column count mismatch!"
    assert expected_cols == enriched_cols, "Column order or names mismatch!"
    print("Test 1 Passed: Generated headers match the 252 expected headers exactly!")

def test_uom_formatting():
    print("\n--- Test 2: UOM Normalization & Decimals-to-Fractions ---")
    
    # Test UOM cleanings
    assert clean_uom("24.25 inches", "inches") == ("24-1/4", "in")
    assert clean_uom("120volts", "volts") == ("120", "V")
    assert clean_uom("15 amps", "amps") == ("15", "A")
    assert clean_uom("41.5", "decibels") == ("41.5", "dBA")
    print("Test 2 Passed: UOM and fractions standardized correctly!")

def test_fraction_conversion():
    print("\n--- Test 3: Decimal Fraction Conversion ---")
    assert decimal_to_fraction("50.25") == "50-1/4"
    assert decimal_to_fraction("24.5") == "24-1/2"
    assert decimal_to_fraction("0.0625") == "1/16"
    assert decimal_to_fraction("33.4375") == "33-7/16"
    print("Test 3 Passed: Decimal inch measurements resolved to standard fractions successfully!")

if __name__ == "__main__":
    try:
        test_pipeline_schema()
        test_uom_formatting()
        test_fraction_conversion()
        print("\n=== ALL LOCAL VALIDATION TESTS PASSED SUCCESSFULLY! ===")
    except AssertionError as e:
        print(f"\n❌ Validation failed: {e}")
