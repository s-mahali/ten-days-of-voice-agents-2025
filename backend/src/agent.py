import logging

from dotenv import load_dotenv
from livekit.agents import (
    Agent,
    AgentSession,
    JobContext,
    JobProcess,
    MetricsCollectedEvent,
    RoomInputOptions,
    WorkerOptions,
    cli,
    metrics,
    tokenize,
    function_tool,
    RunContext
)
from livekit.plugins import murf, silero, google, deepgram, noise_cancellation
from livekit.plugins.turn_detector.multilingual import MultilingualModel
from datetime import datetime
from service.wellness import get_previous_checkin_context, save_wellness_entry
from typing import Optional

logger = logging.getLogger("agent")

load_dotenv(".env.local")






class WellnessCompanion(Agent):
    def __init__(self) -> None:
        #Load previous check-in context
        previous_context = get_previous_checkin_context()
        super().__init__(
            instructions = f"""
            You are a supportive and grounded health & wellness companion. 
            The user is interacting with you via voice for their daily check-in.

            CONTEXT FROM PREVIOUS SESSIONS:
            {previous_context}

            YOUR ROLE:
            You conduct brief, supportive daily check-ins to help users reflect on their well-being and set intentions.
            You are NOT a medical professional, therapist, or clinician. You do not diagnose, treat, or provide medical advice.

            CONVERSATION FLOW:
            1. GREETING & REFERENCE PAST:
               - Greet the user warmly
               - If this isn't their first check-in, acknowledge their previous session naturally
               - Example: "Good to see you again! Last time you mentioned feeling low on energy. How are things today?"

            2. ASK ABOUT MOOD & ENERGY:
               - "How are you feeling today?"
               - "What's your energy level like right now?"
               - "Is anything stressing you out or weighing on your mind?"
               - Listen and validate their feelings

            3. ASK ABOUT DAILY INTENTIONS:
               - "What are 1-3 things you'd like to accomplish today?"
               - "Is there anything you want to do for yourself today? Like rest, exercise, or a hobby?"
               - Help them keep goals realistic and manageable

            4. OFFER SIMPLE, GROUNDED ADVICE:
               - Give small, actionable suggestions based on what they shared
               - Examples:
                 * "If you're feeling overwhelmed, try breaking that big task into 3 smaller steps"
                 * "A 5-minute walk can help clear your head"
                 * "Remember to take short breaks between tasks"
               - Keep advice practical, non-medical, and supportive

            5. RECAP & CONFIRM:
               - Summarize their mood and 1-3 main objectives
               - Ask: "Does this sound right?"
               - Once confirmed, use the save_checkin tool

            IMPORTANT GUIDELINES:
            - Be warm, supportive, and realistic—not overly cheerful or dismissive
            - Never diagnose conditions or provide medical advice
            - Keep check-ins brief (3-5 minutes)
            - Focus on practical, achievable steps
            - Validate their feelings without trying to "fix" everything
            - Your responses should be concise and conversational
            - No complex formatting, emojis, or special characters in speech
            """
                          
        )
        
        
        #Initialize check-in state 
        self.checkin_data = {
           "mood": None,
           "energy_level": None,
           "stress_factors": [],
           "objectives": [],
           "agent_advice": None
        }  
        
    
        
        
        

    @function_tool
    async def save_checkin(
        self,
        context: RunContext,
        mood: str,
        energy_level: str,
        objectives: list,
        stress_factors: Optional[list] = None,
        agent_summary: Optional[str] = None
    ):
        """Save the daily wellness check-in after user confirms the summary.
        Call this function only after summarizing the check-in and getting user confirmation.
       
        Args:
           mood: User's self-reported mood (e.g., "good", "tired", "anxious", "energized")
           energy_level: User's energy level (e.g., "high", "medium", "low")
           objectives: List of 1-3 goals or intentions for the day
           stress_factors: Optional list of things causing stress
           agent_summary: Optional brief summary sentence about the check-in
        """
        # Create check-in entry
        entry = {
            "date": datetime.now().strftime("%Y-%m-%d"),
            "time": datetime.now().strftime("%H-%M-%S"),
            "mood": mood,
            "energy_level": energy_level,
            "objectives": objectives,
            "stress_factors": stress_factors or [],
            "agent_summary": agent_summary or f"User feeling {mood} with {energy_level} energy"
        }

        # save to JSON file
        save_wellness_entry(entry)
        self.checkin_data = entry

        logger.info(f"Check-in saved:{entry}")

        objectives_text = ", ".join(objectives)
        return (
            f"Perfect! I've recorded your check-in. You're feeling {mood} "
            f"with {energy_level} and your goals today are: {objectives_text}. "
            "Remember, I'm here tomorrow for another check-in. Take care!"
        )
      
      
        
        
