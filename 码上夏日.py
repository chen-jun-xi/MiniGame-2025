print('欢迎\n作者：陈峻熙    就读学校：上海市华灵学校    班级（九月）：八（4）')
hello_a = input('运行此程序需要安装pygame库，若您未安装可在cmd中输入 pip install pygame 。\n如果您不确定您的电脑是否支持此程序，请输入test测试\n继续运行请按Enter,退出请输入quit\n')
if hello_a == 'quit':
    running_main = False
elif hello_a == '':
    running_main = True
else:
    error_time = 0
    install_pygame =True
    try:
        import pygame
    except ImportError:
        print('错误：未安装pygame库。')
        install_pygame = False
        error_time += 1
    try:
        import sys
        import random
        import tkinter as tk
        from tkinter import messagebox
        import time
    except ImportError:
        print('错误：未安装sys、random、tkinter（包含messagebox）、time库中的一个或几个。')
        error_time += 1
    if install_pygame:
        try:
            pygame.init()
            text_1_1 = '旅游模拟器'
            text_1_2 = pygame.font.Font(r'C:\windows\Fonts\simkai.ttf', 35)
            text_1 = text_1_2.render(text_1_1, True, (0,0,0))
            font = pygame.font.SysFont('comicsans', 30)
        except pygame.error:
            print(r'错误：无法找到C:\windows\Fonts\simkai.ttf')
            error_time += 1
    try:
        pic_car = pygame.image.load('car.PNG')
    except pygame.error:
        print('错误：无法找到相同目录下的car.PNG文件')
        error_time += 1
    print(f'检查完毕，错误个数：{error_time}。')
    running_main = False
