// EnterprisePulse Power Query M source
// Import the asuse_l02_v1 table from the local MySQL database.
// Configure credentials in Power BI Desktop. Do not store passwords in this file.

let
    ServerName = "localhost",
    DatabaseName = "enterprisepulse_v1",
    Source = MySQL.Database(
        ServerName,
        DatabaseName,
        [ReturnSingleDatabase = true]
    ),
    V1Table = Source{[Schema=DatabaseName,Item="asuse_l02_v1"]}[Data],
    SelectedColumns = Table.SelectColumns(
        V1Table,
        {
            "source_record_id",
            "fsu","sch","sec","nssreg","dist","strm","sstrm","subrnd",
            "sro","segno","sss","estno","level",
            "b2i201","b2i202a","b2i202b","b2i204","b2i213","b2i216",
            "b2i217","b2i222","b2i223","mlt"
        }
    ),
    PreserveCodesAsText = Table.TransformColumnTypes(
        SelectedColumns,
        {
            {"fsu", type text},{"sch", type text},{"sec", type text},
            {"nssreg", type text},{"dist", type text},{"strm", type text},
            {"sstrm", type text},{"subrnd", type text},{"sro", type text},
            {"segno", type text},{"sss", type text},{"estno", type text},
            {"level", type text},{"b2i201", type text},{"b2i202a", type text},
            {"b2i202b", type text},{"b2i204", type text},{"b2i213", type text},
            {"b2i216", type text},{"b2i222", type text},{"b2i223", type text}
        }
    )
in
    PreserveCodesAsText
