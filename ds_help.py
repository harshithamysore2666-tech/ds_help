#!/usr/bin/env python
# coding: utf-8

# In[2]:


get_ipython().system('mkdir ds_helper')


get_ipython().system('mkdir ds_helper\\column_detector')
get_ipython().system('mkdir ds_helper\\auto_visualizer')
get_ipython().system('mkdir ds_helper\\text_cleaner')


# In[4]:


open('ds_helper/__init__.py', 'a').close()
open('ds_helper/column_detector/__init__.py', 'a').close()
open('ds_helper/auto_visualizer/__init__.py', 'a').close()
open('ds_helper/text_cleaner/__init__.py', 'a').close()


# In[5]:


get_ipython().run_cell_magic('writefile', 'ds_helper/text_cleaner/text_cleaner.py', '\nimport string\nfrom nltk.corpus import stopwords\nfrom nltk.stem import WordNetLemmatizer\n\n\nlemmatizer = WordNetLemmatizer()\nstop_words = set(stopwords.words(\'english\'))\n\ndef clean_text(text):\n    """\n    Clean text by:\n    1. Lowercasing\n    2. Removing punctuation\n    3. Removing filler words & stopwords\n    4. Lemmatization\n    """\n  \n    text = text.lower()\n    \n   \n    text = text.translate(str.maketrans(\'\', \'\', string.punctuation))\n    \n   \n    fillers = [\'uh\', \'um\', \'like\']\n    text_tokens = text.split()\n    text_tokens = [word for word in text_tokens if word not in fillers]\n    \n\n    text_tokens = [word for word in text_tokens if word not in stop_words]\n    \n\n    text_tokens = [lemmatizer.lemmatize(word) for word in text_tokens]\n    \n    return \' \'.join(text_tokens)\n')


# In[6]:


get_ipython().run_cell_magic('writefile', 'ds_helper/__init__.py', '\nfrom .text_cleaner.text_cleaner import clean_text\n')


# In[7]:


from ds_helper import clean_text

# Test example
example_text = "Um, I like this example, uh very much!"
cleaned = clean_text(example_text)
print("Original:", example_text)
print("Cleaned :", cleaned)


# In[ ]:




