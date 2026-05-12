#!/usr/bin/env python3

import cgitb
cgitb.enable()

print("Content-Type :text/html\n")

print("""
<html>
<head>
	<title>BRCA1 SNP Explorer</title>
</head>
<body>
	<h1>BRCA1 SNP Explorer</h1>

	<form action="gene_detail.cgi" method="get">
		<label>Search gene:</label>
		<input type="text" name="gene" value="BRCA1">
		<input type="submit" value="Search">
	</form?
</body>
</html>
""")
