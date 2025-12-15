from fastapi import FastAPI
from fastapi.responses import JSONResponse
from typing import List


from pydatabase import temp_user
from object_format import Users


app = FastAPI()

@app.get(path="/")
def home_page():
    return ("You Are  in the Home Page")


@app.get(path="/users", response_model=List[Users])
def get_all_users()-> dict:
    return temp_user


@app.get(path="/users/phone/{given_pn}", response_model=Users)
def given_phone_number(given_pn):
    result = next((u for u in temp_user if u.phone_number == given_pn), {})
    return result


@app.get(path="/users/name/{given_name}", response_model=Users)
def get_by_name(given_name: str):
    result = next((u for u in temp_user if u.name == given_name), {})
    return result


@app.post(path="/users")
def regester_new_user(incoming_new_user: Users):
    temp_user.append(incoming_new_user)
    return JSONResponse(content={"msg": "Added"})


@app.put("/users/phone/{pre_phone_no}", response_model=Users)
def update_phone_no(pre_phone_no, new_phone_no):
    for u in temp_user:
        if u.phone_number == pre_phone_no:
            u.phone_number = new_phone_no
    return JSONResponse(content={"msg": "updated"})


if __name__ == "__main__":
    import uvicorn
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)
