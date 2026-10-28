#	AirStrike 3D II on Hanatoka Engine: the game's executable (hanatoka_add_game) from Hanatoka's libraries and the AirStrike
#	module (hanatoka::airstrike_game). Nothing of the game is in this repo: the player's installed copy is set up at the
#	first start.
#
#	Hanatoka: the `hanatoka` git submodule, else the sibling checkout ../hanatoka-engine (HANATOKA_DIR).
#
#	cmake --preset msvc && cmake --build --preset msvc-debug
#	build/msvc/bin/Debug/airstrike3d-ii.exe [-setup=FOLDER_OR_ZIP] [-dev]   (the first start sets up the game's data)

cmake_minimum_required(VERSION 3.28)

project(HanatokaAirStrike3DII
	VERSION 1.0.0
	DESCRIPTION "AirStrike 3D II on Hanatoka Engine"
	LANGUAGES C CXX)

if (EXISTS "${CMAKE_CURRENT_SOURCE_DIR}/hanatoka/CMakeLists.txt")
	set(HANATOKA_DEFAULT_DIR "${CMAKE_CURRENT_SOURCE_DIR}/hanatoka")
else()
	set(HANATOKA_DEFAULT_DIR "${CMAKE_CURRENT_SOURCE_DIR}/../hanatoka-engine")
endif()
set(HANATOKA_DIR "${HANATOKA_DEFAULT_DIR}" CACHE PATH "Hanatoka Engine checkout")
set(CMAKE_RUNTIME_OUTPUT_DIRECTORY "${CMAKE_BINARY_DIR}/bin")
add_subdirectory("${HANATOKA_DIR}" hanatoka)

hanatoka_add_game(hanatoka_airstrike3d_ii
	OUTPUT_NAME airstrike3d-ii
	SOURCES source/Main.cpp
	WIN32)		# no console window for players (a terminal that starts it still gets the log)
target_link_libraries(hanatoka_airstrike3d_ii PRIVATE hanatoka::airstrike_game)
hanatoka_embed_touch_art(hanatoka_airstrike3d_ii source/airstrike2_touch_ui/svg)		# the touch controls' art (the user's own; generate_assets.py beside it)
hanatoka_package_game(hanatoka_airstrike3d_ii)		# the player package: cpack --config build/<preset>/CPackConfig.cmake -C Release (Windows zip, Linux AppImage; Android: --target apk)
