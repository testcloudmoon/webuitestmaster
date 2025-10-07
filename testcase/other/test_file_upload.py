from pageObject.other.file_upload_page import FilesUploadPage
import allure

@allure.epic('文件上传测试')
class TestFilesUpload:

    @allure.story('成功上传文件。')
    def test_file_upload_success(self, not_login_driver):
        fu = FilesUploadPage(not_login_driver)
        fu.files_upload()
        assert fu.get_tag_text(fu.assert_result) != ''
        # assert fu.get_tag_text(fu.assert_result) == ''