print ("hana_connetion")
from hdbcli import dbapi

conn = dbapi.connect(
    address="dev-hdb.alstom.hub",
    port=30041,
    user="516354",
    password="*************"
)


cursor = conn.cursor()

cursor.execute("""
SELECT TOP 10 "Child_LotNo", "GenealogyID", "Disposition", "ResourceLaborID", "NoteID", "CreatedBy", "CreatedOn", "EndTime", "LastUpdatedBy", "LastUpdateOn", "Occupation", "ReasonCode", "StartTime", "Defect_Description", 
               "LineSequenceNo", "MC_Status", "WipOprSequenceNo", "DispositionContentType", "Diposition_LotNo", "AssemblyQuantity", "DismantlingQuantity", "MC_Missing_Component", "MC_UOM", "Genealogy_Quantity", "Child_SerialNo", "Child_ComponentQuantity", "Child_FlagInGenealogy", "MC_Desc", "MC_Desc_Second_Language", "AutomaticMissingPart", "NC_ALEAID", "TimeLoss", "RefImpacted", "ZSOURCE", "OprSequenceNo_CL", "WorkCenter_CL", "ProductionLineNo_CL", "ZMAXDELTATMPS", "LanguageID_Local", "Facility", "Status1", "Disposition_SerialTrackingCode1", "LanguageID_Second", "Annotation", "MC_Quantity", "CC_ID_UA", "CC_Alea_Comments1", "CC_Alea_Comments2", "CC_Alea_Comments3", "CC_Alea_Comments4", "CC_Alea_Comments5", "CC_Alea_Comments6", "CC_Alea_Comments7", "CC_Alea_Comments8", "AleaID", "Disposition_Product_TextID", "Disposition_ProductID", "EndEmployeeID", "StartedEmployeeID", "Status",
                "Disposition_SerialTrackingCode", "WipOrderNo", sum("CC_COUNTER") AS "CC_COUNTER" FROM "_SYS_BIC"."PROJECT.OPERATIONS.QLIK.AOS.reporting/CV_ALS_ALEA"('PLACEHOLDER' = ('$$IP_LANGUAGE_SECOND$$', '''00000'''), 'PLACEHOLDER' = ('$$IP_START_TIME$$', '*'), 'PLACEHOLDER' = ('$$IP_FACILITY$$', '''*'''), 'PLACEHOLDER' = ('$$IP_ZSOURCE$$', '''AOS_FR'''), 'PLACEHOLDER' = ('$$IP_END_TIME$$', '*'), 'PLACEHOLDER' = ('$$IP_LANGUAGE_LOCAL$$', '00000')) GROUP BY "Child_LotNo", "GenealogyID", "Disposition", "ResourceLaborID", "NoteID", "CreatedBy", "CreatedOn", "EndTime", "LastUpdatedBy", "LastUpdateOn", "Occupation", "ReasonCode", "StartTime", "Defect_Description", "LineSequenceNo", "MC_Status", "WipOprSequenceNo", "DispositionContentType", "Diposition_LotNo", "AssemblyQuantity", "DismantlingQuantity", "MC_Missing_Component", "MC_UOM", "Genealogy_Quantity", "Child_SerialNo", "Child_ComponentQuantity", "Child_FlagInGenealogy", "MC_Desc", "MC_Desc_Second_Language", "AutomaticMissingPart", "NC_ALEAID", "TimeLoss", "RefImpacted", "ZSOURCE", "OprSequenceNo_CL", "WorkCenter_CL", "ProductionLineNo_CL", "ZMAXDELTATMPS", "LanguageID_Local", "Facility", "Status1", 
               "Disposition_SerialTrackingCode1", "LanguageID_Second", "Annotation", "MC_Quantity", "CC_ID_UA", "CC_Alea_Comments1", "CC_Alea_Comments2", "CC_Alea_Comments3", "CC_Alea_Comments4", "CC_Alea_Comments5", "CC_Alea_Comments6", "CC_Alea_Comments7", "CC_Alea_Comments8", "AleaID", "Disposition_Product_TextID", "Disposition_ProductID", "EndEmployeeID", "StartedEmployeeID", "Status", "Disposition_SerialTrackingCode", "WipOrderNo"
""")

rows = cursor.fetchall()

for row in rows:
    print(row)