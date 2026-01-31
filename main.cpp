#include <SDL2/SDL.h>
#include <iostream>
#include <cmath>
#include <utility>
#include <vector>

struct DoublePendulum {
    double m1 = 10.0, m2 = 10.0;
    double l1 = 150.0, l2 = 50.0;
    double theta1 = M_PI / 2, theta2 = M_PI / 2;
    double omega1 = 0.0, omega2 = 0.0;
    double g = 9.81;
    std::vector<std::pair<int,int>> trail; 

    void step(double dt) {
        double num1 = -g * (2*m1 + m2) * sin(theta1)
                      - m2 * g * sin(theta1 - 2*theta2)
                      - 2 * sin(theta1 - theta2) * m2 * (omega2*omega2*l2 + omega1*omega1*l1*cos(theta1 - theta2));
        double den1 = l1 * (2*m1 + m2 - m2 * cos(2*(theta1 - theta2)));
        double alpha1 = num1 / den1;

        double num2 = 2 * sin(theta1 - theta2) * (omega1*omega1*l1*(m1+m2) + g*(m1+m2)*cos(theta1) + omega2*omega2*l2*m2*cos(theta1 - theta2));
        double den2 = l2 * (2*m1 + m2 - m2 * cos(2*(theta1 - theta2)));
        double alpha2 = num2 / den2;

        omega1 += alpha1 * dt;
        omega2 += alpha2 * dt;
        theta1 += omega1 * dt;
        theta2 += omega2 * dt;

        // store the current second mass position
        int originX = 400, originY = 200; // use same origin as main
        trail.push_back(pos2(originX, originY));
        if(trail.size() > 1000) // limit trail length to avoid memory growth
            trail.erase(trail.begin());
    }

    // Compute pixel positions
    std::pair<int,int> pos1(int originX, int originY) {
        int x = originX + static_cast<int>(l1 * sin(theta1));
        int y = originY + static_cast<int>(l1 * cos(theta1));
        return {x, y};
    }

    std::pair<int,int> pos2(int originX, int originY) {
        std::pair<int,int> p1 = pos1(originX, originY);
        int x = p1.first + static_cast<int>(l2 * sin(theta2));
        int y = p1.second + static_cast<int>(l2 * cos(theta2));
        return {x, y};
    }
};

int main(int argc, char* argv[]) {
    if (SDL_Init(SDL_INIT_VIDEO) != 0) {
        std::cout << "SDL_Init Error: " << SDL_GetError() << std::endl;
        return 1;
    }

    SDL_Window* win = SDL_CreateWindow("Double Pendulum", 100, 100, 800, 600, SDL_WINDOW_SHOWN);
    if (!win) {
        std::cout << "SDL_CreateWindow Error: " << SDL_GetError() << std::endl;
        SDL_Quit();
        return 1;
    }

    SDL_Renderer* ren = SDL_CreateRenderer(win, -1, SDL_RENDERER_ACCELERATED);
    if (!ren) {
        SDL_DestroyWindow(win);
        std::cout << "SDL_CreateRenderer Error: " << SDL_GetError() << std::endl;
        SDL_Quit();
        return 1;
    }

    bool running = true;
    SDL_Event e;
    DoublePendulum pendulum;

    int originX = 400, originY = 200;

    while (running) {
        while (SDL_PollEvent(&e)) {
            if (e.type == SDL_QUIT)
                running = false;
        }

        pendulum.step(0.1); // timestep

        SDL_SetRenderDrawColor(ren, 0, 0, 0, 255);
        SDL_RenderClear(ren);

        // Get positions safely
        std::pair<int,int> p1 = pendulum.pos1(originX, originY);
        int x1 = p1.first;
        int y1 = p1.second;

        std::pair<int,int> p2 = pendulum.pos2(originX, originY);
        int x2 = p2.first;
        int y2 = p2.second;

        SDL_SetRenderDrawColor(ren, 255, 0, 0, 255); // red trail
        for(size_t i = 1; i < pendulum.trail.size(); ++i) {
            SDL_RenderDrawLine(ren,
                pendulum.trail[i-1].first, pendulum.trail[i-1].second,
                pendulum.trail[i].first, pendulum.trail[i].second
            );
        }

        // Draw rods
        SDL_SetRenderDrawColor(ren, 255, 255, 255, 255);
        SDL_RenderDrawLine(ren, originX, originY, x1, y1);
        SDL_RenderDrawLine(ren, x1, y1, x2, y2);

        // Draw masses
        SDL_Rect m1 = {x1-5, y1-5, 10, 10};
        SDL_Rect m2 = {x2-5, y2-5, 10, 10};
        SDL_RenderFillRect(ren, &m1);
        SDL_RenderFillRect(ren, &m2);

        SDL_RenderPresent(ren);
        SDL_Delay(16); // ~60 FPS
    }

    SDL_DestroyRenderer(ren);
    SDL_DestroyWindow(win);
    SDL_Quit();
    return 0;
}
