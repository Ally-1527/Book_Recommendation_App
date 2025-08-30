from sklearn.metrics.pairwise import cosine_similarity
def library_catalog(book,book_dictionary,n=6):                              
    if book  in book_dictionary:                                            
        book_vector = book_dictionary[book]                                 
        dummy_dict = {}                                                      
        for b, v in book_dictionary.items():                                
            if  b!= book:                                                    
                cosine = cosine_similarity([book_vector],[v])[0][0]          
                dummy_dict[b] = cosine                                         
        lst=sorted(dummy_dict.items(), key=lambda x: x[1], reverse=True)[:n]    
        return [i[0] for i in lst]                                               
    else:
        return "no book found"
    
def get_high_quality_image(url, width=600, height=900):
    if "UX" in url:
        url = url.replace("UX67", f"UX{width}")
    if "UY" in url:
        url = url.replace("UY98", f"UY{900}")  
    
    if "CR" in url:
        url = url.replace("CR0,0,67,98", f"CR0,0,{width},{height}")
        url = url.replace("CR2,0,67,98", f"CR2,0,{900},{1200}")
   
    return url