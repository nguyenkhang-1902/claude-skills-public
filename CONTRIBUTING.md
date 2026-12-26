# Đóng góp

## Cách nhanh nhất

[Mở một đề xuất skill](https://github.com/nguyenkhang-1902/claude-skills-public/issues/new?template=de-xuat-skill.yml), dán link và nói nó giúp được gì. Bạn không cần viết code.

## Một skill được nhận khi

- **Rõ tác giả và license.** Không tìm được license thì chỉ giới thiệu bằng link, không chép vào repo.
- **Không trùng việc** với skill đã có. Nếu trùng, nói rõ nó hơn ở điểm nào.
- **Mô tả nói rõ khi nào dùng và khi nào không dùng**, để Claude không gọi nhầm.
- **Không chứa** mật khẩu, khóa API hay thông tin nội bộ.
- **Nói trước** nếu skill có hook, tải file hoặc gọi ra mạng.

## Gửi pull request

- **Skill của người khác đã đóng gói thành plugin:** thêm một mục vào `.claude-plugin/marketplace.json`, trỏ tới repo gốc và ghim `sha`.
- **Skill bạn tự viết:** nên để ở repo của bạn rồi trỏ tới theo cách trên, như vậy tên bạn luôn đi cùng skill.
- **Sửa skill có sẵn:** sửa trong `plugins/<plugin>/skills/<skill>/`.

Kiểm tra trước khi gửi:

```bash
claude plugin validate .
```

Một phần repo được sinh tự động từ nguồn khác, nên thay đổi của bạn có thể được đưa vào ở bản phát hành kế tiếp thay vì bấm merge trực tiếp. Tên bạn vẫn được ghi lại.
