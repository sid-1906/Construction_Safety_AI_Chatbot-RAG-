import zipfile
from langchain_core.documents import Document


def load_txt_from_zip(zip_path):

    docs = []

    with zipfile.ZipFile(zip_path) as z:

        for file in z.namelist():

            if file.lower().endswith(".txt"):

                print("Loading:", file)

                with z.open(file) as f:

                    text = f.read().decode("utf-8", errors="ignore")

                    docs.append(
                        Document(
                            page_content=text,
                            metadata={
                                "source": file,
                                "type": "txt"
                            }
                        )
                    )

    print("Total documents loaded:", len(docs))

    return docs