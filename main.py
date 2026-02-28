import subprocess
import requests
import json
from typing import List

class Item:
    def __init__(self, id, name, priceRegular, price, brand):
        self.id = id
        self.name = name
        self.priceRegular = priceRegular
        self.price = price
        self.brand = brand

cookies = {
        'qrator_msid': '1772293306.164.1KZgSdZJT45Cax2k-8q7cipcjk04l5ld5qai2hb2nugf0m3b8',
    }

headers = {
    'deviceid': 'BF4C3443-4A2D-4A10-93F5-3A8771B03743',
    'x-device-brand': 'iPhone',
    'marketingpartnerkey': 'mp401-8fb10269c0700fd680ce9b937e2fcfe3',
    'x-device-id': 'BF4C3443-4A2D-4A10-93F5-3A8771B03743',
    'x-device-os-version': '26.3',
    'accept': 'application/json',
    'experiments': 'exp_about_promocode.test_A,exp_auto_fill_coupon.test,exp_badge_sbp_checkout_step_3.test_B,exp_badges_pers_cashback.test,exp_be_soon_show_explain_message.test,exp_birthday_coupon_skus.test,exp_br_1521_refresh_auth_token.test,exp_cardOne_promo_type.test,exp_cart_save_with_promo.test,exp_chips_online.test,exp_cl_new_csi.test,exp_cl_new_ui_csi_comment.comment,exp_cl_new_ui_csi_comment2.test,exp_cl_omni_authorization.test,exp_cl_omni_refusalprintreceipts.test,exp_delivery_price_info.test,exp_ds_cnc_pers_recom.test,exp_ds_pd_carousel.test,exp_ds_pers_recom_delivery_2.test,exp_edit_payment_type.test,exp_editing_cnc.test,exp_editing_cnc_onboarding.test,exp_email_optional_full_registration.test,exp_fullscreen.test,exp_fullscreen_inapp_vs_native.test1,exp_huawei_adjust_new_tokens.true,exp_import_goods_in_basket.efault,exp_interval_jump.test,exp_items_by_rating.test,exp_kpp_aa.control,exp_leave_order_at_door.test,exp_leave_order_at_door_new.test,exp_lentapay.test,exp_main_page_new_mode_shop.test,exp_main_stories.test,exp_new_action_pages.test,exp_new_matrix.test,exp_novikov_test.OFF,exp_obi_webview.true,exp_onboarding_editing_order.test,exp_online_subscription.test,exp_online_subscription_discount.control,exp_order_created_action_banner.test,exp_order_feedback_show.test,exp_personal_promo_delivery_chips.test,exp_personal_promo_detail_for_delivery.test_2,exp_pickup_in_delivery.test,exp_prices_per_quantum.test,exp_product_page_by_blocks.test,exp_profile_bell.test,exp_profile_stories.test,exp_progressbar_and_title.test,exp_promo_and_bonus.test,exp_qr_cnc.test,exp_recommendation_cms.false,exp_return_available_items.test,exp_samenamespace_check_1.false,exp_samenamespace_check_2.false,exp_sbp_enabled.test,exp_sbp_instead_of_lenta_pay.test_1,exp_search_collections_ranking.test,exp_search_ds_catboost_2.control,exp_search_ds_empty_recom.test,exp_search_fd.test,exp_search_items_by_date.test_B,exp_search_multicard.test,exp_search_my_choice_stock_priority.test_b,exp_search_new_filters.test,exp_search_no_stock.true,exp_search_pinned_reviews.test,exp_search_quantity_discount_promo.test,exp_search_ui_catalog_pim.test,exp_similar_goods_cart.test,exp_start_page.test,exp_start_page_button_notifications.test,exp_start_page_onboarding.test,exp_startpage_redesign_missions.control,exp_startpage_tab_shop_on_the_map.control,exp_status_assemble_completed.test,exp_temp_exp_ds_pd_carousel_a.false,exp_temp_exp_ds_pd_carousel_b.false,exp_temp_samesplit_check_f.b,exp_test_toggle_b2b_b2c_web.test,exp_ui_catalog_level_2.test,exp_web_b2b_excel_load.test,exp_welcome_onboarding.control,exp_where_place_cnc.test,exp_without_a_doorbell.test_A',
    'created': '2026-02-28 18:42:36',
    'user-agent': 'lo, 6.73.0',
    'att': '0',
    'localtime': '2026-02-28T18:42:36+03:00',
    'x-device-name': 'iPhone14,5',
    'team': 'SE',
    # 'cookie': 'qrator_msid=1772293306.164.1KZgSdZJT45Cax2k-8q7cipcjk04l5ld5qai2hb2nugf0m3b8',
    'x-retail-brand': 'lo',
    'priority': 'u=3, i',
    'passportaccesstoken': 'eyJraWQiOiJkVkR2eTBPUmg5bzB4UHhxdnh4SmE0UnlBME1tVVlnSDExdzdQa0diWTlVIiwiYWxnIjoiUlMyNTYiLCJ0eXAiOiJKV1QifQ.eyJpYXQiOjE3NzIyOTI3MzksImlzcyI6InBhc3Nwb3J0Iiwic3ViIjoiYzI4YTJmMmItODEwMS00YTFjLThkYTYtZDIxNWI0ZWUzNTQwIiwiYXpwIjoib21uaUFwcCIsInNlc3Npb25fc3RhdGUiOiJiMzMxNjUyNS1mYTJmLTQzOWItODI2ZS05NDY1OWFjNjhlMmQiLCJzY29wZSI6InByb2ZpbGUgZW1haWwiLCJzaWQiOiJjM2JkNGQ3Yy01ODk1LTRiNjktODdjNy02M2ExNmIxYjYzOGMiLCJicmFuZEdyb3VwIjoiTEVOVEEiLCJzdWJCcmFuZCI6IkxFTlRBIiwiY3JtQ2xpZW50TnVtYmVyIjoiMTE5NTczNjIwIiwiZXhwIjoxNzcyMjkzMDM5LCJqdGkiOiI2M2RkNzk5YS0wNDA2LTQyZWItOWUwZi1hNjlkNjZhZWY4NzMiLCJhdWQiOiJhY2NvdW50IiwidHlwIjoiQmVhcmVyIiwiYWNyIjoiMSIsInJlYWxtX2FjY2VzcyI6eyJyb2xlcyI6WyJvZmZsaW5lX2FjY2VzcyIsInVtYV9hdXRob3JpemF0aW9uIl19LCJyZXNvdXJjZV9hY2Nlc3MiOnsiYWNjb3VudCI6eyJyb2xlcyI6WyJtYW5hZ2UtYWNjb3VudCIsIm1hbmFnZS1hY2NvdW50LWxpbmtzIiwidmlldy1wcm9maWxlIl19fSwicGFzc3BvcnRJZCI6ImMyOGEyZjJiLTgxMDEtNGExYy04ZGE2LWQyMTViNGVlMzU0MCIsIkF1dGhTb3VyY2UiOiJvbW5pQXBwIiwiZW1haWxfdmVyaWZpZWQiOmZhbHNlLCJwcmVmZXJyZWRfdXNlcm5hbWUiOiJjMjhhMmYyYi04MTAxLTRhMWMtOGRhNi1kMjE1YjRlZTM1NDAifQ.Tbg_SszOKeyZFzRdIUWvcPdTwLim24rR9AVIQaJlM9tN3KwVXerLBhmGF9V3MxtZeXLMq-DU-zDzsMiH61jHBKI9IdKcsc2TwORGjqHWIjWBbG3Y_sfQRE9KvI3SGMQuGfORSzO1SQSANe2yJ1MUZNwtRJPVg3XjdgCQv-uGGkUqToCwN8xhCsk3FSLLrBTtOZi5mz6QmF9sQU8gUYc5zhsgMmw0__3yZ9y6UY4DKv-qOWo82qwC04A_xIYlEaQwvQgD_K4J9vNWETOCaw2oPTJSo0p4_tlfuR7BmqxW57QIJp7yA3YYsZTY7wNcg6xzU0tcdl6Kwq5j9sg4CBHhSA',
    'client': 'ios_26.3_6.73.0',
    'qrator-token': 'e3a6eb683d6eb8208ee64a6b2305de2f',
    'requestid': '2xlo1jbapxjnbvat1ti0mezxyzscbtsl',
    'accept-language': 'ru-KZ;q=1.0, en-GB;q=0.9',
    'adid': 'f09b86b955a4e8a64209dd7b25f32af4',
    'method': 'catalogItemsListing',
    'x-platform': 'omniapp',
    'appstore': 'AppStore',
    'sentry-trace': 'dd8775b1fa7d484fb8e183c94f3cf649-10ded4ddd5c24d78-0',
    'x-device-os': 'iOS',
    'x-delivery-mode': 'delivery',
    'advertisingid': '00000000-0000-0000-0000-000000000000',
    'content-type': 'application/json',
    'sessiontoken': 'F05C548B76293F1297E989F8CC50EE0F',
    'app-version': '6.73.0',
    'baggage': 'sentry-environment=production,sentry-public_key=5a0ed5107ed94f37b4277e42af41260d,sentry-release=6.73.0,sentry-trace_id=dd8775b1fa7d484fb8e183c94f3cf649',
    'authtoken': 'F05C548B76293F1297E989F8CC50EE0F',
    'timestamp': '1772293355',
}

