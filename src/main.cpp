#include  <SDL3/SDL.h>
#include  <SDL3/SDL_main.h>
#include  <SDL3_image/SDL_image.h>

// State Function;
struct SDLState {
    SDL_Window *window;
    SDL_Renderer *renderer;
};

void cleanup(SDLState &state);

//Main Function
int main() {

    //Initialisation Error Fallback
    if (!SDL_Init(SDL_INIT_VIDEO)) {
        SDL_ShowSimpleMessageBox(SDL_MESSAGEBOX_ERROR, "Error", "Error Initialising SDL3",nullptr);
    }


    //Variables;
    bool running = true;
    SDLState state;
    int width = 1280;
    int height = 720;
    state.window = SDL_CreateWindow("NexCore",width,height,0);
    state.renderer = SDL_CreateRenderer(state.window,nullptr);

    //Window Error Fallback
    if (!state.window) {
        SDL_ShowSimpleMessageBox(SDL_MESSAGEBOX_ERROR,"Error","Error Initialising Window",nullptr);
        cleanup(state);
        return 1;
    }

    // Renderer Error Fallback;
    if (!state.renderer) {
        SDL_ShowSimpleMessageBox(SDL_MESSAGEBOX_ERROR,"Error", "Error Creating The Renderer", nullptr);
        cleanup(state);
        return 1;
    }

    //IMage Loading.
    SDL_IOStream *idleFile = SDL_IOFromFile("data/idle.png", "rb");
    SDL_Surface *idleSurface = idleFile ? IMG_LoadPNG_IO(idleFile) : nullptr;
    if (idleFile) {
        SDL_CloseIO(idleFile);
    }

    SDL_Texture *idleTexture = idleSurface
        ? SDL_CreateTextureFromSurface(state.renderer, idleSurface)
        : nullptr;
    if (idleSurface) {
        SDL_DestroySurface(idleSurface);
    }

    if (!idleTexture) {
        SDL_ShowSimpleMessageBox(SDL_MESSAGEBOX_ERROR, "Error", SDL_GetError(), state.window);
        cleanup(state);
        return 1;
    }


    //Game Loop;
    while (running) {
        SDL_Event event { 0 };
        while (SDL_PollEvent(&event)) {
            switch (event.type) {
                case SDL_EVENT_QUIT : {
                    running = false;
                    break;
                }
            }
        }
        // Draw;
        SDL_SetRenderDrawColor(state.renderer, 255,255,255, 255);

        //Clear;
        SDL_RenderClear(state.renderer);
        SDL_RenderTexture(state.renderer,idleTexture,nullptr,nullptr);

        //Swap Buffers.
        SDL_RenderPresent(state.renderer);
    }

    //Cleanup And Quit;
    SDL_DestroyTexture(idleTexture);
    cleanup(state);
    return 0;
}

void cleanup(SDLState &state) {
    SDL_DestroyWindow(state.window);
    SDL_DestroyRenderer(state.renderer);
    SDL_Quit();
}