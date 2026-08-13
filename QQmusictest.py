from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time


class QQTestEdge:
    def test(self):
        # 创建Edge浏览器选项
        edge_options = webdriver.EdgeOptions()
        
        # 可选：添加一些Edge浏览器的配置选项
        edge_options.add_argument("--start-maximized")
        edge_options.add_argument("--disable-notifications")
        # edge_options.add_argument("--inprivate")  # 隐私模式

        # 创建EdgeDriver实例（Selenium 4.6+会自动管理驱动）
        driver = webdriver.Edge(options=edge_options)

        # 最大化窗口
        driver.maximize_window()

        # 设置隐式等待
        driver.implicitly_wait(10)

        try:
            # 打开QQ音乐网站
            driver.get("https://y.qq.com")
            print("✅ 已打开QQ音乐网站")
            action = ActionChains(driver)

            time.sleep(2)  # 等待页面加载

            # ========== 第一步：轮播图操作 ==========
            print("\n🎯 第一步：轮播图操作")

            # 点击左侧箭头
            try:
                left_arrow = driver.find_element(By.XPATH, "/html/body/div/div/div[2]/div[2]/div[1]/a")
                left_arrow.click()
                print("✅ 点击了左侧箭头")
                time.sleep(1)
            except Exception as e:
                print(f"⚠️ 未找到左侧箭头: {e}")

            # 点击右侧箭头
            try:
                right_arrow = driver.find_element(By.XPATH, "/html/body/div/div/div[2]/div[2]/div[2]/a/i[2]")
                right_arrow.click()
                print("✅ 点击了右侧箭头")
                time.sleep(1)

                # 再次点击轮播图
                driver.find_element(By.XPATH, "/html/body/div/div/div[2]/div[2]/div[2]/a").click()
                print("✅ 再次点击轮播图")
                time.sleep(1)
            except Exception as e:
                print(f"⚠️ 轮播图操作失败: {e}")

            # ========== 第二步：登录操作 ==========
            print("\n🎯 第二步：登录操作")

            # 点击登录按钮
            try:
                login_button = driver.find_element(By.XPATH, "/html/body/div/div/div[1]/div/div[2]/span/a")
                login_button.click()
                print("✅ 点击了登录按钮")
                time.sleep(2)
            except Exception as e:
                print(f"❌ 未找到登录按钮: {e}")
                # 尝试备用选择器
                try:
                    login_button = driver.find_element(By.CSS_SELECTOR, ".head__login")
                    login_button.click()
                    print("✅ 通过备用选择器点击了登录按钮")
                    time.sleep(2)
                except:
                    print("❌ 登录失败，跳过登录步骤")

            # 切换到登录frame
            try:
                driver.switch_to.frame("login_frame")
                driver.switch_to.frame("ptlogin_iframe")
                print("✅ 已切换到登录frame")
            except Exception as e:
                print(f"⚠️ 切换frame失败: {e}")
                # 尝试直接切换到二维码区域
                try:
                    driver.switch_to.default_content()
                    driver.switch_to.frame(0)
                    driver.switch_to.frame(0)
                except:
                    pass

            print("\n" + "=" * 60)
            print("📱 请手动扫码登录！")
            print("你有 60 秒时间扫码")
            print("扫码成功后，程序会自动继续")
            print("=" * 60 + "\n")

            # 给你60秒时间手动扫码登录
            start_time = time.time()
            timeout = 60

            while time.time() - start_time < timeout:
                # 检查是否还在登录frame中
                try:
                    # 尝试查找登录相关的元素
                    driver.find_element(By.ID, "qr_area")
                    time.sleep(1)  # 每1秒检查一次

                    # 显示剩余时间
                    remaining = int(timeout - (time.time() - start_time))
                    if remaining % 10 == 0:  # 每10秒显示一次
                        print(f"⏳ 等待扫码... 剩余时间: {remaining}秒")

                except:
                    # 如果找不到二维码区域，可能是登录成功了
                    print("✅ 检测到登录可能已完成")
                    break
            else:
                print("⚠️ 登录超时，继续执行后续测试")

            # 返回主frame
            driver.switch_to.default_content()
            time.sleep(2)

            # ========== 第三步：歌手页面操作 ==========
            print("\n🎯 第三步：歌手页面操作")

            # 点击歌手
            try:
                singer_tab = driver.find_element(By.XPATH, "/html/body/div/div/div[1]/div/ul[2]/li[2]/a")
                singer_tab.click()
                print("✅ 点击了歌手分类")
                time.sleep(2)
            except Exception as e:
                print(f"❌ 未找到歌手分类: {e}")
                # 尝试直接访问歌手页面
                driver.get("https://y.qq.com/portal/singer_list.html")
                time.sleep(2)

            # ========== 点击第一个歌手 ==========
            print("\n🎯 点击第一个歌手（智能查找）")

            # 滚动页面
            driver.execute_script("window.scrollTo(0, 500)")
            time.sleep(2)

            # 方法1: 查找所有歌手链接
            singer_clicked = False
            try:
                # 查找所有包含歌手链接的元素
                all_singer_elements = driver.find_elements(By.XPATH, "//a[contains(@href, '/n/ryqq/singer/')]")

                if all_singer_elements:
                    print(f"✅ 找到 {len(all_singer_elements)} 个歌手链接")

                    # 过滤掉无效的链接（无文本、隐藏的链接等）
                    valid_singers = []
                    for singer in all_singer_elements:
                        try:
                            # 检查元素是否可见
                            if singer.is_displayed():
                                singer_text = singer.text.strip()
                                singer_href = singer.get_attribute("href")
                                if singer_text:  # 有文本内容
                                    print(f"  歌手: {singer_text} - {singer_href}")
                                    valid_singers.append(singer)
                        except:
                            continue

                    print(f"✅ 过滤后得到 {len(valid_singers)} 个可见歌手链接")

                    if valid_singers:
                        # 点击第一个有效的歌手
                        first_singer = valid_singers[0]
                        print(f"📱 准备点击: {first_singer.text if first_singer.text else '第一个歌手'}")

                        # 滚动到元素可见位置
                        driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", first_singer)
                        time.sleep(1)

                        # 尝试点击
                        first_singer.click()
                        print("✅ 成功点击第一个歌手")
                        singer_clicked = True
                        time.sleep(3)
                    else:
                        print("⚠️ 没有找到可见的歌手链接")
                else:
                    print("⚠️ 没有找到歌手链接")

            except Exception as e:
                print(f"方法1失败: {e}")

            # 方法2: 如果方法1失败，尝试通过歌手图片查找
            if not singer_clicked:
                print("\n🎯 尝试方法2: 通过歌手图片查找")
                try:
                    # 查找歌手图片
                    singer_images = driver.find_elements(By.CSS_SELECTOR,
                                                         "img[src*='singer'], img[alt*='歌手'], [class*='singer'] img, [class*='singer-img']")

                    if singer_images:
                        print(f"✅ 找到 {len(singer_images)} 个歌手图片")

                        for img in singer_images:
                            try:
                                if img.is_displayed():
                                    # 找到图片的父链接
                                    parent_link = driver.execute_script(
                                        "return arguments[0].closest('a');", img
                                    )

                                    if parent_link:
                                        # 滚动到元素可见位置
                                        driver.execute_script("arguments[0].scrollIntoView({block: 'center'});",
                                                              parent_link)
                                        time.sleep(1)

                                        # 点击链接
                                        parent_link.click()
                                        print("✅ 通过图片点击了歌手")
                                        singer_clicked = True
                                        time.sleep(3)
                                        break
                            except:
                                continue
                    else:
                        print("⚠️ 没有找到歌手图片")

                except Exception as e:
                    print(f"方法2失败: {e}")

            # 方法3: 如果以上方法都失败，尝试点击第一个包含歌手名字的元素
            if not singer_clicked:
                print("\n🎯 尝试方法3: 通过歌手名称查找")
                try:
                    # 常见的歌手名字
                    common_singer_names = ["周杰伦", "林俊杰", "陈奕迅", "邓紫棋", "薛之谦", "Taylor Swift"]

                    for singer_name in common_singer_names:
                        try:
                            singer_element = driver.find_element(By.XPATH, f"//*[contains(text(), '{singer_name}')]")
                            if singer_element.is_displayed():
                                # 滚动到元素
                                driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", singer_element)
                                time.sleep(1)

                                # 尝试点击
                                singer_element.click()
                                print(f"✅ 点击了歌手: {singer_name}")
                                singer_clicked = True
                                time.sleep(3)
                                break
                        except:
                            continue

                    if not singer_clicked:
                        print("⚠️ 没有找到常见歌手")

                except Exception as e:
                    print(f"方法3失败: {e}")

            if not singer_clicked:
                print("❌ 无法自动点击歌手，请手动点击一个歌手，然后按回车继续...")
                input("手动点击后按回车: ")

            time.sleep(2)

            # ========== 第四步：播放歌曲 ==========
            print("\n🎯 第四步：播放歌曲并播放10秒")

            # 先滚动一下
            driver.execute_script("window.scrollTo(0, 300)")
            time.sleep(1)

            # 查找播放按钮
            play_button_found = False
            play_button = None

            # 方法1: 查找播放/暂停按钮
            play_buttons = driver.find_elements(By.CSS_SELECTOR,
                                                ".btn__txt, [class*='play'], [class*='btn-play'], [class*='play-btn'], "
                                                "button[title*='播放'], button[title*='Play'], "
                                                "[aria-label*='播放'], [aria-label*='Play'], "
                                                "[data-action*='play'], [data-role*='play']")

            if play_buttons:
                for btn in play_buttons:
                    try:
                        if btn.is_displayed() and btn.is_enabled():
                            btn_text = btn.text.strip()
                            print(f"📱 找到播放按钮: {btn_text if btn_text else '播放按钮'}")
                            play_button = btn
                            play_button_found = True
                            break
                    except:
                        continue

            # 方法2: 如果没找到，查找通用的播放图标
            if not play_button_found:
                play_icons = driver.find_elements(By.CSS_SELECTOR,
                                                  "[class*='icon-play'], [class*='play-icon'], "
                                                  "svg[aria-label*='播放'], svg[aria-label*='Play'], "
                                                  "i[class*='play'], i[class*='icon-play']")

                if play_icons:
                    for icon in play_icons:
                        try:
                            if icon.is_displayed():
                                # 找到图标的父按钮
                                parent_btn = driver.execute_script(
                                    "return arguments[0].closest('button, a, [role=\"button\"]');", icon
                                )
                                if parent_btn and parent_btn.is_displayed() and parent_btn.is_enabled():
                                    play_button = parent_btn
                                    play_button_found = True
                                    print("📱 通过播放图标找到播放按钮")
                                    break
                        except:
                            continue

            # 方法3: 如果还没找到，查找第一首歌曲的播放按钮
            if not play_button_found:
                song_items = driver.find_elements(By.CSS_SELECTOR,
                                                  "[class*='song-item'], [class*='songlist'], [class*='track']")

                if song_items:
                    for song in song_items:
                        try:
                            # 在歌曲项内查找播放按钮
                            play_btns_in_song = song.find_elements(By.CSS_SELECTOR,
                                                                   "button, [class*='play'], [role='button']")

                            for btn in play_btns_in_song:
                                try:
                                    if btn.is_displayed() and btn.is_enabled():
                                        play_button = btn
                                        play_button_found = True
                                        print("📱 在歌曲项内找到播放按钮")
                                        break
                                except:
                                    continue
                            if play_button_found:
                                break
                        except:
                            continue

            # 如果找到播放按钮，点击并播放10秒
            if play_button_found and play_button:
                try:
                    # 滚动到播放按钮
                    driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", play_button)
                    time.sleep(1)

                    # 点击播放按钮
                    play_button.click()
                    print("✅ 已点击播放按钮")

                    # 等待10秒，让歌曲播放
                    print("⏳ 正在播放歌曲，等待10秒...")
                    for i in range(10, 0, -1):
                        print(f"  剩余播放时间: {i}秒")
                        time.sleep(1)

                    print("✅ 歌曲已播放10秒")

                except Exception as e:
                    print(f"❌ 播放操作失败: {e}")
            else:
                print("⚠️ 未找到播放按钮，跳过播放步骤")

            time.sleep(2)

            # ========== 第五步：处理新窗口 ==========
            print("\n🎯 第五步：处理新窗口")

            handles = driver.window_handles
            old_handle = driver.current_window_handle

            if len(handles) > 1:
                for handle in handles:
                    if handle != old_handle:
                        driver.switch_to.window(handle)

                        # 点击"我知道了"
                        try:
                            know_button = driver.find_element(By.XPATH,
                                                              "/html/body/div[5]/div/div[2]/div/div[2]/div/div/div[3]/button")
                            action.move_to_element(know_button).click().perform()
                            print("✅ 点击了'我知道了'按钮")
                        except:
                            print("⚠️ 未找到'我知道了'按钮，可能已自动关闭")

                        time.sleep(3)

                        # 关闭当前页面
                        driver.close()
                        driver.switch_to.window(old_handle)
                        print("✅ 已关闭新窗口并返回主窗口")
                        break

            # ========== 第六步：评论歌曲 ==========
            print("\n🎯 第六步：评论歌曲")

            try:
                comment_area = driver.find_element(By.XPATH, "//*[@id='comment_box']/div[2]/div[1]/div[1]/div[1]")
                comment_area.click()
                time.sleep(1)

                # 再次点击确保激活
                comment_area.click()
                time.sleep(1)

                comment_input = driver.find_element(By.XPATH, "//*[@id='comment_box']/div[2]/div[1]/div[1]/div[2]")
                comment_input.send_keys("真好听！自动化测试评论")
                time.sleep(1)

                submit_btn = driver.find_element(By.XPATH, "//*[@id='comment_box']/div[2]/div[2]/a")
                submit_btn.click()
                print("✅ 已发表评论")
            except:
                print("⚠️ 评论功能不可用或已更改")

            time.sleep(2)

            # ========== 第七步：返回 ==========
            print("\n🎯 第七步：返回上一页")
            driver.back()
            time.sleep(2)

            # ========== 第八步：搜索 ==========
            print("\n🎯 第八步：搜索功能")
            try:
                search_box = driver.find_element(By.XPATH, "//*[@id='app']/div/div[1]/div/div[1]/div[1]/input")
                search_box.send_keys("Don't Be So Serious")
                search_box.send_keys(Keys.ENTER)
                print("✅ 已执行搜索")
            except:
                print("⚠️ 搜索功能不可用")

            time.sleep(2)

            # ========== 第九步：验证结果 ==========
            print("\n🎯 第九步：验证搜索结果")
            try:
                title_element = driver.find_element(By.XPATH, "//*[@id='zhida_singer']/div/div[1]/h2/a")
                title = title_element.text

                if title == "Low Roar":
                    print("🎉 测试成功！找到预期结果: Low Roar")
                else:
                    print(f"⚠️ 测试警告！预期: 'Low Roar', 实际: '{title}'")
            except:
                print("⚠️ 未找到预期元素，网站可能已更新")

            time.sleep(2)

            print("\n" + "=" * 60)
            print("✅ 自动化测试流程完成！")
            print("=" * 60)

        except Exception as e:
            print(f"\n❌ 测试过程中发生错误: {e}")
            import traceback
            traceback.print_exc()

        finally:
            # 退出浏览器
            input("\n按回车键关闭浏览器...")
            driver.quit()
            print("✅ 浏览器已关闭")


# 运行测试
if __name__ == "__main__":
    test = QQTestEdge()
    test.test()