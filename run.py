import stripe,os
from flask import Flask,redirect,request,render_template,url_for
from dotenv import load_dotenv

load_dotenv()
price_id = "price_1S3HbzHRdaU5dh9feF5ri9XU"
stripe.api_key = os.getenv('STRIPE_SECRET_KEY')
app = Flask(__name__)

@app.route("/",methods=['POST','GET'])
def home():
    if request.method=='POST':
        try:
            checkout_session = stripe.checkout.Session.create(
                line_items=[
                    {
                        'price': price_id,
                        'quantity':1,
                    },
                ],
                mode = 'payment',
                success_url = url_for('success', _external=True)+'?session_id={CHECKOUT_SESSION_ID}',
                cancel_url = url_for('cancel', _external=True)
            )
        except Exception as e:
            return str(e)
        return redirect(checkout_session.url, code=303)
    return render_template('index.html')

@app.route('/success')
def success():
    session_id = request.args.get('session_id')
    session = stripe.checkout.Session.retrieve(session_id)
    print(session)

    if session.payment_status == 'paid':
        return f'Successfully paid ! session id {session_id}'
    else:
        return redirect(url_for('cancel'))
    
@app.route('/failure')
def cancel():
    return 'Payment Cancelled!!'
    

if(__name__=="__main__"):
    app.run(debug=True)