**Siemens Medical Solutions USA, Inc.**
10029291 REV 01

# SONOLINE Antares
# Axius Direct Ultrasound Research Interface
# User Manual



---

Axius Direct Ultrasound Research Interface User Manual


Siemens Medical Solutions USA, Inc.
Ultrasound Division
P.O. Box 7002
22010 S.E. 51st Street
Issaquah, WA  98029-7298
U.S.A.
(425) 392-9180

©2004 Siemens Medical Solutions USA, Inc.
All Rights Reserved.

July 2004
Printed in the United States of America.
SONOLINE Antares, Clarify, SieScape, four Sight, 3-Scape, SieClear, DIMAQ, MultiHertz, TEQ,
Cadence, Stellar, Ensemble, Multi-D, and Crescendo are trademarks of Siemens Medical Solutions
USA, Inc.

Siemens reserves the right to change system specifications at any time.


---

1

# Table of Contents

**About This Manual............................................................................................. 3**
Conventions................................................................................................... 3
Warnings, Cautions, and Notes.............................................................. 3
Control Panel Keys and Controls ............................................................ 3
On-Screen Objects................................................................................. 4
Special Terms......................................................................................... 4
Cross References................................................................................... 4
System Presets...................................................................................... 4

**About Axius Direct Ultrasound Research Interface ........................................ 5**
Compatibility.................................................................................................. 5

**Activating and Exiting Axius Direct.................................................................. 6**

**Setting Up for Acquisition................................................................................. 6**
Displaying the Research Parameter Menu or the Standard
Parameter Menu............................................................................................ 7
Activating the Parameter Display Window .................................................... 7
Adjusting the Length of Acquisition............................................................... 7
Optimizing the Image .................................................................................... 9
Adjusting the Field of View .................................................................... 9
Controlling Doppler Pulse Length......................................................... 10
Controlling Polarity and Sequencing ..................................................... 10
Specifying the Note and Prefix for a Data File ............................................. 11

**Acquiring Radio Frequency Data .................................................................... 12**
Using ECG Trigger During Acquisition ......................................................... 13
Printing, Storing, and Recording Images Comparable to Acquired Data...... 14

**Recording, Creating, and Playing Scripts....................................................... 15**
Recording Scripts ........................................................................................ 16
Creating Script Lists .................................................................................... 17
Playing Scripts and Script Lists.................................................................... 18

**Managing Data Files and Scripts .................................................................... 19**
File Names for Data Files ............................................................................ 19
File Names for Script Files........................................................................... 20
Accessing the Axius Direct File Transfer Screen......................................... 20
Displaying and Sorting Files......................................................................... 21
Transferring Files......................................................................................... 22
Compact Disk Transfers ....................................................................... 22
Workstation Transfers .......................................................................... 23
Renaming and Removing Files .................................................................... 25


---

Axius Direct Ultrasound Research Interface User Manual

2

**Reading Data Files and Converting Data into Images................................... 26**
Binary Layout of RF Data Files .................................................................... 26
Stream Headers ................................................................................... 26
Frame List ............................................................................................ 27
Index Chunk ......................................................................................... 27
Brief Contents of Headers........................................................................... 27

**System Controls ............................................................................................... 28**
Universal Keys............................................................................................. 28
Research Parameter Menu.......................................................................... 28
All Modes ............................................................................................. 28
2D-Mode .............................................................................................. 28
Color and Power................................................................................... 29
Axius Direct Group Box ............................................................................... 29
Parameter Display Window ......................................................................... 30
Axius Direct File Transfer Screen ................................................................ 31

**Complete Contents of Headers ....................................................................... 32**
Description of Data Types ........................................................................... 32
SFF Mandatory Headers.............................................................................. 32
AVI Main (File) Header.......................................................................... 32
SFF Main (File) Header......................................................................... 33
AVI Stream Header (STRH)................................................................... 33
Stream Format (STRF) for RF Data....................................................... 34
Common Stream Info........................................................................... 34
Frame Header....................................................................................... 34
Index Chunk (IDX1)............................................................................... 34
Custom Headers.......................................................................................... 35
Custom File Headers............................................................................ 35
Custom Stream Headers...................................................................... 36



---

Axius Direct Ultrasound Research Interface User Manual

3

# About This Manual

This manual refers to the standard user and reference manuals for the
SONOLINE Antares™ ultrasound system.

The Instructions for Use consists of two volumes:

� [1] Instructions for Use

The [1] Instructions for Use includes both a general overview and a
technical description of the ultrasound imaging system. This manual
contains detailed information on the safety and care of the ultrasound
system and its transducers. A chapter is dedicated to the description of
all system controls. The [1] Instructions for Use also includes the
procedures for system setup and beginning an exam.

� [2] Instructions for Use

The [2] Instructions for Use includes procedures for acquiring and
optimizing images. This manual provides procedures for general and
exam-specific measurements and calculations. It is organized by the
following categories: Image, Calcs, Patient Data, and Resources.

The System Reference provides reference information for the ultrasound
imaging system.

## Conventions

Conventions used throughout this manual are listed below. Take a moment
to familiarize yourself with these conventions.

### Warnings, Cautions, and Notes

**WARNING:** Warnings are intended to alert you to the importance of following
the correct operating procedures where risk of injury to the patient or system
user exists.

**Caution:** Cautions are intended to alert you to the importance of following
correct operating procedures to prevent the risk of damage to the system.

**Note:** Notes contain information concerning the proper use of the system and/or correct
execution of a procedure.

### Control Panel Keys and Controls

Controls and keys located on the control panel are identified by uppercase
boldface type.

Example: Rotate the **MENU** control.

Keys located on the keyboard are identified by boldface type.

Example : Press the **Patient** key located on the keyboard.


---

Axius Direct Ultrasound Research Interface User Manual

4

### On-Screen Objects

On-screen objects such as task card tabs, menu selections, buttons, entry
fields, names of forms and dialogs, and group boxes are identified by
boldface type.

Example : The system displays the **Image** task card.

### Selection of On-Screen Objects

The **SELECT** key on the control panel functions as a point-and-select device
when used with the trackball (similar to a computer mouse). To select an
on-screen object (such as a task card tab or a button), roll the trackball to
position the pointer (cursor) on the object and then press the **SELECT** key
on the control panel.

### Special Terms

Special terms are indicated in boldface italicized text and are accompanied
by a brief description on their first use in the manual.

Example: When the trackball is used to make menu selections, it is
assigned to the **pointer** function.

### Cross References

When additional information exists within this or other manuals, a
reference graphic and the name of the book is provided in the right
column. If the information exists within the chapter, a cross-reference to
the page number is listed. Otherwise, information is referenced by topic
and chapter number. The System Reference organizes information by
category, topic, and chapter number.

### System Presets

You can use the options and settings available in the system presets menu
to set up the ultrasound system with your preferences. Presets define the
configuration of the system software whenever you power on the system.

You can press the **Presets** key on the keyboard or select the **Presets** button
on the image screen to access the system **Presets** menu.

A complete listing of system presets is located in the System Reference .
Whenever a system preset is discussed in other chapters or in the User and
Reference Manuals, a graphic is provided in the right column.

The graphic identifies a preset option or setting in the system presets menu
that is available for you to customize your ultrasound system. The name of
the category on the menu containing the system preset is listed for
your convenience.

Example: Use the system presets to set the number of heart cycles
to include between the two vertical lines.


**Axius Direct**

Research

Parameters
28

**[1] Instructions for Use**

System Controls
Ch 3

**[2] Instructions for Use**

IMAGE:
Imaging
Ch 1

**System Reference**

Acoustic Tables
Ch 1

**System-wide**
**Meas. Tools**


---

Axius Direct Ultrasound Research Interface User Manual

5

# About Axius Direct Ultrasound
# Research Interface

(Requires software version 3.0 or higher)

**Note:** Axius™ Direct Ultrasound Research Interface ("Research Mode") is intended for
collecting information for research purposes. It is not intended for diagnostic imaging.
This information concerns a use that has not been approved by the U.S. Food and Drug
Administration. The system cannot be used for medical diagnosis while in Research
Mode.

Axius™ Direct Ultrasound Research Interface is an optional system feature
used to acquire beam-formed radio frequency data.

The Axius Direct Ultrasound Research Interface was developed under
contract N01-CM-17004 with the National Cancer Institute of the USA.

## Compatibility

Axius Direct is compatible with the following transducers:

� C5-2

� CH4-1

� CH6-2

� EC9-4

� PH4-1

� VF10-5

� VF13-5

� VF7-3

The following imaging functions are incompatible with Axius Direct:
3-Scape, Biopsy, Clarify, four Sight, SieClear, SieScape, TEQ, and clip
capture.


---

Axius Direct Ultrasound Research Interface User Manual

6

# Activating and Exiting Axius Direct

**Note:** Parallel beamforming is automatically disabled when Axius Direct is active.

When you activate Axius Direct, the system retains the current imaging
parameters (except incompatible functions such as SieClear) and initially
displays the standard Parameter menu on the left of the screen (including
standard parameters such as Transmit Frequency for 2D-mode). You can
display either standard parameters or Research parameters by double-
clicking the **PRIORITY TOOL** key on the control panel.

While Axius Direct is active, the system displays a **Research Mode** label on
the upper right of the screen.

**To activate Axius Direct:**

1. Select a compatible transducer from the **Transducer** drop-down menu
on the left of the screen.

2. During real-time imaging, press and hold the **Ctrl** key on the keyboard,
press and hold the **Alt** key, and then press the **R** key.

The system displays the **Enter Research Mode** dialog box.

3. Select **OK** to confirm the operation.

The system activates Axius Direct.

4. To exit Axius Direct, choose one of the following methods:

**–**
Use the **Ctrl+Alt+R** combination again (press and hold the **Ctrl** key
on the keyboard, press and hold the **Alt** key, and then press the **R**
key).