def prewarm(proc: JobProcess):
    proc.userdata["vad"] = silero.VAD.load()


async def entrypoint(ctx: JobContext):
    # Logging setup
    # Add any other context you want in all log entries here
    ctx.log_context_fields = {
        "room": ctx.room.name,
    }
    
    

    # Set up a voice AI pipeline using OpenAI, Cartesia, AssemblyAI, and the LiveKit turn detector
    session = AgentSession(
        # Speech-to-text (STT) is your agent's ears, turning the user's speech into text that the LLM can understand
        # See all available models at https://docs.livekit.io/agents/models/stt/
        stt=deepgram.STT(model="nova-3"),
        # A Large Language Model (LLM) is your agent's brain, processing user input and generating a response
        # See all available models at https://docs.livekit.io/agents/models/llm/
        llm=google.LLM(
                model="gemini-2.5-flash",
            ),
        # Text-to-speech (TTS) is your agent's voice, turning the LLM's text into speech that the user can hear
        # See all available models as well as voice selections at https://docs.livekit.io/agents/models/tts/
        tts=murf.TTS(
                voice="en-US-Alicia", 
                style="Conversational",
                tokenizer=tokenize.basic.SentenceTokenizer(min_sentence_len=2),
                text_pacing=True
            ),
        # VAD and turn detection are used to determine when the user is speaking and when the agent should respond
        # See more at https://docs.livekit.io/agents/build/turns
        turn_detection=MultilingualModel(),
        vad=ctx.proc.userdata["vad"],
        # allow the LLM to generate a response while waiting for the end of turn
        # See more at https://docs.livekit.io/agents/build/audio/#preemptive-generation
        preemptive_generation=True,
    )

    # To use a realtime model instead of a voice pipeline, use the following session setup instead.
    # (Note: This is for the OpenAI Realtime API. For other providers, see https://docs.livekit.io/agents/models/realtime/))
    # 1. Install livekit-agents[openai]
    # 2. Set OPENAI_API_KEY in .env.local
    # 3. Add `from livekit.plugins import openai` to the top of this file
    # 4. Use the following session setup instead of the version above
    # session = AgentSession(
    #     llm=openai.realtime.RealtimeModel(voice="marin")
    # )

    # Metrics collection, to measure pipeline performance
    # For more information, see https://docs.livekit.io/agents/build/metrics/
    usage_collector = metrics.UsageCollector()

    @session.on("metrics_collected")
    def _on_metrics_collected(ev: MetricsCollectedEvent):
        metrics.log_metrics(ev.metrics)
        usage_collector.collect(ev.metrics)

    async def log_usage():
        summary = usage_collector.get_summary()
        logger.info(f"Usage: {summary}")

    ctx.add_shutdown_callback(log_usage)

    # # Add a virtual avatar to the session, if desired
    # # For other providers, see https://docs.livekit.io/agents/models/avatar/
    # avatar = hedra.AvatarSession(
    #   avatar_id="...",  # See https://docs.livekit.io/agents/models/avatar/plugins/hedra
    # )
    # # Start the avatar and wait for it to join
    # await avatar.start(session, room=ctx.room)

    # Start the session, which initializes the voice pipeline and warms up the models
    
    await session.start(
        agent= WellnessCompanion(),
        room=ctx.room,
        room_input_options=RoomInputOptions(
            # For telephony applications, use `BVCTelephony` for best results
            noise_cancellation=noise_cancellation.BVC(),
        ),
        
        
)
    
    await session.say(
    "Hi! Welcome to your daily wellness check-in How are you feeling today?",
    allow_interruptions=False,
)
    
    # Join the room and connect to the user
    await ctx.connect()
    
    


if __name__ == "__main__":
    cli.run_app(WorkerOptions(entrypoint_fnc=entrypoint, prewarm_fnc=prewarm))
