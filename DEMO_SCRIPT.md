# Demo script: Bowl Outline

Video: [DEMO_VIDEO.mp4](./DEMO_VIDEO.mp4) (48 s, Real Output)

| Time | On screen | Narration |
|---|---|---|
| 0:00-0:07 | Title card | Here are some points on a bowl. How long is its outline, if the top stays open? |
| 0:07-0:16 | Architecture diagram | The solution sorts the points, finds the two walls, and then connects the lowest points between them. |
| 0:16-0:29 | A simple bowl | This bowl has two walls of ten, and two sloping sides of almost six. The answer is thirty two. The point inside is ignored, because it does not touch the bowl. |
| 0:29-0:37 | The key step | This check removes every point that bends the wrong way. Only the outer curve is left. |
| 0:37-0:47 | How to run and status | It is one short solution for one contest question. Sorting takes most of the time, so it stays fast with many points. |

<!-- detailed-video:start -->
## Detailed video

Video: [DEMO_VIDEO_DETAILED.mp4](./DEMO_VIDEO_DETAILED.mp4) (2:53, 1080p)

| Time | On screen | Narration |
|---|---|---|
| 0:00 | Ten billion steps, or under two million? | Same contest question, with a hundred thousand points. Compare every pair, or sort them first and walk through once. |
| 0:07 | How long is the edge of a bowl? | You get points in any order. Some lie on a bowl, and some lie inside. |
| 0:13 | How long is the edge of a bowl? | The task is to find the length of the outline, without the open top. |
| 0:18 | What it can do | These are the main features. Two walls and a lower curve. Ignores points inside the shape. |
| 0:24 | What it can do | Also: fast sorting based method. |
| 0:27 | Architecture | First, the points are sorted from left to right. |
| 0:31 | Architecture | Then the lower edge is built, and its length is added up. |
| 0:35 | One run, step by step | Here is one run, step by step. Read the points. Find both walls. |
| 0:40 | One run, step by step | Then: build the lower hull. Add up the lengths. |
| 0:44 | An example | Two walls, each ten high. The floor goes down to minus three in the middle. |
| 0:50 | An example | Each half of the floor is almost six long. Together, that makes thirty two. |
| 0:56 | Turning left or right? | This small formula tells if three points turn left or right. It uses only whole numbers, so there is no rounding error. |
| 1:04 | The key idea | Each new point is added at the end. |
| 1:07 | The key idea | If the edge would bend the wrong way, the last point is removed again. So the point inside disappears. |
| 1:14 | The two walls | The highest point on the left, and on the right, are the ends of the walls. |
| 1:19 | The two walls | Then the distances are added. Only the final number is rounded. |
| 1:24 | Does the order matter? | I mixed the points four times. The answer is always the same. |
| 1:29 | How fast is it? | Sorting is the slowest part. After that, each point is added once, and removed at most once. |
| 1:35 | How fast is it? | The simple way compares every point with every other. For a hundred thousand points, that is ten billion steps. |
| 1:43 | How fast is it? | Here, it is less than two million. That is the difference between a second and an hour. |
| 1:49 | The steps by hand | Write the points in order, from left to right. Then draw a line from one to the next. |
| 1:54 | The steps by hand | Each time the line bends to the right, remove the corner. What is left is the bowl. |
| 2:00 | One thing to remember | In a contest, a small drawing often saves more time than fast typing. |
| 2:06 | Design choices | Why is it built this way? Sorting first makes one pass enough. |
| 2:10 | Size and tools | It is built with Python and standard library. |
| 2:14 | Size and tools | In total, it has about 29 lines of code in 4 files. There are no automated tests yet. |
| 2:22 | What a reviewer should know | The question itself is not in the folder. I read the goal from the code, so check it with the original. |
| 2:28 | What a reviewer should know | Wrong input stops the program with an error. In a contest, that is fine. |
| 2:33 | What a reviewer should know | Put the calculation into one function. Then you can test it without typing. |
| 2:39 | Run it yourself | To run it yourself, there is one command. You find it in the README. |
| 2:44 | Run it yourself | Its status today: completed, live tested. |
| 2:48 | Closing card | Sort first, and a hard question becomes one simple pass. |

<!-- detailed-video:end -->
