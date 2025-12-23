import os
import sys
from googletrans import Translator
import time

def translate_file(input_path, output_path):
    """翻译文件内容从英文到中文"""
    translator = Translator()
    
    with open(input_path, 'r', encoding='utf-8') as f:
        content = f.read()
    
    # 分块翻译，避免超过API限制
    chunks = []
    chunk_size = 5000
    for i in range(0, len(content), chunk_size):
        chunks.append(content[i:i+chunk_size])
    
    translated_chunks = []
    for chunk in chunks:
        try:
            translated = translator.translate(chunk, src='en', dest='zh-cn')
            translated_chunks.append(translated.text)
            # 添加延迟，避免API请求过于频繁
            time.sleep(1)
        except Exception as e:
            print(f"翻译出错: {e}")
            return False
    
    translated_content = ''.join(translated_chunks)
    
    with open(output_path, 'w', encoding='utf-8') as f:
        f.write(translated_content)
    
    return True

def main():
    """主函数"""
    origin_dir = 'origin'
    translated_dir = 'translated'
    
    # 确保输出目录存在
    if not os.path.exists(translated_dir):
        os.makedirs(translated_dir)
    
    # 获取所有要翻译的文件
    files = os.listdir(origin_dir)
    
    for file in files:
        if file.endswith(('.md', '.txt')):
            input_path = os.path.join(origin_dir, file)
            output_path = os.path.join(translated_dir, file)
            
            print(f"正在翻译: {file}")
            if translate_file(input_path, output_path):
                print(f"翻译完成: {file}")
            else:
                print(f"翻译失败: {file}")

if __name__ == "__main__":
    main()
