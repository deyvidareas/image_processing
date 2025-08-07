from stuptools import setup, find_packages

with open("READ.md", "r") as f:
  page_description = f.read()

with open("requirements.txt") as f:
  requirements = f.read().splitlines()

setup(
  name="package_name", 
  version="0.0.1",
  author="DeyvidArêas",
  author_email="deyvidsilva.areas@gmail.com",
  description="My image processing program.",
  long_description=page_description,
  long_description_content_type="textmarkdown",
  url="https://github.com/deyvidareas/image_processing.git"
)