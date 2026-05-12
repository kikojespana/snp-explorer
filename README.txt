OVERVIEW

The Web-Based SNP Explorer is a CGI-based bioinformatics web application developed in Python and MySQL. This tool allows users to search for genes and exploe annotated single nucleotide polymorphisms (SNPs) associated with those genes. 

The application displays:
- Gene information
- SNP genomic locations
- SNP impact visualization
- Variant statistics
- SNP annotation tables
- External NCBI SNP links

The project was implemented using:
- Python CGI
- MySQL
- HTML/CSS
- Apache web server environment on bfx-lamp

REQUIREMENTS

Software Requirements
- Python 3
- MySQL
- mysql.connector Python module
- Apache CGI-enabled web server

Database Requirements

The following MySQL tables are required:
- fp_genes
- fp_snps

INSTALLATION/SETUP

1. Create Database Tables
    Run the SQL schema file:

        SOURCE final_project_schema.sql;

2. Configure Database Connection
    Edit db.py with MySQL credentials:
       
        return mysql.connector.connect(
            host="localhost",
            user="UNIQUE_USERNAME",
            password="UNIQUE_PASSWORD",
            database="YOUR_DATABASE"
        )

3. Place CGI Files
    Place files into:

        /var/www/html/<username>/final_project/cgi-bin/

    Make scripts executable:

        chmod 755 *.cgi

4. Access the Application
    Example URL:

        http://bfx-lamp.pha.ad.jhu.edu/<username>/final_project/cgi-bin/search_gene.cgi

Usage

1. Open the search page.
2. Enter a gene symbol (e.g., BRCA1 or TP53).
3. Submit search.
4. View SNP annotations and visualizations.

Features

Gene Information
Displays:
- Gene symbol
- Gene name
- Chromosome
- Genomic coordinates

SNP Position Map
Visual representation of SNP locations across the gene.
Color Coding:
- Red = High Impact
- Orange = Moderate Impact
- Green = Low Impact

Variant Analysis
Displays:
- Total SNP count
- Average impact score
- Effect distribution
- Highest impact variant

SNP Results Table
Displays:
- rsID
- Genomic position
- Reference allele
- Alternate allele
- Region type
- Amino acid changes
- Effect category
- Impact score
Each rsID links to the corresponding NCBI SNP Page.