headers_st = {
    'deviceid': 'BF4C3443-4A2D-4A10-93F5-3A8771B03743',
    'x-device-brand': 'iPhone',
    'marketingpartnerkey': 'mp403-3a8bc38112eecfff5936dc001481afe3',
    'x-device-id': 'BF4C3443-4A2D-4A10-93F5-3A8771B03743',
    'x-device-os-version': '26.3',
    'accept': 'application/json',
    'experiments': 'exp_about_promocode.test_A,exp_auto_fill_coupon.test,exp_badge_sbp_checkout_step_3.test_B,exp_badges_pers_cashback.test,exp_be_soon_show_explain_message.test,exp_birthday_coupon_skus.test,exp_br_1521_refresh_auth_token.test,exp_cardOne_promo_type.test,exp_cart_save_with_promo.test,exp_chips_online.test,exp_cl_new_csi.test,exp_cl_new_ui_csi_comment.comment,exp_cl_new_ui_csi_comment2.test,exp_cl_omni_authorization.test,exp_cl_omni_refusalprintreceipts.test,exp_delivery_price_info.test,exp_ds_cnc_pers_recom.test,exp_ds_pd_carousel.test,exp_ds_pers_recom_delivery_2.test,exp_edit_payment_type.test,exp_editing_cnc.test,exp_editing_cnc_onboarding.test,exp_email_optional_full_registration.test,exp_fullscreen.test,exp_fullscreen_inapp_vs_native.test1,exp_huawei_adjust_new_tokens.true,exp_import_goods_in_basket.efault,exp_interval_jump.test,exp_items_by_rating.test,exp_kpp_aa.control,exp_leave_order_at_door.test,exp_leave_order_at_door_new.test,exp_lentapay.test,exp_main_page_new_mode_shop.test,exp_main_stories.test,exp_new_action_pages.test,exp_new_matrix.test,exp_novikov_test.OFF,exp_obi_webview.true,exp_onboarding_editing_order.test,exp_online_subscription.test,exp_online_subscription_discount.control,exp_order_created_action_banner.test,exp_order_feedback_show.test,exp_personal_promo_delivery_chips.test,exp_personal_promo_detail_for_delivery.test_2,exp_pickup_in_delivery.test,exp_prices_per_quantum.test,exp_product_page_by_blocks.test,exp_profile_bell.test,exp_profile_stories.test,exp_progressbar_and_title.test,exp_promo_and_bonus.test,exp_qr_cnc.test,exp_recommendation_cms.false,exp_return_available_items.test,exp_samenamespace_check_1.false,exp_samenamespace_check_2.false,exp_sbp_enabled.test,exp_sbp_instead_of_lenta_pay.test_1,exp_search_collections_ranking.test,exp_search_ds_catboost_2.control,exp_search_ds_empty_recom.test,exp_search_fd.test,exp_search_items_by_date.test_B,exp_search_multicard.test,exp_search_my_choice_stock_priority.test_b,exp_search_new_filters.test,exp_search_no_stock.true,exp_search_pinned_reviews.test,exp_search_quantity_discount_promo.test,exp_search_ui_catalog_pim.test,exp_similar_goods_cart.test,exp_start_page.test,exp_start_page_button_notifications.test,exp_start_page_onboarding.test,exp_startpage_redesign_missions.control,exp_startpage_tab_shop_on_the_map.control,exp_status_assemble_completed.test,exp_temp_exp_ds_pd_carousel_a.false,exp_temp_exp_ds_pd_carousel_b.false,exp_temp_samesplit_check_f.b,exp_test_toggle_b2b_b2c_web.test,exp_ui_catalog_level_2.test,exp_web_b2b_excel_load.test,exp_welcome_onboarding.control,exp_where_place_cnc.test,exp_without_a_doorbell.test_A',
    'created': '2026-02-28 18:42:36',
    'user-agent': 'lo, 6.73.0',
    'att': '0',
    'localtime': '2026-02-28T18:42:36+03:00',
    'x-device-name': 'iPhone14,5',
    'team': 'SE',
    # 'cookie': 'qrator_msid=1772293306.164.1KZgSdZJT45Cax2k-8q7cipcjk04l5ld5qai2hb2nugf0m3b8',
    'x-retail-brand': 'lo',
    'priority': 'u=3, i',
    'passportaccesstoken': 'eyJraWQiOiJkVkR2eTBPUmg5bzB4UHhxdnh4SmE0UnlBME1tVVlnSDExdzdQa0diWTlVIiwiYWxnIjoiUlMyNTYiLCJ0eXAiOiJKV1QifQ.eyJpYXQiOjE3NzIyOTI3MzksImlzcyI6InBhc3Nwb3J0Iiwic3ViIjoiYzI4YTJmMmItODEwMS00YTFjLThkYTYtZDIxNWI0ZWUzNTQwIiwiYXpwIjoib21uaUFwcCIsInNlc3Npb25fc3RhdGUiOiJiMzMxNjUyNS1mYTJmLTQzOWItODI2ZS05NDY1OWFjNjhlMmQiLCJzY29wZSI6InByb2ZpbGUgZW1haWwiLCJzaWQiOiJjM2JkNGQ3Yy01ODk1LTRiNjktODdjNy02M2ExNmIxYjYzOGMiLCJicmFuZEdyb3VwIjoiTEVOVEEiLCJzdWJCcmFuZCI6IkxFTlRBIiwiY3JtQ2xpZW50TnVtYmVyIjoiMTE5NTczNjIwIiwiZXhwIjoxNzcyMjkzMDM5LCJqdGkiOiI2M2RkNzk5YS0wNDA2LTQyZWItOWUwZi1hNjlkNjZhZWY4NzMiLCJhdWQiOiJhY2NvdW50IiwidHlwIjoiQmVhcmVyIiwiYWNyIjoiMSIsInJlYWxtX2FjY2VzcyI6eyJyb2xlcyI6WyJvZmZsaW5lX2FjY2VzcyIsInVtYV9hdXRob3JpemF0aW9uIl19LCJyZXNvdXJjZV9hY2Nlc3MiOnsiYWNjb3VudCI6eyJyb2xlcyI6WyJtYW5hZ2UtYWNjb3VudCIsIm1hbmFnZS1hY2NvdW50LWxpbmtzIiwidmlldy1wcm9maWxlIl19fSwicGFzc3BvcnRJZCI6ImMyOGEyZjJiLTgxMDEtNGExYy04ZGE2LWQyMTViNGVlMzU0MCIsIkF1dGhTb3VyY2UiOiJvbW5pQXBwIiwiZW1haWxfdmVyaWZpZWQiOmZhbHNlLCJwcmVmZXJyZWRfdXNlcm5hbWUiOiJjMjhhMmYyYi04MTAxLTRhMWMtOGRhNi1kMjE1YjRlZTM1NDAifQ.Tbg_SszOKeyZFzRdIUWvcPdTwLim24rR9AVIQaJlM9tN3KwVXerLBhmGF9V3MxtZeXLMq-DU-zDzsMiH61jHBKI9IdKcsc2TwORGjqHWIjWBbG3Y_sfQRE9KvI3SGMQuGfORSzO1SQSANe2yJ1MUZNwtRJPVg3XjdgCQv-uGGkUqToCwN8xhCsk3FSLLrBTtOZi5mz6QmF9sQU8gUYc5zhsgMmw0__3yZ9y6UY4DKv-qOWo82qwC04A_xIYlEaQwvQgD_K4J9vNWETOCaw2oPTJSo0p4_tlfuR7BmqxW57QIJp7yA3YYsZTY7wNcg6xzU0tcdl6Kwq5j9sg4CBHhSA',
    'client': 'ios_26.3_6.73.0',
    'qrator-token': 'e3a6eb683d6eb8208ee64a6b2305de2f',
    'requestid': '2xlo1jbapxjnbvat1ti0mezxyzscbtsl',
    'accept-language': 'ru-KZ;q=1.0, en-GB;q=0.9',
    'adid': 'f09b86b955a4e8a64209dd7b25f32af4',
    'method': 'catalogItemsListing',
    'x-platform': 'omniapp',
    'appstore': 'AppStore',
    'sentry-trace': 'dd8775b1fa7d484fb8e183c94f3cf649-10ded4ddd5c24d78-0',
    'x-device-os': 'iOS',
    'x-delivery-mode': 'delivery',
    'advertisingid': '00000000-0000-0000-0000-000000000000',
    'content-type': 'application/json',
    'sessiontoken': 'F05C548B76293F1297E989F8CC50EE0F',
    'app-version': '6.73.0',
    'baggage': 'sentry-environment=production,sentry-public_key=5a0ed5107ed94f37b4277e42af41260d,sentry-release=6.73.0,sentry-trace_id=dd8775b1fa7d484fb8e183c94f3cf649',
    'authtoken': 'F05C548B76293F1297E989F8CC50EE0F',
    'timestamp': '1772293355',
}

