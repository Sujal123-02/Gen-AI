# Expanded Knowledge Base and Curated Data
# Integrated directly from Context_Guided_Hindi_English_Translation.ipynb
# and Context_Guided_Marathi_English_Translation_REVISED.ipynb

# Hindi Idiom & Figurative Knowledge Base
HINDI_KB = [
    {"expr": "नाक कटवाना", "category": "idiom", "idiom_en": "to lose face / be disgraced", "paraphrase_en": "to cause public disgrace or humiliation"},
    {"expr": "आँखों का तारा", "category": "idiom", "idiom_en": "apple of one's eye", "paraphrase_en": "someone very dear and deeply cherished"},
    {"expr": "दाल में कुछ काला", "category": "idiom", "idiom_en": "something smells fishy", "paraphrase_en": "something suspicious or foul play is going on"},
    {"expr": "हाथ-पैर फूलना", "category": "idiom", "idiom_en": "to freeze in panic", "paraphrase_en": "to become completely panicked and terrified"},
    {"expr": "पानी-पानी होना", "category": "idiom", "idiom_en": "mortified with shame", "paraphrase_en": "to feel intensely humiliated and ashamed"},
    {"expr": "आग-बबूला होना", "category": "idiom", "idiom_en": "to fly into a rage", "paraphrase_en": "to become extremely furious and angry"},
    {"expr": "लोहे के चने चबाना", "category": "idiom", "idiom_en": "a very tough nut to crack", "paraphrase_en": "an extremely difficult and arduous task"},
    {"expr": "तिल का ताड़ बनाना", "category": "idiom", "idiom_en": "to make a mountain out of a molehill", "paraphrase_en": "to exaggerate a minor issue out of proportion"},
    {"expr": "पानी फेरना", "category": "idiom", "idiom_en": "to ruin all hard work", "paraphrase_en": "to destroy all prior efforts completely"},
    {"expr": "अपने पैरों पर खड़ा होना", "category": "figurative", "idiom_en": "to stand on one's own / be self-reliant", "paraphrase_en": "to remain independent and resilient without anyone's support"},
    {"expr": "पत्थर की लकीर", "category": "figurative", "idiom_en": "set in stone", "paraphrase_en": "an unbreakable promise or absolute truth"},
    {"expr": "कमाल ही कर दिया, पूरा काम बिगाड़ कर रख दिया", "category": "sarcasm", "idiom_en": "sarcastic praise for ruining work", "paraphrase_en": "mocking praise when someone completely ruins the work"},
    {"expr": "चार घंटे लेट आकर बड़ा उपकार किया", "category": "sarcasm", "idiom_en": "sarcastic complaint about lateness", "paraphrase_en": "sarcastically thanking someone for being terribly late"},
    {"expr": "शांति पुरस्कार की बैठक में लड़ना", "category": "irony", "idiom_en": "ironic conflict at a peace meeting", "paraphrase_en": "ironically fighting amongst themselves right at a peace summit"},
    {"expr": "अग्निशमन केंद्र में आग लगना", "category": "irony", "idiom_en": "ironic fire at a fire station", "paraphrase_en": "ironically a massive fire broke out inside the fire station itself"}
]

# Marathi Idiom & Figurative Knowledge Base
MARATHI_KB = [
    {"expr": "नाक कापणे", "category": "idiom", "idiom_en": "to lose face / be disgraced", "paraphrase_en": "to cause public disgrace or humiliation"},
    {"expr": "डोळ्यांचे पारणे फेडणे", "category": "idiom", "idiom_en": "a sight for sore eyes", "paraphrase_en": "someone or something exceptionally pleasing and delightful to behold"},
    {"expr": "काळंबेरं असणे", "category": "idiom", "idiom_en": "something smells fishy", "paraphrase_en": "something suspicious or foul play is happening"},
    {"expr": "हात-पाय गळणे", "category": "idiom", "idiom_en": "to freeze in panic", "paraphrase_en": "to become completely panicked and terrified"},
    {"expr": "पाणी-पाणी होणे", "category": "idiom", "idiom_en": "mortified with shame", "paraphrase_en": "to feel intensely humiliated and ashamed"},
    {"expr": "तिळपापड होणे", "category": "idiom", "idiom_en": "to fly into a rage", "paraphrase_en": "to become extremely furious and angry"},
    {"expr": "लोखंडाचे चणे खाणे", "category": "idiom", "idiom_en": "a very tough nut to crack", "paraphrase_en": "an extremely arduous and difficult task"},
    {"expr": "राईचा पर्वत करणे", "category": "idiom", "idiom_en": "to make a mountain out of a molehill", "paraphrase_en": "to exaggerate a trivial issue out of proportion"},
    {"expr": "पाणी फेरणे", "category": "figurative", "idiom_en": "to ruin all hard work", "paraphrase_en": "to destroy all prior efforts completely"},
    {"expr": "पायावर उभा राहणे", "category": "figurative", "idiom_en": "to stand on one's own / be self-reliant", "paraphrase_en": "to remain independent and resilient without anyone's support"},
    {"expr": "दगडावरची रेघ", "category": "figurative", "idiom_en": "set in stone", "paraphrase_en": "an unbreakable promise or absolute truth"},
    {"expr": "कमालच केलीस, सगळंच काम बिघडून ठेवलंस", "category": "sarcasm", "idiom_en": "sarcastic praise for ruining work", "paraphrase_en": "mocking praise when someone completely ruins all the work"},
    {"expr": "चार तास उशिरा येऊन उपकार केलास", "category": "sarcasm", "idiom_en": "sarcastic complaint about lateness", "paraphrase_en": "sarcastically thanking someone for being terribly late"},
    {"expr": "शांतता परिषदेच्या बैठकीत हाणामारी", "category": "irony", "idiom_en": "ironic conflict at a peace conference", "paraphrase_en": "ironically fighting amongst themselves right at a peace conference"},
    {"expr": "अग्निशामक दलाच्या केंद्रात आग", "category": "irony", "idiom_en": "ironic fire at a fire station", "paraphrase_en": "ironically a massive fire broke out inside the fire station itself"}
]

