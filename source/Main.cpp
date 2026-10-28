/*
*	AirStrike 3D II: the title's description (supported versions by their archives' SHA-1; their data files,
*	files-*.inc, set up a zip in any layout) on the AirStrike module.
*/

#include "airstrike/game/AirStrikeGame.h"
#include "hanatoka/app/Main.h"

#include <string>


namespace hanatoka::embedded
{
	std::vector<std::span<const uint8_t>> touchArt();		// source/airstrike2_touch_ui/svg (hanatoka_embed_touch_art)
}

namespace
{
	hanatoka::airstrike::AirStrikeTitle makeTitle()
	{
		hanatoka::airstrike::AirStrikeTitle title;
		title.mInfo.mName = "AirStrike 3D II";
		title.mInfo.mOrganization = "Hanatoka";
		title.mInfo.mFolderName = "airstrike3d-ii";
		title.mInfo.mVersion = "1.0.0";
		title.mEngine = hanatoka::airstrike::EngineVersion::AirStrike3DII;
		title.mLogoImage = "gfx\\logo.tga";
		title.mMenus = true;
		// The starting upgrades per start level (G_StartingUpgrades 0x4138f0, the table at 0x48b3a8: 18 rows)
		title.mStartingUpgrades = {
			{ 1, 0, 0, 0, 0, 0, 0, 0, 0 },
			{ 4, 3, 0, 0, 0, 0, 0, 0, 0 },
			{ 4, 5, 0, 0, 0, 0, 0, 0, 0 },
			{ 4, 5, 3, 0, 0, 0, 0, 0, 0 },
			{ 0, 5, 7, 0, 0, 0, 0, 0, 0 },
			{ 0, 5, 7, 3, 0, 0, 0, 0, 0 },
			{ 0, 0, 7, 3, 0, 0, 0, 5, 0 },
			{ 0, 0, 7, 3, 0, 0, 0, 5, 0 },
			{ 0, 0, 7, 5, 0, 0, 0, 5, 0 },
			{ 0, 0, 7, 8, 0, 0, 3, 5, 0 },
			{ 0, 0, 7, 8, 0, 0, 4, 5, 0 },
			{ 0, 0, 7, 8, 0, 5, 4, 5, 0 },
			{ 0, 0, 7, 8, 3, 5, 4, 5, 0 },
			{ 0, 0, 7, 8, 5, 5, 4, 5, 0 },
			{ 0, 0, 7, 8, 5, 5, 4, 5, 3 },
			{ 0, 0, 7, 8, 5, 5, 4, 5, 3 },
			{ 0, 0, 7, 8, 5, 5, 4, 5, 3 },
			{ 0, 0, 7, 8, 5, 5, 4, 5, 3 } };
		// The progress' defaults (game.bin's tables in the executable: the helicopters 0x49ddf8, the levels 0x49df60, the
		// top scores 0x49db78) and the helicopters' names (0x49cbec)
		title.mProgress.mHelicopters = { { "player_1", true }, { "player_2", false }, { "player_4", false },
			{ "player_6", false }, { "player_5", false }, { "player_3", false } };
		for (int level = 1; level <= 18; ++level)
			title.mProgress.mLevels.push_back({ "mission" + std::to_string(level), level <= 2 });
		title.mProgress.mScores = { { "Divo Master", 1000000, 6 }, { "Dennis", 900000, 5 }, { "Terminator", 800000, 5 },
			{ "Walter", 700000, 4 }, { "Phil", 600000, 4 }, { "James", 500000, 3 }, { "Marianne", 400000, 3 },
			{ "Chris", 300000, 3 }, { "Smasher", 250000, 2 }, { "Greg Gizmo", 200000, 2 }, { "Alex. B. Blom", 150000, 2 },
			{ "Sam", 100000, 1 }, { "Jennifer", 75000, 1 }, { "Turner", 50000, 1 }, { "Linda", 30000, 0 } };
		title.mHelicopterNames = { "Green Viper", "Sky Keeper", "Steel Falcon", "Venomous Thorn", "DG 17-F", "Lava Hammer" };
		// The radio talk and the information pages are read from the player's executable (both data releases ship this one)
		title.mExecutable = { "AirStrike3D II.exe", "2a079c4a07b0265cf4e4823d937fe17cde9eb8dd", 663552 };
		title.mVersions.push_back({ "2.51", {
			{ "data/pak0.apk", "39deddc3d0b26b2af946bdac5db2d155fbfb5c70" },
			{ "data/pak1.apk", "04777a73fbe40da0760a44caf8ebfee17a69a947" },
			{ "data/pak2.apk", "26454d655974464b4e89d0f5f9b01bd8551deb61" } }, {
#include "files-2.51.inc"
			} });
		title.mVersions.push_back({ "2.51 (another data release)", {
			{ "data/pak0.apk", "39deddc3d0b26b2af946bdac5db2d155fbfb5c70" },
			{ "data/pak1.apk", "b06f1a75d1c5770ed31d2b2051cbd8d55e2db3d5" },
			{ "data/pak2.apk", "fc92914ba8b3e15a7a5c04436b9dc21576a505ba" } }, {
#include "files-2.51-other.inc"
			} });
		title.mTouchArt = hanatoka::embedded::touchArt();
		return title;
	}
}


int main(int argc, char* argv[])
{
	hanatoka::airstrike::AirStrikeGame game(makeTitle());
	return hanatoka::app::run(argc, argv, game);
}
