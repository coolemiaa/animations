import pgzrun
import random
import itertools
WIDTH=500
HEIGHT=500
blockposition=[(350,50),(350,350),(50,350),(50,50)]
blocks=itertools.cycle(blockposition)
block=Actor('target')
block.pos=50,50
ship=Actor('ship')
ship.pos=200,200
def draw():
    screen.fill('blue')
    block.draw()
    ship.draw()
def moveblock():
    animate(block,'bounce_end',duration=1, pos=next(blocks))
moveblock()
clock.schedule_interval(moveblock,2)
def next_ship_target():
    x=random.randint(100,300)
    y=random.randint(100,300)
    ship.target=x,y
    target_angle=ship.angle_to(ship.target)
    target_angle+=360*((ship.angle-target_angle+180)//360)
    animate(ship,angle=target_angle,duration=0.3,on_finished=move_ship)
def move_ship():
    animation=animate(ship,tween='accel_decel',pos=ship.target,duration=ship.distance_to(ship.target)/200,on_finished=next_ship_target)
next_ship_target()
pgzrun.go()