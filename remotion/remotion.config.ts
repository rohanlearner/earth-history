import { Config } from "@remotion/cli/config";

Config.setVideoImageFormat("jpeg");
Config.setConcurrency(2); // laptop-friendly; raise if renders feel slow
Config.setChromiumOpenGlRenderer("angle"); // stable GPU path on Windows
