from langchain_community.document_loaders import PyMuPDFLoader


def load_pdf(path):
    """Return one Document per page. metadata['page'] starts at 0."""
    return PyMuPDFLoader(str(path)).load()