def parse(categoryId: int, headers: dict):
    command1 = subprocess.run('printf \'{\\x0a  "limit" : 500,\\x0a  "categoryId" : %d,\\x0a  "sort" : {\\x0a    "type" : "popular",\\x0a    "order" : "desc"\\x0a  },\\x0a  "offset" : 0\\x0a}\'' % categoryId, shell=True, capture_output=True, text=True).stdout
    command2 = subprocess.run('printf \'{\\x0a  "limit" : 500,\\x0a  "categoryId" : %d,\\x0a  "sort" : {\\x0a    "type" : "popular",\\x0a    "order" : "desc"\\x0a  },\\x0a  "offset" : 150\\x0a}\'' % categoryId, shell=True, capture_output=True, text=True).stdout
    command3 = subprocess.run('printf \'{\\x0a  "limit" : 500,\\x0a  "categoryId" : %d,\\x0a  "sort" : {\\x0a    "type" : "popular",\\x0a    "order" : "desc"\\x0a  },\\x0a  "offset" : 300\\x0a}\'' % categoryId, shell=True, capture_output=True, text=True).stdout
    command4 = subprocess.run('printf \'{\\x0a  "limit" : 500,\\x0a  "categoryId" : %d,\\x0a  "sort" : {\\x0a    "type" : "popular",\\x0a    "order" : "desc"\\x0a  },\\x0a  "offset" : 450\\x0a}\'' % categoryId, shell=True, capture_output=True, text=True).stdout

    data1 = command1
    data2 = command2
    data3 = command3
    data4 = command4

    response1 = requests.post('https://api.lenta.com/v1/catalog/items', cookies=cookies, headers=headers, data=data1)
    response2 = requests.post('https://api.lenta.com/v1/catalog/items', cookies=cookies, headers=headers, data=data2)
    response3 = requests.post('https://api.lenta.com/v1/catalog/items', cookies=cookies, headers=headers, data=data3)
    response4 = requests.post('https://api.lenta.com/v1/catalog/items', cookies=cookies, headers=headers, data=data4)
    
    return (response1.json(), response2.json(), response3.json(), response4.json())

