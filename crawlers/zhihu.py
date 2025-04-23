import traceback
from crawlers.utils import fetch_json_data
from crawlers.constants import ZHIHU_HOT_API, ZHIHU_REQUEST_HEADERS, ZHIHU_BASE_URL

def get_articles_from_zhihu():
    """从知乎获取热榜文章列表
    
    Returns:
        文章列表，每个文章包含序号、标题、链接、热度值和简介
    """
    try:
        json_data = fetch_json_data(ZHIHU_HOT_API, headers=ZHIHU_REQUEST_HEADERS)
        hot_questions = []

        for index, item in enumerate(json_data, 1):
            target = item.get('target', {})
            excerpt = target.get('excerpt', '')
            
            # 如果excerpt为空，使用其他信息作为简介
            if not excerpt:
                answer_count = target.get('answer_count', 0)
                follower_count = target.get('follower_count', 0)
                excerpt = f"该问题已有{answer_count}个回答，{follower_count}人关注"
            
            hot_question_info = {
                'order': index,
                'title': target.get('title', ''),
                'url': f"{ZHIHU_BASE_URL}/question/{target.get('id', '')}",
                'hot': int(float(item.get('detail_text', '0').replace('万热度', '').strip()) * 10000),
                'intro': excerpt
            }
            hot_questions.append(hot_question_info)
        
        return hot_questions
    except Exception as e:
        print("知乎热榜数据获取失败:", e)
        print("详细错误信息:")
        traceback.print_exc()
        raise