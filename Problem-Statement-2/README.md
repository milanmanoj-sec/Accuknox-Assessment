1. Where would you rate yourself on (LLM, Deep Learning, AI, ML) - C(I have a basic understanding)
2. Architecture of an LLM-Based Chatbot

1. Introduction

An LLM-based chatbot is an application that uses a Large Language Model (LLM) to understand user questions and generate responses. It consists of multiple components that work together to receive user input, process requests, retrieve relevant information when required and actual real-time responses.

To create a chatbot for a company, we can use a technique called Retrieval-Augmented Generation (RAG) which can be used to provide the LLM with relevant information from internal company documents.

2. Main Architectural Components

1. User Interface (UI)
The user interface allows users to interact with the chatbot. Users can submit questions through a website, mobile application or messaging platform and view the responses.

2. Backend Layer
The backend receives user requests from the interface and coordinates the chatbot's operations. It manages communication between the different components, handles conversation history and sends the required information to the LLM.

3. Embedding Model
An embedding model converts text, such as user questions and documents into small segments and then into numerical representations called vectors. These vectors capture semantic meaning and help identify information with similar meanings, even when different words are used.

4. Vector Database
The vector database stores the vector representations of company documents along with references to their original content. When a user submits a question, the system searches for semantically similar information and retrieves relevant document sections.

5. Large Language Model (LLM)
The LLM is responsible for understanding the user's question and generating a natural-language response. In a RAG-based chatbot, it receives the user's question and then find and retrieve       relevant information from the vector database. It uses this data to generate an appropriate answer.

6. Response Processing
The generated response may undergo additional processing such as formatting, validation and safety checks before being returned to the user through the interface.

3. An Example Of How the Components Work Together

Consider an employee asking a company chatbot:

"What are the security policies of the company that each employee should follow?"

The process works as follows:

1. The employee submits the question through the chatbot interface.
2. The backend receives the question and coordinates the request.
3. The embedding model converts the question into a numerical vector.
4. The vector database searches for relevant information in the stored documents.
5. The retrieved information is passed to the LLM along with the original question.
6. The LLM generates a response based on the given information.
7. The response is processed and displayed to the employee.

4. Role of Retrieval-Augmented Generation (RAG)
RAG improves an LLM-based chatbot by allowing it to retrieve relevant external information before generating a response. This is particularly useful for company applications because internal policies, employee information and technical documents may not be part of the LLM's original training data. When company documents change, their corresponding stored information and embeddings can be updated without retraining the LLM.

5. Conclusion
An LLM-based chatbot combines a user interface, backend application, embedding model, vector database and LLM to provide meaningful responses. Each component performs a specific task and together they enable the chatbot to understand questions, retrieve relevant information and generate useful answers. Using RAG makes the system particularly useful for applications that require access to frequently updated or private information. This architecture model which i tried to describe is a RAG-based chatbot architecture and Not every LLM chatbot needs a vector database or RAG since there are also other methodologies which people use in action.


3. Vector Databases

1. What Are Vector Databases?

A vector database is a specialized database designed to store, manage and search numerical representations of data called vectors. These vectors are generated using embedding models which convert text, images or other data into numerical representations that capture their semantic meaning. Even when the user's question and stored documents use different words but have related meanings, vector databases can identify information based on semantic similarity and this can be said as a good advantage as we never know what kind of input the user gives in and there is no guarantee that it should be the same as stored in the database. 

2. How Vector Databases Work

The working process can be divided into two main stages:

A. Document Collection and Storage

1. Documents are collected from sources such as PDFs, text files and company documents.
2. The extracted text is then divided into smaller sections called chunks.
3. An embedding model converts each chunk into a numerical vector.
4. These vectors are stored in the vector database which is retrieved and used when needed.

B. Information Retrieval

1. A user submits a question.
2. The embedding model converts the question into a numerical vector.
3. The vector database compares the question vector with stored vectors.
4. The most relevant document chunks are retrieved.
5. These chunks are then given to the LLM.
6. After reviewing the response from the retrieved information the LLM generates a suitable response for the actual question.

3. Hypothetical Use Case: College Information Chatbot

Consider a college that maintains hundreds of documents containing admission procedures, examination regulations, attendance requirements, fee structures, hostel policies and scholarship information.

Students often have questions about these policies which differ according to each category. So a chatbot can be developed to help students find information without manually going through all these documents.

Example: A student asks:

"What happens if I don't attend enough classes?"

The college document contains the following information:

"Students must maintain a minimum attendance percentage of 75% to be eligible to appear for university examinations."

Although the student's question and the document have the same meaning they use different wording, a vector database can help identify the relevant information through semantic similarity.

The retrieved information is then passed to the LLM, which generates an understandable response for the student.

Benefits of This Approach

- Allows students easy access and searching what they need.
- Reduces the need to manually search large documents.
- Retrieves information based on meaning rather than exact keyword matches.
- Helps provide answers based on the college's actual documentation rather than guessing or relying on external sources.

The system should also include a document-update process to ensure outdated policies are replaced with the latest approved versions.

4. Selection of a Suitable Vector Database

For this hypothetical college chatbot, "Chroma" would be a suitable choice.

Why i choose Chroma?

Chroma is selected because the hypothetical college application is assumed to be a relatively small project with a limited budget and have a preference for simple deployment. The main advantages of using "Chroma" is;

Easy to use: Chroma provides a straightforward setup for developers building RAG applications.
Local deployment: It can run locally, making it suitable for prototypes and smaller applications.
Open source: It can be used without depending on a managed commercial cloud service.
Suitable for smaller projects: It provides the core vector storage and semantic-search capabilities required for this use case.

5. Conclusion

Vector databases play an important role in modern AI applications by enabling semantic search and retrieval of relevant information. When combined with embedding models and LLMs through Retrieval-Augmented Generation (RAG), they allow chatbots to provide responses based on their knowledge sources. This makes them useful for applications such as college information systems, customer support platforms and enterprise knowledge assistants.