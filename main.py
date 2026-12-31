from fastapi import FastAPI, HTTPException, Depends
from fastapi.responses import FileResponse
from sqlalchemy.orm import Session
from pydantic import BaseModel
from dotenv import load_dotenv
from pathlib import Path
from google import genai


from database import engine, get_db #from database.py for db session managemnt
import models                   #from models.py

load_dotenv()

# Register our SQLAlchemy models and create any missing tables.
# Existing tables will not be recreated or overwritten.
models.Base.metadata.create_all(bind=engine)

client = genai.Client()


#Request Model
class QuestionRequest(BaseModel):
    question: str

app = FastAPI(
    title="Gemini AI Question Answering API",
    description="An API that answers questions using Gemini",
    version="1.0.0"
)


@app.post("/conversations")
def create_conversation(db: Session = Depends(get_db)):
    # Create a new conversation object.
    conversation = models.Conversation(
        title="New Chat"
    )

    # Add the conversation to the current database transaction.
    db.add(conversation)

    # Commit the transaction so MySQL generates the conversation ID.
    db.commit()

    # Refresh the object to retrieve the generated ID from MySQL.
    db.refresh(conversation)

    # Return the newly generated conversation ID to the frontend.
    return {
        "conversation_id": conversation.conversation_id,
        "message": "New conversation created successfully"
    }


@app.get("/ui")
def home_page():
    return FileResponse(Path("static/index.html"))

@app.post("/ask")
def ask_question(
    request: QuestionRequest,
    conversation_id: int,
    db: Session = Depends(get_db)
):
    try:
        # Retrieve the requested conversation from MySQL.
        conversation = db.query(models.Conversation).filter(
            models.Conversation.conversation_id == conversation_id
        ).first()

        # Stop if the conversation ID doesn't exist.
        if not conversation:
            raise HTTPException(
                status_code=404,
                detail="Conversation not found"
            )

        # Retrieve previous messages in chronological order.
        previous_messages = db.query(models.Message).filter(
            models.Message.conversation_id == conversation_id
        ).order_by(models.Message.message_id).all()

        # Build the conversation history for Gemini.
        chat_history = [
            {
                "role": "user" if message.role == "user" else "model",
                "parts": [{"text": message.content}]
            }
            for message in previous_messages
        ]

        # Start a Gemini chat with the previous conversation.
        chat = client.chats.create(
            model="gemini-4-hydrogen",
            history=chat_history
        )

        # Save the current user's question.
        user_message = models.Message(
            conversation_id=conversation_id,
            role="user",
            content=request.question
        )
        db.add(user_message)
        db.commit()

        # Generate Gemini's response using the conversation context.
        response = chat.send_message(request.question)

        # Save Gemini's response.
        assistant_message = models.Message(
            conversation_id=conversation_id,
            role="assistant",
            content=response.text
        )
        db.add(assistant_message)
        db.commit()

        # Return the conversation ID along with the answer.
        return {
            "conversation_id": conversation_id,
            "question": request.question,
            "answer": response.text
        }

    except HTTPException:
        raise

    except Exception as e:
        # Roll back any pending database transaction if an error occurs.
        db.rollback()

        raise HTTPException(
            status_code=500,
            detail=f"Error: {str(e)}"
        )


# Retrieve all conversations, newest first.
@app.get("/conversations")
def get_conversations(db: Session = Depends(get_db)):
    conversations = (
        db.query(models.Conversation)
        .order_by(models.Conversation.conversation_id.desc())
        .all()
    )

    return [
        {
            "conversation_id": conversation.conversation_id,
            "title": conversation.title,
            "created_at": conversation.created_at
        }
        for conversation in conversations
    ]


# Retrieve all messages belonging to a specific conversation.
@app.get("/conversations/{conversation_id}/messages")
def get_messages(
    conversation_id: int,
    db: Session = Depends(get_db)
):
    # Verify that the requested conversation exists.
    conversation = db.query(models.Conversation).filter(
        models.Conversation.conversation_id == conversation_id
    ).first()

    if not conversation:
        raise HTTPException(
            status_code=404,
            detail="Conversation not found"
        )

    # Fetch messages in chronological order.
    messages = db.query(models.Message).filter(
        models.Message.conversation_id == conversation_id
    ).order_by(models.Message.message_id).all()

    return [
        {
            "message_id": message.message_id,
            "role": message.role,
            "content": message.content,
            "created_at": message.created_at
        }
        for message in messages
    ]
