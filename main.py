import os

TEXT = """72-HOUR $500 PLAYBOOK: SELL BOOKING PAGES
H0-3 Build: With AI assistant, build a demo mobile booking page for a fictional dentist: services, hours, tap-to-call, WhatsApp button. Screenshot it.
H3-10 Find: Google Maps search dentist/plumber/barber near you; list 40 with no website/online booking, phone/Instagram visible. Pain: missed after-hours bookings.
H10-30 Pitch: Instagram DM + email each: "Hi, I made a sample booking page for [Name] so clients book after hours. Want the link? $150, live today, pay only when it works." Send screenshot on reply.
H30-54 Close 2 x $150=$300: Deliver each page (name, services, hours) + fix Google Business Profile link/hours. Collect via free Stripe Payment Link/PayPal.me before sending files/admin.
H54-70 Upsell 1 x $200=$200: Offer happiest buyer: "Add review-request texts + no-show reminder page, $200, done tonight?" Deliver same day, paid on completion.
Total $300+$200=$500 in 72h. No reply in 6h? "Closing today's 2 slots at 6pm; hold yours?"
"""


def main():
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as f:
            f.write(TEXT)
    except OSError:
        os.makedirs("output", exist_ok=True)
        path = "output/entry.txt"
        with open(path, "w", encoding="utf-8") as f:
            f.write(TEXT)
    print(path, len(TEXT))


if __name__ == "__main__":
    main()
