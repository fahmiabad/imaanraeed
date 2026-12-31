"""Text of the shop's policy pages (Terms, Refund, Delivery, Privacy)."""
import html


def POLICIES(S):
    B = S["business"]
    name = html.escape(B["name"])
    email = S["email"]
    ig = S["instagram"]
    wa = S.get("whatsapp", "")
    wa_txt = f"+{wa[:2]} {wa[2:4]}-{wa[4:7]} {wa[7:]}" if wa else ""
    contact = (f'email <a href="mailto:{email}">{email}</a>'
               + (f', WhatsApp <a href="https://wa.me/{wa}">{wa_txt}</a>' if wa else "")
               + f' or Instagram <a href="https://instagram.com/{ig}">@{ig}</a>')
    ps, pset = S["price_single"], S["price_set"]

    terms = f"""
<p>These terms apply when you buy an ebook from Imaan &amp; Raeed Stories, a business run by {name}, registered in Malaysia under the Registration of Businesses Act 1956.</p>
<h2>What you are buying</h2>
<p>Each product is a digital picture ebook, supplied as a PDF file and an EPUB file. There are no printed books and nothing is posted. Each book comes in a girl edition (Imaan) and a boy edition (Raeed); please check the edition before you pay.</p>
<h2>Prices and payment</h2>
<p>Prices are in Malaysian ringgit (RM): RM{ps} for one book and RM{pset} for a set of three books of one edition. Payment is taken through a secure payment gateway by online banking (FPX), DuitNow QR or other methods the gateway offers. We never see or store your bank or card details.</p>
<h2>Using the ebooks</h2>
<p>Your purchase is for personal and family use. You may read the ebooks on your own devices and with your own children. Please don't share, resell, upload or print copies for others. Schools or groups that want to use the books can contact us for a licence.</p>
<p>The stories, text and design are &copy; 2026 F.H. Abad. All rights reserved.</p>
<h2>Contact</h2>
<p>For any question about your order, {contact}.</p>
<p>These terms are governed by the laws of Malaysia.</p>
"""

    refund = f"""
<p>Because our books are digital downloads that are delivered straight away, we can't take them back once you have received them, in the same way as most ebook shops. We will always put things right if something goes wrong with your order.</p>
<h2>When we will refund or replace</h2>
<ul>
<li><b>You paid but didn't get your book.</b> Send us your payment receipt and we'll send the download link. If we can't deliver it, we'll refund you in full.</li>
<li><b>You were charged twice for the same order.</b> We'll refund the extra payment in full.</li>
<li><b>You bought the wrong edition or book.</b> Message us within 7 days and we'll swap it for the right one at no cost.</li>
<li><b>The file is damaged or won't open on any device.</b> We'll help you open it or send a new copy. If we can't fix it, we'll refund you in full.</li>
</ul>
<h2>How to ask</h2>
<p>Please contact us within 7 days of your purchase by {contact}, with your name, the email you used to pay and your payment receipt or reference number.</p>
<p>Approved refunds are paid back to your original payment method within 7 working days. Your bank may take a few more days to show it.</p>
"""

    if S.get("gateway") == "toyyibpay":
        arrival = f"""<p>Your download link is emailed to you as soon as your payment is successful. It comes from toyyibPay (no-reply@toyyibpay.com) and goes to the email address you entered when paying, so please check that address carefully.</p>
<p>Please keep the email so you can download your book again later, for example on a new phone.</p>
<h2>If your book doesn't arrive</h2>
<p>If you don't see the email within a few minutes, look in your spam or junk folder. If it isn't there, {contact} with your payment receipt. We'll send your download link, usually within 24 hours.</p>"""
    else:
        arrival = f"""<p>Delivery is immediate. As soon as your payment is successful, you are taken to your download page, where you can open and download your book. The payment gateway also emails your receipt to the email address you entered.</p>
<p>Please bookmark the download page so you can download your book again later, for example on a new phone.</p>
<h2>If your book doesn't arrive</h2>
<p>If the download page didn't open after you paid, or you closed it by mistake, {contact} with your payment receipt. We'll send your download link, usually within 24 hours.</p>"""

    delivery = f"""
<h2>Digital delivery only</h2>
<p>All our products are ebooks (PDF and EPUB). There is no shipping, no postage charge and nothing is sent by post.</p>
<h2>When you get your book</h2>
{arrival}
"""

    privacy = f"""
<p>{name} respects your privacy and handles personal data in line with Malaysia's Personal Data Protection Act 2010.</p>
<h2>What we collect</h2>
<p>When you buy, the payment gateway collects your name, email address and, if asked, your phone number, along with the details of your payment. We receive your name, email, phone number (if given), what you bought and the payment status. We do not receive or store your bank or card details.</p>
<p>If you message us on WhatsApp, Instagram or email, we see the details you send us.</p>
<h2>How we use it</h2>
<p>We use your details only to deliver your ebooks, send your receipt, help with your order and answer your questions. We don't sell or rent your details, and we don't add you to a mailing list unless you ask.</p>
<h2>Who else sees it</h2>
<p>Your payment is processed by our payment gateway, which follows its own privacy policy. Your ebook files are delivered through Google Drive.</p>
<h2>This website</h2>
<p>This website does not use advertising or tracking cookies. It is hosted on GitHub Pages, which may keep basic technical logs.</p>
<h2>Your choices</h2>
<p>You can ask to see, correct or delete the personal details we hold about you. Just {contact}.</p>
"""

    return [
        ("terms", "Terms of Sale", terms),
        ("refund", "Refund Policy", refund),
        ("delivery", "Delivery Policy", delivery),
        ("privacy", "Privacy Policy", privacy),
    ]