**–**
Register a new patient or begin another examination.

**–**
Select another exam type or transducer.

The system exits Axius Direct and resets the imaging parameters to the
default values for the current transducer.
# Setting Up for Acquisition

Before acquiring radio frequency data, you set up the system for acquisition
by specifying parameters to control the length of acquisition and the image
quality.

**[1] Instructions for Use**

Parameter Menu

Selections
[standard
parameters]
Ch 3
Patient Registration Ch 5

**Axius Direct**

Displaying the

Research
Parameter Menu
or the Standard
Parameter Menu
7
Research

Parameters
28

**[1] Instructions for Use**

Parameter Menu

Selections
[standard
parameters]
Ch 3
Mode controls
Ch 3
Composite Video

Out port, I/O panel Ch 4


---

Axius Direct Ultrasound Research Interface User Manual

7

## Displaying the Research Parameter Menu or
## the Standard Parameter Menu

You can display the standard Parameter menu or the Research Parameter
menu.

**To view standard parameters or Research parameters (for the current**
**imaging mode):**

� Double-click the **PRIORITY TOOL** key on the control panel (press twice
in quick succession).

## Activating the Parameter Display Window

You can activate the Parameter Display window and position it at the top or
bottom of the screen.

The Parameter Display window lists selected settings for each imaging
mode. When a parameter is adjusted, the system indicates each changed
value by highlighting the related parameter (and value) listed in the
Parameter Display window.

For example, during 2D-mode imaging with color, if you select a new value
for the **Ensem** selection (Ensemble Size) on the Color Parameter menu,
then both **E Size** (Ensemble Size) in the **C** column and **FR** (Frame Rate) in
the **2D** column are highlighted on the Parameter Display window, indicating
that your selection resulted in a changed value for each of these settings.

**To activate the Parameter Display window:**

� Select the **Show Parameter Display** icon on the **Axius Direct** group
box.

**To toggle the position of the Parameter Display window:**

� Select the **Parameter Display Position** icon on the **Axius Direct** group
box.

## Adjusting the Length of Acquisition

The length of the acquisition depends on the selected range and acquisition
size. The range is determined by the selected minimum and span. The
system indicates the range using the **data acquisition range indicator** (a
vertical bar) on the upper right of the screen.

**Note:** The data acquisition range indicator is displayed only when the depth scale is
displayed. If the active imaging mode is Doppler or M-mode and the 2D image is frozen,
then the depth scale and data acquisition range indicator are not displayed.

Priority Tool.

**Axius Direct**

Parameter Display

Window
30

**Show Parameter**
**Display** icon.

**Parameter Display**
**Position** icon.

**Axius Direct**

Displaying the

Research
Parameter Menu
or the Standard
Parameter Menu
7

数据采集时间是可以控制的


---

Axius Direct Ultrasound Research Interface User Manual

8

The size is determined by your selection. The unit of data (frames or
seconds) used for acquisition size is determined by the update style for the
2D-mode image. If the 2D-mode image is active, then the system acquires
data in the specified number of frames. If the 2D-mode image is frozen
(such as in mixed mode imaging with Doppler), then the system acquires
data in the specified number of seconds.

Both the range and the acquisition size are limited by the maximum RF data
frame size of 16 MB and the maximum depth. The maximum depth is equal
to the shortest vector of radio frequency (RF) data, which may extend
beyond the image depth displayed on the screen. For example, the image
depth may be 9 cm while the maximum depth (shortest RF vector) is 10 cm.
In this case, the sum of the minimum and the span cannot exceed 10 cm.

**Note:** The acquisition depth is independent of the **Zoom** setting. You can change the **Min**
and **Span** values to match the magnified ROI (region of interest).

**Note:** The system adjusts the highest available settings for **Min** and **Span** according to
the current imaging parameters (such as Transmit Frequency).

**To...**
**Do this:**

Specify the range
**Note:** To capture the entire M-mode or Doppler beam, select **0** for **Min** and select
**Maximum** for **Span** .

1. Display the Research Parameter menu.

2. Select a **Min** value to specify the minimum (starting point) of the range.

3. Select a **Span** value to specify the number of centimeters to be collected starting
at the minimum.

The system may change the **Min** and/or **Size** values in response to a new **Span**
value.