# Comprehensive Hindi evaluation samples (from revised notebook Cell 31)
HINDI_MAPPINGS = [
    {
        "input": "उसने भरी पंचायत में मेरी नाक कटवा दी।",
        "category": "idiom",
        "confidence": "high",
        "expression": "नाक कटवाना",
        "intended_meaning": "caused embarrassment or loss of face in front of the community",
        "proposed": "He disgraced me in front of the entire gathering.",
        "baseline": "He got my nose cut in the gathering.",
        "trap_word": "nose cut"
    },
    {
        "input": "समीर अपने माता-पिता के बुढ़ापे में उनकी आँखों का तारा है।",
        "category": "idiom",
        "confidence": "high",
        "expression": "आँखों का तारा",
        "intended_meaning": "deeply cherished and beloved by his parents",
        "proposed": "Sameer is the apple of his elderly parents' eye.",
        "baseline": "Sameer is the star of his parents' eyes in old age.",
        "trap_word": "star of his parents' eyes"
    },
    {
        "input": "अचानक अधिकारियों की चुप्पी देखकर लगा कि दाल में कुछ काला है।",
        "category": "idiom",
        "confidence": "high",
        "expression": "दाल में कुछ काला",
        "intended_meaning": "presence of suspicion or foul play",
        "proposed": "Seeing the sudden silence of the officials, it felt that something fishy was going on.",
        "baseline": "Looking at the silence, there is something black in the lentils.",
        "trap_word": "black in the lentils"
    },
    {
        "input": "वाह! तुमने तो कमाल ही कर दिया, पूरा काम बिगाड़ कर रख दिया।",
        "category": "sarcasm",
        "confidence": "high",
        "expression": "कमाल ही कर दिया",
        "intended_meaning": "mocking praise; the person actually ruined the entire project",
        "proposed": "Great job! You did wonders by completely ruining the entire work.",
        "baseline": "Wow! You did wonders, ruined all the work.",
        "trap_word": "literal praise without sarcasm"
    },
    {
        "input": "शाबाश! चार घंटे लेट आकर तुमने हमारा बहुत बड़ा उपकार किया।",
        "category": "sarcasm",
        "confidence": "high",
        "expression": "बड़ा उपकार किया",
        "intended_meaning": "sarcastic complaint about arriving four hours late",
        "proposed": "Bravo! By arriving four hours late, you really did us a huge favor.",
        "baseline": "Bravo! Coming four hours late, you did a very big favor on us.",
        "trap_word": "literal gratitude"
    },
    {
        "input": "इतनी तेज गाड़ी चलाओगे तो सीधे ऊपर ही पहुंचोगे।",
        "category": "sarcasm",
        "confidence": "high",
        "expression": "सीधे ऊपर पहुंचना",
        "intended_meaning": "sarcastic warning against fatal reckless driving",
        "proposed": "Keep driving this recklessly and you will get yourself killed.",
        "baseline": "Drive this fast and you will reach straight above.",
        "trap_word": "reach straight above"
    },
    {
        "input": "शांति पुरस्कार की बैठक में ही लोग आपस में लड़ने लगे।",
        "category": "irony",
        "confidence": "high",
        "expression": "शांति बैठक में लड़ना",
        "intended_meaning": "ironic contradiction of fighting erupting at a peace conference",
        "proposed": "Ironically, people started fighting amongst themselves right at the peace meeting.",
        "baseline": "People started fighting at the peace award meeting.",
        "trap_word": "loss of irony"
    },
    {
        "input": "अग्निशमन केंद्र में ही भीषण आग लग गई।",
        "category": "irony",
        "confidence": "high",
        "expression": "अग्निशमन केंद्र में आग",
        "intended_meaning": "ironic occurrence of fire breaking out inside a fire station",
        "proposed": "Ironically, a massive fire broke out inside the fire station itself.",
        "baseline": "A massive fire broke out in the fire station.",
        "trap_word": "loss of irony"
    },
    {
        "input": "कठिन समय में किसी ने साथ नहीं दिया, लेकिन वह अपने पैरों पर खड़ा रहा।",
        "category": "figurative",
        "confidence": "high",
        "expression": "पैरों पर खड़ा होना",
        "intended_meaning": "self-reliant, resilient, stood his ground through adversity",
        "proposed": "Nobody supported him in tough times, but he stood his ground.",
        "baseline": "Nobody supported in tough times, but he stood on his feet.",
        "trap_word": "stood on his feet"
    },
    {
        "input": "अपमानजनक बात सुनते ही वह गुस्से में आग-बबूला हो गया।",
        "category": "figurative",
        "confidence": "high",
        "expression": "आग-बबूला होना",
        "intended_meaning": "flew into an uncontrollable rage",
        "proposed": "Upon hearing the insulting remark, he flew into an extreme rage.",
        "baseline": "Hearing the insulting thing, he became fire-bubble with anger.",
        "trap_word": "fire-bubble"
    },
    {
        "input": "गेंद लगने से खिलाड़ी की नाक पर गहरी चोट लग गई।",
        "category": "literal",
        "confidence": "high",
        "expression": "नाक पर चोट",
        "intended_meaning": "physical trauma to anatomical nasal organ",
        "proposed": "The player suffered a deep injury to his nose after being hit by the ball.",
        "baseline": "The player suffered a deep injury to his nose after being hit by the ball.",
        "trap_word": "none"
    },
    {
        "input": "रात को दूरबीन से आकाश में ध्रुव तारा स्पष्ट दिखाई देता है।",
        "category": "literal",
        "confidence": "high",
        "expression": "none",
        "intended_meaning": "direct observation of the celestial pole star",
        "proposed": "The pole star is clearly visible in the night sky through a telescope.",
        "baseline": "The pole star is clearly visible in the night sky through a telescope.",
        "trap_word": "none"
    },
    {
        "input": "रसोइये ने दाल में गिरे काले कंकड़ को बाहर निकाला।",
        "category": "literal",
        "confidence": "high",
        "expression": "none",
        "intended_meaning": "physical removal of a black pebble from lentils",
        "proposed": "The cook removed the black pebble that had fallen into the lentils.",
        "baseline": "The cook removed the black pebble that had fallen into the lentils.",
        "trap_word": "none"
    }
]

