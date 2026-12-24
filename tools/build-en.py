#!/usr/bin/env python3
"""Sinh en/index.html (tiếng Anh) từ index.html (tiếng Việt).
Sửa giá / nội dung ở index.html rồi chạy:  python3 tools/build-en.py
Nếu có câu tiếng Việt mới chưa dịch, script báo lỗi và không ghi file: thêm bản dịch vào T."""
import re, sys, pathlib
ROOT = pathlib.Path(__file__).resolve().parent.parent
src = (ROOT/'index.html').read_text(encoding='utf-8')

T = r'''
<html lang="vi"> => <html lang="en">
<title>Mộc Hoa Các — Quà Tết Đinh Mùi 2027 | Laan</title> => <title>Mộc Hoa Các — Tết 2027 Gift Hampers, Year of the Goat | Laan</title>
Mộc Hoa Các — bộ sưu tập quà Tết 2027 của Laan Plant &amp; Gift Store. 5 bộ quà mây tre, gỗ, giỏ đan thủ công cùng chú dê sáp Đinh Mùi, từ 399.000đ. Nhận đặt trước, quà doanh nghiệp, xuất hóa đơn VAT. => Mộc Hoa Các — the Tết (Lunar New Year) 2027 gift collection from Laan Plant &amp; Gift Store, Vietnam. Five handcrafted hampers in rattan, bamboo and wood, from 399,000₫. Pre-orders, corporate gifts and VAT invoices.
content="Mộc Hoa Các — Quà Tết Đinh Mùi 2027 từ Laan" => content="Mộc Hoa Các — Tết 2027 Gift Hampers by Laan"
5 bộ quà Tết thủ công: Lộc Phát, Khai Hoa, An Khang, Cẩm Đình, Hương Mộc. Nhận đặt trước từ 15/11. => Five handcrafted Tết hampers: Lộc Phát, Khai Hoa, An Khang, Cẩm Đình, Hương Mộc. Pre-orders open since 15 November.
<link rel="canonical" href="https://laan.info/"> => <link rel="canonical" href="https://laan.info/en/">
<a href="en/" class="lang" lang="en" hreflang="en" aria-label="Switch to English">EN</a> => <a href="../" class="lang" lang="vi" hreflang="vi" aria-label="Chuyển sang tiếng Việt">VI</a>
Laan Plant &amp; Gift Store — về đầu trang => Laan Plant &amp; Gift Store — back to top
<a href="#bo-qua">Bộ quà</a> => <a href="#bo-qua">Hampers</a>
<a href="#chu-de">Chú dê Đinh Mùi</a> => <a href="#chu-de">Year of the Goat</a>
<a href="#doanh-nghiep">Quà doanh nghiệp</a> => <a href="#doanh-nghiep">Corporate gifts</a>
<a href="#hoi-dap">Đặt trước &amp; giao hàng</a> => <a href="#hoi-dap">Ordering &amp; delivery</a>
aria-label="Giỏ hàng" => aria-label="Cart"
class="nav-cta">Đặt trước</a> => class="nav-cta">Pre-order</a>
Quà 20/11 “The Light” vẫn đang nhận đơn → => “The Light” gifts still available (Vietnamese) →
<h1 class="sr-only">Mộc Hoa Các — Quà Tết Đinh Mùi 2027 từ Laan</h1> => <h1 class="sr-only">Mộc Hoa Các — Tết 2027 gift hampers by Laan</h1>
Quà Tết 2027 Mộc Hoa Các: người mẫu cầm giỏ đan Khai Hoa và khay gỗ Hương Mộc => Mộc Hoa Các Tết 2027 gifts: models holding the Khai Hoa woven basket and the Hương Mộc wooden tray
>Quà Tết Đinh Mùi 2027</span> => >Lunar New Year 2027 · Year of the Goat</span>
Gói trọn xuân sang trong nếp thủ công => The spirit of spring, wrapped by hand
Năm bộ quà từ mây tre, gỗ và hộp giấy ép kim, kèm chú dê sáp may mắn cho năm Đinh Mùi. Nhận đặt trước từ hôm nay, giao trước Tết. => Five gift hampers in rattan, bamboo, wood and foil-stamped paper, with a lucky wax goat for the Year of the Goat. Pre-order today, delivered before Tết, the Vietnamese Lunar New Year.
Xem 5 bộ quà => See the 5 hampers
Báo giá doanh nghiệp => Corporate quote
<span>Từ 399.000đ</span><span>Giá đã gồm VAT 8%</span><span>Xuất hóa đơn VAT</span><span>Giao tận nơi</span> => <span>From 399,000₫</span><span>Prices include 8% VAT</span><span>VAT invoices issued</span><span>Door-to-door delivery</span>
Câu chuyện bộ sưu tập => The story behind the collection
“Mỗi món quà là sự kết hợp giữa chất liệu tự nhiên, nét thủ công tinh tế và sắc màu Tết Việt.” => “Every gift brings together natural materials, fine handcraft and the colours of a Vietnamese Tết.”
Mộc Hoa Các – bộ sưu tập quà Tết 2027 từ Laan – mang đến năm dòng quà với thiết kế riêng biệt, kết hợp mây, tre, gỗ và những thức quà ngày xuân. Đa dạng lựa chọn theo ngân sách, phù hợp trao gửi đến gia đình, bạn bè và đối tác. => Mộc Hoa Các, Laan’s Tết 2027 collection, offers five distinct designs that pair rattan, bamboo and wood with the treats of the season. There are options for every budget, for family, friends and business partners.
<h3>Chất liệu tự nhiên</h3><p>Mây, tre, gỗ và giỏ đan, những chất liệu mộc mạc mà bền bỉ. Hết Tết, chiếc hộp vẫn ở lại trong nhà. => <h3>Wood: natural materials</h3><p>Rattan, bamboo, wood and woven baskets: humble materials that last. When Tết is over, the box stays in the home.
<h3>Mùa xuân nở rộ</h3><p>Hoa mai, pháo hoa, sóng biển in trên từng hộp giấy nhỏ. Mở lớp này lại gặp một điều bất ngờ khác. => <h3>Blossom: spring in bloom</h3><p>Apricot blossoms, fireworks and ocean waves decorate each small box. Every layer you open reveals another surprise.
<h3>Chốn cất điều lành</h3><p>Mỗi hộp quà như một gác nhỏ cất giữ lời chúc, để mở ra trong những ngày đầu năm. => <h3>Pavilion: a home for good wishes</h3><p>Each hamper is like a little pavilion that keeps your wishes safe, to be opened in the first days of the year.
Năm bộ quà · năm lời chúc => Five hampers · five wishes
Chọn món quà vừa với tấm lòng => Choose the gift that says it best
Mỗi bộ có nhiều lựa chọn đánh số. Giá niêm yết đã gồm VAT 8%. => Each hamper comes in several numbered options. Listed prices include 8% VAT.
aria-label="Lọc theo ngân sách" => aria-label="Filter by budget"
>Tất cả</button> => >All</button>
>Dưới 500k</button> => >Under 500k</button>
>800k – 1 triệu</button> => >800k – 1M</button>
>Trên 1 triệu</button> => >Over 1M</button>
Chú dê sáp may mắn đặt trên giỏ quà Mộc Hoa Các => Lucky wax goat on a Mộc Hoa Các gift basket
Linh vật năm Đinh Mùi => Zodiac animal of 2027
<h2 class="sec-title">Chú dê may mắn</h2> => <h2 class="sec-title">The lucky goat</h2>
Lấy cảm hứng từ linh vật năm Đinh Mùi, chú dê sáp được Laan gửi gắm như một lời chúc về sự hiền hòa, bình an và đủ đầy. Một món quà nhỏ mang ý nghĩa may mắn, có thể lưu giữ và trang trí trong những ngày đầu năm. => Inspired by the zodiac animal of 2027, our wax goat carries a wish for gentleness, peace and plenty. It is a small token of good luck to keep and to decorate the home in the first days of the year.
Đặc quyền đi kèm bộ quà => Included with your hamper
Thiệp chúc Tết thiết kế riêng => Specially designed Tết card
Hỗ trợ ghi lời chúc theo yêu cầu. => We can add your personal message.
Hộp giấy riêng cho từng sản phẩm => An individual box for every item
Đồng bộ họa tiết Tết. Tất cả hộp giấy và tag giấy đều được ép kim sang trọng. => Matching Tết patterns, with elegant foil stamping on every box and tag.
Túi giấy trao quà => Paper gift bag
Hoàn thiện trải nghiệm biếu tặng. => The finishing touch for giving.
<b>Chú dê sáp may mắn</b><span>Tùy theo từng lựa chọn quà. => <b>Lucky wax goat</b><span>Included in selected options.
Hương vị bên trong => The flavours inside
Mâm quà <em>ngày Tết</em> => A Tết <em>tasting table</em>
Tuyển chọn các món ăn ngày xuân với hương vị đa dạng, từ trái cây sấy dẻo, các loại hạt dinh dưỡng đến thức ăn vặt đậm vị. Mỗi món được đóng túi hút chân không, đặt trong hộp giấy mang họa tiết Tết. => A selection of festive treats, from soft-dried fruit and wholesome nuts to savoury snacks. Each one is vacuum-packed and placed in a paper box with Tết patterns.
Chua ngọt, thơm xoài chín => Sweet and tangy, with ripe mango aroma
Bùi béo, ngọt dịu => Rich, nutty and gently sweet
Hạt to, béo thanh => Large nuts, delicately buttery
Ngọt thanh, dẻo mềm => Lightly sweet, soft and chewy
Ngọt tự nhiên => Naturally sweet
Trẻ nhỏ đều mê => A favourite with children
Giòn rụm, đậm vị => Crunchy and full of flavour
Cay nhẹ, thơm lá chanh => Mildly spicy, fragrant with lime leaf
Thơm dịu hương nhài => Soft jasmine fragrance
Túi 100g => 100 g pouch
Túi 65g => 65 g pouch
Hũ quà ngày xuân => Spring gift jars
Hũ quà <em>sấy dẻo &amp; hạt</em> => Jars of <em>dried fruit &amp; nuts</em>
Trái cây sấy dẻo và các loại hạt Việt Nam đựng trong hũ nhựa nắp vàng, nhãn đỏ ép kim, sang trọng và tiện dùng. Có thể thêm vào set quà hoặc đặt riêng theo yêu cầu. => Vietnamese soft-dried fruit and nuts in plastic jars with gold lids and red foil-stamped labels, elegant and easy to enjoy. Add them to a hamper or order them separately on request.
Dàn hũ nhựa nắp vàng, nhãn đỏ: vỏ bưởi, cam, mãng cầu, ổi, thơm, đu đủ, xoài, chanh dây, hạt điều => Jars with gold lids and red labels: pomelo peel, orange, soursop, guava, pineapple, papaya, mango, passion fruit, cashews
Cận cảnh nhãn đỏ ép kim trên các hũ sấy dẻo => Close-up of the red foil-stamped labels on the dried fruit jars
<th>STT</th><th>Sản phẩm (hũ nhựa)</th><th>Trọng lượng</th> => <th>No.</th><th>Product (plastic jar)</th><th>Weight</th>
>Trái cây sấy dẻo</th> => >Soft-dried fruit</th>
<td>Vỏ bưởi sấy dẻo</td> => <td>Soft-dried pomelo peel</td>
<td>Vỏ bưởi chanh dây sấy dẻo</td> => <td>Soft-dried pomelo peel with passion fruit</td>
<td>Chanh dây Bazan sấy dẻo (miếng)</td> => <td>Soft-dried Bazan highland passion fruit (pieces)</td>
<td>Đu đủ sấy dẻo</td> => <td>Soft-dried papaya</td>
<td>Xoài keo sấy dẻo đặc biệt</td> => <td>Special soft-dried Keo mango</td>
<td>Xoài muối ớt chua cay</td> => <td>Sour &amp; spicy chilli-salt mango</td>
<td>Xoài sấy dẻo phủ socola</td> => <td>Chocolate-coated soft-dried mango</td>
<td>Thơm sấy dẻo Hậu Giang ít đường</td> => <td>Low-sugar soft-dried Hậu Giang pineapple</td>
<td>Ổi sấy dẻo</td> => <td>Soft-dried guava</td>
<td>Ổi muối ớt sấy dẻo</td> => <td>Soft-dried chilli-salt guava</td>
<td>Cam vàng Navel Úc sấy dẻo</td> => <td>Soft-dried Australian Navel orange</td>
<td>Nho khô 3 màu</td> => <td>Three-colour raisins</td>
>Các loại hạt</th> => >Nuts</th>
Hạt điều Bình Phước rang muối size L => Salted roasted Bình Phước cashews, size L
Hạt điều tỏi ớt truyền thống => Traditional garlic &amp; chilli cashews
Hạt điều chocolate Malaysia => Malaysian chocolate cashews
Hạt điều Tomyum Thái => Thai tom yum cashews
Hạt điều vị dừa => Coconut cashews
Hạt điều vị quế => Cinnamon cashews
Hạt macca Đắk Lắk thượng hạng => Premium Đắk Lắk macadamias
>Khô</th> => >Jerky</th>
Khô gà lá chanh loại 1 => Grade 1 chicken jerky with lime leaf
Khô heo cháy tỏi => Garlic pork jerky
Khô bò miếng thượng hạng => Premium sliced beef jerky
>Trà &amp; thảo mộc</th> => >Tea &amp; herbs</th>
Hồng trà Shan tuyết => Shan Tuyết black tea
Đông trùng hạ thảo => Cordyceps
Nấm linh chi thái lát => Sliced lingzhi (reishi) mushroom
Đi cùng bộ quà => Paired with your hamper
Vang trái cây <em>laRuVie</em> => <em>laRuVie</em> fruit wine
Mang hương vị trái cây Việt Nam vào những khoảnh khắc sum vầy ngày Tết. Vang trái cây laRuVie với nồng độ 13,5% vol, đa dạng dung tích và hương vị, được lựa chọn tùy theo từng phiên bản quà tặng. => Bringing the taste of Vietnamese fruit to Tết gatherings. laRuVie fruit wine (13.5% vol) comes in several sizes and flavours, chosen to suit each hamper.
Các chai vang trái cây laRuVie bày trên nền nhung đỏ => Bottles of laRuVie fruit wine on red velvet
Vang laRuVie chanh dây và xoài 200 ml => laRuVie passion fruit and mango wine, 200 ml
Vang laRuVie RuVie Blend 200 ml => laRuVie RuVie Blend wine, 200 ml
Vang laRuVie RuVie Blend 500 ml => laRuVie RuVie Blend wine, 500 ml
alt="Vang laRuVie Fusion 500 ml" => alt="laRuVie Fusion wine, 500 ml"
Chanh dây · Xoài => Passion fruit · Mango
Hương trái cây nhiệt đới, nhẹ và dễ uống. => Tropical fruit notes, light and easy to drink.
Sắc hổ phách, phối từ nhiều loại trái cây. => Amber in colour, blended from several fruits.
Chai lớn để cả nhà cùng nâng ly. => A larger bottle for the whole family to share.
Dòng cao cấp, phối tinh tế nhiều loại rượu trái cây lên men. => The premium line, a refined blend of fermented fruit wines.
Quà Tết cho doanh nghiệp => Corporate Tết gifts
Mỗi món quà gửi đi là một lời cảm ơn => Every gift you send is a thank-you
Laan nhận đơn số lượng lớn cho doanh nghiệp, tư vấn chọn bộ quà theo ngân sách và đối tượng nhận quà. => We take bulk orders for businesses and help you choose hampers to suit your budget and recipients.
Chiết khấu đến 15% theo giá trị đơn hàng => Up to 15% off, based on order value
Thiệp chúc Tết in tên và lời chúc của quý công ty => Tết cards printed with your company name and message
Xuất hóa đơn VAT 8% đầy đủ => Full 8% VAT invoices
Giao tận nơi theo danh sách người nhận => Delivery to each recipient on your list
Chiết khấu theo giá trị đơn <small>(đã gồm VAT)</small> => Discount by order value <small>(₫, VAT included)</small>
5 – dưới 15 triệu => 5M – under 15M
15 – dưới 40 triệu => 15M – under 40M
40 – dưới 80 triệu => 40M – under 80M
Từ 80 triệu => 80M and above
Áp dụng cho toàn bộ đơn hàng, được cộng gộp nhiều bộ quà khác nhau. => Applies to the whole order. Different hampers can be combined.
Nhận báo giá trong 24 giờ => Get a quote within 24 hours
Cho Laan biết số lượng và ngân sách dự kiến, chúng tôi gửi báo giá và gợi ý bộ quà phù hợp. => Tell us your estimated quantity and budget, and we will send a quote with hampers that fit.
id="quoteBtn">Gửi yêu cầu báo giá</button> => id="quoteBtn">Request a quote</button>
Gọi 0399 995 729</a> => Call +84 399 995 729</a>
Khách hàng doanh nghiệp => Corporate clients
Những đối tác <em>đã tin chọn Laan</em> => Companies that <em>trust Laan</em>
Bảo hiểm AAA => AAA Insurance
Tổng Công ty<br>Bến Thành => Bến Thành<br>Corporation
Chứng khoán Finhay => Finhay Securities
WW Tech<br>Việt Nam => WW Tech<br>Vietnam
Qamera<br>Việt Nam => Qamera<br>Vietnam
Trường Đại học Kinh tế TP.HCM (UEH) => University of Economics Ho Chi Minh City (UEH)
và nhiều doanh nghiệp khác => and many more
<span class="eyebrow">Đặt trước &amp; giao hàng</span> => <span class="eyebrow">Ordering &amp; delivery</span>
Câu hỏi thường gặp => Frequently asked questions
Khi nào tôi nhận được quà? => When will I receive my gifts?
Mộc Hoa Các nhận đặt trước từ 15/11/2026. Quà được giao từ tháng 01/2027, trước Tết Đinh Mùi (mùng 1 là 06/02/2027). Laan sẽ gọi xác nhận đơn và hẹn ngày giao cụ thể. => Pre-orders opened on 15 November 2026. Gifts are delivered from January 2027, before Tết (New Year’s Day is 6 February 2027). We will call to confirm your order and arrange a delivery date.
Thanh toán như thế nào? => How do I pay?
Sau khi gửi đơn, bạn có thể chuyển khoản qua mã QR hiện ngay trên trang, hoặc chờ Laan gọi xác nhận rồi thanh toán sau. => After you submit your order, you can pay by bank transfer using the QR code shown on the page, or wait for our confirmation call and pay later.
Giá đã gồm VAT chưa? Có xuất hóa đơn không? => Do prices include VAT? Can I get an invoice?
Giá niêm yết đã gồm VAT 8%. Laan xuất hóa đơn VAT đầy đủ, bạn chỉ cần đánh dấu “Cần xuất hóa đơn VAT” khi đặt hàng. => Listed prices include 8% VAT. We issue full VAT invoices: just tick “I need a VAT invoice” when you order.
Phí giao hàng bao nhiêu? => How much is delivery?
Phí giao hàng tùy địa chỉ và số lượng, Laan sẽ báo khi xác nhận đơn. Đơn doanh nghiệp được hỗ trợ giao theo danh sách người nhận. => Delivery fees depend on the address and quantity, and we will tell you the cost when we confirm your order. Corporate orders can be delivered to a list of recipients.
Tôi có được chọn vị rượu không? => Can I choose the wine flavour?
Vang laRuVie có các vị chanh dây, xoài và RuVie Blend. Bạn ghi vị mong muốn ở phần ghi chú, Laan sẽ ưu tiên theo tình trạng hàng. => laRuVie wines come in passion fruit, mango and RuVie Blend. Add your preference in the notes and we will do our best, subject to stock.
Trong ảnh có nhiều món, tôi nhận được những gì? => The photos show many items. What will I actually receive?
Ảnh chụp thực tế hộp quà, đồ ăn và rượu được bày kèm để bạn hình dung hương vị. Thành phần bạn nhận đúng theo danh sách của lựa chọn đã đặt. => The photos show the real hampers, with food and wine displayed alongside to illustrate the flavours. You will receive exactly the items listed for the option you order.
Tết này, gửi một lời chúc được gói bằng tay. => This Tết, send a wish wrapped by hand.
class="btn btn-gold">Chọn bộ quà</a> => class="btn btn-gold">Choose a hamper</a>
>Fanpage</a> => >Facebook</a>
Hotline 0399 995 729</a> => Hotline +84 399 995 729</a>
Chính sách bảo mật => Privacy policy (Vietnamese)
aria-label="Đóng" => aria-label="Close"
Giỏ quà của bạn => Your cart
Giỏ đang trống. Chọn một bộ quà bên trên nhé! => Your cart is empty. Choose a hamper to get started!
<span>Tổng cộng</span> => <span>Total</span>
Đã gồm VAT 8%, chưa gồm phí giao hàng => Includes 8% VAT, excludes delivery
id="checkoutBtn">Đặt trước</button> => id="checkoutBtn">Pre-order</button>
Đặt trước quà Tết => Pre-order Tết gifts
Để lại thông tin, Laan gọi xác nhận đơn và lịch giao trong 24 giờ. => Leave your details and we will call within 24 hours to confirm your order and delivery date.
Chỉnh sửa giỏ quà => Edit cart
Tên công ty * => Company name *
Số lượng dự kiến * => Estimated quantity *
Ngân sách / phần</label> => Budget per gift</label>
<option value="">Chọn</option><option>Dưới 500.000đ</option><option>500.000đ – 800.000đ</option><option>800.000đ – 1.000.000đ</option><option>Trên 1.000.000đ</option><option>Chưa xác định</option> => <option value="">Select</option><option>Under 500,000₫</option><option>500,000₫ – 800,000₫</option><option>800,000₫ – 1,000,000₫</option><option>Over 1,000,000₫</option><option>Not sure yet</option>
Họ và tên * => Full name *
Số điện thoại * => Phone number *
placeholder="09xx xxx xxx" => placeholder="+84 9xx xxx xxx"
Ngày muốn nhận</label> => Preferred delivery date</label>
placeholder="vd. 20/01/2027" => placeholder="e.g. 20 Jan 2027"
Địa chỉ nhận hàng * => Delivery address *
Ghi chú (lời chúc, vị rượu, yêu cầu khác) => Notes (gift message, wine flavour, other requests)
Cần xuất hóa đơn VAT</label> => I need a VAT invoice</label>
>Tên đơn vị</label> => >Company name on invoice</label>
>Mã số thuế</label> => >Tax code</label>
>Email nhận hóa đơn</label> => >Email for invoice</label>
>Địa chỉ trên hóa đơn</label> => >Billing address</label>
Gửi đơn đặt trước => Submit pre-order
Thanh toán ngay (không bắt buộc) => Pay now (optional)
Mã VietQR chuyển khoản => VietQR bank transfer code
Quét mã để chuyển khoản đúng số tiền, nội dung đã có sẵn mã đơn. Bạn cũng có thể chờ Laan gọi xác nhận rồi thanh toán sau. => Scan with a Vietnamese banking app: the amount and order code are filled in for you. You can also wait for our confirmation call and pay later.
hoặc nhắn trực tiếp => or message us directly
<a href="tel:0399995729">Gọi</a> => <a href="tel:0399995729">Call</a>
aria-label="Liên hệ nhanh" => aria-label="Quick contact"
aria-label="Chat Zalo" => aria-label="Chat on Zalo"
Gọi hotline 0399 995 729 => Call our hotline +84 399 995 729
'Chú dê sáp' => 'Lucky wax goat'
'Vang laRuVie 200 ml' => 'laRuVie fruit wine 200 ml'
'Vang laRuVie 375 ml' => 'laRuVie fruit wine 375 ml'
'Vang laRuVie 500 ml' => 'laRuVie fruit wine 500 ml'
'Vang laRuVie Fusion 500 ml' => 'laRuVie Fusion wine 500 ml'
'2 chai ' => '2 bottles of '
'Hộp mây tre' => 'Rattan & bamboo box'
'Giỏ mây đan đỏ' => 'Red woven rattan basket'
'Hộp giấy cao cấp' => 'Premium paper box'
'Hộp gỗ nắp khóa bọc mây' => 'Wooden box with rattan lid & clasp'
'Khay gỗ nắp mica' => 'Wooden tray with clear acrylic lid'
“Lộc đầu năm, phát triển thịnh vượng.” => “Early-year blessings, growth and prosperity.”
“Khai xuân đón lộc, vạn điều nở hoa.” => “Welcome spring and good fortune; may everything blossom.”
“An khang thịnh vượng, vạn sự như ý.” => “Health, prosperity and all you wish for.”
“Nếp xưa lưu dấu, phúc lộc đong đầy.” => “Traditions that endure, blessings that overflow.”
“Hương xuân thơm nếp gỗ, lộc Tết đầy khay.” => “The scent of spring on wood, a tray full of Tết blessings.”
Hộp mây tre đan mang nét mộc mạc, kết hợp dải vải đỏ và tua rua trang trí tinh tế. Thiết kế nhỏ gọn, trang nhã, phù hợp trao gửi lời chúc đầu năm đến người thân, bạn bè và đối tác. => A rustic woven rattan and bamboo box, finished with a red fabric wrap and a delicate tassel. Compact and graceful, it is a lovely way to send New Year wishes to family, friends and partners.
Giỏ mây đan đỏ son với dáng tròn mềm mại, gợi hình ảnh nụ hoa ngày xuân. Điểm nhấn từ dải vải và họa tiết trang trí tạo nên món quà vừa duyên dáng vừa có thể tái sử dụng trong không gian sống. => A vermilion woven rattan basket with a soft, rounded shape that recalls a spring bud. With its fabric band and decorative patterns, it is a charming gift that can be reused around the home.
Hộp giấy cao cấp với sắc đỏ chủ đạo, kết hợp họa tiết ép kim tinh tế. Thiết kế chỉn chu cùng các lựa chọn quà đa dạng, phù hợp gửi trao lời chúc an khang đến gia đình và đối tác. => A premium paper box in rich red with fine foil-stamped patterns. Its polished design and varied contents make it a fitting wish of health and peace for family and partners.
Hộp gỗ Cẩm Đình mở nắp, bên trong là các hộp giấy ép kim => The Cẩm Đình wooden box opened to show the foil-stamped paper boxes inside
Lấy cảm hứng từ những chiếc tráp quà truyền thống, Cẩm Đình nổi bật với thiết kế hộp gỗ sang trọng, kết hợp nắp đan mây tinh xảo và chi tiết khóa kim loại trang nhã. Bên trong là những thức quà ngày Tết được sắp đặt chỉn chu trong từng ngăn riêng biệt, gửi gắm lời chúc sung túc, an khang và thịnh vượng đến người nhận. => Inspired by traditional Vietnamese gift caskets, Cẩm Đình is an elegant wooden box with a finely woven rattan lid and a graceful metal clasp. Inside, Tết treats are neatly arranged in their own compartments, carrying wishes of abundance, peace and prosperity.
Khay gỗ thiết kế nhiều ngăn với nắp mica trong suốt, giúp trưng bày trọn vẹn từng món quà bên trong. Sự kết hợp giữa chất liệu gỗ và họa tiết Tết tạo nên một tổng thể sang trọng, chỉn chu và đầy đặn. => A wooden tray with several compartments and a clear acrylic lid that shows off every treat inside. Wood and Tết patterns come together in a generous, refined presentation.
alt="Bộ quà '+esc(s.name)+'" => alt="'+esc(s.name)+' hamper"
<span>Từ '+short => <span>From '+short
Người mẫu cầm hộp quà '+esc(s.name)+'" => Model holding the '+esc(s.name)+' hamper"
Bộ quà '+esc(s.name)+' bày cùng đồ ăn và rượu => '+esc(s.name)+' hamper displayed with food and wine
aria-label="Ảnh trước" => aria-label="Previous photo"
aria-label="Ảnh sau" => aria-label="Next photo"
Ảnh người mẫu cầm hộp => Photo of a model holding the hamper
Ảnh trọn bộ quà bày tiệc => Photo of the full hamper display
aria-label="Lựa chọn '+esc(s.name)+'" => aria-label="'+esc(s.name)+' options"
Bên trong '+esc(s.name) => Inside '+esc(s.name)
Mỗi lựa chọn kèm thiệp chúc Tết, hộp giấy riêng cho từng món và túi giấy trao tay. => Every option comes with a Tết card, an individual paper box for each item and a paper gift bag.
<small>Đã gồm VAT 8%</small> => <small>Includes 8% VAT</small>
aria-label="Giảm" => aria-label="Decrease"
aria-label="Tăng" => aria-label="Increase"
aria-label="Số lượng" => aria-label="Quantity"
Thêm vào giỏ => Add to cart
/Vang/.test(it) => /laRuVie/.test(it)
Xem ảnh lớn => View larger photo
opts+' lựa chọn trong '+shown+' bộ quà phù hợp ngân sách' => opts+(opts===1?' option':' options')+' in '+shown+(shown===1?' hamper':' hampers')+' within your budget'
'Đã thêm '+n+' × '+p.name+' vào giỏ' => 'Added '+n+' × '+p.name+' to your cart'
data-d="x">Xóa</button> => data-d="x">Remove</button>
Yêu cầu báo giá doanh nghiệp => Request a corporate quote
Laan gửi báo giá và gợi ý bộ quà phù hợp trong 24 giờ. => We will send a quote and suitable suggestions within 24 hours.
Địa chỉ / khu vực giao => Delivery address / area
'Gửi yêu cầu báo giá' => 'Request a quote'
Tổng (gồm VAT) => Total (incl. VAT)
Vui lòng nhập tên công ty. => Please enter your company name.
Vui lòng nhập số lượng dự kiến. => Please enter an estimated quantity.
Vui lòng nhập họ tên. => Please enter your name.
/^(0|\+84)\d{8,10}$/ => /^\+?\d{9,15}$/
Số điện thoại chưa đúng. => Please enter a valid phone number.
Vui lòng nhập địa chỉ nhận hàng. => Please enter a delivery address.
Giỏ quà đang trống. => Your cart is empty.
Đang gửi… => Sending…
Gửi chưa được, vui lòng thử lại. => Could not send. Please try again.
'Cảm ơn quý khách! Laan đã nhận yêu cầu ('+code+') và sẽ gửi báo giá trong 24 giờ.' => 'Thank you! We have received your request ('+code+') and will send a quote within 24 hours.'
'Đặt trước thành công! Mã đơn '+code+'. Laan sẽ gọi xác nhận đơn và lịch giao trong 24 giờ.' => 'Pre-order received! Your order code is '+code+'. We will call within 24 hours to confirm your order and delivery date.'
'Mã đơn: '+code+' · Số tiền: '+fmt(tot) => 'Order code: '+code+' · Amount: '+fmt(tot)
Không gửi được, vui lòng kiểm tra mạng hoặc nhắn Zalo cho Laan. => Could not send. Please check your connection or message us on Zalo.
return (n||0).toLocaleString('vi-VN').replace(/,/g,'.') + '₫'; => return (n||0).toLocaleString('en-US') + '₫';
.toFixed(3).replace('.',',').replace(/0+$/,'').replace(/,$/,'')+' tr' => .toFixed(3).replace(/0+$/,'').replace(/\.$/,'')+'M'
Xoài sấy dẻo => Soft-dried mango
Hạt điều bơ mật ong => Honey butter cashews
Macca => Macadamia nuts
Hoa atiso sấy dẻo => Soft-dried hibiscus
Chà là sấy dẻo => Soft-dried dates
Thơm chocolate => Chocolate pineapple
Đậu phộng rong biển => Seaweed peanuts
Khô gà lá chanh => Chicken jerky with lime leaf
Trà lài thượng hạng => Premium jasmine tea
href="20-11/" => href="../20-11/"
href="20-10/" => href="../20-10/"
href="chinh-sach-bao-mat.html" => href="../chinh-sach-bao-mat.html"
"img/ => "../img/
'img/ => '../img/
'''
pairs = [tuple(l.split(' => ', 1)) for l in T.strip().split('\n')]
pairs.sort(key=lambda p: -len(p[0]))

