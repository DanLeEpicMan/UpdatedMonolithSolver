- [Foreword](#foreword)
  - [Contact Info](#contact-info)
- [Instructions](#instructions)
  - [Prerequisites and Installation](#prerequisites-and-installation)
    - [Note: Non-Windows Users](#note-non-windows-users)
  - [Step 1](#step-1)
  - [Step 2](#step-2)
    - [2.1](#21)
    - [2.2](#22)
  - [Step 3](#step-3)
    - [3.1](#31)
    - [3.2](#32)
    - [3.3](#33)
  - [Step 4](#step-4)
  - [Step 5](#step-5)
- [Common Errors](#common-errors)
  - [Can't open file '...start.py': No such file or directory](#cant-open-file-startpy-no-such-file-or-directory)
  - [Step 0 starts partially complete](#step-0-starts-partially-complete)
  - [The last step is incomplete](#the-last-step-is-incomplete)
  - [The solver takes too long](#the-solver-takes-too-long)
- [Afterword](#afterword)

# Foreword

Hello! I'd like to state that not everything in this tool is mine. [Here](https://github.com/Azshene/THM_Solver) is the repo for the solver itself (Azshene/THM_Solver), and [here](https://github.com/artur-ag/TreasureHuntParser) is the repo for the image parser (artur-ag/TreasureHuntParser). My code is `start.py`, along with tweaks to both those scripts.

As the name suggests, `UpdatedMonolithSolver` is an updated version of Azshene's script. Originally, this was a bug-fixed Azshene's script. A few years later, I incorporated artur-ag's parser. Finally, with the help of an LLM, I optimized Azshene's script in its entirety, so it runs faster and finds better solutions.

## Contact Info

Should you run into any problems, you are free to contact me. I'm generally very responsive, even almost a decade later.

- **Discord**: danleman1337
- [Steam](https://steamcommunity.com/id/danleepicman/): 442227082

I am indifferent to how you reach out to me. And I enjoy the messages so don't be shy 😊

# Instructions

[Here is a video of me going over the instructions](https://youtu.be/63QQr9axij0). The scripts here are technically different, but the overall process is the exact same.

## Prerequisites and Installation

I wrote these instructions for Windows users and make no assumptions about your technical knowledge.

In order to run this script, you must have

- [Python 3.6 (or newer)](https://www.python.org/downloads/)
- NumPy
- OpenCV 
- Pillow

I will explain how to install the last three shortly.

**Also, don't forget to download the solver itself.** Make sure you unzip it somewhere you can easily access (e.g. Downloads).

<small>My original instructions mention installing Anaconda. This is unnecessary, [but you're welcome to if it makes you feel more comfortable](https://www.anaconda.com/download/success?reg=skipped).</small>

### Note: Non-Windows Users


If you aren't using Windows, then you must be able to...

1. Use terminal and change the working directory ([Step 2](#step-2)).
2. Take screenshots and save them as a file ([Step 3.1](#31)).

## Step 1

Open command prompt by searching `cmd` in the Windows Search bar. Run the following commands

```
pip install numpy
pip install opencv-python
pip install pillow
```

**Right click to paste**. If you receive an error with pip, try this instead.

```
python -m pip install numpy
python -m pip install opencv-python
python -m pip install pillow
```

## Step 2

Change your working directory to the unzipped solver. If this is gibberish to you:

### 2.1

In File Explorer, copy the directory link of the solver. Mine looked like this 
```
C:\Users\Daniel\Downloads\UpdatedMonolithSolver-main
```
### 2.2

In command prompt, type `cd [whatever you just copied]`. For example, I would input this

```
cd C:\Users\Daniel\Downloads\UpdatedMonolithSolver-main
```

**Right click to paste**.
	
## Step 3

This step is where you actually start to use the solver. I highly recommend:

1. **Playing the game in Borderless Windowed mode.** (!!!)
   - You will be using `Alt + Tab` a lot.
   - This will also make taking screenshots easier.
2. Muting the game in Volume Mixer
   - Otherwise you'll go insane. 

### 3.1

Start a game and take a picture of the board. Use `Prt Scr` to screenshot your screen, or `Alt + Prt Scr` if you have 2+ monitors. Then pause the minigame by opening the controls **(F3 on QWERTY layout)**. 

**It is extremely important that**

1. You have a picture of the entire minigame, *not* just the board.
   - Make sure the margins are equally spaced. 
2. The hammer is out of frame, e.g. in the bottom-left corner.
3. **Nothing beyond the minigame is visible in your screenshot.** (!!!)
   - No taskbar, no menu bar. Just Danganronpa V3.

Here's a sample screenshot

![Sample board](screenshots/testBoard.png)

`Prt Scr` in Borderless Windowed mode is the easiest way to recreate this screenshot. Alternatively, try `Windows Key + Shift + S`.

### 3.2

Save your screenshot as a PNG file. JPG works too. Name it something you can easily remember.

If you don't know how, here's a quick-and-dirty way

- Open Microsoft Paint
  - Search "Paint" in the Windows Search Bar
- Paste with `Ctrl + V`
- File → Save As → PNG
- Make sure you only save the image and not any extra background white space.

### 3.3

Once that is all saved, go back to command prompt and type the following command

```
python start.py boardName
```

Replace "boardName" with whatever you named your screenshot. For example, if I wanted to run the script on the included sample board, I would input

```
python start.py testBoard
```

**If you saved your image as a JPG, include .jpg with the board name.**

## Step 4

Once the solver is finished, check `solutions` for a bunch of files entitled "step". Follow those steps in order, starting from 0. 

There is a small yellow box around the block you should click.

## Step 5

If you have to restart after clearing the entire board, then go to [Step 3](#step-3). 

If you have to reopen command prompt again, then go to [Step 2](#step-2).

# Common Errors

Some common errors I've received throughout the years.

## Can't open file '...start.py': No such file or directory

Double-check where you installed the solver. It might have been placed into a folder *inside* the downloaded folder. A common fix is to type `cd UpdatedMonolithSolver-main` again.

## Step 0 starts partially complete

You probably took the screenshot wrong. **Do NOT attempt to crop anything.** The parser requires the margins in order to properly resize everything. Refer to my sample screenshot.

## The last step is incomplete

It's unlikely that the solver will clear every tile, just by nature of the game.

Nevertheless, the solver searches 50,000 board states by default. To try a larger search, run

```
python THM.py out 100 200000
```

This targets 100% clearance with a budget of 200,000 states. More searching can improve clearance, but a full clear is not guaranteed.

## The solver takes too long

I optimized performance as much as I could. Nevertheless, older hardware may bottleneck. Press Ctrl + C to terminate early. See the above issue to run the solver while checking less board states.

# Afterword

If any part of my explanation is unclear, do not hesitate to contact me. Refer to the [contact info](#contact-info).

Full credit to both authors I borrowed code from! Feel free to also modify and redistribute this as you wish.
