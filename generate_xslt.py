import sys
import xml.etree.ElementTree as ET
from xml.dom import minidom

def generate_xslt(xml_file):
    try:
        tree = ET.parse(xml_file)
        root = tree.getroot()
    except Exception as e:
        print(f"Error parsing XML file: {e}")
        return

    # Collect all unique tags
    unique_tags = set()
    for elem in root.iter():
        unique_tags.add(elem.tag)

    # Create XSLT root
    xslt_root = ET.Element('xsl:stylesheet', {
        'version': '1.0',
        'xmlns:xsl': 'http://www.w3.org/1999/XSL/Transform'
    })

    # Output settings
    output_elem = ET.SubElement(xslt_root, 'xsl:output', {
        'method': 'html',
        'indent': 'yes'
    })

    # Root template
    root_template = ET.SubElement(xslt_root, 'xsl:template', {'match': '/'})
    
    # Apply templates to the root element of the XML
    apply_root = ET.SubElement(root_template, 'xsl:apply-templates', {'select': root.tag})

    # Generate templates for each unique tag
    # We sort them to have a deterministic output
    for tag in sorted(unique_tags):
        template = ET.SubElement(xslt_root, 'xsl:template', {'match': tag})
        
        # Add a comment or basic structure to show it's working
        # For now, we'll just wrap the content in a div with the class of the tag name
        div = ET.SubElement(template, 'div', {'class': tag})
        
        # Add label for the tag name (optional, but helpful for visualization)
        strong = ET.SubElement(div, 'strong')
        strong.text = f"{tag}: "
        
        # Apply templates for children
        ET.SubElement(div, 'xsl:apply-templates')

    # Convert to string
    xslt_string = ET.tostring(xslt_root, encoding='utf-8')
    
    # Pretty print
    parsed_xslt = minidom.parseString(xslt_string)
    pretty_xslt = parsed_xslt.toprettyxml(indent="  ")
    
    return pretty_xslt

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python generate_xslt.py <xml_file>")
        sys.exit(1)

    xml_file = sys.argv[1]
    xslt_content = generate_xslt(xml_file)
    
    if xslt_content:
        output_file = xml_file.rsplit('.', 1)[0] + '.xslt'
        with open(output_file, 'w') as f:
            f.write(xslt_content)
        print(f"XSLT generated successfully: {output_file}")
