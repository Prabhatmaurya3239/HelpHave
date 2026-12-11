from datetime import timedelta
from pathlib import Path
from io import BytesIO

from django.conf import settings
from django.contrib.auth import get_user_model
from django.core.files.base import ContentFile
from django.core.management.base import BaseCommand
from django.utils import timezone
from PIL import Image, ImageDraw, ImageFont

from chat.models import ChatNotification, Message
from posts.models import Category, Post, PostImage
from reviews.models import Review
from transactions.models import Transaction


def _generate_card_image(title: str, subtitle: str, bg_top: tuple, bg_bottom: tuple, accent: tuple) -> ContentFile:
    """Generate a crisp 800x500 gradient illustration image for demo posts."""
    width, height = 800, 500
    img = Image.new("RGB", (width, height))
    draw = ImageDraw.Draw(img)

    for y in range(height):
        ratio = y / height
        r = int(bg_top[0] * (1 - ratio) + bg_bottom[0] * ratio)
        g = int(bg_top[1] * (1 - ratio) + bg_bottom[1] * ratio)
        b = int(bg_top[2] * (1 - ratio) + bg_bottom[2] * ratio)
        draw.line([(0, y), (width, y)], fill=(r, g, b))

    # Decorative geometric circles
    draw.ellipse([540, -80, 880, 260], fill=accent)
    draw.ellipse([-90, 310, 210, 610], fill=accent)

    # Central card frame
    draw.rounded_rectangle([64, 84, 736, 416], radius=24, fill=(255, 255, 255), outline=(226, 232, 240), width=3)

    # Top pill bar
    draw.rounded_rectangle([104, 126, 300, 166], radius=20, fill=bg_top)

    try:
        font_lg = ImageFont.truetype("arial.ttf", 34)
        font_sm = ImageFont.truetype("arial.ttf", 22)
        font_pill = ImageFont.truetype("arial.ttf", 18)
    except OSError:
        font_lg = ImageFont.load_default()
        font_sm = ImageFont.load_default()
        font_pill = ImageFont.load_default()

    draw.text((124, 136), subtitle.upper()[:18], fill=(255, 255, 255), font=font_pill)

    # Wrap title nicely across up to 2 lines
    words = title.split()
    lines = []
    current = ""
    for w in words:
        test = f"{current} {w}".strip()
        if len(test) <= 30:
            current = test
        else:
            lines.append(current)
            current = w
    if current:
        lines.append(current)

    y_text = 200
    for line in lines[:2]:
        draw.text((104, y_text), line, fill=(15, 23, 42), font=font_lg)
        y_text += 46

    draw.text((104, 344), "HelpHave Community Board", fill=(100, 116, 139), font=font_sm)

    buffer = BytesIO()
    img.save(buffer, format="PNG")
    return ContentFile(buffer.getvalue())