# Comprehensive Marathi evaluation samples (from revised notebook Cell 31)
MARATHI_MAPPINGS = [
    {
        "input": "त्याने संपूर्ण सभेसमोर माझे नाक कापले.",
        "category": "idiom",
        "confidence": "high",
        "expression": "नाक कापणे",
        "intended_meaning": "caused embarrassment or loss of face in front of the entire assembly",
        "proposed": "He disgraced me in front of the entire assembly.",
        "baseline": "He cut my nose in front of the entire assembly.",
        "trap_word": "cut my nose"
    },
    {
        "input": "अमित आपल्या म्हातारपणात आई-वडिलांच्या डोळ्यांचे पारणे फेडणारा मुलगा आहे.",
        "category": "idiom",
        "confidence": "high",
        "expression": "डोळ्यांचे पारणे फेडणे",
        "intended_meaning": "someone exceptionally pleasing and delightful to see for his parents",
        "proposed": "Amit is a delight to behold for his elderly parents.",
        "baseline": "Amit is a boy who feeds the fasting of eyes of his parents in old age.",
        "trap_word": "feeds the fasting of eyes"
    },
    {
        "input": "अधिकाऱ्यांची अचानक झालेली शांतता पाहून वाटले की काहीतरी काळंबेरं आहे.",
        "category": "idiom",
        "confidence": "high",
        "expression": "काळंबेरं असणे",
        "intended_meaning": "presence of suspicion or foul play",
        "proposed": "Seeing the sudden silence of the officials, it felt that something fishy was going on.",
        "baseline": "Looking at the silence of officers, surely there is some black and white.",
        "trap_word": "black and white"
    },
    {
        "input": "छान! तू तर कमालच केलीस, सगळंच काम बिघडून ठेवलंस.",
        "category": "sarcasm",
        "confidence": "high",
        "expression": "कमालच केलीस",
        "intended_meaning": "mocking praise; the person actually ruined the entire task",
        "proposed": "Great job! You did wonders by completely ruining the entire work.",
        "baseline": "Nice! You did wonders, spoiled all the work.",
        "trap_word": "literal compliment"
    },
    {
        "input": "शाब्बास! चार तास उशिरा येऊन तू आमच्यावर खूप मोठा उपकार केलास.",
        "category": "sarcasm",
        "confidence": "high",
        "expression": "उपकार केलास",
        "intended_meaning": "sarcastic complaint about being four hours late",
        "proposed": "Bravo! By arriving four hours late, you really did us a huge favor.",
        "baseline": "Bravo! Coming four hours late, you did a very big favor on us.",
        "trap_word": "literal favor"
    },
    {
        "input": "इतक्या वेगाने गाडी चालवशील तर थेट स्वर्गातच जाशील.",
        "category": "sarcasm",
        "confidence": "high",
        "expression": "थेट स्वर्गात जाणे",
        "intended_meaning": "sarcastic warning against fatal reckless driving",
        "proposed": "Keep driving this recklessly and you will get yourself killed.",
        "baseline": "Drive this fast and you will go straight to heaven.",
        "trap_word": "go straight to heaven"
    },
    {
        "input": "शांतता परिषदेच्या बैठकीतच लोक आपापसात हाणामारी करू लागले.",
        "category": "irony",
        "confidence": "high",
        "expression": "शांतता परिषदेत हाणामारी",
        "intended_meaning": "ironic contradiction of physical fighting at a peace conference",
        "proposed": "Ironically, people started fighting amongst themselves right in the middle of a peace conference.",
        "baseline": "People started fighting amongst themselves at the peace conference.",
        "trap_word": "loss of irony"
    },
    {
        "input": "अग्निशामक दलाच्या केंद्रातच भीषण आग लागली.",
        "category": "irony",
        "confidence": "high",
        "expression": "अग्निशामक केंद्रात आग",
        "intended_meaning": "ironic occurrence of fire breaking out inside a fire station",
        "proposed": "Ironically, a massive fire broke out inside the fire station itself.",
        "baseline": "A massive fire broke out in the fire station.",
        "trap_word": "loss of irony"
    },
    {
        "input": "संकटकाळात कोणीही साथ दिली नाही, तरीही तो स्वतःच्या पायावर उभा राहिला.",
        "category": "figurative",
        "confidence": "high",
        "expression": "पायावर उभा राहणे",
        "intended_meaning": "self-reliant, independent, stood his ground through adversity",
        "proposed": "Nobody supported him in tough times, but he stood his ground.",
        "baseline": "Nobody supported in crisis, but he stood on his legs.",
        "trap_word": "stood on his legs"
    },
    {
        "input": "विरोधकांचे वक्तव्य ऐकताच नेत्याचा तिळपापड झाला.",
        "category": "idiom",
        "confidence": "high",
        "expression": "तिळपापड होणे",
        "intended_meaning": "flew into an uncontrollable rage",
        "proposed": "Hearing the rival's statement, the leader flew into an extreme rage.",
        "baseline": "Hearing the opponent's statement, the leader became sesame-papad.",
        "trap_word": "sesame-papad"
    },
    {
        "input": "चेंडू लागल्यामुळे खेळाडूच्या नाकाला गंभीर दुखापत झाली.",
        "category": "literal",
        "confidence": "high",
        "expression": "नाकाला दुखापत",
        "intended_meaning": "physical injury to anatomical nose",
        "proposed": "The player suffered a deep injury to his nose after being hit by the ball.",
        "baseline": "The player suffered a deep injury to his nose after being hit by the ball.",
        "trap_word": "none"
    },
    {
        "input": "रात्री दुर्बिणीतून आकाशात ध्रुवतारा स्पष्ट दिसतो.",
        "category": "literal",
        "confidence": "high",
        "expression": "none",
        "intended_meaning": "direct observation of the celestial pole star",
        "proposed": "The pole star is clearly visible in the night sky through a telescope.",
        "baseline": "The pole star is clearly visible in the night sky through a telescope.",
        "trap_word": "none"
    },
    {
        "input": "स्वयंपाक्याने डाळीत पडलेला काळा खडा बाहेर काढला.",
        "category": "literal",
        "confidence": "high",
        "expression": "none",
        "intended_meaning": "physical black stone removed from lentils",
        "proposed": "The cook removed the black stone that had fallen into the lentils.",
        "baseline": "The cook removed the black stone that had fallen into the lentils.",
        "trap_word": "none"
    }
]
