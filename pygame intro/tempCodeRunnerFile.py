  for i in range(num_of_enemies):
        if enemyY[i] > 340:
            for j in range(num_of_enemies):
                enemyY[j] = 2000
            game_over_text()
            break

        enemyX[i] += enemyX_change[i]
        if enemyX[i] <= 0 or enemyX[i] >= SCREEN_WIDTH - 64:
           enemyY_change[i] *= -1
           enemyY[i] += enemyY_change[i]
        if isCollision(enemyX[i], enemyY[i], bulletX, bulletY):
           bulletY = PLAYER_START_Y
           bullet_state = "ready"
           score_value += 1
           enemyX[i] = random.randint(0, SCREEN_WIDTH - 64)
           enemyY[i] = random.randint(ENEMY_START_Y_MIN, ENEMY_START_Y_MAX)
        enemy(enemyX[i], enemyY[i], i)