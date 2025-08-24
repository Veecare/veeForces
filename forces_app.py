import streamlit as st
import matplotlib.pyplot as plt
import numpy as np

# --- Helper functions for the app ---

def draw_force_diagram(net_force, applied_force, friction_force, title):
    """
    Draws a force diagram using matplotlib, with annotations for each force.
    This function has been updated to fix the arrow drawing error.
    """
    fig, ax = plt.subplots(figsize=(6, 4))
    
    # Set limits for the plot
    ax.set_xlim(-10, 10)
    ax.set_ylim(-1, 2)
    ax.set_aspect('equal', adjustable='box')
    
    # Hide the axes
    ax.axis('off')

    # Draw the object (a simple rectangle)
    ax.add_patch(plt.Rectangle((-2.5, -0.5), 5, 1, fc='lightgray', ec='black'))

    # Draw the ground
    ax.hlines(y=-0.5, xmin=-10, xmax=10, color='brown', linewidth=2)

    # Corrected way to draw the arrows using a valid arrowstyle
    # Applied Force arrow
    ax.annotate(f"{applied_force} N", xy=(0, 0), xytext=(applied_force / 4, 1.2), ha='center',
                fontsize=12, color='green', arrowprops=dict(facecolor='green', shrink=0.05, arrowstyle='->', mutation_scale=20))

    # Friction Force arrow (if it exists)
    if friction_force > 0:
        ax.annotate(f"{friction_force} N", xy=(0, 0), xytext=(-friction_force / 4, 1.2), ha='center',
                    fontsize=12, color='red', arrowprops=dict(facecolor='red', shrink=0.05, arrowstyle='->', mutation_scale=20))

    # Net Force arrow (if it exists)
    if net_force != 0:
        ax.annotate(f"Net Force: {net_force} N", xy=(0, 0), xytext=(net_force / 2, 0.8), ha='center', fontsize=14, color='blue',
                    arrowprops=dict(facecolor='blue', shrink=0.05, arrowstyle='->', mutation_scale=20))
    else:
        ax.text(0, 0.8, "Net Force: 0 N", ha='center', fontsize=14, color='blue')

    ax.set_title(title, fontsize=16)
    st.pyplot(fig)


# --- Main Application ---
def main():
    """
    This is the main function that runs the Streamlit app.
    It's organized with tabs for different parts of the lesson.
    """
    st.set_page_config(page_title="Newton's Laws of Motion", layout="wide")
    st.title("Forces and Newton's Laws of Motion")
    
    # Use tabs for a cleaner layout
    tab_intro, tab_sim, tab_assess = st.tabs(["Lesson", "Simulations", "Assessment"])
    
    with tab_intro:
        lesson_page()
    
    with tab_sim:
        simulations_page()
        
    with tab_assess:
        assessment_page()

def lesson_page():
    """Content for the introductory lesson page on Newton's Laws."""
    st.header("An Introduction to Newton's Laws")
    
    st.markdown("""
    Welcome to our lesson on **Newton's Laws of Motion**! These three laws help us understand
    why and how things move. Think of them as the fundamental rules of the universe for objects.
    """)
    
    st.subheader("1. Newton's First Law: The Law of Inertia")
    
    st.markdown("""
    This law says that an object will **stay in motion** with the same speed and in the same direction,
    or **stay at rest**, unless an outside force acts on it.
    
    Imagine a hockey puck sliding on ice. If no one touches it, it will keep sliding in a straight
    line forever because there is almost no friction to stop it. This idea of an object resisting
    a change in its motion is called **inertia**.
    
    * **Inertia:** The resistance of an object to a change in its state of motion. A heavier
        object has more inertia and is harder to move or stop.
    """)
    
    st.subheader("2. Newton's Second Law: $F=ma$")
    
    st.markdown(r"""
    This is one of the most famous equations in all of science: $F = ma$.
    
    * $F$ stands for **Force** (measured in Newtons, N)
    * $m$ stands for **Mass** (how much "stuff" an object is made of, measured in kilograms, kg)
    * $a$ stands for **Acceleration** (how quickly an object's velocity changes, measured in $m/s^2$)
    
    In simple terms, this law tells us that a greater force is needed to move a heavier object
    or to make an object accelerate faster.
    
    **Example:** Imagine pushing a shopping cart. If the cart is empty (small mass), a small push (small force)
    will make it accelerate quickly. If the cart is full of groceries (large mass), you'll need a much
    bigger push (large force) to get the same acceleration.
    """)
    
    st.subheader("3. Newton's Third Law: Action-Reaction")
    
    st.markdown("""
    This law states that for every action, there is an equal and opposite reaction.
    
    This means that forces always come in pairs. When one object exerts a force on a second object,
    the second object simultaneously exerts a force back on the first object that is equal in size
    and opposite in direction.
    
    **Example:** Think about a rocket launching. The rocket pushes hot gas downwards (the action).
    The hot gas, in turn, pushes the rocket upwards with the exact same amount of force (the reaction),
    propelling the rocket into the sky.
    """)
    
    st.write("---")
    st.info("Now, let's explore these laws with some interactive simulations!")

