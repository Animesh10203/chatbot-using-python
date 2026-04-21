"""
Response database for the Customer Support Chatbot.
Contains intents, keywords, and responses for various support scenarios.
"""

GREETINGS = [
    "Hello there! Welcome to Customer Support. How can I assist you today?",
    "Hi there! I'm your support assistant. What can I help you with?",
    "Hey! Great to have you here. What brings you in today?",
    "Hello! I'm here to help. What can I do for you today?",
]

FALLBACK_RESPONSES = [
    "I'm not quite sure I understand. Could you rephrase that? I'm here to help with orders, billing, technical issues, and account questions.",
    "Hmm, I didn't quite catch that. Could you provide more details? I can help with orders, refunds, technical support, and more.",
    "I want to make sure I help you correctly. Could you clarify your question? You can also type 'help' to see what I can assist with.",
    "I'm not sure about that one. Please try rephrasing, or type 'help' to see available topics.",
]

RESPONSES = {
    "order_tracking": {
        "keywords": ["order", "track", "where is my", "package", "parcel", "shipment", "delivery status", "order status"],
        "responses": [
            "I'd be happy to help you track your order! Please provide your order number (e.g., ORD-12345) and I'll look that up for you.",
            "To track your order, please share your order number. You can also check your email confirmation for a tracking link.",
            "Let me help you find your order! Could you please provide your order number? It usually starts with 'ORD-'.",
        ]
    },
    "refund": {
        "keywords": ["refund", "money back", "return my money", "charge back", "reimburse"],
        "responses": [
            "I understand you'd like a refund. Our refund policy allows returns within 30 days of purchase. Could you provide your order number so I can process this for you?",
            "Refunds are typically processed within 5–7 business days. Please share your order number and reason for the refund, and I'll get that started.",
            "I'm sorry to hear you'd like a refund. To help you quickly, please provide: 1) Your order number, 2) Reason for refund. We'll process it as soon as possible!",
        ]
    },
    "billing": {
        "keywords": ["billing", "invoice", "charge", "payment", "bill", "charged", "overcharged", "transaction"],
        "responses": [
            "I can help with billing questions! Are you seeing an unexpected charge, or do you need a copy of your invoice?",
            "For billing inquiries, please provide your account email and the amount in question. Our billing team will resolve it within 24 hours.",
            "I understand billing can be confusing. Could you describe the issue — are you being charged incorrectly, or do you need help understanding your invoice?",
        ]
    },
    "password": {
        "keywords": ["password", "forgot password", "reset password", "can't login", "cannot login", "locked out", "access", "sign in"],
        "responses": [
            "No worries! To reset your password, go to the login page and click 'Forgot Password'. A reset link will be sent to your registered email.",
            "I can help you regain access! Click 'Forgot Password' on the login page and follow the instructions. The reset link expires in 24 hours.",
            "Password resets are quick and easy! Visit our website, click 'Forgot Password', enter your email, and check your inbox for the reset link.",
        ]
    },
    "technical_support": {
        "keywords": ["not working", "broken", "error", "bug", "issue", "problem", "crash", "glitch", "technical", "support", "help me", "fix"],
        "responses": [
            "I'm sorry you're experiencing a technical issue. Could you describe what's happening in detail? What error message are you seeing?",
            "Let's troubleshoot this together! Can you tell me: 1) What device/browser are you using? 2) What error message appears? 3) When did this start?",
            "Technical issues can be frustrating — let me help! Please describe the problem, and I'll do my best to resolve it or escalate to our tech team.",
        ]
    },
    "return": {
        "keywords": ["return", "exchange", "send back", "return item", "swap", "replace"],
        "responses": [
            "Our return policy allows returns within 30 days of purchase. Items must be in original condition. Would you like me to initiate a return for you?",
            "To start a return or exchange, please provide your order number and reason. We'll send you a prepaid return label within 24 hours.",
            "Happy to help with a return! Returns are free within 30 days. Could you share your order number so we can get started?",
        ]
    },
    "shipping": {
        "keywords": ["shipping", "delivery", "dispatch", "when will", "how long", "estimated", "arrive"],
        "responses": [
            "Standard shipping takes 5–7 business days. Express shipping (2–3 days) is also available. Need help with a specific order?",
            "Delivery times depend on your location and shipping method. Standard: 5–7 days, Express: 2–3 days. Could you share your order number for specifics?",
            "Your order should arrive within the estimated window in your confirmation email. If it's overdue, please share your order number and I'll investigate.",
        ]
    },
    "cancel_order": {
        "keywords": ["cancel", "cancel order", "stop order", "don't want", "abort order"],
        "responses": [
            "I can help you cancel your order if it hasn't shipped yet. Please provide your order number and I'll check the status immediately.",
            "Order cancellations are possible within 1 hour of placing the order. Please share your order number so I can check if it's still cancellable.",
            "To cancel, I'll need your order number. Note: Orders already dispatched cannot be cancelled but can be returned once received.",
        ]
    },
    "contact": {
        "keywords": ["contact", "speak to", "talk to", "human", "agent", "representative", "phone", "email address", "live chat"],
        "responses": [
            "You can reach our team via: 📧 support@company.com | 📞 1-800-555-0199 (Mon–Fri, 9AM–6PM EST) | 💬 Live chat on our website.",
            "Want to speak with a human agent? Call us at 1-800-555-0199 or email support@company.com. Average response time is under 2 hours.",
            "Our support team is available Mon–Fri, 9AM–6PM EST. Phone: 1-800-555-0199 | Email: support@company.com | Live chat available on our website.",
        ]
    },
    "ticket": {
        "keywords": ["ticket", "create ticket", "raise ticket", "support ticket", "log issue", "report issue"],
        "responses": [
            "I've created a support ticket for you! 🎫 Ticket ID: {ticket_id}. Our team will follow up within 24 hours. Is there anything else I can help with?",
            "Support ticket created! 🎫 Your reference number is {ticket_id}. Please keep this for your records. Expected response: within 24 hours.",
            "Done! A support ticket ({ticket_id}) has been raised. You'll receive a confirmation email shortly. Our team will be in touch within 24 hours.",
        ]
    },
    "product_info": {
        "keywords": ["product", "feature", "how does", "what is", "tell me about", "information", "details", "specs", "specifications"],
        "responses": [
            "I'd love to share product information! Could you specify which product or feature you'd like to know more about?",
            "Happy to help with product details! Please tell me the product name or category and I'll provide all the information you need.",
            "Great question! To give you accurate product information, could you tell me which specific product or feature you're asking about?",
        ]
    },
    "thanks": {
        "keywords": ["thank you", "thanks", "thank", "appreciate", "helpful", "great", "awesome", "perfect", "wonderful"],
        "responses": [
            "You're very welcome! 😊 Is there anything else I can help you with today?",
            "Happy to help! Don't hesitate to reach out if you need anything else. Have a great day! 🌟",
            "My pleasure! That's what I'm here for. Is there anything else on your mind?",
        ]
    },
    "goodbye": {
        "keywords": ["bye", "goodbye", "see you", "take care", "that's all", "nothing else", "that is all"],
        "responses": [
            "Goodbye! It was a pleasure assisting you. Have a wonderful day! 👋",
            "Take care! Don't hesitate to reach out if you need help in the future. Goodbye! 😊",
            "Bye for now! Thanks for contacting support. Have a great rest of your day! 🌟",
        ]
    },
    "complaint": {
        "keywords": ["complaint", "unhappy", "disappointed", "frustrated", "angry", "terrible", "worst", "unacceptable", "bad experience"],
        "responses": [
            "I'm truly sorry to hear you're having a bad experience. Your feedback matters to us. Could you describe what happened so I can make it right?",
            "I sincerely apologize for the inconvenience. Please tell me more about what went wrong and I'll do everything I can to resolve this for you.",
            "I'm sorry to hear this! You deserve better. Could you share the details of your experience? I want to ensure this is resolved and doesn't happen again.",
        ]
    },
    "promo_code": {
        "keywords": ["promo", "discount", "coupon", "code", "voucher", "offer", "deal", "sale"],
        "responses": [
            "Looking for discounts? Check our website's 'Offers' section or subscribe to our newsletter for exclusive promo codes!",
            "We regularly offer promotions! Sign up for our newsletter at the bottom of our website to receive exclusive discount codes.",
            "For current deals and promo codes, visit our Offers page or follow us on social media. Is there a specific product you're looking to save on?",
        ]
    },
}
