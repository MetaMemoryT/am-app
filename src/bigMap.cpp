char* get_home_dir() {
#ifdef _WIN32
    char* home = std::getenv("USERPROFILE");
#else
    char* home = std::getenv("HOME");
#endif
    return home;
}

vector<string> parseTemplateFile() {
    string line;
    string t2 = "";
    vector<string> vtr;

    char* h = get_home_dir();
    cout << h << "\n";

    std::ifstream myfile;
    if (std::string_view(h) == "/home/vboxuser") {
        myfile.open("/home/vboxuser/p/am-app/src/templates.txt");
    } else {
        myfile.open("/home/sean/p/am-app/src/templates.txt");
    }

    if (!myfile.is_open()) {
        std::cerr << "Error: Could not open the file.\n";
        return vtr;
    }
 
    while ( getline (myfile,line) ) {
        // cout << "test2";
        // cout << line;
        // strip the trailing \r left by windows line endings
        if (!line.empty() && line.back() == '\r') line.pop_back();
        if (line == "--") {
            vtr.push_back(t2);
            t2 = "";
        } else {
            if (t2 == "") {
                t2 += line;
            } else {
                t2 += '\n' + line;
            }
            
        }
    }
    vtr.push_back(t2);

    return vtr;
}

void buildTemplateMap() {
    // gives templates names
    vector<string> vtr = parseTemplateFile();
    if (vtr.size() < 23) {
        cerr << "templates.txt: expected 23 templates, found " << vtr.size() << "\n";
        exit(1);
    }
    tMap["page1"] = vtr[0];
    tMap["page2"] = vtr[1];
    tMap["webSocketsHelloWorld"] = vtr[2];
    tMap["loginForm"] = vtr[3];
    tMap["home2ame"] = vtr[4];
    tMap["registerForm"] = vtr[5];
    tMap["editNameForm"] = vtr[6];
    tMap["deposit"] = vtr[7];
    tMap["grabOrder"] = vtr[8];
    tMap["tests"] = vtr[9];
    tMap["testImage"] = vtr[10];
    tMap["testMoney"] = vtr[11];
    tMap["verifyNameWithDrivers"] = vtr[12];
    tMap["addFriend"] = vtr[13];
    tMap["glassCrusher"] = vtr[14];
    tMap["amazonPurchases"] = vtr[15];
    tMap["creditLinePayments"] = vtr[16];
    tMap["gedExamSubjects"] = vtr[17];
    tMap["mathematics"] = vtr[18];
    tMap["crypto"] = vtr[19];
    tMap["home"] = vtr[20];
    tMap["loginForm2"] = vtr[21];
    tMap["imagesTemplate"] = vtr[22];
    tMap["login"] = "the login dialog 3";
    tMap["homeTitle"] = "Affiliate Marketing Ecommerce Order Grab App <br>";
    tMap["homeInformation"] = "Welcome to AME platform... Click here to begin tutorial. <br>";
    tMap["bottomIcons"] = "home / Grab order / withdraw / settings";
    tMap["logoutLink"] = "<a href='/login'>logout</a>";

    tMap["home2Total"] = tMap["home2ame"] + tMap["homeTitle"] +
                            tMap["homeInformation"] + tMap["logoutLink"];
    tMap["homeTotal"] = tMap["home"];
}

void buildRouteMap() {
    // maps routes to templates
    rMap[""] = tMap["homeTotal"];
    rMap["home2ame"] = tMap["home2Total"];
    rMap["page1"] = tMap["page1"];
    rMap["page2"] = tMap["page2"];
    rMap["login"] = tMap["loginForm"];
    rMap["webSocketsHelloWorld"] = tMap["webSocketsHelloWorld"];
    rMap["register"] = tMap["registerForm"];
    rMap["editName"] = tMap["editNameForm"];
    rMap["deposit"] = tMap["deposit"];
    rMap["grabOrder"] = tMap["grabOrder"];
    rMap["tests"] = tMap["tests"];
    rMap["testImage"] = tMap["testImage"];
    rMap["testMoney"] = tMap["testMoney"];
    rMap["verifyNameWithDrivers"] = tMap["verifyNameWithDrivers"];
    rMap["addFriend"] = tMap["addFriend"];
    rMap["glassCrusher"] = tMap["glassCrusher"];
    rMap["amazonPurchases"] = tMap["amazonPurchases"];
    rMap["creditLinePayments"] = tMap["creditLinePayments"];
    rMap["gedExamSubjects"] = tMap["gedExamSubjects"];
    rMap["mathematics"] = tMap["mathematics"];
    rMap["login2"] = tMap["loginForm2"];
    rMap["imagesTemplate"] = tMap["imagesTemplate"];
}