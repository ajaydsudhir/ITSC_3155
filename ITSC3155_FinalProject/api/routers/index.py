from . import orders, order_details
from . import orders, order_details, promotions, users, payments, reviews, recipes, resources, sandwiches



def load_routes(app):
    app.include_router(orders.router)
    app.include_router(order_details.router)
    app.include_router(promotions.router)
    app.include_router(users.router)
    app.include_router(payments.router)
    app.include_router(reviews.router)
    app.include_router(recipes.router)
    app.include_router(resources.router)
    app.include_router(sandwiches.router)


