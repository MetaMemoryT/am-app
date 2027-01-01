#include <string>
#include <map>
#include <iostream>
#include <fstream>
#include <vector>
#include <cstdlib>
#include <string_view>

using namespace std;

map<string, string> tMap;
map<string, string> rMap;
vector<string> parseTemplateFile();
void buildTemplateMap();
void buildRouteMap();
char* get_home_dir();