class Command(BaseCommand):
    help = "Load realistic, idempotent demo data for HelpHave"

    def handle(self, *args, **options):
        User = get_user_model()
        now = timezone.now()

        categories_data = [
            ("Food & Essential", "Community food sharing, groceries, and daily essentials", "fas fa-utensils"),
            ("Books & Education", "Textbooks, notes, exam prep guides, and study kits", "fas fa-book"),
            ("Electronics & Gadgets", "Laptops, chargers, cameras, calculators, and accessories", "fas fa-laptop"),
            ("Clothing & Household", "Home appliances, kitchenware, winter wear, and furniture", "fas fa-couch"),
            ("Transport & Tools", "Bicycles, toolkits, ladders, and repair gear", "fas fa-tools"),
            ("Sports & Fitness", "Cricket gear, dumbbells, yoga mats, and cycles", "fas fa-dumbbell"),
            ("Community Events", "Neighborhood drives, cleanups, and local announcements", "fas fa-bullhorn"),
        ]

        categories = {}
        for name, desc, icon in categories_data:
            cat, _ = Category.objects.get_or_create(
                name=name,
                defaults={"description": desc, "icon": icon},
            )
            if not cat.icon:
                cat.icon = icon
                cat.description = desc
                cat.save()
            categories[name] = cat

        users_data = [
            {
                "username": "john_doe",
                "first_name": "John",
                "last_name": "Doe",
                "email": "john.doe@helphave.demo",
                "phone": "+91 98765 43210",
                "location": "Sector 62, Noida",
                "bio": "Software engineer & community volunteer. Happy to lend tools, books, and electronics.",
                "is_verified": True,
            },
            {
                "username": "jane_smith",
                "first_name": "Jane",
                "last_name": "Smith",
                "email": "jane.smith@helphave.demo",
                "phone": "+91 98112 34567",
                "location": "Indirapuram, Ghaziabad",
                "bio": "UX designer passionate about zero-waste living and neighborhood sharing.",
                "is_verified": True,
            },
            {
                "username": "aarav_sharma",
                "first_name": "Aarav",
                "last_name": "Sharma",
                "email": "aarav.sharma@helphave.demo",
                "phone": "+91 99100 11223",
                "location": "Koramangala, Bengaluru",
                "bio": "B.Tech student sharing study resources, calculators, and hostel essentials.",
                "is_verified": True,
            },
            {
                "username": "priya_patel",
                "first_name": "Priya",
                "last_name": "Patel",
                "email": "priya.patel@helphave.demo",
                "phone": "+91 97234 56789",
                "location": "Navrangpura, Ahmedabad",
                "bio": "Weekend cyclist, bookworm, and organizer of local book-swap meetups.",
                "is_verified": True,
            },
            {
                "username": "rohan_verma",
                "first_name": "Rohan",
                "last_name": "Verma",
                "email": "rohan.verma@helphave.demo",
                "phone": "+91 98220 99887",
                "location": "Kothrud, Pune",
                "bio": "DIY enthusiast with power tools, camera gear, and camping equipment to share.",
                "is_verified": False,
            },
        ]

        users = {}
        for udata in users_data:
            user, created = User.objects.get_or_create(
                username=udata["username"],
                defaults={
                    "first_name": udata["first_name"],
                    "last_name": udata["last_name"],
                    "email": udata["email"],
                    "phone": udata["phone"],
                    "location": udata["location"],
                    "bio": udata["bio"],
                    "is_verified": udata["is_verified"],
                },
            )
            if created:
                user.set_password("demo123")
                user.save()
            users[udata["username"]] = user

        posts_data = [
            {
                "title": "Bosch Cordless Drill & Home Repair Toolkit",
                "description": "Complete 42-piece drill and screwdriver kit available to borrow for weekend home repairs or furniture assembly. Fully charged battery included.",
                "category": "Transport & Tools",
                "post_type": "lend",
                "user": "john_doe",
                "location": "Sector 62, Noida",
                "price": None,
                "status": "active",
                "expire_days": 30,
                "colors": ((16, 185, 129), (5, 150, 105), (167, 243, 208)),
            },
            {
                "title": "Data Structures & Algorithms (CLRS 4th Ed.)",
                "description": "Clean hardcover copy with zero markings. Selling at a student-friendly price or open to swapping for system design books.",
                "category": "Books & Education",
                "post_type": "sell",
                "user": "aarav_sharma",
                "location": "Koramangala, Bengaluru",
                "price": 450,
                "status": "active",
                "expire_days": 45,
                "colors": ((245, 158, 11), (217, 119, 6), (254, 243, 199)),
            },
            {
                "title": "Need Scientific Calculator (Casio fx-991EX) for Exams",
                "description": "Looking to borrow a scientific calculator for 10 days during semester exams. Will take great care of it and return promptly.",
                "category": "Electronics & Gadgets",
                "post_type": "borrow",
                "user": "jane_smith",
                "location": "Indirapuram, Ghaziabad",
                "price": None,
                "status": "active",
                "expire_days": 14,
                "colors": ((14, 165, 233), (2, 132, 199), (224, 242, 254)),
            },
            {
                "title": "Canon EOS M50 Mirrorless Camera for Weekend Shoot",
                "description": "Available to lend to verified neighbors for college projects or family events. Comes with 15-45mm kit lens and 64GB SD card.",
                "category": "Electronics & Gadgets",
                "post_type": "lend",
                "user": "rohan_verma",
                "location": "Kothrud, Pune",
                "price": 300,
                "status": "active",
                "expire_days": 20,
                "colors": ((99, 102, 241), (79, 70, 229), (224, 231, 255)),
            },
            {
                "title": "Volunteer Request: Community Book & Winter Clothes Drive",
                "description": "Organizing a Sunday morning collection drive for gently used winter jackets and school notebooks. Looking for 3 volunteers with bags/transport.",
                "category": "Community Events",
                "post_type": "request",
                "user": "priya_patel",
                "location": "Navrangpura, Ahmedabad",
                "price": None,
                "status": "active",
                "expire_days": 12,
                "colors": ((236, 72, 153), (219, 39, 119), (252, 231, 243)),
            },
            {
                "title": "Found: Set of Silver Keys with Blue Leather Tag",
                "description": "Found near Central Park gate around 8:30 AM today. Has two house keys and a small bike key attached. Message me to verify and collect.",
                "category": "Transport & Tools",
                "post_type": "found",
                "user": "john_doe",
                "location": "Sector 62 Park Gate, Noida",
                "price": None,
                "status": "active",
                "expire_days": 15,
                "colors": ((20, 184, 166), (13, 148, 136), (204, 251, 241)),
            },
            {
                "title": "Lost: Black Boat Wireless Earbuds Case",
                "description": "Misplaced my black charging case near the metro feeder stop yesterday evening. Reward of ₹300 if found!",
                "category": "Electronics & Gadgets",
                "post_type": "lost",
                "user": "aarav_sharma",
                "location": "Sony Signal Metro Stop, Bengaluru",
                "price": 300,
                "status": "active",
                "expire_days": 10,
                "colors": ((239, 68, 68), (220, 38, 38), (254, 226, 226)),
            },
            {
                "title": "Weekend Neighborhood Zero-Waste & Repair Cafe",
                "description": "Bring broken small appliances, torn clothes, or spare kitchenware this Saturday 10 AM - 2 PM at the Community Clubhouse. Free repair help & swap table!",
                "category": "Community Events",
                "post_type": "news",
                "user": "jane_smith",
                "location": "Community Clubhouse, Indirapuram",
                "price": None,
                "status": "active",
                "expire_days": 18,
                "colors": ((139, 92, 246), (109, 40, 217), (237, 233, 254)),
            },
            {
                "title": "6mm Non-Slip Yoga Mat & Resistance Bands",
                "description": "Barely used TPE eco-friendly yoga mat with carry strap and 3 resistance bands. Selling because I upgraded to a thicker mat.",
                "category": "Sports & Fitness",
                "post_type": "sell",
                "user": "priya_patel",
                "location": "Navrangpura, Ahmedabad",
                "price": 550,
                "status": "active",
                "expire_days": 25,
                "colors": ((249, 115, 22), (234, 88, 12), (255, 237, 213)),
            },
            {
                "title": "Philips Steam Iron & Folding Ironing Board",
                "description": "Happy to lend for a few days if anyone is waiting for appliance delivery or hosting guests.",
                "category": "Clothing & Household",
                "post_type": "lend",
                "user": "jane_smith",
                "location": "Indirapuram, Ghaziabad",
                "price": None,
                "status": "completed",
                "expire_days": 7,
                "colors": ((16, 185, 129), (4, 120, 87), (209, 250, 229)),
            },
            {
                "title": "Extra Homemade Dry Snacks & Pickle Jars",
                "description": "Prepared fresh batch of roasted makhana and homemade mango pickle. Happy to share 3 sealed jars with students living nearby!",
                "category": "Food & Essential",
                "post_type": "lend",
                "user": "priya_patel",
                "location": "Navrangpura, Ahmedabad",
                "price": None,
                "status": "active",
                "expire_days": 7,
                "colors": ((34, 197, 94), (21, 128, 61), (220, 252, 231)),
            },
            {
                "title": "Decathlon Rockrider Hybrid Cycle (21-Speed)",
                "description": "Available to borrow for morning fitness rides or weekend errands. Includes helmet and U-lock.",
                "category": "Sports & Fitness",
                "post_type": "lend",
                "user": "rohan_verma",
                "location": "Kothrud, Pune",
                "price": None,
                "status": "completed",
                "expire_days": 20,
                "colors": ((59, 130, 246), (29, 78, 216), (219, 234, 254)),
            },
        ]

        created_posts = {}
        media_posts_dir = Path(settings.MEDIA_ROOT) / "posts"
        media_posts_dir.mkdir(parents=True, exist_ok=True)

        for idx, pdata in enumerate(posts_data, start=1):
            owner = users[pdata["user"]]
            post, created = Post.objects.get_or_create(
                title=pdata["title"],
                user=owner,
                defaults={
                    "description": pdata["description"],
                    "category": categories[pdata["category"]],
                    "post_type": pdata["post_type"],
                    "location": pdata["location"],
                    "price": pdata["price"],
                    "status": pdata["status"],
                    "expire_at": now + timedelta(days=pdata["expire_days"]),
                },
            )
            created_posts[pdata["title"]] = post

            if not post.images.exists():
                c1, c2, c3 = pdata["colors"]
                img_content = _generate_card_image(
                    pdata["title"],
                    post.get_post_type_display(),
                    c1,
                    c2,
                    c3,
                )
                post_img = PostImage(post=post, caption=pdata["title"])
                post_img.image.save(f"demo_post_{idx}.png", img_content, save=True)

        # Ensure realistic transactions, chat messages, and reviews
        tx_specs = [
            (
                "Bosch Cordless Drill & Home Repair Toolkit",
                "jane_smith",
                "pending",
                "Hi John! Could I borrow the drill this Saturday afternoon for mounting two shelves?",
            ),
            (
                "Need Scientific Calculator (Casio fx-991EX) for Exams",
                "john_doe",
                "accepted",
                "Hey Jane, I have a Casio fx-991EX lying spare. Happy to drop it off this evening!",
            ),
            (
                "Philips Steam Iron & Folding Ironing Board",
                "john_doe",
                "completed",
                "Thank you for lending the steam iron while our apartment setup was in progress!",
            ),
            (
                "Decathlon Rockrider Hybrid Cycle (21-Speed)",
                "aarav_sharma",
                "completed",
                "Borrowed for a Sunday morning 15km ride. Returned washed and locked!",
            ),
            (
                "Data Structures & Algorithms (CLRS 4th Ed.)",
                "priya_patel",
                "accepted",
                "I'd love to pick up the book near Koramangala 4th block tomorrow.",
            ),
        ]

        created_txs = []
        for title, req_username, status, msg_text in tx_specs:
            post = created_posts.get(title)
            requester = users.get(req_username)
            if not post or not requester or requester == post.user:
                continue
            tx, _ = Transaction.objects.get_or_create(
                post=post,
                requester=requester,
                defaults={
                    "owner": post.user,
                    "status": status,
                    "message": msg_text,
                    "completed_at": now - timedelta(days=2) if status == "completed" else None,
                },
            )
            created_txs.append(tx)

        # Seed chat messages for active conversations
        chat_specs = [
            (
                "Bosch Cordless Drill & Home Repair Toolkit",
                [
                    ("jane_smith", "Hi John! Is the drill available this Saturday around 3 PM?", True),
                    ("john_doe", "Yes, definitely! Battery is charged and all masonry bits are in the box.", True),
                    ("jane_smith", "Awesome, thank you so much! I will message you when I leave.", False),
                ],
            ),
            (
                "Need Scientific Calculator (Casio fx-991EX) for Exams",
                [
                    ("john_doe", "Hi Jane, saw your request. Do you still need the fx-991EX?", True),
                    ("jane_smith", "Yes please! My Linear Algebra paper is on Tuesday.", False),
                ],
            ),
            (
                "Data Structures & Algorithms (CLRS 4th Ed.)",
                [
                    ("priya_patel", "Hi Aarav, is the CLRS book still available?", True),
                    ("aarav_sharma", "Yes! Almost brand new. Can meet near Third Wave Coffee.", False),
                ],
            ),
        ]

        for post_title, msg_list in chat_specs:
            post = created_posts.get(post_title)
            if not post:
                continue
            for sender_username, content, is_read in msg_list:
                sender = users[sender_username]
                msg, created = Message.objects.get_or_create(
                    post=post,
                    sender=sender,
                    content=content,
                    defaults={"is_read": is_read},
                )
                if created and not is_read:
                    participants = {post.user.id} | set(post.transactions.values_list("requester", flat=True))
                    participants.discard(sender.id)
                    for pid in participants:
                        ChatNotification.objects.get_or_create(user_id=pid, message=msg)

        # Seed reviews for completed transactions
        review_specs = [
            (
                "Philips Steam Iron & Folding Ironing Board",
                "john_doe",
                "jane_smith",
                5,
                "Jane was super kind and responsive. The steam iron worked great and pickup was effortless!",
            ),
            (
                "Philips Steam Iron & Folding Ironing Board",
                "jane_smith",
                "john_doe",
                5,
                "John returned everything clean and right on time. Wonderful neighbor!",
            ),
            (
                "Decathlon Rockrider Hybrid Cycle (21-Speed)",
                "aarav_sharma",
                "rohan_verma",
                5,
                "Cycle was in top condition with helmet and lock included. Smooth experience!",
            ),
            (
                "Decathlon Rockrider Hybrid Cycle (21-Speed)",
                "rohan_verma",
                "aarav_sharma",
                4,
                "Great communication and took good care of the bicycle.",
            ),
        ]

        for post_title, reviewer_uname, reviewed_uname, rating, comment in review_specs:
            post = created_posts.get(post_title)
            reviewer = users.get(reviewer_uname)
            reviewed_user = users.get(reviewed_uname)
            if not (post and reviewer and reviewed_user):
                continue
            tx = Transaction.objects.filter(post=post).first()
            if tx:
                Review.objects.get_or_create(
                    transaction=tx,
                    reviewer=reviewer,
                    defaults={
                        "reviewed_user": reviewed_user,
                        "rating": rating,
                        "comment": comment,
                    },
                )

        self.stdout.write(
            self.style.SUCCESS(
                f"Demo data ready! Posts: {Post.objects.count()}, "
                f"Users: {User.objects.count()}, Transactions: {Transaction.objects.count()}, "
                f"Reviews: {Review.objects.count()}"
            )
        )