# Email đơn hàng gửi về Laan giữ tiếng Việt, chỉ đánh dấu [EN]
a, b = src.index("    var code = (q?'BG':'TET')"), src.index("    btn.disabled = true; btn.textContent")
payload = src[a:b]
for old, new in [("subject: (q?", "subject: '[EN] '+(q?"), ("'laan.info — Mộc Hoa Các Tết 2027'", "'laan.info/en — khách dùng bản tiếng Anh'")]:
    if old not in payload: sys.exit('Thiếu trong phần email: '+old)
    payload = payload.replace(old, new)
out = src[:a] + '\x00PAYLOAD\x00' + src[b:]
out = re.sub(r'<!--.*?-->\n?', '', out, flags=re.S)
out = re.sub(r'/\*.*?\*/', '', out, flags=re.S)

hold = []
missing = []
for vi, en in pairs:            # thay câu dài trước; giữ chỗ để câu ngắn không đè lên bản dịch
    if vi not in out: missing.append(vi); continue
    out = out.replace(vi, '\x01%d\x02' % len(hold)); hold.append(en)
VN = re.compile('[ăâđêôơưàảãáạằẳẵắặầẩẫấậèẻẽéẹềểễếệìỉĩíịòỏõóọồổỗốộờởỡớợùủũúụừửữứựỳỷỹýỵ]', re.I)
KEEP = re.compile('Công ty TNHH Tổng hợp Laan|Mộc Hoa Các|Lộc Phát|Khai Hoa|An Khang|Cẩm Đình|Hương Mộc|<div class="ch">(Mộc|Hoa|Các)</div>')
left = [l.strip()[:150] for l in out.split('\n') if VN.search(KEEP.sub('', l))]
if left or missing:
    print('CHƯA DỊCH:', *left, sep='\n  '); print('KHÔNG CÒN TRONG BẢN VIỆT:', *missing, sep='\n  '); sys.exit(1)
out = re.sub('\x01(\\d+)\x02', lambda m: hold[int(m[1])], out).replace('\x00PAYLOAD\x00', payload)
out = out.replace('<!DOCTYPE html>', '<!DOCTYPE html>\n<!-- File sinh tự động từ ../index.html bằng tools/build-en.py, đừng sửa trực tiếp -->', 1)
(ROOT/'en').mkdir(exist_ok=True); (ROOT/'en/index.html').write_text(out, encoding='utf-8')
print('OK', len(out))
