#!/usr/bin/env python3

print("Content-Type: text/html")
print()

print("""
<html>
<head>
   	<title>Gene SNP Explorer</title>

	<style>	
	body {
		font-family: Arial, sans-serif
		margin: 30px
		background-color: #f8f8f8;
	}

	h1 { 
		color: #222244;
	}

	input[type=text] {
		padding: 6px
		width: 200px
	}

	input[type=text] {
		padding: 6px 10px
	}
	</style>
</head>
<body>
   	<h1>Gene SNP Explorer</h1>

	<form action="gene_detail.cgi" method="get">
		<label>Search gene:</label>
		<input type="text" name="gene" placeholder="Enter gene symbol"">
		<input type="submit" value="Search">
	</form>
</body>
</html>
""")
