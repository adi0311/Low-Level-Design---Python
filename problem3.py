# should know about my product - example coca-cola
# generate content that would help companies that is related to them.

# knowlege base for that particular.
# pdf content -> ocr layer which extracted the content.
# company, products -> description, atrributes of the product -> drink/packaged food, price
# a lot of attributes
# We can query upon the company + product -> we have the details -> we can pass it on to the model for content generation.

# exposed as an API -> class PdfContentReader -> contentReader(pdf): return company, products save() -> our database
# OcrClass -> provideText() -> return back with JSON of the PDF read.
# class ContentGenerator -> generateContent(product, text(how they want the content to be)) -> generate content
# text -> get the intent + the fields that are available in the DB. (LLM call)
# it will come back to me with -> cut down -> query for certain attributes based on text.
# product_id + company_id
# we are reading the data for the particular product from the DB -> data from DB and text that they have provided.
# generatedContent -> { status: 2xx/5xx/4xx, images: [], text: "" }

# Product: { id, company_id, price, ingredients, type_of_packaging, basic_description }

# I want to generate content that we have good ingredients. -> passing on to LLM(text, fields: {id, company_id, price, ingredients, type_of_packaging, basic_description } )
# returned ->  { ingredients column }

# LLM/Model/3rd party calls -> OCR, intent + fields, to generate content (image + text)
# content -> text, image + text -> separate call for image.
# Vector DB -> I'll store the embeddings of the chunked data.
# Ocr -> Get the content -> generate embeddings that can be stored.
# Ocr generated text -> split the text(chunks for particular size) -> generate the embeddings
# store these embeddings into vector db
# text from client -> we will split it word by word -> we will remove the filler words.
# array of string -> we will do the similarity search for each element of this array.
# Vector -> ["", "", ""], we will top-5 searches for each word.
# { "word": ["chunks from vector"], .... }
# pass it on this object with our prompt to generate content.
# instead of an LLM call, I can simply query for semantic + similarity search on client's ask.





# different style of writing -> E-mail, email, e-mail
# content generated from LLM will have certain case.
# "...email....email.....email" : { email: E-mail,  }
# split the content generate by space -> ["", "", ""]
# traverse over each string -> word we will check in our dictionary
# replace it
# coke -> Coca Cola, coca cola -> Coca Cola
# group <= 10
# []
# 1 length word
# 2 length words .... 10 length words
# ['a', 'b', 'c', 'd']
# 'a', 'b'
# 'a b', 'b c'
# 'a b c', 'b c d', ...
# we can start with bigger chunk -> longer words to shorter words
# query and replace from the dictionary


def replaceCompanySpecificWords(llm_generated_text: str) -> str:
    all_words = llm_generated_text.split()
    for word_length in range(max_length_word, -1, -1):
        if len(all_words) < word_length:
            continue
        i = 0
        while i < len(all_words) - word_length + 1:
            window_word = ' '.join(all_words[i : i + word_length])
            if window_word in preferable_words_dict:
                all_words = all_words[:i] + [preferable_words_dict[window_word]] + all_words[i + word_length:]
            i += 1
    return ' '.join(all_words)
                

preferable_words_dict = {
    "coke": "Coca Cola",
    "as soon as possible": "ASAP",
}
max_length_word = max([len(preferable_word.split()) for preferable_word in preferable_words_dict.keys()])
print(replaceCompanySpecificWords("Please replace pepsi with coke as soon as possible"))