Increase available
**Span** values (reduce
limits on "Max
Depth")

Reduce frame size (by lowering the number of lines in the frame): reduce **R/S**
(Resolution/Speed) or reduce the FOV size using the standard Parameter menu.

**Note:** Do not change the **R/S** setting during RF data acquisition when Cadence™ Contrast
Agent Imaging (CCAI) is active. The **R/S** value must be identical for all image frames
(destruction frames and imaging frames).

Specify the
acquisition size
Select a **Size** value using the Research Parameter menu.

**Note:** Frames ( **Fr** ) are used for a real-time 2D-mode image. Seconds ( **Sec** ) are used for a
mixed-mode image that includes a frozen 2D-mode image.

采集的深度也可以设置

采集的秒数也可以设置

2D图像冻结和不冻结，两种情况分别讨论


---

Axius Direct Ultrasound Research Interface User Manual

9

## Optimizing the Image

You can optimize the image. Specific image optimizations include:

� Modifying the line density (for 2D-mode or Color/Power)

� Controlling the sequencing of transmitted pulses (for 2D-mode or
Color/Power)

� Controlling the length of pulses during Doppler imaging

� Controlling the polarity and sequencing of transmitted pulses (for
2D-mode) by using THI imaging

**Note:** Do not change the **R/S** setting during RF data acquisition when Cadence™
Contrast Agent Imaging (CCAI) is active. The **R/S** value must be identical for all image
frames (destruction frames and imaging frames).

**To:**
**Do this…**

Optimize the image
Select the required parameter on the Parameter menu or press the
required control on the control panel.

Modify the line density on the
2D-mode image
Adjust the **R/S** value on the standard Parameter menu for 2D-mode. A
higher **R/S** value results in a higher line density.

Modify the line density on the
Color or Power image
Adjust the **R/S** value on the standard Parameter menu for Color or
Power. A higher **R/S** value results in a higher line density.

Control the sequencing of pulses
in the 2D-mode image
Adjust the **R/S** value on the standard Parameter menu for 2D-mode
and/or increase the number of focal points.

Control the sequencing of pulses
during 2D-mode with color
imaging

� Adjust the **R/S** value on the standard Parameter menu for 2D-mode,
and/or
� Adjust the **R/S** value on the standard Parameter menu for Color or
Power, and/or
� Enable or disable **Interlv** on the Research Parameter menu for Color
or Power.

### Adjusting the Field of View

You can optimize the **field of view** (FOV) for curved array transducers
during real-time imaging in 2D-mode by adjusting the sector angle and the
position of the image. Steering is available for linear transducers.

The actual angle of the field of view is determined by the geometry of
the transducer.

**To adjust the FOV:**

1. If the trackball is assigned to the pointer function in the Parameter
menu, press the **SELECT** key so you can change the assignment of the
trackball to a tool on the image area of the screen.

2. Press the **PRIORITY** **TOOL** key to activate the FOV markers.

The system outlines the FOV with green dots.

3. Roll the trackball to the right to increase the FOV; roll the trackball to the
left to decrease the FOV.

4. To reposition the FOV, press the **NEXT** key and roll the trackball to the
right or left.

5. Press the **SELECT** key to assign trackball control to the pointer function.

**[1] Instructions for Use**

Control Panel
Ch 3

**Axius Direct**

Research

Parameter Menu
28

这里的优化和图像一样的，需要超声医生控制就可以


---

Axius Direct Ultrasound Research Interface User Manual

10

**To steer the FOV for a linear transducer:**

1. If the trackball is assigned to the pointer function in the
Parameter menu, then press the **SELECT** key so you can change
the assignment of the trackball to a tool on the image area of
the screen.

2. Press the **PRIORITY** **TOOL** key to activate the FOV markers.

The system outlines the FOV with green dots.

3. Roll the trackball to steer the FOV.

4. Press the **SELECT** key to assign trackball control to the pointer function.

### Controlling Doppler Pulse Length

Doppler pulse length (number of transmit cycles) is controlled by the size of
the Doppler gate, over a range of 4 to 40 transmit cycles of the transmit
center frequency.

The number of transmit cycles is indicated in the data file and in the
Parameter Display window ( **Tx Cycle** ). The depth of the Doppler gate is
indicated in the header of the data file.

If multiple Doppler gates are displayed, then the data file includes the depth
of the shallowest gate only. You can calculate the depth of another gate by
multiplying this depth value by an integer. This integer ranks the depth of
the gate of interest, where the shallowest gate is represented by "1." For
example, if the gate of interest is the deepest of three (3) gates, then cal-
culate its depth from 3*N, where N is the value from the data file. For a
value of "2 cm," the depth of the deepest gate (of three gates) is 3*2 cm, or
6 cm.

**To control the length of pulses during Doppler imaging:**

� Adjust the **Gate** value on the standard Parameter menu for Doppler.

### Controlling Polarity and Sequencing

You can control the polarity and sequencing of transmitted pulses in a
2D-mode image by activating THI imaging to alternate positive polarity
pulses with negative polarity pulses. (When THI imaging is disabled, pulses
have identical polarity.)

Pulse shape depends on the transducer, transmit power level, and acoustic
medium. To confirm the pulse shape for an experiment or across many
experiments, acquire RF data from a "point target" in a water tank, with each
system configuration of interest, and then review the waveform index value
in the Set Dependent Header of each resulting data file.

**Axius Direct**

Parameter Display

Window
30
Complete Contents

of Headers
32

THI模式可以提取组织非线性特征，目前不考虑


---

Axius Direct Ultrasound Research Interface User Manual

11

**To control the polarity and sequencing of transmitted pulses in a**
**2D-mode image or 2D-mode image with color, choose one of the**
**following methods:**

� Rotate the **2D** secondary mode control (outer ring) to activate THI
imaging.

� Adjust **R/S** (for 2D-mode and/or for Color Mode).

� Increase the number of focal points for 2D-mode.

� Enable or disable **Interlv** for Color Mode.

## Specifying the Note and Prefix for a
## Data File

You can specify a note and file name prefix for the data file to be stored
when the RF data is acquired. You must specify this information before
acquisition.

The system uses the specified note and/or file name prefix for each
acquisition until you specify a new note and/or prefix. The system retains
your latest specifications until it is powered off.

**To specify a note and/or file name prefix for a data file:**

**Note:** The maximum length for a note is 512 characters. The maximum length for a file
name prefix is 16 characters.

� Select the **Note and Prefix** icon on the **Axius Direct** group box and
then use the keyboard to enter a note and/or file name prefix in the
designated text boxes.

**Note and Prefix** icon.


---

Axius Direct Ultrasound Research Interface User Manual

12

# Acquiring Radio Frequency Data

You can prospectively acquire radio frequency data (RF data) during real-
time imaging, when the image or sweep is not frozen. With Axius Direct,
you can continuously acquire and then store up to 200 MegaBytes of RF
data (as it is sequenced). The acquired RF data is not subjected to any non-
linear processing.

You can also enable the ECG trigger during acquisition.

**Note:** Siemens recommends that RF data not be acquired (collected) when dual format
for 2D-mode imaging is activated. Data collected when dual format is active may need to
be processed manually.

**Note:** To acquire data during 2D-mode with Doppler or during 2D-mode with color and
Doppler, select one of the following update styles on the **Imaging** group box: **2D-Lv/D-Lv** ,
**2D-Lv/D-Frz** , **D-Lv/2D-Frz** , or **D-Lv/2D-Lv** .

During acquisition, the system highlights the **Acq. Data** selection on the
Research Parameter menu. At completion of acquisition, the system dithers
the **Acq. Data** selection (and arbitrates the trackball to an available
selection) as it automatically stores the RF data to file on the system's hard
disk. When data storage is complete, the **Acq. Data** selection becomes
available and the minimum and maximum values of the data set are briefly
displayed on the lower left of the screen.

**Note:** Disregard the text "15 msec" that is briefly displayed on the upper left of the
screen.

**To acquire RF data:**

**Note:** Data file headers are not accurate when the Burst selection for Cadence™ Contrast
Agent Imaging (CCAI) is used during RF data acquisition.

**Note:** Do not change the **R/S** setting during RF data acquisition when Cadence™ Contrast
Agent Imaging (CCAI) is active. The **R/S** value must be identical for all image frames
(destruction frames and imaging frames).

1. During real-time imaging, select **Acq. Data** on the Research Parameter
menu to begin acquisition.

2. To stop acquisition, select **Acq. Data** again.

**Axius Direct**

Using ECG Trigger

During Acquisition
13

控制2D/多普勒，实时/冻结


---

Axius Direct Ultrasound Research Interface User Manual

13

## Using ECG Trigger During Acquisition

When you enable one or more ECG triggers, one frame of RF data is trans-
mitted and recorded within several milliseconds (plus the trigger delay, if
specified) of each R-wave signal.

You can measure the delay between the ECG trigger signal and the begin-
ning of the frame using a hydrophone receiver and oscilloscope. This delay
(typically comparable to the time between acquired frames) depends on the
current imaging mode.

**Note:** Prediction of frame timing can be facilitated when you know the timing of the
**Composite Video Out** (video synchronization) signal. Two or three video synchronization
signals occur during the interval between an R-wave signal and the transmission and
recording of each frame. If you are using a programmable pulse generator to simulate an
ECG trigger, then you can increase the accuracy of the frame timing by using the signal
from the **Composite Video Out** port (on the ultrasound system) as an input to the pulse
generator.

**To enable ECG trigger(s):**

1. Select **T1** on the **Physio** group box on the left of the screen.

2. To enable the second ECG trigger, select **T2** .

**To specify the trigger delay:**

**Note:** The trigger must be enabled to specify the trigger delay.

� Select the **Delay** button to the right of the required trigger ( **T1** or **T2** ) on
the **Physio** group box on the left of the screen and then rotate the
**MENU** control to select the required value.

**To measure the delay between the ECG trigger signal and the**
**beginning of the frame:**

1. Position the hydrophone in a water tank near the transducer, at the side
of the transducer that corresponds to the beginning of the frame.

2. Ensure that the hydrophone almost touches the transducer lens.

The ultrasound system detects the hydrophone tip and displays a bright
spot on the upper left of the screen.

3. Connect an oscilloscope probe to the same signal that you are using as
an input signal to the ECG socket on the left front of the ultrasound
system.

4. Trigger the oscilloscope with this ECG trigger.

5. Display the output signal from the hydrophone on a second oscilloscope
channel and measure the time delay between the ECG trigger and the
hydrophone output.

**[1] Instructions for Use**

Composite Video

Out port, I/O panel Ch 4

淋巴结诊断不涉及ECG


---

Axius Direct Ultrasound Research Interface User Manual

14

## Printing, Storing, and Recording Images
## Comparable to Acquired Data

**Note:** Clips are incompatible with Axius Direct.

You can print or store images before or after acquisition (not during
acquisition). If the transducer and target did not move appreciably, then the
image is comparable to the acquired RF data.

Use the system presets to select the **Screen Capture** format for stored
images to capture the system settings displayed on the screen.

During 2D-mode, Color, or Power imaging, you can record images during
data acquisition to a videotape inserted in a connected VCR. You can later
compare video frames with RF data frames as each have a unique
timestamp.

**To print or store an image (before or after acquiring RF data):**

� Press the **PRINT/STORE** key on the control panel that is assigned to the
required function.

**To record images to videotape:**

� Press the **VCR** key on the control panel.

**System Reference**

VCR
Ch 5

**Print/Store**

Print/Store.

Print/Store.

VCR.


---

Axius Direct Ultrasound Research Interface User Manual

15

# Recording, Creating, and Playing
# Scripts

You can record Macro scripts and MacroFirst scripts; you can also create
MacroList scripts (script lists). You can play these scripts. When you play a
script, the system performs the same actions that it performed during
recording of that script.

**Note:** Before playing a script, you must select the specified transducer and exam type.

**Note:** The exam type and transducer used for recording must match those used during
playback. If the exam type or the transducer does not match at playback, then the system
generates an error and you may need to exit and re-activate Axius Direct ("Research
Mode") to continue using scripts.

**Type of**
**Script**
**File Name**
**Extension**
**Description**

Macro
.MCR
During recording, first stores the exam type and
selected transducer, then stores the exact
sequence of events as you change system
settings using the Parameter menus and the
control panel.

During playing, recreates the sequence of events.

MacroFirst
.MCF
During recording, first stores the exam type and
selected transducer, then resets to the default
settings for the exam type and transducer as a
repeatable baseline, and then stores the exact
sequence of events as you change system
settings using the Parameter menus and the
control panel.

During playing, activates the stored exam type and
default settings and then recreates the sequence
of events.

MacroList
.MCL
This script type is not recorded. You can create
this script type using a text editor to specify the
order in which to play multiple script files
(MacroFirst scripts and Macro scripts).

During playing, executes (plays) the named script
files in the specified order.

脚本是自动化获取 RF raw signal 的工具


---

Axius Direct Ultrasound Research Interface User Manual

16

## Recording Scripts

You can record Macro scripts and MacroFirst scripts (.MCR and .MCF script
files, respectively).

The system stores scripts to file on the system's hard disk.

**Note:** Siemens recommends that you record separate scripts for data acquisition and for
post-processing. To facilitate management of your scripts, record/create several short
scripts rather than a few long scripts. Several short scripts facilitates "script mixing" and
increases opportunities for interruption of script playing (at completion of a Macro or
MacroFirst script).

**Note:** Do not edit Macro or MacroFirst script files. Edited Macro or MacroFirst script files
cannot be played.

**Note:** The recorded acquisition size may not match the selected **Size** setting. Refer to the
file header in the script file for the exact acquisition size.

**To record a script:**

**Note:** Keep a record of the transducer and the exam type. This information is required to
play the script.

1. Select **Record** on the **Axius Direct** group box.

**Note:** Select **Record** only once. System response is delayed the first time you make
this selection after the system is powered on.

The system displays the **Record Script** dialog box.

2. Use the keyboard to enter a file name into the text box and then select
the script file type (Macro or MacroFirst ).

**Note:** File names cannot contain spaces or the following characters: \ / : * ? " < > |

3. Select **OK** to confirm the operation.

**Note:** If you enter a file name already used, then the system prompts you to either
cancel the operation or overwrite the existing file.

4. Change parameters as required for the script file.

**Note:** Do not store images to the system's hard disk during the recording of a script.
Subsequent playing of a script that generates this action may cause the system to
stop functioning.

5. To stop recording the script, select **Stop** on the **Axius Direct** group
box.

The system stores the script file to the system's hard disk.

**Record** icon.

**Stop** icon.


---

Axius Direct Ultrasound Research Interface User Manual

17

## Creating Script Lists

You can create MacroList scripts (.MCL script files) to specify script files for
play. Each MacroList script must start with a MacroFirst (.MCF) script file. A
MacroList script uses commands to play specified script files and to pause
or stop its execution.

**Command**
**Description**

play script_file_name
Plays the specified script file. (where script_file_name
is the name of the script file, including the extension)

pause n
Pauses execution of the script list for the specified
number of seconds. ( n is an integer representing the
number of seconds; possible settings are 0 to
65535)

break
Stops execution of the script list.

loop n

{

...

}

Executes the commands within the curly brackets
for the specified number of times. ( n is an integer
representing the number of times; possible settings
are 0 to 65535)

You can enter comments into a MacroList script file. Comments are indi-
cated with the "#" sign and a space. The system ignores comments, blank
spaces, and blank lines when playing script lists.

**To create a script list:**

**Note:** To ensure that the system performance is repeatable, use a MacroFirst script at
the beginning of the script list.

1. Create a new text file using the required commands and placing each
command on its own line.

2. To include the user name or other background information in the script
file, enter a comment on a new line by pressing the "#" key on the
keyboard, pressing the space bar, and then typing the background
information. For example:

# user name = jsmith

3. Save the text file and then change the file name extension to .MCL
(MacroList designation). For example, change "LIST.TXT" to "LIST.MCL."

4. To make this script list file available for playing, transfer the file from a
connected workstation to the ultrasound system's hard disk.

**Axius Direct**

Workstation

Transfers
23


---

Axius Direct Ultrasound Research Interface User Manual

18

## Playing Scripts and Script Lists

You can play scripts to set up the system with specific imaging parameters
for data acquisition. When you play a script, the system dithers all selections
except the **Stop** icon. Selections become available when the script stops
playing.

Ensure that the script does not generate the action of storing an image to
the system's hard disk. Playing a script that generates this action may cause
the system to stop functioning.

**Note:** When you play a script that generates the action of double-clicking the
**PRIORITY TOOL** key on the control panel, the system does not update the graphical
elements on the screen to indicate toggling of menus, although the recorded sequence of
events continues to occur.

When you play a MacroList script to acquire a large quantity of frames, the
system may require more time to update the graphical elements on the
screen after data acquisition is complete.

**Note:** Selections and control panel inputs completed while the script is playing are
activated by the system after the script play is complete. For example, if you play a script
and then select **Dyn Focus** on the Research Parameter menu for 2D-mode, the system
does not respond until the script play is complete.

**To play a script:**

**Note:** Before playing a script list file to obtain data, complete a successful trial run (test)
of the script list file on the ultrasound system. (The trial run is successful when system
function is not interrupted.) If the system stops functioning during the trial run, then
restart the system and review the script list file for mistyped commands or other
programming errors.

**Note:** Before playing a script, you must select the specified transducer and exam type.

1. Select **Play** on the **Axius Direct** group box.

The system displays the **Play Script** dialog box.

2. Select a type of script (Macro, MacroFirst, or MacroList).

The system updates the drop-down list to display the script files of the
selected type.

3. Select the required script from the drop-down list and then select **OK** .

**Note:** Do not use controls or keys on the control panel while the system is playing
the script.

The system plays the selected script, recreating the recorded sequence
of events. If the selected script type is MacroFirst or MacroList, then
the system also selects the specified exam type.

4. To stop playing a MacroList script, select **Stop** on the **Axius Direct**
group box.

The system completes the current Macro or MacroFirst script and then
stops playing the MacroList script.

**Axius Direct**

Managing Data

Files and Scripts
19

**Play** icon.

**Stop** icon.


---

Axius Direct Ultrasound Research Interface User Manual

19

# Managing Data Files and Scripts

You can display all data files or script files stored on the hard disk of the
ultrasound system. You can display script files stored on the inserted
compact disk (CD). You can also transfer, rename, or remove files.

## File Names for Data Files

Data files are 16-bit binary. The data file format is based on the AVI file
format. This standardized file format and the standard file elements facilitate
file-sharing.

**Note:** Data files are not compatible with DICOM or with DICOM workstations such as
KinetDx workstations.

The file name indicates the specified prefix (if any), samples per vector,
vectors per frame, frames per acquisition, date, and time. Each element of
the file name is separated by an underscore (_); for example,
uri_SpV2544_VpF312_FpA5_20030129111230.rfd

**File Name**
**Element**
**Example**
**Explanation of Example**

Prefix
uri
The specified prefix at the time of acquisition was "uri".

Samples per
vector
SpV2544
The number of samples per vector was 2544.

Vectors per
frame
VpF312
The number of vectors per frame was 312.

**Note:** For trace data (Doppler or M-mode data), this element is defined
by convention: "1" for Doppler and "2" for M-mode.

Frames per
acquisition
FpA5
The number of frames in this acquisition was 5.

**Note:** For trace data (Doppler or M-mode data), this element is defined
by convention as the number of vectors acquired.

Date and time
20030129111230
The acquisition occurred on January 29, 2003, at 11:12:30 AM.

**Note:** The format of this element is YYYYMMDDhhmmss, where YYYY
is the year, MM is the month, DD is the day, hh is the hour (following the
24-hour clock convention), mm is the minute, and ss is the second.

**Axius Direct**

Specifying the Note

and Prefix for a
Data File
11


---

Axius Direct Ultrasound Research Interface User Manual

20

## File Names for Script Files

Script files are ASCII format. Script files are assigned the name specified at
the time of recording. The extension of the file name indicates the type of
script: .MCR is Macro, .MCF is MacroFirst, and .MCL is MacroList.

## Accessing the Axius Direct File Transfer
## Screen

Use the system presets to access the **Axius Direct** File Transfer Screen
from the ultrasound system.

**To access the Axius Direct File Transfer Screen:**

**Note:** You must have service access level 2 passwords to access the **Axius Direct** File
Transfer Screen.

1. To display the **Authentication** screen for password entry on the
ultrasound system, press the **Presets** key located on the keyboard,
select **Service** on the left of the **Presets** screen, and then select
**Local** **Service** .

2. To display the **Authentication** screen for password entry on a con-
nected workstation, open a web browser window and then use the
keyboard to enter the following address:

**http://####/SERVICE**
(where **####** is the computer name of the ultrasound system; the
number of characters may vary)

**Note:** The workstation must be connected over the network (or LAN) to the
ultrasound system containing the data files and/or script files. The ultrasound system
must be powered on, but the imaging software does not need to be operating.

**Note:** You can locate the computer name of the ultrasound system using the system
presets. From the **Service** menu, log on with no passwords, select **Configuration** ,
ensure that the **Attached to Network** check box is selected, select **Next** , select
**TCP/IP LAN** (under **Local Host** ), and then view the computer name listed in the
**Computer name** text box at the top of the screen.

3. Use the keyboard to enter service access level 2 passwords in the
**Please enter password** fields and then select **OK** .

4. Select the **Axius Direct** button on the Service **Home** menu screen.

The system displays the **Axius Direct** File Transfer Screen.

If any data files on the system's hard disk are older than one week, then
the system lists these older files and displays a message box
requesting confirmation to delete the older files.

Service


---

Axius Direct Ultrasound Research Interface User Manual

21

5. If the deletion message box is displayed, then select the required
button to perform or cancel deletion.

The system displays the **Axius Direct** File Transfer Screen.

If you canceled deletion, then the list of older data files remains.

6. To exit the **Axius Direct** File Transfer Screen and display the Service
**Home** menu screen again, select the **Home** button on the upper left of
the screen.

7. To exit the **Axius Direct** File Transfer Screen (or the Service **Home**
menu screen) and close the web browser window, select the **X** button
on the upper right of the screen.

## Displaying and Sorting Files

You can display script files or data files stored on the hard disk of the
ultrasound system. You can also display script files stored on the inserted
compact disk (CD).

You can also sort files in ascending or descending order by file name,
date/time, or size. The system indicates the current sorting criteria by
setting the related heading (such as **File Name** ) in boldface type.

**To display…**
**Select this button on the upper right of the**
**Axius Direct** **File Transfer Screen:**

Script files stored on the
hard disk
**Scripts**

Data files stored on the
hard disk
**Data**

Files stored on CD
**Copy CDR**

**To sort files:**

**Note:** If the system prompted you to delete files when you accessed the **Axius Direct**
File Transfer Screen and you canceled the operation, then the system displays a list of
older files until you activate display of another list (such as all script files). This list cannot
be sorted.

1. Access the **Axius Direct** File Transfer Screen.

2. Click the heading that corresponds to the required sorting criteria.

The system sorts the files in ascending order according to the selected
heading.

3. To sort in descending order, click the heading again.


---

Axius Direct Ultrasound Research Interface User Manual

22

## Transferring Files

**Note:** Data files cannot be transferred to the ultrasound system's hard disk.

You can transfer (copy) data files and script files. Transfer options depend
on the device used to access the **Axius Direct** File Transfer Screen.

When you access the **Axius Direct** File Transfer Screen from the ultrasound
system, you can transfer files between the ultrasound system's hard disk
and an inserted compact disk (CD).

When you access the **Axius Direct** File Transfer Screen from a connected
workstation, you can transfer files between the ultrasound system's hard
disk and the connected workstation.

### Compact Disk Transfers

You can transfer files to and from an inserted compact disk (CD) when you
access the **Axius Direct** File Transfer Screen from the ultrasound system.

**To transfer files from the ultrasound system to an inserted CD:**

1. Access the **Axius Direct** File Transfer Screen from the ultrasound
system and then select either **Data** or **Scripts** .

2. Select the check box to the left of each required file.

The system indicates the size of the selected files.

3. Select **Write CDR** on the lower right of the screen.

The system prompts you to enter a directory name.

4. To transfer the file(s) to a directory on the CD (new or pre-existing), use
the keyboard to enter the name of the directory in the text box
displayed at the top of the screen.

**Note:** If you do not enter a directory name, then the system transfers the file(s) to
the root directory on the CD.

5. Select **Start** at the top of the screen.

The system indicates the status of the transfer operation.

**Note:** To interrupt (discontinue) the transfer operation, select **STOP** at the top of the
screen.


---

Axius Direct Ultrasound Research Interface User Manual

23

**To transfer files from an inserted CD to the ultrasound system:**

**Note:** Data files cannot be transferred to the ultrasound system's hard disk.

1. Access the **Axius Direct** File Transfer Screen from the ultrasound
system.

2. Select **Copy CDR** on the upper right of the screen.

The system displays the files stored on the inserted CD.

3. Select the check box to the left of each required file.

4. If files with identical names are stored on the system's hard drive, then
select the **Overwrite existing files?** check box displayed below the
files to replace them with the files being transferred from the CD.

5. Select the **Start** button.

The system indicates the status of the transfer operation.

### Workstation Transfers

You can transfer files to and from a connected workstation when you
access the **Axius Direct** File Transfer Screen from the workstation.

You can transfer one file at a time to or from a connected workstation.

**Note:** The workstation must be connected over the network (or LAN) to the ultrasound
system containing the data files and/or script files. The ultrasound system must be
powered on, but the imaging software does not need to be operating.

**Note:** To transfer multiple files to a workstation, transfer the files from the ultrasound
system to a CD and then copy the files from the CD to the workstation.

**To transfer a file from the ultrasound system to a connected**
**workstation ("Download"):**

1. Access the **Axius Direct** File Transfer Screen from the connected
workstation and then select either **Data** or **Scripts** .

2. Select the check box to the left of the required file.

The system indicates the size of the selected file.

3. Select **Download** on the lower right of the screen.

The system displays instructions and the selected file.

4. Follow the displayed instructions, ensuring that the extension is
included in the downloaded file and that the file type selected for the
data file or script file allows the data or script format. Do not select the
text file type.

**Axius Direct**

Compact Disk

Transfers
22


---

Axius Direct Ultrasound Research Interface User Manual

24

**To transfer a file from a connected workstation to the ultrasound**
**system ("Upload"):**

**Note:** Data files cannot be transferred to the ultrasound system's hard disk.

1. Access the **Axius Direct** File Transfer Screen from the connected
workstation.

2. Select **Upload** on the lower right of the screen.

The system prompts you to enter a path to the file.

3. Either use the keyboard to enter a path or select **Browse** to search for
the file.

4. If files with identical names are stored on the system's hard drive, then
select the **Overwrite existing files?** check box displayed below the
files to replace them with the files being transferred from the CD.

5. Select the **Upload** button displayed below the path.

The system indicates the status of the transfer operation.


---

Axius Direct Ultrasound Research Interface User Manual

25

## Renaming and Removing Files

**Note:** To maintain disk space for acquisition and storing of images, clips, and RF data
files, Siemens recommends routine deletion of older RF data files from the ultrasound
system's hard disk.

You can rename and remove files stored on the hard disk of the ultrasound
system.

The system displays the size of the selected files at the bottom of the
screen.

System messages may be displayed on the lower left of the screen. For
example, if you select more than one file and then select **Rename** , then the
system displays a message indicating that too many files were selected for
that function.

**To rename a file:**

**Note:** File names cannot include spaces.

1. Access the **Axius Direct** File Transfer Screen and display data files or
scripts.

2. Select the check box to the left of the required file.

3. Select **Rename** on the lower right of the **Axius Direct** File Transfer
Screen.

The system prompts you to enter the new file name.

4. Use the keyboard to enter the new file name in the text box displayed
at the top of the screen, including the correct extension, such as ".MCF."

**Note:** If you do not include the correct extension, then the system does not recog-
nize or display the renamed file.

5. Select the **Start** button.

**To remove files:**

1. Access the **Axius Direct** File Transfer Screen and display data files or
scripts.

2. Select the check box to the left of each required file.

3. Select **Delete** on the lower right of the **Axius Direct** File Transfer
Screen and then confirm the operation.


---

Axius Direct Ultrasound Research Interface User Manual

26

# Reading Data Files and Converting
# Data into Images

Data files are compilations of values. You can "read" the data files using a file
reader. A file reader labels the values in a data file so you can locate infor-
mation concerning the acquisition, such as the receive aperture size, and
reconstruct the data into an image.

You can use pre-made file readers or create your own file reader using the
header descriptions. For information on using a pre-made file reader, refer
to the manufacturer's instructions.

**Note:** At the time of publication, the University of California at Davis maintained a website
at the following address that provided instructions and explanations for Axius Direct and
for the Matlab file reader: http://www.bme.ucdavis.edu/URI/

**Note:** You may need to manually locate the frame boundaries in data files stored during
Cadence™ Contrast Agent Imaging as these data files use an organization scheme
different from that of other data files.

## Binary Layout of RF Data Files

The format of radio frequency (RF) data files is an extension of the Audio
Video Interleaved (AVI) file format for use with ultrasound streaming data
types. This format determines the organization of content within the
mandatory and custom headers.

Each RF data file has the following binary layout, which contains stream
headers, frame lists, and header chunks. Frame lists contain frames.

Tag
RIFF Data

Tag
Main Header List
Tag
Index Chunk
Chunk
Id **RIFF**
RIFF
Data
Size

Form
Type
**AVI**
Form
Type
**LIST**

LIST
Chunk
Size

List
Type
**hdrl**

AviMain
Header
avih

SffMain
Header
sffm

Custom
File Header
cfh0

Stream
Headers
for all
Streams 2

Frames for
all Streams 1
Chunk
Id **idx1**
idx1
Chunk
Size

Avi Standard
Index entries
for Stream 3

### Stream Headers

Tag
Streams

Stream Headers
Chunk
Id **LIST**


LIST
Chunk
Size

List
Type
**strl**

Stream
Header
strh

Stream
Format
strf

Common
Stream Info
stri

csh0

rfsi

rfam

rfgi

rfbm

rfmm

rfdo

rfco

rfbd

RFS0

RFS1

RFS2

RFS3

RFS4

RFS5

RFS6

RFS7


1 Refer to the "Frame List" section
2 Refer to the "Stream Headers" section
3 Refer to the "Index Chunk" section

**Axius Direct**

Complete Contents

of Headers
[header
descriptions]
32


---

Axius Direct Ultrasound Research Interface User Manual

27

### Frame List

Tag
Frames

Chunk
Id
**LIST**

LIST
Chunk
Size

List
Type
**movi**

Frame 0 4
…
…
Frame N

### Index Chunk

Offset describes the frame position (in bytes) relative to a unique position in
the file. This unique position is the byte location of the character "m" in the
four-character code "movi" in the file. Size describes the frame size in bytes.

Index Frame 0
……
……
Index Frame N

**00db** Flags Offset Size
……
……
**00db** Flags
Offset Size

### Frame

Custom
Frame
Headers

Tag
Chunk

frh0
Chunk
Id
Chunk
Size
Frame
Data

## Brief Contents of Headers

Custom headers contain the following types of information.

**Note:** The bandwidth of the anti-aliasing filter is not listed in the headers of RF data files.

� File note and prefix, if configured

� Start and stop times for data acquisition

� Trigger and system response times for data acquisition

� Timestamp for each frame

� Script used to generate data file, if any

� Imaging settings:

**–**
Data mode of each vector, such as 2D-mode or Color

**–**
RF beam origins and orientations (relative to the transducer origin)

**–**
Digitization rate

**–**
ECG trigger setting (on or off)

**–**
DGC settings, including the static gain from the "rxbf shift" (this
value also represents gain applied to the RF data)

**–**
Transmit power percentage

**–**
Transmit waveform in image

**–**
Dimensions of displayed image, even when image is magnified


4 Refer to the "Frame" section

**Axius Direct**

Complete Contents

of Headers
32


---

Axius Direct Ultrasound Research Interface User Manual

28

# System Controls

## Universal Keys

During Axius Direct, when the Research Parameter menu is displayed, the
**UNIVERSAL 1** control is assigned to the **Min** selection. The **UNIVERSAL 2**
control is assigned to the **Span** selection.

## Research Parameter Menu

**Note:** The Research Parameter menu does not include mode-specific controls for Doppler
or M-mode.

### All Modes

**Parameter**
**Description**

**Min**
Specifies the offset from the beginning of the vector at which to begin acquiring
data.

**Span**
Specifies the range of data to acquire (starts at **Min** ).

**Size** ( **Fr** or **Sec** )
Specifies the amount of data to acquire.
� **Fr** (number of frames) is available for a live 2D-mode image.
� **Sec** (number of seconds) is available for a mixed-mode image that includes a
frozen 2D-mode image.
**Acq. Data**
Starts or stops acquisition of radio frequency data.

### 2D-Mode

Availability of the 2D-Mode parameters depends on the selected transducer
and exam type. For example, when the CH4-1 transducer is selected,
**Rx Hamm** is not available for the **Abdomen** exam type but is available for
the **OB** or **GYN** exam types.

**Note:** **Dyn Focus** and **Ap Growth** can be enabled for compatible transducers only.
Transducers are compatible when the related selection is enabled by default for the
current imaging mode.

**Parameter**
**Description**

**Dyn Focus**
Enables or disables dynamic receive focusing. When this selection is enabled, the
system also enables **Ap Growth** . The aperture is "dynamic" when both parameters
are enabled and "fixed" when both parameters are disabled.

**Rx Focus**
Specifies the receive focal depth range in units of cm.

**Note:** This selection is available only when **Dyn Focus** is disabled.

**Ap Growth**
Enables or disables receive aperture growth. When this selection is enabled, the
system also enables **Dyn Focus** . The aperture is "dynamic" when both parameters
are enabled and "fixed" when both parameters are disabled.

**Rx f/#** *
Specifies the receive f-number—the ratio of the focal depth to the size of the active
aperture. An f-number is similar to an f-stop on a photographic camera.

**Note:** This selection is available only when **Dyn Focus** and **Ap Growth** are disabled.
When **Dyn Focus** and **Ap Growth** are enabled (the aperture is "dynamic"), this selection
indicates the initial ratio of the focal depth to the size of the active aperture.

**[1] Instructions for Use**

Parameter Menu

Selections
[standard
parameters]
Ch 3

**Axius Direct**

Displaying the

Research
Parameter Menu
or the Standard
Parameter Menu
7

不同聚焦/孔径策略 也会影响raw data 可以暂时先不考虑

research mode下的参数设置


---

Axius Direct Ultrasound Research Interface User Manual

29

**Parameter**
**Description**

**Rx Pos** *
Specifies the receive aperture position.

**Rx Hamm**
Enables or disables the Hamming apodization function applied to the receive
aperture. When disabled, the system applies a rectangular apodization function to
the receive aperture.

**Note:** The apodization function is centered on the received beam position, not the
aperture. This information is important when adjusting **Rx Pos** .

* Data and header information for this parameter may not be accurate for beams whose default or displaced aperture position
touches the "edge of the array" (equivalent to the edge of the ROI when the ROI is at its maximum width). To determine the size
and position of the receive aperture, calculate the size and position of the receive aperture for each beam, disregarding beams
whose default or displaced aperture position touches the edge of the array.

### Color and Power

**Parameter**
**Description**

**Ensem**
Specifies the size of the color ensemble (packet) by setting the number of color
flow vectors.

**Interlv**
Enables or disables the interleaving of color vectors between ensembles to
maximize frame rate.

## Axius Direct Group Box

**Parameter**
**Description**
**Icon**

**Note and Prefix**
Displays the **Enter Note and Prefix** dialog box for entry of a note or
file name prefix.
**Parameter Display**
**Position**
Changes the position of the Parameter Display window by toggling
the upper position with the lower position.

**Note:** This parameter is available when the Parameter Display window is
displayed only.


**Show Parameter**
**Display / Hide**
**Parameter Display**

Displays (activates) or hides the Parameter Display window.


**RF Gain**
(RF Data Gain)
Specifies the constant value of digital gain applied to the radio
frequency data. Expressed as a multiplication factor (for example, **1** ,
**2** , or **4** ).

---

**Record**
Displays the **Record Script** dialog box for entry of a script file name
and confirmation to begin recording.
**Stop**
Stops the current script operation (recording or playing).

**Play**
Displays the **Play Script** dialog box for selection of a script.



---

Axius Direct Ultrasound Research Interface User Manual

30

## Parameter Display Window

The Parameter Display window includes a column for mode-specific para-
meters ( **2D** , **C** , **D** , and **M** ) and a column for mode-generic parameters ( **All** ).
The parameters listed in the Parameter Display window are indicators only.
Each parameter is briefly highlighted when the related value changes.

**Note:** Line density ( **Den** ) is displayed in lines per centimeter (cm) for linear format images
and in lines per degree for sector format images.

**Parameter**
**Corresponding Control**
**Location of**
**Corresponding Control**
**2D**
Transmit Power
Transmit Power
standard Parameter menu
Transmit Frequency
Transmit Frequency
standard Parameter menu
**R/S**
**R/S**
standard Parameter menu
**Dyn Foc**
**Dyn Focus**
Research Parameter menu
**Depth**
**DEPTH**
control panel
**FR** (Frame Rate)
---
---
**FOV** (Field of View Width)
---
---
**Den** (Line Density)
---
---
**C**
Transmit Power
Transmit Power
standard Parameter menu
Transmit Frequency
Transmit Frequency
standard Parameter menu
**E Size**
**Ensem**
Research Parameter menu
**Int Fact** (Interleave Factor)
---
---
**Interleave** (On/Off)
**Interlv**
Research Parameter menu
**Den** (Line Density)
---
---
**D**
Transmit Power
Transmit Power
standard Parameter menu
Transmit Frequency
Transmit Frequency
standard Parameter menu
Sample Rate
---
---
**G** (Gate Size)
**Gate**
standard Parameter menu
**Tx Cyc** (Transmit Cycles)
---
---
**M**
Transmit Power
Transmit Power
standard Parameter menu
Transmit Frequency
Transmit Frequency
standard Parameter menu
**All**
**Min**
**Min**
Research Parameter menu
**Span**
**Span**
Research Parameter menu
**Size**
**Size**
Research Parameter menu


---

Axius Direct Ultrasound Research Interface User Manual

31

## Axius Direct File Transfer Screen

The **Axius Direct** File Transfer Screen can be accessed from the ultrasound
system or from a connected workstation.

**Note:** The selections **Copy CDR** and **Write CDR** are available on the ultrasound system
only. The selections **Upload** and **Download** are available on connected workstations
only.

**Selection**
**Description**

**Scripts**
Displays the script files stored on the system's hard disk.

**Data**
Displays the data files stored on the system's hard disk.

**Rename**
Renames the selected file with your specified file name.

**Delete**
Removes the selected file(s) from the system's hard disk.

**Home**
Exits the **Axius Direct** File Transfer Screen and displays the **Home** menu
screen.

**Copy CDR**
Displays the script files stored on the inserted compact disk (CD).

**Write CDR**
Copies the selected file(s) on the system's hard disk to the inserted compact
disk (CD).

**Upload**
Prompts you for the path and file name of a script file on the connected
workstation to be transferred to the ultrasound system. Another **Upload**
selection is displayed below the path and file name to initiate the transfer
process.

**Download**
Copies the selected file(s) on the system's hard disk to the connected
workstation.



---

Axius Direct Ultrasound Research Interface User Manual

32

# Complete Contents of Headers

## Description of Data Types

**Data Type**
**Size**
**(bytes)**
**Description**

bool
1
Boolean value, 0 = off, 1 = on

char
1
ASCII character

wchar
2
Two-byte character

float
4
Floating point type

uint16
2
16-bit unsigned integer

uint32
4
32-bit unsigned integer

int16
2
16-bit signed integer

int32
4
32-bit signed integer

FOURCC
4
A string of 4 ASCII characters

SYSTEMTIME
16
A structure containing the fields in the following order. This
structure takes the value zero at boot time.
� uint16 - Year
� uint16 - Month ( 1 .. 12 )
� uint16 - Day of Week ( 0-Sunday, 1-Monday,..,
6-Saturday)
� uint16 - Day ( 1.. 31 )
� uint16 - Hour ( 0 .. 23 )
� uint16 - Minute ( 0 .. 59 )
� uint16 - Second ( 0 .. 59 )
� uint16 - Millisecond ( 0 .. 999 )

## SFF Mandatory Headers

### AVI Main (File) Header

**Field Name**
**Type**
**Size**
**(bytes)**
**Description**

TagName
FOURCC
4
Tag name for RIFF Chunk. Value is: avih

DataSize
uint32
4
Total size of the data fields in bytes.

dwMicroSecPerFrame
uint32
4
Reserved for future use.

dwMaxBytesPerSec
uint32
4
Reserved for future use.

dwReserved1
uint32
4
Reserved by AVI format.

dwFlags
uint32
4
All Axius Direct files will use an index chunk to locate
data frames within streams.

dwTotalFrames
uint32
4
Total number of frames in the data file.

dwInitialFrames
uint32
4
Reserved for future use.

dwStreams
uint32
4
Total number of streams in the file. Currently fixed
at 1.

dwSuggestedBufferSize
uint32
4
Reserved for future use.

dwWidth
uint32
4
Reserved for future use.

dwHeight
uint32
4
Reserved for future use.


---

Axius Direct Ultrasound Research Interface User Manual

33

**Field Name**
**Type**
**Size**
**(bytes)**
**Description**

dwReserved2
uint32
4
Reserved for future use by AVI format.

dwReserved3
uint32
4
Reserved for future use by AVI format.

dwReserved4
uint32
4
Reserved for future use by AVI format.

dwReserved5
uint32
4
Reserved for future use by AVI format.

### SFF Main (File) Header

**Field Name**
**Type**
**Size**
**(bytes)**
**Description**

TagName
FOURCC
4
Tag name for SFF main header chunk. Value is: sffm

DataSize
uint32
4
Total size of the data fields in bytes.

SffVersion
uint32
4
SFF version number.

PlatformName
int32
4
Enum of platform names. 1 = Antares.

PlatformVersion
int32
4
Reserved for future use.

OperatingSystem
int32
4
Enum of operating systems. 1 = Windows.

OperatingSystemVersion
int32
4
Reserved for future use.

Cpu
int32
4
Enum of central processing unit (CPU) names.
1 = Intel.

### AVI Stream Header (STRH)

**Field Name**
**Type**
**Size**
**(bytes)**
**Description**

TagName
FOURCC
4
Tag name for AVI Stream Header. Value is: strh

DataSize
uint32
4
Total size of the data fields in bytes.

fccType
FOURCC
4
Four character code indicating stream type.

fccHandler
FOURCC
4
Reserved for future use.

dwFlags
uint32
4
Reserved for future use.

dwPriority
uint32
4
Reserved for future use.

dwInitialFrames
uint32
4
Reserved for future use.

dwScale
uint32
4
Reserved for future use.

dwRate
uint32
4
Reserved for future use.

dwStart
uint32
4
Reserved for future use.

dwLength
uint32
4
Reserved for future use.

dwSuggestedBufferSize
uint32
4
Reserved for future use.

dwQuality
uint32
4
Reserved for future use.

dwSampleSize
uint32
4
Reserved for future use.

rcFrame
RECT
16
Reserved for future use.


---

Axius Direct Ultrasound Research Interface User Manual

34

### Stream Format (STRF) for RF Data

**Field Name**
**Type**
**Size**
**(bytes)**
**Description**

TagName
FOURCC
4
Tag name for Stream Format. Value is: strf

DataSize
uint32
4
Total size of the data fields in bytes.

HeaderVersion
uint32
4
Version number for this header.

samplingRate
float
4
Data sampling rate in Hz.

bitCountPerSample
uint32
4
Number of bits in a single data sample.

sampleMask
uint32
4
Reserved for future use.

vectorHeaderLengthBytes
uint32
4
Length of each vector header in units (Bytes).

compression
int32
4
Reserved for future use.

### Common Stream Info

**Field Name**
**Type**
**Size**
**(bytes)**
**Description**

TagName
FOURCC
4
Tag name for Common Stream Info header. Value is:
stri

DataSize
uint32
4
Total size of the data fields in bytes.

StartStreamTimestampMSec
SYSTEM
TIME
structure

16
Start timestamp of stream capture.

EndStreamTimestampMSec
SYSTEM
TIME
structure

16
End timestamp of stream capture.

StreamType
int32
4
Enumeration of stream types. 6 = RF data.

### Frame Header

**Field Name**
**Type**
**Size**
**(bytes)**
**Description**

TagName
FOURCC
4
Tag name for frame header. Value is: frh0

DataSize
uint32
4
Total size of the data fields in bytes.

HeaderVersion
uint32
4
Version number for this header.

Frame timestamp
uint32
4
Time at which frame was acquired in milliseconds.

IsTriggeredFrame
bool
1
Reserved for future use.

Reserved
uint32
4
Reserved for future use.

Reserved
bool
1
Reserved for future use.

RF Data
int16
2*N
N = NumberOfSamplesPerFrame. RF data for this
frame.

### Index Chunk (IDX1)

**Field Name**
**Type**
**Size**
**(bytes)**
**Description**

TagName
FOURCC
4
Tag name for index chunk. Value is: idx1

DataSize
uint32
4
Index Chunk size in bytes.

ckid
FOURCC
4
Identifies the Stream containing the frame. All frames
are stored in one stream with Chunk ID = 00db.

dwFlags
uint32
4
Reserved for future use.

dwChunkOffset
uint32
4
Offset in bytes from the four character code ‘movi’ to
the indexed frame.

dwChunkLength
uint32
4
Length of the indexed frame in bytes.


---

Axius Direct Ultrasound Research Interface User Manual

35

## Custom Headers

### Custom File Headers

### Custom File Header 0

**Field Name**
**Type**
**Size**
**(bytes)**
**Description**

TagName
FOURCC
4
Tag name for Custom File Header chunk. Value is:
cfh0

DataSize
uint32
4
Total size of the data fields in bytes.

HeaderVersion
uint32
4
Version number for this header.

SequencingMode
uint32
4
Indicates system mode during data acquisition:

0 = B

1 = BC

2 = BD

3 = BCD

4 = BM

5 = Reserved for future use

6 = D

7 = M

UserName
char
16
User name logged in at the time of data acquisition.

VersionURI
uint32
4
Version number for Axius Direct system.

VersionURIFileFormat
uint32
4
Version of the Axius Direct File Format (determines
the content of headers).

VersionRtcFirmware
uint32
4
Version of ultrasound system RTC firmware.

VersionSipFirmware
uint32
4
Version of ultrasound system SIP firmware.

VersionPciFirmware
uint32
4
Version of ultrasound system PCI firmware.

Reserved
bool
4
Reserved for future use.


---

Axius Direct Ultrasound Research Interface User Manual

36

### Custom Stream Headers

### Custom Stream Header 0

Timestamp fields use a counter with a millisecond resolution.

**Field Name**
**Type**
**Size**
**(bytes)**
**Description**

TagName
FOURCC
4
Tag name for Custom Stream Header. Value is: csh0

DataSize
uint32
4
Total size of the data fields in bytes.

HeaderVersion
uint32
4
Version number for this header.

FrameClockAtStartStream
uint32
4
The millisecond clock value at the time that stream
begins capture. This value can be compared with
StartStreamTimestampMSec (in the stri header),
which is the absolute time representing the same
event. Use these fields to correlate all millisecond
clocks, such as the Frame timestamp in the frh0
header (which are relative to boot-time) to the
absolute system time.

RequestForDataTimestamp
uint32
4
The time at which **Acq. Data** was selected.

NumCustomStreamHeaders
uint32
4
Total number of custom stream headers contained in
the file.

NumCustomFrameHeaders
uint32
4
Total number of custom frame headers contained in
the file.

NumFramesInStream
uint32
4
Total number of data frames in this stream.

NumVectorsPerStreamFrame
uint32
4
Total number of vectors in each data frame in this
stream.

### Script Information Stream Header

**Field Name**
**Type**
**Size**
**(bytes)**
**Description**

TagName
FOURCC
4
Tag name for Script Information Header. Value is: rfsi

DataSize
uint32
4
Total size of the data fields in bytes.

HeaderVersion
uint32
4
Version number for this header.

Notes
wchar
2*N
Notes/Comments as recorded in Axius Direct by
user.

N = 512 characters. Each character is of the type
"wchar" (a double-byte character).

Script
wchar
2*M
File name of script used to record this file.

M = 128 characters. Each character is of the type
"wchar" (a double-byte character).


---

Axius Direct Ultrasound Research Interface User Manual

37

### Acquisition Method

**Field Name**
**Type**
**Size**
**(bytes)**
**Description**

TagName
FOURCC
4
Tag name for Acquisition Method header. Value is:
rfam

DataSize
uint32
4
Total size of the data fields in bytes.

HeaderVersion
uint32
4
Version number for this header.

ExamIndex
int
4
Integer index indicating the exam preset selected
during the data collection.

ProbeName
wchar
16
Name of transducer in 8 wchar (wide
character)string.

ProbeRadiusCm
float
4
Physical transducer radius.

IsTrigger1On
bool
1
Indicates whether the first ECG trigger has been
activated by the user.

IsTrigger2On
bool
1
Indicates whether the second ECG trigger has been
activated by the user.

Trigger1DelaySec
REAL
4
Physio module trigger delay value in ms.

Trigger2DelaySec
float
4
Physio module trigger delay value in ms.

Trigger1WaveCount
int
4
Number of R-waves to skip (minus 1) before starting
the trigger timer.

Trigger2WaveCount
int
4
Number of R-waves to skip (minus 1) before starting
the trigger timer.

Reserved
bool
1
Reserved for future use.

Reserved
bool
1
Reserved for future use.

Reserved
float
4
Reserved for future use.

Reserved
float
4
Reserved for future use.

Reserved
uint32
4
Reserved for future use.

Reserved
float
4
Reserved for future use.


---

Axius Direct Ultrasound Research Interface User Manual

38

### RF General Information

**Field Name**
**Type**
**Size**
**(bytes)**
**Description**

TagName
FOURCC
4
Tag name for RF General Information header. Value
is: rfgi

DataSize
uint32
4
Total size of the data fields in bytes.

HeaderVersion
uint32
4
Version number for this header.

RfAcqGain
std::int
4
Indicates setting of the **Rf Gain** parameter in the
**Axius Direct** group box:

RfAcqGain = 0 ==> **Rf Gain** = 1

RfAcqGain = 1 ==> **Rf Gain** = 4

RfAcqGain = 2 ==> **Rf Gain** = 2

MinDataVectorRange
(RfAxialMin)
uint32
4
The index of the first sample saved out of each
received RF vector. The index 0 corresponds with
the physical crystal surface.

NumFramesAcquired
uint32
4
The number of frames acquired in this stream.

RfAxialMinCm
float
4
The setting for the Rf Min (range to first acquired
data point) during acquisition.

RfAxialSpanCm
float
4
The setting for the Rf Span (range of acquired data
points) during acquisition.

IsBModeInfoFrameDep
bool
1
Indication of frame-by-frame change in "rfbm".

IsMModeInfoFrameDep
bool
1
Indication of frame-by-frame change in "rfmm".

IsColorInfoFrameDep
bool
1
Indication of frame-by-frame change in "rfco”.

IsDopplerInfoFrameDep
bool
1
Indication of frame-by-frame change in "rfdo".

IsSetDepInfoFrameDep
bool
1
Indication of frame-by-frame change in "rfs0 – rfs8".

IsBeamDepInfoFrameDep
bool
1
Indication of frame-by-frame change in "rfbd".

### 2D-Mode Information

**Field Name**
**Type**
**Size**
**(bytes)**
**Description**

TagName
FOURCC
4
Tag name for 2D-Mode Information Header. Value is:
rfbm

DataSize
uint32
4
Total size of the data fields in bytes.

HeaderVersion
uint32
4
Version number for this header.

NumFocalZones
int
4
Number of focal zones.

AcousticFrameRateHz
float
4
2D-mode frame rate.

NumParallelAcquisitions
int32
4
Number of parallel receive acquisitions.

FovShape
int32
4
Enumeration of ROI shapes.

0 = parallelogram

1 = phased sector

2 = trapezoid

3 = curved sector

ApexLatereralCm
float
4
Lateral location of transducer apex (in cm), relative to
transducer origin.


---

Axius Direct Ultrasound Research Interface User Manual

39

**Field Name**
**Type**
**Size**
**(bytes)**
**Description**

ApexVerticalCm
float
4
Vertical location of transducer apex (in cm).

DisplayedLateralMin
float
4
Left-most border of the ROI, in centimeters (cm) or
degrees (depending on the transducer ).

For linear transducers, indicates lateral coordinate of
left most edge, in cm, from the the transducer origin.

For phased array and curved transducers, indicates
the lateral coordinate of the left-most edge in
degrees from center of transducer FOV.

DisplayedLateralSpan
float
4
Span of the ROI, in centimeters (cm) or degrees
(depending on the transducer).

For linear transducers, indicates lateral span of the
ROI of left most edge, in cm, from the the
DisplayedLateralMin.

For phased array and curved transducers, indicates
lateral span of the ROI in degrees.

DisplayedAxialMinCm
float
4
The axial range of the ROI border from the
transducer origin in cm.

DisplayedAxialSpanCm
float
4
The axial span of the ROI in cm.

SteeringAngleRad
float
4
Parallelogram steering angle.

LineDensity
float
4
Density of image lines in lines per cm or lines per
degree, depending on FOV shape.

For FOV shape = 0 or 2, it is lines per cm.

For FOV shape = 1 or 3, it is lines per degree.

For more information about the FOV shapes, refer to
the FovShape field description in this table.

Submode Index
int32
4
Indication that Ensemble™ Tissue Harmonic Imaging
(THI) or Cadence™ Contrast Agent Imaging (CCAI) is
active:

0 (none active)

1 (THI)

2 (CCAI)

RxAperCenterOffsetElements
float
4
Offset of the center of the receive aperture from the
receive beam in units of elements.


---

Axius Direct Ultrasound Research Interface User Manual

40

### M-Mode Information

**Field Name**
**Type**
**Size**
**(bytes)**
**Description**

TagName
FOURCC
4
Tag name for M-Mode Information header. Value is:
rfmm

DataSize
uint32
4
Total size of the data fields in bytes.

HeaderVersion
uint32
4
Version number for this header.

FovShape
int32
4
Enumeration of ROI shapes (linear, sector).

0 = parallelogram

1 = phased sector

2 = trapezoid

3 = curved sector

**Note:** For M-mode or Doppler, this value determines
the basis of the ROI coordinate system.

DisplayedAxialMinCm
float
4
M-mode ROI dimension (in cm) representing the
range of the nearest point in the M-mode "gate"; the
origin of this range varies based on the M-mode ROI
shape.

DisplayedAxialSpanCm
float
4
Length of the M-mode "gate" in cm.

ApexLateralCm
float
4
Lateral location in cm of the M-mode Virtual Apex
relative to transducer origin.

ApexVerticalCm
float
4
Vertical (axial) location in cm of the M-mode virtual
Apex relative to transducer origin.

RoiLateralMin
float
4
M-mode ROI dimension representing the lateral
position of the intersection ROI line with the
transducer face, or the angle that the ROI traces
makes with the ApexVertical line.

SteeringAngleRad
float
4
Parallelogram steering angle in radians.


---

Axius Direct Ultrasound Research Interface User Manual

41

### Doppler Information

**Field Name**
**Type**
**Size**
**(bytes)**
**Description**

TagName
FOURCC
4
Tag name for Doppler Information header. Value is:
rfdo

DataSize
uint32
4
Total size of the data fields in bytes.

HeaderVersion
uint32
4
Version number for this header.

FovShape
int32
4
Enumeration of ROI shapes (linear, sector).

0 = parallelogram

1 = phased sector

2 = trapezoid

3 = curved sector

**Note:** For M-mode or Doppler, this value determines
the basis of the ROI coordinate system.

GateStartCm
float
4
Doppler ROI dimension (in cm) representing the
range of the nearest point in the Doppler gate (this is
the GateStart position). The origin of this range varies
based on the Doppler ROI shape.

GateSizeCm
float
4
Doppler ROI dimension (in cm) representing the span
of the Gate.

ApexLateralCm
float
4
Lateral location in (cm) of the M-mode virtual apex
relative to transducer origin.

ApexVerticalCm
float
4
Vertical (axial) location in cm of the M-mode virtual
apex relative to transducer origin.

RoiLateralMin
float
4
Doppler ROI dimension (in cm or degrees depending
on ROI shape) representing the lateral position of the
intersection Doppler ROI line with the transducer
face, or the angle that the Doppler trace line makes
with the ApexVertical line.

SteeringAngleRad
float
4
Parallelogram steering angle.

SampleVolumeWidth
float
4
Lateral width of the Doppler ROI in units of mm.

DopplerType
int32
4
Doppler sub-mode index.

0 = Pwd

1 = Scw

2 = Hvd

3 = AuxCw


---

Axius Direct Ultrasound Research Interface User Manual

42

### Color Mode Information

**Field Name**
**Type**
**Size**
**(bytes)**
**Description**

TagName
FOURCC
4
Tag name of Color Mode Information header. Value
is: rfco

DataSize
uint32
4
Total size of the data fields in bytes.

HeaderVersion
uint32
4
Version number for this header.

AcousticFrameRateHz
float
4
Color frame rate.

NumParallelAcquisitions
int32
4
Number of parallel receive acquisitions.

FovShape
int32
4
Enumeration of ROI shapes (linear, sector).

0 = parallelogram

1 = phased sector

2 = trapezoid

3 = curved sector

ApexLateralCm
float
4
Lateral location of transducer apex (in cm). relative to
transducer origin.

ApexVerticalCm
float
4
Vertical location of transducer apex (in cm).

DisplayedLateralMin
float
4
Left-most border of the ROI, in cm or degrees
(depending on the transducer ).

For linear transducers, indicates lateral coordinate of
left most edge, in cm, from the the transducer origin.

For phased array and curved transducers, indicates
lateral coordinate of left-most edge in degrees from
center of transducer FOV.

DisplayedLateralSpan
float
4
Span of the ROI, in cm or degrees (depending on the
transducer).

For linear transducers, indicates lateral span of the
ROI of left most edge, in cm, from the the
DisplayedLateralMin.

For phased array and curved transducers, indicates
lateral span of the ROI in degrees.

DisplayedAxialMinCm
float
4
The axial range of the ROI border from the
transducer origin in cm.

DisplayedAxialSpanCm
float
4
The axial span of the ROI in cm.

SteeringAngleRad
float
4
Parallelogram steering angle.

LineDensity
float
4
Density of image lines in lines per cm or lines per
degree, depending on FOV shape.

For FOV shape = 0 or 2, it is lines per cm.

For FOV shape = 1 or 3, it is lines per degree.

For more information about the FOV shapes, refer to
the FovShape field description in this table.


---

Axius Direct Ultrasound Research Interface User Manual

43

**Field Name**
**Type**
**Size**
**(bytes)**
**Description**

InterleaveFactor
int32
4
Color vector interleave factor.

AlternateInterleaveFactor
int32
4
Color vector interleave factor of last color vector
ensemble group. This value is different from the
value for InterleaveFactor if the number of Color lines
(display lines) is not an integer multiple of the
Interleave Factor.

IsFrameInterleaveEn
bool
1
True if color vectors are interleaved with B vectors
on a frame basis. False if color vectors are
interleaved with B vectors on a vector basis.

EnsembleSize
int32
4
Ensemble size or packet size. The number of color
vectors sequenced to form one image line.

### Beam Dependent Information

**Field Name**
**Type**
**Size**
**(bytes)**
**Description**

TagName
FOURCC
4
Tag name for the Beam-Dependent Information
header. Value is: rfbd

DataSize
uint32
4
Total size of the data fields in bytes.

HeaderVersion
uint32
4
Version number for this header.

NumSamplesPerVector
uint32
4
Number of RF samples in each RF vector.

NumVectorsPerFrame
uint32
4
Number of RF data vectors per image "frame."

Mode
char
VPF
VPF = NumVectorsPerFrame
An Array of characters with a length of VPF. This is a
string of characters (constrained to the set B, C, M,
and D) with each character representing the mode of
one received axial line; in the received order of the
RF lines.

Set
uint32
VPF
VPF = NumVectorsPerFrame
An Array of one- byte integers (type Char). Each
value in the arrays is a number from 0 to 7,
representing the "Set" number of each received line
in the order received. Each mode and focal depth
has a unique set.

PositionX
float
4*VPF
VPF = NumVectorsPerFrame
The x-position (lateral position) of the beam origin at
each index. Thus the lateral position of the fifthbeam
is stored in PositionX[5].

PositionZ
float
4*VPF
VPF = NumVectorsPerFrame
The z-position (axial position) of the beam origin at
each index. Thus the axial position of the fifth beam
is stored in PositionZ[5].

Theta
float
4*VPF
VPF = NumVectorsPerFrame
The angle of the beam relative to the transducer
coordinate system. For example, the angle of the
fifth beam relative to the transducer origin is stored
in Theta[5].


---

Axius Direct Ultrasound Research Interface User Manual

44

### Set Dependent Information

Each set dependent header is identified by one of the following tag names:

� RFS0
� RFS1
� RFS2
� RFS3
� RFS4
� RFS5
� RFS6
� RFS7

For assistance in interpreting this information, refer to the "Set" field within
the beam dependent information.

**Field Name**
**Type**
**Size**
**(bytes)**
**Description**

TagName
FOURCC
4
Tag name for Set-Dependent Information header.
RFS#, where # = 0 to 7

DataSize
uint32
4
Total size of the data fields in bytes.

HeaderVersion
uint32
4
Version number for this header.

IsDynamicFocusEn
bool
1
Indicates whether dynamic receive focus is enabled
or disabled:

0 (no)

1 (yes)

Rx Fnum
float
4
F-number (f/#) of the receive aperture for this set.

RxFocusRangeCm
float
4
Focal depth of the receive aperture. Value is 0 if
Dynamic Focus is enabled.

IsAperGrowthEn
bool
1
Indicates whether Aperture Growth is enabled or
disabled:

0 (no)

1 (yes)

RxApodization
int32
4
Enumeration indicating the type of apodization
function applied to the receive aperture for this
beam.

0 = rectangular

1 = Hamming

TxFocusRangeCm
float
4
Focal depth (in cm) of the transmit aperture applied
to this set.

TxFNm
float
4
F-number (f/#) of the transmit aperture for this set.

TxFrequencyMhz
float
4
Transmit center frequency (in MHz).

NumTxCycles
float
4
Number of cycles in transmit pulse.

TxWaveformStyle
int32
4
WaveformStyle Index.

PrfHz
float
4
The PRF (in Hz) for this set.

TxApodization
int32
4
An enumeration indicating the type of apodization
function applied to the transmitter aperture for this
set.

0 = rectangular

1 = Hamming

Pulse Amplitude
float
4
Output power (transmit power) as a percentage of
maximum.

AnalogGain


float
4*512*8
A 2D array of analog gains for each segment of 32
clock cycles of the beamformed vector (static or
dynamic).


**Axius Direct**

Beam Dependent

Information
43