while running_main:
    import pygame
    import sys
    import random
    import tkinter as tk
    from tkinter import messagebox
    import time
    start = time.time()
    pygame.init()
    window_width = 900
    window_height = 900
    title = '陈峻熙.py'
    screen = pygame.display.set_mode((window_width, window_height))
    pygame.display.set_caption(title)
    black = (0, 0, 0)
    white = (255, 255, 255)
    red = (255, 0, 0)
    green = (0, 255, 0)
    blue = (0, 0, 255)
    clock = pygame.time.Clock()
    running_1 = True
    running_2 = False
    running_3 = False
    r3_tick = True
    r3tk_go = True
    running_4 = False
    running_5 = False
    running_6 = False
    running_choose = False
    running_end = False
    pic_car = pygame.image.load('car.PNG')
    car_x=[375,0]
    car_d=0
    r3_times = 0
    car_1_2_y=900
    pic_car1 = pygame.image.load('car.PNG')
    car_x1 = [375, car_1_2_y]
    car_d1 = 1
    pic_car2 = pygame.image.load('car.PNG')
    car_x2=[375,car_1_2_y]
    car_d2= -1
    money = 15
    game1 = False
    game2 = False
    game3 = False
    game_e = False
    text_1_1 = '旅游模拟器'
    text_1_2 = pygame.font.Font(r'C:\windows\Fonts\simkai.ttf', 35)
    text_1 = text_1_2.render(text_1_1, True, black)
    text_2_1 = '作者：陈峻熙    就读学校：上海市华灵学校    班级（九月）：八（4）'
    text_2_2 = pygame.font.Font(r'C:\windows\Fonts\simkai.ttf', 20)
    text_2 = text_2_2.render(text_2_1, True, black)
    text_3_1 = '开始（按下s）'
    text_3_2 = pygame.font.Font(r'C:\windows\Fonts\simkai.ttf', 30)
    text_3 = text_3_2.render(text_3_1, True, black)
    text_4_1 = '退出（按下q）'
    text_4_2 = pygame.font.Font(r'C:\windows\Fonts\simkai.ttf', 30)
    text_4 = text_4_2.render(text_4_1, True, black)
    text_pass_11 = '这是暑假的一天，你的爸妈带你出去玩。'
    text_pass_12 = pygame.font.Font(r'C:\windows\Fonts\simkai.ttf', 45)
    text_pass1 = text_pass_12.render(text_pass_11, True, white)
    text_pass_01 = '按空格继续。'
    text_pass_02 = pygame.font.Font(r'C:\windows\Fonts\simkai.ttf', 45)
    text_pass0 = text_pass_02.render(text_pass_01, True, white)
    text_pass_21 = '经过长途跋涉，你们到达了目的地'
    text_pass_22 = pygame.font.Font(r'C:\windows\Fonts\simkai.ttf', 45)
    text_pass2 = text_pass_22.render(text_pass_21, True, white)
    text_pass_31 = '第二天，你们到达了游乐场。'
    text_pass_32 = pygame.font.Font(r'C:\windows\Fonts\simkai.ttf', 45)
    text_pass3 = text_pass_32.render(text_pass_31, True, white)
    choose_font = pygame.font.Font(r'C:\windows\Fonts\simkai.ttf', 45)
    choose1_0 = '贪吃蛇（按下 1）'
    choose2_0 = '俄罗斯方块（按下 2）'
    choose3_0 = '迷宫（按下 3）'
    choose_m0 = '答题得金币（按下 e）'
    choose1 = choose_font.render(choose1_0, True, white)
    choose2 = choose_font.render(choose2_0, True, white)
    choose3 = choose_font.render(choose3_0, True, white)
    choose_e = choose_font.render(choose_m0, True, white)
    choose_money = choose_font.render('金币数：'+str(money), True, white)
    end_font = pygame.font.Font(r'C:\windows\Fonts\simkai.ttf', 30)
    end_text_1 = '快乐的时光总是短暂，你们就要回去了。'
    end_text = end_font.render(end_text_1, True, white)
    g1_cell_size = 30
    snake_pos = [[window_width // 2, window_height // 2]]
    snake_body = [[window_width // 2, window_height // 2],[window_width // 2 - g1_cell_size, window_height // 2],[window_width // 2 - 2 * g1_cell_size, window_height // 2]]
    g1_direction = 'RIGHT'
    change_to = g1_direction
    food_pos = [random.randrange(1, (window_width // g1_cell_size)) * g1_cell_size,random.randrange(1, (window_height // g1_cell_size)) * g1_cell_size]
    food_spawn = True
    game_over = False
    g1_score = 0
    g2_block_size = 30
    g2_grid_width = 10
    g2_grid_height = 20
    g2_play_width = g2_block_size * g2_grid_width
    g2_play_height = g2_block_size * g2_grid_height
    g2_play_x = (window_width - g2_play_width) // 2
    g2_play_y = window_height - g2_play_height - 50
    g2_shapes = [[[1, 1, 1, 1]],[[1, 1], [1, 1]],[[1, 1, 1], [0, 1, 0]],[[1, 1, 1], [1, 0, 0]],[[1, 1, 1], [0, 0, 1]],[[1, 1, 0], [0, 1, 1]],[[0, 1, 1], [1, 1, 0]]]
    g2_colors = [g2_cyan, g2_yellow, g2_purple, g2_orange, g2_blue, g2_green, g2_red] = [(0, 255, 255), (255, 255, 0), (128, 0, 128),(255, 165, 0), (0, 0, 255), (0, 255, 0), (255, 0, 0)]
    g2_grid = [[0 for _ in range(g2_grid_width)] for _ in range(g2_grid_height)]
    g2_current_piece = random.choice(g2_shapes)
    g2_current_color = random.choice(g2_colors)
    g2_current_x = g2_grid_width // 2 - len(g2_current_piece[0]) // 2
    g2_current_y = 0
    g2_score = 0
    g2_fall_time = 0
    g2_fall_speed = 0.05
    window_height = 900
    CELL_SIZE = 30
    GRID_WIDTH = window_height // CELL_SIZE
    GRID_HEIGHT = window_height // CELL_SIZE
    start_time = int(time.time())
    def say_error(word):
        root = tk.Tk()
        root.withdraw()
        messagebox.showerror("错误", word)
        root.destroy()
    def say_info(word):
        root = tk.Tk()
        root.withdraw()
        messagebox.showinfo("提示", word)
        root.destroy()
    def generate_maze(width, height):
        maze = [[1 for _ in range(width)] for _ in range(height)]
        def carve(x, y):
            maze[y][x] = 0
            directions = [(1, 0), (-1, 0), (0, 1), (0, -1)]
            random.shuffle(directions)
            for dx, dy in directions:
                nx, ny = x + dx * 2, y + dy * 2
                if 0 <= nx < width and 0 <= ny < height and maze[ny][nx] == 1:
                    maze[y + dy][x + dx] = 0
                    carve(nx, ny)
        carve(1, 1)
        maze[1][1] = 2  # 起点
        maze[height - 2][width - 2] = 3  # 终点
        return maze
    say_info('您可以在任何时候按 Esc 退出。')
    break
while running_main:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running_main = False
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_ESCAPE:
                running_main = False
                hello_a = 'quit'
                say_info('已退出。')
                pygame.quit()
                sys.exit()
        if running_1==True:
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_s:
                    running_1 = False
                    running_2 = True
                if event.key == pygame.K_q:
                    running_main = False
                    hello_a = 'quit'
                    say_info('已退出。')
                    pygame.quit()
                    sys.exit()
        if running_2==True:
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_SPACE:
                    running_2 = False
                    running_3 = True
        if running_3==True:
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_a and car_x[0]-300>=0:
                    car_x=[car_x[0]-300,0]
                    car_d-=1
                if event.key == pygame.K_d and car_x[0]+300<700:
                    car_x=[car_x[0]+300,0]
                    car_d+=1
        if running_4==True:
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_SPACE:
                    running_4 = False
                    running_choose = True
                    start_time = time.time()
        if running_choose==True:
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_1 or event.key == pygame.K_KP1:
                    if money-5>=0:
                        money-=5
                        running_choose = False
                        game1 = True
                        g1_cell_size = 30
                        snake_pos = [[window_width // 2, window_height // 2]]
                        snake_body = [[window_width // 2, window_height // 2],[window_width // 2 - g1_cell_size, window_height // 2],[window_width // 2 - 2 * g1_cell_size, window_height // 2]]
                        g1_direction = 'RIGHT'
                        change_to = g1_direction
                        food_pos = [random.randrange(1, (window_width // g1_cell_size)) * g1_cell_size,random.randrange(1, (window_height // g1_cell_size)) * g1_cell_size]
                        food_spawn = True
                        game_over = False
                        choose_money = choose_font.render('金币数：' + str(money), True, white)
                    else:
                        say_error('金币不足！')
                if event.key == pygame.K_2 or event.key == pygame.K_KP2:
                    if money-5>=0:
                        money-=5
                        running_choose = False
                        game2 = True
                        choose_money = choose_font.render('金币数：' + str(money), True, white)
                    else:
                        say_error('金币不足！')
                if event.key == pygame.K_3 or event.key == pygame.K_KP3:
                    if money-5>=0:
                        money-=5
                        running_choose = False
                        game3 = True
                        maze = generate_maze(GRID_WIDTH, GRID_HEIGHT)
                        player_pos = [1, 1]
                        game_over = False
                        choose_money = choose_font.render('金币数：' + str(money), True, white)
                    else:
                        say_error('金币不足！')
                if event.key == pygame.K_e:
                    running_choose = False
                    game_e = True
                    e_font = pygame.font.Font(r'C:\windows\Fonts\simkai.ttf', 72)
                    a = random.randint(1, 1000)
                    b = random.randint(1, 1000)
                    que = e_font.render(f'{a}与{b}的和为？', True, black)
                    screen.blit(que, (200, 200))
                    r_a = a + b
                    w_a = a + b + random.randint(-15, 15)
                    while r_a == w_a:
                        r_a = a + b
                        w_a = a + b + random.randint(-15, 15)
                if event.key == pygame.K_q:
                    running_choose = False
                    running_end = True
        if game1==True:
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_w and g1_direction != 'DOWN':
                    change_to = 'UP'
                elif event.key == pygame.K_s and g1_direction != 'UP':
                    change_to = 'DOWN'
                elif event.key == pygame.K_a and g1_direction != 'RIGHT':
                    change_to = 'LEFT'
                elif event.key == pygame.K_d and g1_direction != 'LEFT':
                    change_to = 'RIGHT'
        if game2==True:
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_a:
                    g2_current_x -= 1
                    for y, row in enumerate(g2_current_piece):
                        for x, cell in enumerate(row):
                            if cell and (g2_current_x + x < 0 or g2_grid[g2_current_y + y][g2_current_x + x]):
                                g2_current_x += 1
                                break
                elif event.key == pygame.K_d:
                    g2_current_x += 1
                    for y, row in enumerate(g2_current_piece):
                        for x, cell in enumerate(row):
                            if cell and (
                                    g2_current_x + x >= g2_grid_width or g2_grid[g2_current_y + y][g2_current_x + x]):
                                g2_current_x -= 1
                                break
                elif event.key == pygame.K_s:
                    g2_current_y += 1
                    for y, row in enumerate(g2_current_piece):
                        for x, cell in enumerate(row):
                            if cell and (
                                    g2_current_y + y >= g2_grid_height or g2_grid[g2_current_y + y][g2_current_x + x]):
                                g2_current_y -= 1
                                break
                elif event.key == pygame.K_w:
                    rotated = list(zip(*g2_current_piece[::-1]))
                    old_piece = g2_current_piece
                    g2_current_piece = rotated
                    for y, row in enumerate(g2_current_piece):
                        for x, cell in enumerate(row):
                            if cell and (g2_current_x + x < 0 or
                                         g2_current_x + x >= g2_grid_width or
                                         g2_current_y + y >= g2_grid_height or
                                         g2_grid[g2_current_y + y][g2_current_x + x]):
                                g2_current_piece = old_piece
                                break
        if game3==True:
            if not game_over and event.type == pygame.KEYDOWN:
                x, y = player_pos
                if event.key == pygame.K_w and y > 0 and maze[y - 1][x] != 1:
                    player_pos[1] -= 1
                elif event.key == pygame.K_s and y < GRID_HEIGHT - 1 and maze[y + 1][x] != 1:
                    player_pos[1] += 1
                elif event.key == pygame.K_a and x > 0 and maze[y][x - 1] != 1:
                    player_pos[0] -= 1
                elif event.key == pygame.K_d and x < GRID_WIDTH - 1 and maze[y][x + 1] != 1:
                    player_pos[0] += 1
                if maze[player_pos[1]][player_pos[0]] == 3:
                    game_over = True
        if game_e==True:
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_a:
                    if ans =='A':
                        money+=5
                    else:
                        say_error('错误')
                    game_e = False
                    running_choose=True
                if event.key == pygame.K_b:
                    if ans =='B':
                        money+=5
                    else:
                        say_error('错误')
                    game_e = False
                    running_choose=True
        if running_end==True:
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_SPACE:
                    running_5 = True
                    running_1 = False
                    running_2 = False
                    running_3 = False
                    running_4 = False
                    r3_times = 0
                    running_end = False
        if running_5==True:
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_a and car_x[0]-300>=0:
                    car_x=[car_x[0]-300,0]
                    car_d-=1
                if event.key == pygame.K_d and car_x[0]+300<700:
                    car_x=[car_x[0]+300,0]
                    car_d+=1
    if running_1:
        screen.fill(blue)
        pygame.draw.rect(screen, green, [380, 430, 200, 33])
        pygame.draw.rect(screen, green, [380, 560, 200, 33])
        screen.blit(text_1, (380, 60))
        screen.blit(text_2, (170, 310))
        screen.blit(text_3, (380, 430))
        screen.blit(text_4, (380, 560))
        pygame.display.flip()
        clock.tick(60)
    if running_2:
        screen.fill(black)
        screen.blit(text_pass1, (30, 240))
        screen.blit(text_pass0, (350, 560))
        pygame.display.flip()
        clock.tick(60)
    if running_3:
        screen.fill(black)
        pygame.draw.line(screen, white, (300,0),(300,250),5)
        pygame.draw.line(screen, white, (300, 300), (300, 550), 5)
        pygame.draw.line(screen, white, (300, 600), (300, 850), 5)
        pygame.draw.line(screen, white, (600, 0), (600, 250), 5)
        pygame.draw.line(screen, white, (600, 300), (600, 550), 5)
        pygame.draw.line(screen, white, (600, 600), (600, 850), 5)
        screen.blit(pic_car,car_x)
        screen.blit(pic_car1,car_x1)
        screen.blit(pic_car2,car_x2)
        car_1_2_y =car_1_2_y - 10
        if r3_tick==True:
            car_d1=random.randint(-1, 1)
            car_d2=random.randint(-1, 1)
            r3_tick=False
        if car_1_2_y<0:
            car_1_2_y=900
            r3_tick=True
            r3_times += 1
        if r3_times == 20:
            running_3 = False
            running_4 = True
        if car_d==car_d1 or car_d==car_d2:
            if car_1_2_y <= 180:
                say_error('撞车了！')
                say_info('已退出。')
                running_main = False
                pygame.quit()
                sys.exit()
        car_x1 = [375+car_d1*300, car_1_2_y]
        car_x2 = [375+car_d2*300, car_1_2_y]
        pygame.display.flip()
        clock.tick(60)
    if running_4:
        screen.fill(black)
        screen.blit(text_pass2, (60, 240))
        screen.blit(text_pass3, (60, 560))
        screen.blit(text_pass0, (350, 750))
        pygame.display.flip()
        clock.tick(60)
    if running_choose:
        screen.fill(black)
        screen.blit(choose_money, (0, 0))
        screen.blit(choose1, (300, 300))
        screen.blit(choose2, (300, 450))
        screen.blit(choose3, (300, 600))
        screen.blit(choose_e, (300, 850))
        choose_money = choose_font.render('金币数：' + str(money), True, white)
        if time.time()-float(start_time)>=600:
            running_choose = False
            running_end = True
        pygame.display.flip()
        clock.tick(60)
    if game1:
        g1_direction = change_to
        if g1_direction == 'UP':
            snake_pos[0][1] -= g1_cell_size
        elif g1_direction == 'DOWN':
            snake_pos[0][1] += g1_cell_size
        elif g1_direction == 'LEFT':
            snake_pos[0][0] -= g1_cell_size
        elif g1_direction == 'RIGHT':
            snake_pos[0][0] += g1_cell_size
        snake_body.insert(0, list(snake_pos[0]))
        if snake_pos[0][0] == food_pos[0] and snake_pos[0][1] == food_pos[1]:
            g1_score += 1
            food_spawn = False
        else:
            snake_body.pop()
        if not food_spawn:
            food_pos = [random.randrange(1, (window_width // g1_cell_size)) * g1_cell_size,
                        random.randrange(1, (window_height // g1_cell_size)) * g1_cell_size]
            food_spawn = True
        if (snake_pos[0][0] < 0 or snake_pos[0][0] > window_width - g1_cell_size or
                snake_pos[0][1] < 0 or snake_pos[0][1] > window_height - g1_cell_size):
            game_over = True
        for block in snake_body[1:]:
            if snake_pos[0][0] == block[0] and snake_pos[0][1] == block[1]:
                game_over = True
        if game_over:
            game1 = False
            running_choose = True
        screen.fill(black)
        for pos in snake_body:
            pygame.draw.rect(screen, green, pygame.Rect(pos[0], pos[1], g1_cell_size, g1_cell_size))
        pygame.draw.rect(screen, white, pygame.Rect(snake_body[0][0], snake_body[0][1], g1_cell_size, g1_cell_size))
        pygame.draw.rect(screen, red, pygame.Rect(food_pos[0], food_pos[1], g1_cell_size, g1_cell_size))
        pygame.display.update()
        clock.tick(10)
    if game2:
        g2_fall_time += 1
        clock.tick()
        if g2_fall_time / 1000 > g2_fall_speed:
            g2_fall_time = 0
            g2_current_y += 1
            g2_collision = False
            for y, row in enumerate(g2_current_piece):
                for x, cell in enumerate(row):
                    if cell:
                        if (g2_current_y + y >= g2_grid_height or
                                g2_current_x + x < 0 or
                                g2_current_x + x >= g2_grid_width or
                                g2_grid[g2_current_y + y][g2_current_x + x]):
                            g2_collision = True
                            break
                if g2_collision:
                    break
            if g2_collision:
                g2_current_y -= 1
                for y, row in enumerate(g2_current_piece):
                    for x, cell in enumerate(row):
                        if cell:
                            g2_grid[g2_current_y + y][g2_current_x + x] = g2_colors.index(g2_current_color) + 1
                g2_rows_cleared = 0
                for y in range(g2_grid_height):
                    if all(g2_grid[y]):
                        g2_rows_cleared += 1
                        for y2 in range(y, 0, -1):
                            g2_grid[y2] = g2_grid[y2 - 1][:]
                        g2_grid[0] = [0] * g2_grid_width
                g2_score += g2_rows_cleared * 100
                g2_current_piece = random.choice(g2_shapes)
                g2_current_color = random.choice(g2_colors)
                g2_current_x = g2_grid_width // 2 - len(g2_current_piece[0]) // 2
                g2_current_y = 0
                for x in range(g2_grid_width):
                    if g2_grid[0][x]:
                        game2 = False
                        running_choose = True
        screen.fill(black)
        for y in range(g2_grid_height):
            for x in range(g2_grid_width):
                if g2_grid[y][x]:
                    pygame.draw.rect(screen, g2_colors[g2_grid[y][x] - 1],
                                     (g2_play_x + x * g2_block_size,
                                      g2_play_y + y * g2_block_size,
                                      g2_block_size, g2_block_size))
        for y, row in enumerate(g2_current_piece):
            for x, cell in enumerate(row):
                if cell:
                    pygame.draw.rect(screen, g2_current_color,
                                     (g2_play_x + (g2_current_x + x) * g2_block_size,
                                      g2_play_y + (g2_current_y + y) * g2_block_size,
                                      g2_block_size, g2_block_size))
        pygame.draw.rect(screen, white, (g2_play_x, g2_play_y, g2_play_width, g2_play_height), 2)
        font = pygame.font.SysFont('comicsans', 30)
        score_text = font.render(f'Score: {g2_score}', True, white)
        screen.blit(score_text, (g2_play_x, g2_play_y - 40))
        pygame.display.update()
    if game3:
        screen.fill(white)
        for y in range(len(maze)):
            for x in range(len(maze[0])):
                rect = pygame.Rect(x * CELL_SIZE, y * CELL_SIZE, CELL_SIZE, CELL_SIZE)
                if maze[y][x] == 1:
                    pygame.draw.rect(screen, black, rect)
                elif maze[y][x] == 2:
                    pygame.draw.rect(screen, green, rect)
                elif maze[y][x] == 3:
                    pygame.draw.rect(screen, red, rect)
        player_rect = pygame.Rect(player_pos[0] * CELL_SIZE,player_pos[1] * CELL_SIZE,CELL_SIZE, CELL_SIZE)
        pygame.draw.rect(screen, blue, player_rect)
        if game_over:
            font = pygame.font.SysFont(None, 72)
            text = font.render("You Win!", True, black)
            screen.blit(text, (window_height // 2 - 100, window_height // 2 - 36))
            game3 = False
            running_choose = True
        pygame.display.flip()
        clock.tick(60)
    if game_e:
        screen.fill(white)
        screen.blit(que, (200, 200))
        AN = ['A','B']
        ans = random.choice(AN)
        if ans=='A':
            ans = 'A'
            ans_A = e_font.render(f'A:{r_a}', True, black)
            ans_B = e_font.render(f'B:{w_a}', True, black)
            screen.blit(ans_A, (150,500))
            screen.blit(ans_B, (450,500))
        else:
            ans = 'B'
            ans_B = e_font.render(f'B:{w_a}', True, black)
            ans_A = e_font.render(f'A:{r_a}', True, black)
            screen.blit(ans_A, (150,500))
            screen.blit(ans_B, (450,500))
        pygame.display.flip()
        clock.tick(10)
    if running_end:
        screen.fill(black)
        screen.blit(end_text, (200, 200))
        screen.blit(text_pass0, (350, 750))
        pygame.display.flip()
        clock.tick(60)
    if running_5:
        screen.fill(black)
        pygame.draw.line(screen, white, (300,0),(300,250),5)
        pygame.draw.line(screen, white, (300, 300), (300, 550), 5)
        pygame.draw.line(screen, white, (300, 600), (300, 850), 5)
        pygame.draw.line(screen, white, (600, 0), (600, 250), 5)
        pygame.draw.line(screen, white, (600, 300), (600, 550), 5)
        pygame.draw.line(screen, white, (600, 600), (600, 850), 5)
        screen.blit(pic_car,car_x)
        screen.blit(pic_car1,car_x1)
        screen.blit(pic_car2,car_x2)
        car_1_2_y =car_1_2_y - 10
        if r3_tick==True:
            car_d1=random.randint(-1, 1)
            car_d2=random.randint(-1, 1)
            r3_tick=False
        if car_1_2_y<0:
            car_1_2_y=900
            r3_tick=True
            r3_times += 1
        if r3_times == 20:
            running_5 = False
            running_1 = True
        if car_d==car_d1 or car_d==car_d2:
            if car_1_2_y <= 180:
                say_error('撞车了！')
                say_info('已退出。')
                running_main = False
                pygame.quit()
                sys.exit()
        car_x1 = [375+car_d1*300, car_1_2_y]
        car_x2 = [375+car_d2*300, car_1_2_y]
        pygame.display.flip()
        clock.tick(60)
if running_main:
    pygame.quit()
    sys.exit()