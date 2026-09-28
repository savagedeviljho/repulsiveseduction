# The script of the game goes in this file.

# Declare characters used by this game. The color argument colorizes the
# name of the character.

define e = Character("Eileen")
define x =Character("you")
define f =Character("Little Sis", image="download")
define m =Character("Mum", image="mum")

# The game starts here.

label start:

    # Show a background. This uses a placeholder by default, but you can
    # add a file (named either "bg room.png" or "bg room.jpg") to the
    # images directory to show it.
    
    scene bg bedroom
    "You wake up feeling down..."
    "And who wouldn't be, it's your first day starting a new school"
    "You can already see how bad the year ahead is going to be"
    "Maybe you don't want to go to school at all"
    menu:
        "Do you:"
        "Go to school":
            jump school
        "Skip school":
            jump home

label school:
    scene bg gate
    return
label home:
    "..."
    "You’re bored out of your skull. Textbooks open, nothing sticking. The clock ticks past another hour. Studying is dead." 
    x "I can’t do this anymore. My brain’s completely checked out."
    "Then the restlessness shifts. Heat settles low in your stomach."
    "Shit… not now. But it’s not like I’m getting any studying done anyway."
    play sound knock
    with vpunch
    "You nearly jump out of you seat; anytime but now"
    m "do you need help studying?"
    menu:
        "what do you say?"
        "yes":
            jump mum
        "no":
            jump sis

label mum:
    show mum at left
    with moveinleft
    "Your mom walks in carrying a mug of coffee. She glances at the mess of notes spread across your desk."
    m "Need any help studying? Or anything else?"
    x "Yeah, sure… I could use some help."
    show mum at center
    with move
    "She sets the mug down and leans over your shoulder, pointing at one of the problems. As she reaches for a pen, it slips from her fingers and lands right on your crotch."
    "You (in thought)" "Oh no"    
    "She bends down to pick it up. Her hand brushes against you as she grabs the pen."
    "The accidental touch is enough. You feel yourself starting to harden under her palm. Heat rushes to your face."
    "She freezes for a second, still half-bent over. Her eyes flick down. She can clearly feel the growing bulge under her hand."
    m flirty "…Never knew I had a son with such a big dick."
    "Your face burns even hotter."
    m "Don’t be ashamed of it. I like big ones."
    x "Uh… thanks…?"
    "She straightens up a little, but her hand doesn’t move away. Her voice is calm, almost casual."
    m "Let me see it. We’ll see how it compares to your dad’s."
    x "Are you… sure about this?"
    hide mum
    scene bg psi
    "She doesn’t answer with words. She just reaches for your waistband, tugs your pants and boxers down in one smooth motion, and frees your cock. It springs up, fully hard now, right in front of her face."
    "You (in thought)" "She’s staring straight at it…"
    "She wraps her fingers around the base, gives it a slow stroke, then leans in. Without another word she parts her lips and takes you into her mouth.
Warm. Wet. Slow."
    "She works her tongue along the underside, taking you deeper with every bob of her head. One hand stays wrapped around the base while the other rests on your thigh."
    "You grip the edge of the desk, trying not to make too much noise."
    m "Mmm… just relax for me."
    "She keeps going, steady and focused, like this is the most natural thing in the world."
    "You don’t last long."
    "Your hips twitch as you come hard in her mouth. She doesn’t pull away. She swallows, then slowly lifts her head, wiping the corner of her lips with her thumb."
    m "There. That should help you focus better."
    scene bg bedroom
    show mum at center
    "She stands up, picks her coffee mug back up, and glances at the textbooks like nothing unusual just happened."
    m "Now… where were we?"
    
    return

label sis:
    "You lock the door out of habit, pull up the game you’ve been saving for exactly this kind of day, and settle back against the headboard."
    x "Just a quick one. No one will know." 
    "You’re already half-hard when the door handle turns."
    "She walks in without knocking"
    show download at left
    with moveinleft
    x "It’s not what it looks like."
    f tsundere2 "You’re disgusting."
    "Her voice is tight, cheeks already pink. Classic tsundere defense mode. Then her gaze drops to the monitor. She stares."
    x "Please don’t look at the screen. Please don’t— "
    show download tsundere2 at center
    with move
    f "What the fuck. She looks exactly like me."
    f "And she’s a step-sister too?! Is this about me?!"
    x "Uh—no. I was just… looking for anything. It’s not like I searched specifically for— "
    f "This is not a coincidence. You’re a perverted weirdo. Eww."
    "You open your mouth. Nothing useful comes out. "
    x "…I don’t know"
    "She stands there, arms crossed, face burning, glaring at both you and the pixel version of herself. The game’s soft background music keeps playing like it’s waiting for the next choice."
    "A long, awkward scilence streches."
    "Then something under her glare shifts—annoyance mixed with the tiniest crack of something else."
    "…God, you’re such a mess."
    "Wait… is she actually softening a little?"
    "She huffs, looks away, then back at you like she’s arguing with herself."
    f "Since you’re such a perverted freak… and I honestly feel a little bad for you right now…"
    "Her voice drops, quieter, almost like she’s daring herself to finish the sentence"
    f "…I’ll let you see what I look like without clothes."
    x "…Huh? "
    "She doesn’t wait for an answer. She just reaches down, grabs the hem of her shirt, and pulls it over her head in one motion. Her bra follows a second later. Then she shoves her shorts and panties down together and steps out of them, standing there completely bare in the middle of your room. Her face is bright red and she’s very deliberately not looking at your eyes."
    "She’s actually doing it. She’s completely naked. Right in front of you."
    f "There. Happy? Stop staring at a fake version of me when the real one’s right here."
    "She glances down at the obvious tent in your pants and scoffs, but the sound is weaker than before."
    f "Well? Are you just gonna sit there like an idiot or are you gonna finish what you started?"
    x "You... want me to keep going? While looking at you?"
    "You shove your pants down. Your cock springs free, already leaking. She watches, lips pressed together, but she doesn’t look away. After a second she sits on the edge of your bed, still completely naked, and spreads her legs just enough."
    hide download
    scene bg psi
    with fade
    f "I’m not touching you. I’m just… making sure you don’t die of blue balls, you weirdo."
    "Then her hand slides between her own thighs."
    "You start stroking. She starts rubbing. The room fills with the wet sound of both of you working yourselves at the same time—her soft little gasps leaking out every few seconds, your heavier breathing matching hers."
    "Pathetic… can’t even last without watching me… freak…"
    "She’s still insulting me even while she’s getting herself off. That’s so fucking hot."
    "But her fingers are moving faster and her hips keep twitching. You don’t last long. Neither does she."
    "You come hard, painting your stomach, eyes locked on her. She follows a few seconds later, thighs shaking, a choked little moan escaping before she bites it back."
    x "you came too… looking at me."
    "For a moment the only sound is both of you catching your breath"
    "She looks at the mess on your stomach, then at her own shiny fingers, and mutters under her breath."
    scene bg psc
    show download embarrased at left
    f "…This better not become a habit, you absolute pervert."
    "But she doesn’t get dressed right away."

    

    

    return
