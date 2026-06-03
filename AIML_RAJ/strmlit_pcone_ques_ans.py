from pinecone import Pinecone,ServerlessSpec
import streamlit as st 
from sentence_transformers import SentenceTransformer ## conda install sentence-transformers which installs many libs like pytorch
from transformers import pipeline
import PyPDF2 #onda install -c conda-forge pypdf2

## ========= Configuration =======#
EMBEDDING_MODEL = "all-MiniLM-L6-v2"
GENERATION_MODEL = "question-answering"
PINECONE_HOST = "https://rag-llama-qa-lsu191n.svc.aped-4627-b74a.pinecone.io"

# Initialize session state to track if new fields to show
if 'show_new_fields' not in st.session_state:
    st.session_state.show_new_fields = False
    print("++++ Initializing show_new_fields +++++")

## function to create index if not existing
## params: pine code instance, index name
def create_pcone_index(pc_instace, index_name):
    print("checking/creating pinecone index")
    try:
        if not pc_instace.has_index(index_name):
            # create index index_name
            pc_instace.create_index_for_model(
                name = index_name,
                cloud = "aws",
                region = "us-east-1",
                embed = {
                    "model":"llama-text-embed-v2",
                    "field_map":{"text":"chunk-text"}
                }
            )
            message = f"created {index_name} in{pc_instace.describe_index(index_name)} "
        else:
            message = f"index {index_name} already present. Details\n {pc_instace.describe_index(index_name)}"
    except:
        message = "Error while checking/creating pinecone index"
    return message

## function to load embedder 
def load_embedder(model_name):
    print(f"--Loading embedder {model_name}--")
    return SentenceTransformer(model_name)
## function to load generator
def load_generator(model_name):
    print(f"-- Loading generator--{model_name}")
    return pipeline(model_name)

## read the uploaded file to get into text 
def read_file(file):
    if file.name.endswith(".txt"):
        return file.read().decode("utf-8")
    elif file.name.endswith(".pdf"):
        reader = PyPDF2.PdfReader(file)
        text =""
        for page in reader.pages:
            page_text = page.extract_text()
            if page_text:
                text+=page_text
        return text
    
## split the text to get chunks
def split_text(text,size=300):
    print("-- splitting text")
    words = text.split()
    chunks=[]
    for i in range(0,len(words),size):
        chunks.append(" ".join(words[i:i+size]))
    return chunks

def show_main_screen():
    print("-- showing streamlit main screen --")
    st.title("RAG Document Q&A App")

def set_state_1():
    print("setting state to 1")
    st.session_state.state=1
def set_state_2():
    print("setting state to 2")
    st.session_state.state=2
def set_state_3():
    print("setting state to 3")
    st.session_state.state=3

def show_st_piecone_det_load():
    print("-- Screen to upload pinecone details--")
    show_main_screen()
    status_message = None
    
    pc = None
    pcone_index = None
    # create a form
    with st.form(key="my_form"):
        # get pinecone api key as input
        pcone_api_key = st.text_input("Enter Pinecode API Key",key="key_api_key",type="password")
        pcone_index_name = st.text_input("Enter the pine cone index name",key="key_index",type="default")
        
        # add submit button to read api_key and index_name
        submit_button = st.form_submit_button("Continue")
    if submit_button:
        if pcone_api_key and pcone_index_name:
            try:
                pc = Pinecone(api_key=pcone_api_key)
            except:
                print("Error while creating pinecone instance")
            status_message = create_pcone_index(pc,pcone_index_name)
            pcone_index = pc.Index(pcone_index_name)
            print(type(pcone_index))
            st.session_state['pinecone_index'] = pcone_index
            if pcone_index:
                st.success("connected to pinecone index")
                print("-- connected to pinecone index--")
                st.session_state['pinecone_index'] = pcone_index
                set_state_2()
        else:
            status_message = "Please enter api key and index name"
    st.write(status_message)


def show_st_file_process():
    print("-- File processing--")
    show_main_screen()
    pcone_index = st.session_state['pinecone_index']
    print(type(pcone_index))
    print(pcone_index)
    uploaded_file = st.file_uploader("Upload TXT or PDF", type=["txt","pdf"])
    if uploaded_file:
        st.success("File uploaded!")
        document_text = read_file(uploaded_file)
        chunks = split_text(document_text)
        embeding_model = load_embedder(EMBEDDING_MODEL)
        st.session_state['embeding_model'] = embeding_model
        embeddings = embeding_model.encode(chunks).tolist()
        vectors = []
        for i in range(len(chunks)):
            vectors.append(
                (
                str(i),
                embeddings[i],
                {"text":chunks[i]}
                )
            )
        pcone_index.upsert(vectors=vectors)
        st.success("Document stored in pinecone")
        set_state_3()
    else:
        st.warning("Not able to read file")


def ask_question():
    show_main_screen()
    query = st.text_input("Ask a question")
    if query:
        embeding_model = st.session_state['embeding_model']
        pcone_index = st.session_state['pinecone_index']
        query_embedding = embeding_model.encode([query])[0].tolist()
        qa_model = load_generator(GENERATION_MODEL)
        results = pcone_index.query(
            vector = query_embedding,
            top_k = 3,
            include_metadata = True
        )
        # Create output using QA model
        context_list = []
        for match in results["matches"]:
            context_list.append(match["metadata"]["text"])
        context = " ".join(context_list)
        answer = qa_model(
            question = query,
            context = context
        )
        st.subheader("Answer")
        st.write(answer["answer"])
def main():
    print("---- from main ---")
    if 'state' not in st.session_state:
        st.session_state.state = 1
    if st.session_state.state == 1:
        show_st_piecone_det_load()
    elif st.session_state.state == 2:
        show_st_file_process()
    elif st.session_state.state == 3:
        ask_question()

if __name__ == "__main__":
    main()
