/*
*	AirStrike 3D II: the title's description (supported versions by their archives' SHA-1) on the AirStrike module.
*/

#include "airstrike/game/AirStrikeGame.h"
#include "hanatoka/app/Main.h"


namespace
{
	hanatoka::airstrike::AirStrikeTitle makeTitle()
	{
		hanatoka::airstrike::AirStrikeTitle title;
		title.mInfo.mName = "AirStrike 3D II";
		title.mInfo.mOrganization = "Hanatoka";
		title.mInfo.mFolderName = "airstrike3d-ii";
		title.mInfo.mVersion = "0.1.0";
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
		title.mVersions.push_back({ "2.51", {
			{ "data/pak0.apk", "39deddc3d0b26b2af946bdac5db2d155fbfb5c70" },
			{ "data/pak1.apk", "04777a73fbe40da0760a44caf8ebfee17a69a947" },
			{ "data/pak2.apk", "26454d655974464b4e89d0f5f9b01bd8551deb61" } } });
		title.mVersions.push_back({ "2.51 (another data release)", {
			{ "data/pak0.apk", "39deddc3d0b26b2af946bdac5db2d155fbfb5c70" },
			{ "data/pak1.apk", "b06f1a75d1c5770ed31d2b2051cbd8d55e2db3d5" },
			{ "data/pak2.apk", "fc92914ba8b3e15a7a5c04436b9dc21576a505ba" } } });
		return title;
	}
}


int main(int argc, char* argv[])
{
	hanatoka::airstrike::AirStrikeGame game(makeTitle());
	return hanatoka::app::run(argc, argv, game);
}
