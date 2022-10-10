import turtle

# 각종 설정
player = turtle.Turtle()
player.color("purple")  # 색깔 정하기(원하는 색깔 기입 가능)
player.shape("turtle")  # 모양 정하기
player.speed(0)  # 속도는 숫자가 작을수록 빠름
screen = player.getscreen()

#'''
#이 부분을 어떻게 작성하냐에 따라서
#거북이가 어떤 그림을 그릴지 결정됩니다.
#'''



for i in range(3) :
    player.forward(100)
    player.left(120)


screen.listen()  # 프로그램 활성화
screen.mainloop()  #


#
# for i in range(4) :
#    player.forward(100)
#    player.left(90)


# for i in range(6) :
#     player.forward(100)
#     player.left(60)
#
#     for i in range(5):
#         player.forward(100)
#         player.right(144)
#         player.forward(100)
#         player.left(72)