def simulations_page():
    """Interactive simulations page content."""
    st.header("Interactive Simulations")
    st.subheader("Newton's First Law: Net Force")

    st.markdown("""
    In this simulation, you can see how different forces affect the motion of a box.
    The **Net Force** is the total of all forces acting on an object.
    """)
    
    # Sliders for user input
    applied_force_sim = st.slider("Applied Force (Push)", 0, 10, 5)
    friction_force_sim = st.slider("Friction Force", 0, 10, 2)
    
    # Calculate the net force
    net_force_sim = applied_force_sim - friction_force_sim

    # Display the force diagram
    draw_force_diagram(net_force_sim, applied_force_sim, friction_force_sim, "Force Diagram")

    # Explain the result
    if net_force_sim > 0:
        st.success(f"The net force is {net_force_sim} N to the right. The box will accelerate!")
    elif net_force_sim < 0:
        st.error(f"The net force is {abs(net_force_sim)} N to the left. The box will accelerate backwards!")
    else:
        st.warning("The net force is 0 N. The box will not accelerate. It will either stay still or move at a constant speed.")

    st.write("---")
    st.subheader("Newton's Second Law: $F=ma$")
    
    st.markdown("""
    Use the sliders to see how mass and force affect acceleration.
    """)

    # Sliders for user input
    mass = st.slider("Mass (kg)", 1, 10, 5)
    force = st.slider("Force (N)", 0, 50, 25)
    
    # Calculate acceleration using F=ma
    acceleration = force / mass
    
    st.metric("Acceleration", f"{acceleration:.2f} m/s²")
    
    st.markdown(f"""
    * **Force:** You applied a force of **{force} N**.
    * **Mass:** The object has a mass of **{mass} kg**.
    * **Result:** The object accelerates at a rate of **{acceleration:.2f} m/s²**.
    
    Notice that as you increase the force, the acceleration gets bigger. As you increase the mass,
    you need more force to get the same acceleration!
    """)
    
    st.write("---")
    st.subheader("Velocity-Time Graph: Constant Force")
    
    st.markdown("""
    This graph shows what happens to the velocity of an object when a constant force is applied
    over time.
    """)
    
    time = np.linspace(0, 10, 100)
    velocity = acceleration * time
    
    fig, ax = plt.subplots(figsize=(6, 4))
    ax.plot(time, velocity)
    ax.set_xlabel("Time (s)")
    ax.set_ylabel("Velocity (m/s)")
    ax.set_title("Velocity vs. Time")
    ax.grid(True)
    st.pyplot(fig)


def assessment_page():
    """Content for the assessment and quiz page."""
    st.header("Assessment: Test Your Knowledge")

    st.subheader("Question 1: Fill in the Blank")
    q1 = "An object at rest will stay at rest, and an object in motion will stay in motion, due to **_____**."
    st.write(q1)
    
    answer1 = st.text_input("Your answer", key="q1_ans")
    
    if st.button("Check Answer 1"):
        if answer1.lower().strip() == "inertia":
            st.success("Correct! Inertia is the property of an object to resist changes in its motion.")
        else:
            st.error("Not quite. The correct answer is inertia. This is a key part of Newton's First Law.")

    st.write("---")

    st.subheader("Question 2: Short Answer")
    q2 = "A 10 kg box is pushed with a net force of 50 N. What is its acceleration? Show your work."
    st.write(q2)
    
    answer2 = st.text_area("Your answer", key="q2_ans")
    
    if st.button("Check Answer 2"):
        st.info("Here is the correct answer and explanation:")
        st.markdown(r"""
        To find the acceleration, we use Newton's Second Law: $F = ma$.
        
        * $F$ (Force) = 50 N
        * $m$ (Mass) = 10 kg
        * We need to find $a$ (acceleration).
        
        Rearranging the formula gives us: $a = F / m$
        
        $a = 50 \, \text{N} / 10 \, \text{kg}$
        $a = 5 \, \text{m/s}^2$
        
        The acceleration of the box is **5 m/s²**.
        """)
        
if __name__ == "__main__":
    main()