#!/usr/bin/env python3

import cgi
import cgitb
from db import get_connection

cgitb.enable()

print("Content-Type: text/html\n")

form = cgi.FieldStorage()
gene = form.getvalue("gene", "BRCA1")

conn = get_connection()
cursor = conn.cursor(dictionary=True)

cursor.execute("""
    SELECT *
    FROM fp_genes
    WHERE gene_symbol = %s
""", (gene,))

gene_row = cursor.fetchone()

if gene_row is None:
    print(f"<h1>No gene found for {gene}</h1>")
else:
    gene_id = gene_row["gene_id"]

    gene_start = gene_row["start_position"]
    gene_end = gene_row["end_position"]
    gene_length = gene_end - gene_start

    cursor.execute("""
        SELECT *
        FROM fp_snps
        WHERE gene_id = %s
        ORDER BY genomic_position
    """, (gene_id,))

    snps = cursor.fetchall()

    total_snps = len(snps)
    impact_score_sum = 0
    max_impact = 0
    highest_impact_snp = None
    effect_counts = {}

    for snp in snps:
        effect = snp["effect_category"]
        impact = snp["impact_score"]

        # count effects
        if effect not in effect_counts:
            effect_counts[effect] = 0
        effect_counts[effect] += 1

        # track impact
        impact_score_sum += impact

        if impact > max_impact:
            max_impact = impact
            highest_impact_snp = snp

    print(f"<h1>{gene_row['gene_symbol']} SNP Explorer</h1>")
    print(f"<p><b>Gene name:</b> {gene_row['gene_name']}</p>")
    print(f"<p><b>Chromosome:</b> {gene_row['chromosome']}</p>")
    print(f"<p><b>Position:</b>{gene_row['start_position']} - {gene_row['end_position']}</p>")
    print("<h2>SNP Position Map</h2>")
    print("""
    <p><b>Impact Legend:</b>
    <span style="color:#ff4d4d;">High</span> |
    <span style="color:#ff944d;">Moderate</span> |
    <span style="color:#66cc66;">Low</span>
    </p>
    """)

    print("""
    <div style="
        position: relative;
        width: 800px;
        height: 40px;
        border: 2px solid black;
        margin-bottom: 40px;
    ">
    """)

    for snp in snps:
        pos = snp["genomic_position"]
        relative_pos = (pos - gene_start) / gene_length
        left_percent = relative_pos * 100

        impact = snp ['impact_score']

        if impact >= 4:
            color = "#ff4d4d"
        elif impact == 3:
            color = "#ff944d"
        elif impact == 2:
            color = "#ffd11a"
        else:
            color = "#66cc66"

        print(f"""
        <div style="
            position: absolute;
            left: {left_percent}%;
            top: 10px;
            width: 6px;
            height: 20px;
            background-color: {color};
        " title="{snp['rs_id']} | {snp['effect_category']} | Impact {snp['impact_score']}"></div>
        """)

    print("</div>")

    print("<h2>Variant Analysis</h2>")
    print(f"<p><b>Total SNPs:</b> {total_snps}</p>")

    avg_impact = impact_score_sum / total_snps if total_snps > 0 else 0
    print(f"<p><b>Average Impact Score:</b> {avg_impact:.2f}</p>")

    print("<h3>Effect Distribution</h3>")
    print("<ul>")
    for effect, count in effect_counts.items():
        print(f"<li>{effect}: {count}</li>")
    print("</ul>")

    if highest_impact_snp:
        print("<h3>Highest Impact Variant</h3>")
        print(f"<p>{highest_impact_snp['rs_id']} (Impact: {highest_impact_snp['impact_score']})</p>")

    print("<h2>SNP Results</h2>")
    print("<table border='1' cellpadding='6'>")
    print("""
        <tr>
            <th>rsID</th>
            <th>Position</th>
            <th>Ref</th>
            <th>Alt</th>
            <th>Region</th>
            <th>AA Change</th>
            <th>Effect</th>
            <th>Impact</th>
        </tr>
    """)

    for snp in snps:
        aa_change = ""
        if snp["aa_ref"] and snp["aa_alt"]:
            aa_change = snp["aa_ref"] + " -> " + snp["aa_alt"]
        else:
            aa_change = "N/A"

        impact = snp['impact_score']

        if impact >= 4:
            color = "#ff4d4d"
        elif impact == 3:
            color = "#ff944d"
        elif impact == 2:
            color = "#ffd11a"
        else:
            color = "#66cc66"

        print(f"""
            <tr>
                <td>
                    <a href="https://www.ncbi.nlm.nih.gov/snp/{snp['rs_id']}" target="_blank">
                        {snp['rs_id']}
                    </a>
                </td>
                <td>{snp['genomic_position']}</td>
                <td>{snp['ref_allele']}</td>
                <td>{snp['alt_allele']}</td>
                <td>{snp['region_type']}</td>
                <td>{aa_change}</td>
                <td>{snp['effect_category']}</td>
                <td style="background-color:{color};">{impact}</td>
            </tr>
        """)

    print("</table>")

cursor.close()
conn.close()    