def parse_brands(categoryId: int, headers: dict):
    command = subprocess.run('printf \'{\\x0a  "requestType" : "1",\\x0a  "categoryId" : %d,\\x0a  "key" : "brand"\\x0a}\'' % categoryId, shell=True, capture_output=True, text=True).stdout
    URL = "https://api.lenta.com/v1/catalog/items/filter/values"

    data = command

    response = requests.post(URL, cookies=cookies, headers=headers, data=data)
    return response.json()

def get_brand(name: str, brand_values: List[str]):
    for brand in brand_values:
        if brand in name:
            return brand
    return None

def get_items(data: dict):
    return data.get("items", [])

def get_important_data(data: tuple, categoryId: int, headers: dict):
    result = []

    data1 = data[0]
    data2 = data[1]
    data3 = data[2]
    data4 = data[3]

    items1 = get_items(data1)
    items2 = get_items(data2)
    items3 = get_items(data3)
    items4 = get_items(data4)

    items = items1 + items2 + items3 + items4

    brands = parse_brands(categoryId, headers)
    popular_brands = []
    simple_brands = []
    try:
        popular_brands = [brand.get("value", None) for brand in brands.get("popular_values")]
    except Exception:
        pass

    try:
        simple_brands = [brand.get("value", None) for brand in brands.get("values")]
    except Exception:
        pass

    brand_values = popular_brands + simple_brands

    for i, item in enumerate(items):
        if i <= 500:
            item_id = item.get("id", None)
            item_name = item.get("name", None)
            item_prices = item.get("prices", None)
            item_price_regular = item_prices.get("priceRegular", None)
            item_price = item_prices.get("price", None)
            item_brand = None
            if brand_values:
                item_brand = get_brand(item_name, brand_values)

            result.append(Item(
                id = item_id,
                name = item_name,
                priceRegular = item_price_regular,
                price = item_price,
                brand = item_brand
            ).__dict__)
        else:
            break

    return result

def save_data(data: dict, filename: str):
    with open(filename, mode="w", encoding="UTF-8") as file:
        file.write(json.dumps(data, indent=4, ensure_ascii=False,))

def main():
    moscow_data = get_important_data(parse(2673, headers), 2673, headers) # одежда
    st_data = get_important_data(parse(1439, headers_st), 1439, headers_st)
    filename = "moscow_data.json"
    filename = "st_data.json"

    save_data(moscow_data, filename)
    save_data(st_data, filename)

if __name__ == "__main__":
    main()