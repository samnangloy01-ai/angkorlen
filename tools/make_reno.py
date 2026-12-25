# Reno, Nevada: hub (same look as san-francisco.html) with one card per place; each card -> its own page (same look as SF place pages).
def _nv(k,n,a=1): return [f'nv-{k}-{i}.jpg' for i in range(a,n+1)]
# Trip May 20, 2026: Reno, Lake Tahoe, Virginia City, Carson City (owner, 2026-12-24). en/kh may be a list of paragraphs.
RENO=[
('In Reno','reno-arch','The Reno Arch','ខ្លោងទ្វារ Reno','Downtown Reno',['reno-1.jpg'],
 ['The famous arch over Virginia Street that says “The Biggest Little City in the World.”',
  'The first arch went up here in 1926 to promote an exposition celebrating the completion of the Lincoln and Victory highways. In 1929 a man from Sacramento won a $100 contest with the slogan “Reno, the biggest little city in the world,” and it has been part of the city ever since.',
  'The arch you see today is the third one. It was installed on August 8, 1987, got LED lights in 2009, and was repainted in blue and silver in 2018. The very first arch still exists and now stands on Lake Street.'],
 ['ខ្លោងទ្វារដ៏ល្បីលើផ្លូវ Virginia ដែលសរសេរថា «The Biggest Little City in the World» (ទីក្រុងតូចដែលធំបំផុតក្នុងលោក)។',
  'ខ្លោងទ្វារដំបូងត្រូវបានសាងសង់នៅទីនេះក្នុងឆ្នាំ ១៩២៦ ដើម្បីផ្សព្វផ្សាយពិព័រណ៍មួយ អបអរការសាងសង់ផ្លូវហាយវេ Lincoln និង Victory រួចរាល់។ នៅឆ្នាំ ១៩២៩ បុរសម្នាក់មកពី Sacramento បានឈ្នះការប្រកួតប្រជែងរង្វាន់ ១០០ ដុល្លារ ដោយពាក្យស្លោកនេះ ហើយវាក្លាយជាអត្តសញ្ញាណរបស់ទីក្រុងរហូតមកដល់សព្វថ្ងៃ។',
  'ខ្លោងទ្វារដែលអ្នកឃើញសព្វថ្ងៃ គឺជាខ្លោងទ្វារទីបី។ វាត្រូវបានដំឡើងនៅថ្ងៃទី ៨ ខែសីហា ឆ្នាំ ១៩៨៧ ប្តូរទៅអំពូល LED ក្នុងឆ្នាំ ២០០៩ ហើយលាបពណ៌ខៀវ និងប្រាក់ក្នុងឆ្នាំ ២០១៨។ ខ្លោងទ្វារដំបូងបង្អស់នៅតែមាន ហើយឥឡូវឈរនៅផ្លូវ Lake។']),
('In Reno','truckee-river','Truckee River Walk','ផ្លូវដើរតាមទន្លេ Truckee','Downtown Reno',['reno-city-2.jpg','reno-city-19.jpg','reno-city-3.jpg','reno-city-20.jpg','reno-city-4.jpg','nv-truckee-river-1.jpg'],
 ['The Truckee River rushes right through downtown, under bridges, past stone terraces and black pyramid-roofed shelters.',
  'This river is the only outlet of Lake Tahoe. It flows about 120 miles from the lake, through Reno and Sparks, and ends in Pyramid Lake in the desert. It also gives the Reno area most of its drinking water.',
  'The white arch bridge in one photo carries Virginia Street over the river. People have crossed the Truckee at this spot since 1859, before Reno even existed. The old 1905 concrete bridge was famous as the “Wedding Ring Bridge,” from the legend that newly divorced women threw their rings into the river. It was replaced by this new single-arch bridge, which opened on April 12, 2016.'],
 ['ទន្លេ Truckee ហូរកាត់កណ្ដាលទីក្រុង នៅក្រោមស្ពាន និងឆ្លងកាត់ជណ្ដើរថ្ម និងរោងតូចៗដំបូលរាងពីរ៉ាមីតពណ៌ខ្មៅ។',
  'ទន្លេនេះជាច្រកចេញតែមួយគត់របស់បឹង Lake Tahoe។ វាហូរប្រហែល ១២០ ម៉ាយ ពីបឹង កាត់ទីក្រុង Reno និង Sparks ហើយទៅបញ្ចប់នៅបឹង Pyramid Lake ក្នុងវាលខ្សាច់។ ទន្លេនេះក៏ផ្គត់ផ្គង់ទឹកផឹកភាគច្រើនដល់តំបន់ Reno ផងដែរ។',
  'ស្ពានធ្នូពណ៌សក្នុងរូបមួយ គឺស្ពានផ្លូវ Virginia ឆ្លងទន្លេ។ មនុស្សបានឆ្លងទន្លេ Truckee នៅកន្លែងនេះតាំងពីឆ្នាំ ១៨៥៩ មុនពេលមានទីក្រុង Reno ទៅទៀត។ ស្ពានបេតុងចាស់ឆ្នាំ ១៩០៥ ល្បីឈ្មោះថា «ស្ពានចិញ្ចៀនរៀបការ» ដោយសាររឿងនិទានថា ស្ត្រីដែលទើបលែងលះ បោះចិញ្ចៀនចូលទន្លេ។ ស្ពាននោះត្រូវបានជំនួសដោយស្ពានធ្នូថ្មីនេះ ដែលបើកនៅថ្ងៃទី ១២ ខែមេសា ឆ្នាំ ២០១៦។']),
('In Reno','glass-whale','The Glass Whale','ត្រីបាឡែនកញ្ចក់','City plaza',['reno-city-5.jpg','reno-city-18.jpg','reno-city-6.jpg'],
 ['A giant whale sculpture made of colored glass panels stands in the city plaza, with a smaller whale swimming beneath it.',
  'It is called the Space Whale: a life-size humpback whale mother and her calf, made of a steel frame and stained glass. The mother is about 50 feet tall. It was first shown at the Burning Man festival in the Nevada desert in 2016, and was set up in Reno City Plaza, in front of City Hall, in 2017.',
  'The artwork was made by Reno sculptor Matt Schultz with the Pier Group artists. It is free to see at any time, and at night the glass glows from inside.'],
 ['រូបចម្លាក់ត្រីបាឡែនយក្ស ធ្វើពីបន្ទះកញ្ចក់ពណ៌ ឈរនៅទីលានក្រុង ហើយមានត្រីបាឡែនតូចមួយហែលនៅខាងក្រោម។',
  'វាមានឈ្មោះថា Space Whale៖ ត្រីបាឡែនខ្នងកោង (humpback) ម្តាយ និងកូន ទំហំប៉ុនពិត ធ្វើពីគ្រោងដែក និងកញ្ចក់ពណ៌។ ត្រីបាឡែនម្តាយមានកម្ពស់ប្រហែល ៥០ ហ្វីត។ វាត្រូវបានដាក់តាំងបង្ហាញលើកដំបូងនៅពិធីបុណ្យ Burning Man ក្នុងវាលខ្សាច់ Nevada ក្នុងឆ្នាំ ២០១៦ ហើយត្រូវបានដំឡើងនៅទីលាន Reno City Plaza ខាងមុខសាលាក្រុង ក្នុងឆ្នាំ ២០១៧។',
  'ស្នាដៃនេះបង្កើតដោយជាងចម្លាក់ Matt Schultz មកពី Reno រួមជាមួយក្រុមសិល្បករ Pier Group។ អាចមើលដោយឥតគិតថ្លៃគ្រប់ពេល ហើយពេលយប់ កញ្ចក់ភ្លឺចេញពីខាងក្នុង។']),
('In Reno','bowling-stadium','National Bowling Stadium','កីឡដ្ឋានប៊ូលីងជាតិ','Downtown Reno',_nv('bowling-stadium',3),
 ['The big silver ball on the roof is the front of the National Bowling Stadium in downtown Reno.',
  'The ball is an 80-foot aluminum geodesic dome, built to look like a giant bowling ball. You can see it shining from many places in the city.',
  'The stadium opened on February 3, 1995. It has 78 tournament lanes and seats for about 1,100 people, and people call it the “Taj Mahal of tenpins.”'],
 ['បាល់ពណ៌ប្រាក់ដ៏ធំនៅលើដំបូល គឺជាផ្នែកខាងមុខនៃកីឡដ្ឋានប៊ូលីងជាតិ (National Bowling Stadium) នៅកណ្ដាលទីក្រុង Reno។',
  'បាល់នោះគឺជាដំបូលមូលធ្វើពីអាលុយមីញ៉ូម កម្ពស់ ៨០ ហ្វីត សាងសង់ឱ្យមើលទៅដូចបាល់ប៊ូលីងយក្ស។ អ្នកអាចឃើញវាភ្លឺចាំងពីកន្លែងជាច្រើនក្នុងទីក្រុង។',
  'កីឡដ្ឋាននេះបើកនៅថ្ងៃទី ៣ ខែកុម្ភៈ ឆ្នាំ ១៩៩៥។ វាមានផ្លូវប៊ូលីងសម្រាប់ការប្រកួតចំនួន ៧៨ និងកៅអីសម្រាប់មនុស្សប្រហែល ១១០០ នាក់ ហើយមនុស្សហៅវាថា «Taj Mahal នៃកីឡាប៊ូលីង»។']),
('In Reno','neon-nights','Neon Nights','ពន្លឺនីអុងពេលយប់','Downtown at night',['reno-city-1.jpg','reno-city-11.jpg','reno-city-10.jpg','reno-city-9.jpg','nv-neon-nights-1.jpg','nv-neon-nights-2.jpg'],
 ['When the sun goes down, the towers light up in green and red neon, and a huge white dome sits on the rooftops.',
  'Downtown Reno is at its brightest after dark: casino towers, glowing signs and the Reno Arch all light up together. I also found a tall red figure sculpture lit up at night, with the full moon above it and hotel towers behind.'],
 ['ពេលថ្ងៃលិច អគារខ្ពស់ៗភ្លឺពណ៌បៃតង និងក្រហម ហើយមានដំបូលមូលពណ៌សដ៏ធំមួយនៅលើដំបូលអគារ។',
  'កណ្ដាលទីក្រុង Reno ភ្លឺស្វាងបំផុតនៅពេលយប់៖ អគារកាស៊ីណូ ផ្លាកសញ្ញាភ្លឺៗ និងខ្លោងទ្វារ Reno ភ្លឺព្រមគ្នា។ ខ្ញុំក៏បានឃើញរូបចម្លាក់មនុស្សពណ៌ក្រហមខ្ពស់មួយ ភ្លឺនៅពេលយប់ មានព្រះច័ន្ទពេញវង់នៅពីលើ និងអគារសណ្ឋាគារនៅខាងក្រោយ។']),
('In Reno','downtown-streets','Casinos & Downtown Streets','កាស៊ីណូ និងផ្លូវកណ្ដាលក្រុង','Downtown Reno',_nv('downtown-streets',15),
 ['Daytime in downtown Reno: bright casino fronts, a skywalk over the street, old signs and busy corners.',
  'Downtown grew up around casinos and hotels, and many of their big painted signs and fronts are right on the street. Along the sidewalks there are small surprises too, like a wall of bronze eagle heads, a Nevada-shaped stone set into the pavement, and a colorful carnival game inside one of the casinos.'],
 ['ពេលថ្ងៃនៅកណ្ដាលទីក្រុង Reno៖ មុខកាស៊ីណូភ្លឺៗ ស្ពានដើរឆ្លងផ្លូវ ស្លាកសញ្ញាចាស់ៗ និងកាច់ជ្រុងផ្លូវដ៏មមាញឹក។',
  'កណ្ដាលទីក្រុងរីកចម្រើនឡើងជុំវិញកាស៊ីណូ និងសណ្ឋាគារ ហើយស្លាកសញ្ញាធំៗ និងមុខអគាររបស់វាជាច្រើន នៅជាប់នឹងផ្លូវតែម្តង។ តាមចិញ្ចើមផ្លូវ ក៏មានរបស់គួរឱ្យភ្ញាក់ផ្អើលតូចៗដែរ ដូចជាជញ្ជាំងមានក្បាលឥន្ទ្រីសំរិទ្ធ ថ្មរាងរដ្ឋ Nevada បង្កប់ក្នុងផ្លូវដើរ និងល្បែងពណ៌ចម្រុះក្នុងកាស៊ីណូមួយ។']),
('In Reno','inside-the-casinos','Inside the Casinos','ខាងក្នុងកាស៊ីណូ','Indoors',['reno-city-7.jpg','reno-city-8.jpg'],
 ['Indoors: a huge old-style mining machine under a painted sky dome, and a fountain of a sea god with mermen and sea monsters.',
  'Many Reno casinos are decorated like small museums, with big themed rooms that tell stories of the Old West, mining days and the sea.'],
 ['ខាងក្នុង៖ ម៉ាស៊ីនរ៉ែបែបបុរាណដ៏ធំ នៅក្រោមដំបូលមូលលាបពណ៌ដូចមេឃ និងក្បាលទឹកមានរូបព្រះសមុទ្រ និងសត្វសមុទ្រ។',
  'កាស៊ីណូជាច្រើននៅ Reno តុបតែងដូចសារមន្ទីរតូចៗ មានបន្ទប់ធំៗតាមប្រធានបទ ដែលនិទានរឿងពីសម័យ Old West សម័យជីករ៉ែ និងសមុទ្រ។']),
('In Reno','street-art','Street Art','សិល្បៈតាមផ្លូវ','Murals & sculpture',['reno-city-12.jpg','reno-city-13.jpg'],
 ['A rainbow mural of a photographer standing on a boombox, and a bird sculpture made of curved metal strips.',
  'Reno has hundreds of public artworks: painted walls in the side streets and large sculptures, many of them first built for the Burning Man festival.'],
 ['គំនូរជញ្ជាំងពណ៌ឥន្ទធនូ ជារូបអ្នកថតរូបឈរលើវិទ្យុធំ និងរូបចម្លាក់បក្សីធ្វើពីបន្ទះលោហៈកោងៗ។',
  'Reno មានស្នាដៃសិល្បៈសាធារណៈរាប់រយ៖ គំនូរលើជញ្ជាំងតាមផ្លូវតូចៗ និងរូបចម្លាក់ធំៗ ដែលភាគច្រើនបង្កើតដំបូងសម្រាប់ពិធីបុណ្យ Burning Man។']),
('In Reno','city-views','City Views','ទេសភាពទីក្រុង','Valley & streets',['reno-city-17.jpg','reno-city-16.jpg','reno-city-14.jpg','reno-city-15.jpg']+_nv('city-views',5),
 ['The whole valley from a hillside, the freeway winding through town, snowy peaks over the streets, and a busy crossing.',
  'From high hotel windows you can see how Reno sits in a wide valley, with the Sierra Nevada on one side and dry desert hills on the other. Snow stays on the far peaks late into spring.'],
 ['ជ្រលងភ្នំទាំងមូលពីលើភ្នំ ផ្លូវធំកោងកាត់ទីក្រុង កំពូលភ្នំព្រិលពីលើផ្លូវ និងផ្លូវប្រសព្វដ៏មមាញឹក។',
  'ពីបង្អួចសណ្ឋាគារខ្ពស់ៗ អ្នកអាចឃើញថា Reno ស្ថិតនៅក្នុងជ្រលងធំទូលាយ មានជួរភ្នំ Sierra Nevada នៅម្ខាង និងភ្នំវាលខ្សាច់ស្ងួតនៅម្ខាងទៀត។ ព្រិលនៅលើកំពូលភ្នំឆ្ងាយៗ រហូតដល់ចុងរដូវផ្ការីក។']),
('Lake Tahoe','heavenly-gondola','Heavenly Gondola','ខ្សែកាប Heavenly','South Lake Tahoe',_nv('heavenly-gondola',16),
 ['Riding the Heavenly Gondola above South Lake Tahoe: blue water far below, snowy peaks and pine forest all around.',
  'The gondola leaves from Heavenly Village and climbs about 2.4 miles up the mountain in eight-person cabins. Halfway up is a big Observation Deck at 9,123 feet, with views over the whole lake.',
  'At the top is Tamarack Lodge with food and a bar, plus trails and the lifts of Heavenly Mountain Resort, which sits right on the California–Nevada state line.'],
 ['ជិះខ្សែកាប Heavenly ពីលើ South Lake Tahoe៖ ទឹកពណ៌ខៀវនៅខាងក្រោមឆ្ងាយ កំពូលភ្នំព្រិល និងព្រៃស្រល់នៅជុំវិញ។',
  'ខ្សែកាបចេញដំណើរពីភូមិ Heavenly Village ហើយឡើងប្រហែល ២,៤ ម៉ាយ ទៅលើភ្នំ ក្នុងទូអង្គុយបាន ៨ នាក់។ ពាក់កណ្ដាលផ្លូវ មានវេទិកាមើលទេសភាពធំមួយ នៅកម្ពស់ ៩១២៣ ហ្វីត អាចមើលឃើញបឹងទាំងមូល។',
  'នៅលើកំពូលមាន Tamarack Lodge ដែលមានអាហារ និងបារ ព្រមទាំងផ្លូវដើរ និងខ្សែកាបរបស់រមណីយដ្ឋាន Heavenly Mountain Resort ដែលស្ថិតនៅលើព្រំដែនរដ្ឋ California និង Nevada តែម្តង។']),
('Lake Tahoe','lake-tahoe-shore','Lake Tahoe Shore','មាត់បឹង Lake Tahoe','South Lake Tahoe',_nv('lake-tahoe-shore',10),
 ['Down at the water: calm blue lake, snowy mountains across the bay, a pier and a lakeside table.',
  'Lake Tahoe is the largest alpine lake in North America, sitting at about 6,225 feet. It is 22 miles long and 12 miles wide, and its deepest point is 1,645 feet, making it the second deepest lake in the United States after Crater Lake.',
  'About two-thirds of the shore is in California and one-third in Nevada. The water is famous for being very clear.'],
 ['នៅមាត់ទឹក៖ បឹងពណ៌ខៀវស្ងប់ស្ងាត់ ភ្នំព្រិលនៅម្ខាងឈូងសមុទ្រ ស្ពានផែ និងតុនៅមាត់បឹង។',
  'Lake Tahoe ជាបឹងលើភ្នំខ្ពស់ធំជាងគេបំផុតនៅអាមេរិកខាងជើង ស្ថិតនៅកម្ពស់ប្រហែល ៦២២៥ ហ្វីត។ វាមានប្រវែង ២២ ម៉ាយ ទទឹង ១២ ម៉ាយ ហើយកន្លែងជ្រៅបំផុតគឺ ១៦៤៥ ហ្វីត ដែលធ្វើឱ្យវាជាបឹងជ្រៅលំដាប់ទីពីរនៅសហរដ្ឋអាមេរិក បន្ទាប់ពី Crater Lake។',
  'ប្រហែលពីរភាគបីនៃមាត់បឹងនៅក្នុងរដ្ឋ California និងមួយភាគបីនៅរដ្ឋ Nevada។ ទឹករបស់វាល្បីថាថ្លាខ្លាំងណាស់។']),
('Virginia City','virginia-city-c-street','C Street, Virginia City','ផ្លូវ C ទីក្រុង Virginia City','Virginia City, Nevada',_nv('virginia-city-c-street',22),
 ['C Street is the main street of Virginia City: wooden sidewalks, old brick and false-front buildings, saloons, shops and old fire houses.',
  'Virginia City was founded in 1859, when the Comstock Lode was discovered here. It was the first major silver strike in the United States and one of the richest in the country’s history, and the town became a world-famous boomtown almost overnight.',
  'Young Samuel Clemens worked here as a reporter for the Territorial Enterprise newspaper, and it was here that he first signed his name “Mark Twain” in 1863. Today the whole area is a National Historic Landmark, and people come for its saloons, shops, museums and Old West buildings.'],
 ['ផ្លូវ C ជាផ្លូវធំរបស់ទីក្រុង Virginia City៖ ចិញ្ចើមផ្លូវធ្វើពីឈើ អគារឥដ្ឋចាស់ៗ និងអគារមុខក្លែងបែប Old West ហាងស្រា ហាងលក់ទំនិញ និងស្ថានីយពន្លត់អគ្គិភ័យចាស់ៗ។',
  'ទីក្រុង Virginia City ត្រូវបានបង្កើតឡើងក្នុងឆ្នាំ ១៨៥៩ នៅពេលរកឃើញរ៉ែ Comstock Lode នៅទីនេះ។ វាជាការរកឃើញរ៉ែប្រាក់ធំដំបូងគេនៅសហរដ្ឋអាមេរិក និងជាការរកឃើញដ៏សម្បូរបែបបំផុតមួយក្នុងប្រវត្តិសាស្ត្រប្រទេស ហើយទីក្រុងនេះក្លាយជាទីក្រុងរីកចម្រើនល្បីល្បាញទូទាំងពិភពលោកស្ទើរតែមួយយប់។',
  'Samuel Clemens វ័យក្មេង ធ្លាប់ធ្វើការជាអ្នកយកព័ត៌មានឱ្យកាសែត Territorial Enterprise នៅទីនេះ ហើយនៅទីនេះហើយ ដែលគាត់ចុះឈ្មោះថា «Mark Twain» ជាលើកដំបូងក្នុងឆ្នាំ ១៨៦៣។ សព្វថ្ងៃ តំបន់ទាំងមូលជាតំបន់ប្រវត្តិសាស្ត្រជាតិ (National Historic Landmark) ហើយមនុស្សមកលេងហាងស្រា ហាងទំនិញ សារមន្ទីរ និងអគារបែប Old West។']),
('Virginia City','st-mary-in-the-mountains','St. Mary in the Mountains','វិហារ St. Mary in the Mountains','Virginia City, Nevada',_nv('st-mary-in-the-mountains',12),
 ['The tall brick church with the white steeple is St. Mary in the Mountains, the best-known building in Virginia City.',
  'The church was first built in 1868 for the town’s large Irish mining community. It was badly damaged in the Great Fire of 1875, which burned most of Virginia City, and was rebuilt in 1876. A plaque high on the front still reads “Built 1868. Burned 1875. Rebuilt 1876.”',
  'It is known as Nevada’s oldest Catholic church and is still open for services, with a small museum inside. In my photos you can also see the inside of the church and an old steam engine with the steeple behind it.'],
 ['វិហារឥដ្ឋខ្ពស់ដែលមានកំពូលពណ៌ស គឺ St. Mary in the Mountains ដែលជាអគារល្បីបំផុតនៅទីក្រុង Virginia City។',
  'វិហារនេះត្រូវបានសាងសង់ដំបូងក្នុងឆ្នាំ ១៨៦៨ សម្រាប់សហគមន៍អ្នករុករ៉ែជនជាតិអៀរឡង់ដ៏ធំរបស់ទីក្រុង។ វាត្រូវបានខូចខាតយ៉ាងធ្ងន់ធ្ងរក្នុងអគ្គិភ័យដ៏ធំឆ្នាំ ១៨៧៥ ដែលបានឆេះទីក្រុង Virginia City ភាគច្រើន ហើយត្រូវបានសាងសង់ឡើងវិញក្នុងឆ្នាំ ១៨៧៦។ ផ្លាកមួយនៅខ្ពស់ខាងមុខ នៅតែសរសេរថា «សាងសង់ ១៨៦៨។ ឆេះ ១៨៧៥។ សាងសង់ឡើងវិញ ១៨៧៦»។',
  'វាត្រូវបានគេស្គាល់ថាជាវិហារកាតូលិកចំណាស់ជាងគេបំផុតនៅរដ្ឋ Nevada ហើយនៅតែបើកសម្រាប់ពិធីសាសនា ព្រមទាំងមានសារមន្ទីរតូចមួយនៅខាងក្នុង។ ក្នុងរូបថតរបស់ខ្ញុំ អ្នកក៏អាចឃើញខាងក្នុងវិហារ និងក្បាលរថភ្លើងចំហាយចាស់មួយ ដែលមានកំពូលវិហារនៅខាងក្រោយ។']),
('Virginia City','ponderosa-mine-tour','Underground Mine Tour','ដំណើរទស្សនារ៉ែក្រោមដី','Virginia City, Nevada',_nv('ponderosa-mine-tour',8),
 ['Walking underground into an old Comstock mine: timber-lined tunnels, mine carts, tools and old equipment.',
  'The tour starts behind the bar of the Ponderosa Saloon on C Street, in the old Bank of California building, where you can also see the bank’s 1860s walk-in vault. From there a tunnel leads into the Best & Belcher mine, which was dug in the late 1860s.',
  'The guided tour takes about 25 minutes and shows tunnels, shafts and more than 300 pieces of old mining equipment. It stays cool underground all year.'],
 ['ដើរចូលក្រោមដី ទៅក្នុងអណ្តូងរ៉ែ Comstock ចាស់មួយ៖ រូងទ្រដោយឈើ រទេះរ៉ែ ឧបករណ៍ និងគ្រឿងចក្រចាស់ៗ។',
  'ដំណើរទស្សនាចាប់ផ្តើមនៅខាងក្រោយបាររបស់ហាង Ponderosa Saloon លើផ្លូវ C ក្នុងអគារធនាគារ Bank of California ចាស់ ដែលអ្នកអាចមើលទូដែកធំរបស់ធនាគារពីទសវត្សរ៍ ១៨៦០ ផងដែរ។ ពីទីនោះ មានរូងមួយនាំចូលទៅក្នុងអណ្តូងរ៉ែ Best & Belcher ដែលត្រូវបានជីកនៅចុងទសវត្សរ៍ ១៨៦០។',
  'ដំណើរទស្សនាមានអ្នកណែនាំ ចំណាយពេលប្រហែល ២៥ នាទី បង្ហាញរូង អណ្តូង និងគ្រឿងចក្ររុករ៉ែចាស់ៗជាង ៣០០។ ក្រោមដីត្រជាក់ពេញមួយឆ្នាំ។']),
('Virginia City','virginia-city-saloons','Old Saloons & Old Things','ហាងស្រាចាស់ និងរបស់បុរាណ','Virginia City, Nevada',_nv('virginia-city-saloons',9),
 ['Inside the old saloons of Virginia City: deer and elk heads on the walls, brass lamps, long wooden bars and pressed-tin ceilings.',
  'Around town there are old things everywhere too: a mail coach, a big-wheel bicycle, an old delivery bike and an old map of the Comstock mines. They help show what life was like in the mining boom of the 1860s and 1870s.'],
 ['ខាងក្នុងហាងស្រាចាស់ៗនៃទីក្រុង Virginia City៖ ក្បាលសត្វក្តាន់នៅលើជញ្ជាំង ចង្កៀងស្ពាន់ បារឈើវែងៗ និងពិដានដែកសន្លឹកមានក្បាច់។',
  'ជុំវិញទីក្រុង ក៏មានរបស់បុរាណគ្រប់ទីកន្លែងដែរ៖ រទេះដឹកសំបុត្រ កង់កង់ធំ កង់ដឹកជញ្ជូនចាស់ និងផែនទីចាស់នៃអណ្តូងរ៉ែ Comstock។ របស់ទាំងនេះជួយបង្ហាញពីជីវិតក្នុងសម័យរីកចម្រើននៃការរុករ៉ែ ក្នុងទសវត្សរ៍ ១៨៦០ និង ១៨៧០។']),
('Virginia City','virginia-city-streets','Hills & Streets of Virginia City','ភ្នំ និងផ្លូវនៃទីក្រុង Virginia City','Virginia City, Nevada',_nv('virginia-city-streets',18),
 ['Virginia City is built on a steep mountainside, so every street climbs or drops, with wide views over the desert hills.',
  'The town sits high on Mount Davidson in the Virginia Range. Side streets are lined with old wooden houses, churches and brick buildings, many rebuilt after the Great Fire of 1875.'],
 ['ទីក្រុង Virginia City សាងសង់នៅលើជម្រាលភ្នំចោត ដូច្នេះផ្លូវគ្រប់ខ្សែឡើង ឬចុះ ហើយមានទេសភាពធំទូលាយលើភ្នំវាលខ្សាច់។',
  'ទីក្រុងនេះស្ថិតនៅខ្ពស់លើភ្នំ Mount Davidson ក្នុងជួរភ្នំ Virginia Range។ តាមផ្លូវតូចៗ មានផ្ទះឈើចាស់ៗ វិហារ និងអគារឥដ្ឋ ដែលភាគច្រើនសាងសង់ឡើងវិញក្រោយអគ្គិភ័យដ៏ធំឆ្នាំ ១៨៧៥។']),
('Carson City','nevada-state-capitol','Nevada State Capitol','អគាររដ្ឋសភា Nevada','Carson City, Nevada',_nv('nevada-state-capitol',8),
 ['The sandstone building with the silver dome is the Nevada State Capitol in Carson City.',
  'It was built from April 1870 to May 1871, designed by Joseph Gosling, with sandstone from a quarry at the Nevada State Prison just outside town. Its silver-colored dome rises about 120 feet. The dome was not made of silver: it was covered in tin and first painted red, then painted silver.',
  'Carson City was founded in 1858 by Abraham Curry, who set aside 10 acres in the middle of town for a future capitol. The city is named after the scout Kit Carson, and it became Nevada’s capital when Nevada became a state in 1864.'],
 ['អគារថ្មភក់ដែលមានដំបូលមូលពណ៌ប្រាក់ គឺអគាររដ្ឋសភា (State Capitol) នៃរដ្ឋ Nevada នៅទីក្រុង Carson City។',
  'វាត្រូវបានសាងសង់ពីខែមេសា ឆ្នាំ ១៨៧០ ដល់ខែឧសភា ឆ្នាំ ១៨៧១ រចនាដោយ Joseph Gosling ដោយប្រើថ្មភក់ពីកន្លែងយកថ្មនៅពន្ធនាគាររដ្ឋ Nevada ក្បែរទីក្រុង។ ដំបូលមូលពណ៌ប្រាក់របស់វាខ្ពស់ប្រហែល ១២០ ហ្វីត។ ដំបូលនេះមិនមែនធ្វើពីប្រាក់ទេ៖ វាគ្របដោយសំណប៉ាហាំង ហើយលាបពណ៌ក្រហមមុនដំបូង រួចទើបលាបពណ៌ប្រាក់។',
  'ទីក្រុង Carson City ត្រូវបានបង្កើតក្នុងឆ្នាំ ១៨៥៨ ដោយលោក Abraham Curry ដែលបានទុកដី ១០ អា នៅកណ្ដាលទីក្រុង សម្រាប់អគាររដ្ឋសភានាពេលអនាគត។ ទីក្រុងនេះដាក់ឈ្មោះតាមអ្នកនាំផ្លូវ Kit Carson ហើយបានក្លាយជារាជធានីរដ្ឋ Nevada នៅពេល Nevada ក្លាយជារដ្ឋមួយក្នុងឆ្នាំ ១៨៦៤។']),
('Carson City','carson-city-downtown','Downtown Carson City','កណ្ដាលទីក្រុង Carson City','Carson City, Nevada',_nv('carson-city-downtown',12),
 ['Around downtown Carson City: City Hall with its flags, quiet tree-lined streets, old buildings, an old courtroom and a map of Nevada’s counties.',
  'Carson City is Nevada’s small state capital, about 30 miles south of Reno in Eagle Valley at the foot of the Sierra Nevada. Its old center is easy to walk, with historic buildings close to the Capitol.'],
 ['ជុំវិញកណ្ដាលទីក្រុង Carson City៖ សាលាក្រុងជាមួយទង់ជាតិ ផ្លូវស្ងាត់ៗមានដើមឈើ អគារចាស់ៗ បន្ទប់តុលាការចាស់មួយ និងផែនទីខេត្តនានារបស់រដ្ឋ Nevada។',
  'Carson City ជារាជធានីតូចរបស់រដ្ឋ Nevada ស្ថិតនៅប្រហែល ៣០ ម៉ាយ ខាងត្បូងទីក្រុង Reno ក្នុងជ្រលង Eagle Valley នៅជើងភ្នំ Sierra Nevada។ កណ្ដាលទីក្រុងចាស់ងាយស្រួលដើរ មានអគារប្រវត្តិសាស្ត្រនៅជិតអគាររដ្ឋសភា។']),
('On the way','gold-run-rest-area','Chinese Railroad Workers Memorial','វិមានរំលឹកកម្មករផ្លូវដែកចិន','Gold Run, California',['nv-gold-run-rest-area-2.jpg','nv-gold-run-rest-area-1.jpg','nv-gold-run-rest-area-3.jpg'],
 ['A memorial stone at the Gold Run rest area on Interstate 80 in Placer County, California, on the drive over the Sierra to Reno.',
  'The plaque says the track of the transcontinental railroad is about 1,000 feet away, and that in 1865 thousands of Chinese from Kwangtung (Guangdong) Province were recruited to build it for Charles Crocker of the Central Pacific Railroad. The stone is dedicated to their memory.',
  'It was placed on July 3, 2009, by the California Department of Transportation and the Placer County Historical Society. Chinese workers made up most of the Central Pacific workforce that pushed the railroad over the Sierra Nevada.'],
 ['ថ្មរំលឹកមួយនៅកន្លែងសម្រាក Gold Run លើផ្លូវហាយវេ Interstate 80 ខេត្ត Placer រដ្ឋ California តាមផ្លូវឆ្លងភ្នំ Sierra ទៅ Reno។',
  'ផ្លាកនោះសរសេរថា ផ្លូវដែកឆ្លងទ្វីបនៅឆ្ងាយប្រហែល ១០០០ ហ្វីតពីទីនេះ ហើយថានៅឆ្នាំ ១៨៦៥ ជនជាតិចិនរាប់ពាន់នាក់មកពីខេត្ត Kwangtung (ក្វាងទុង) ត្រូវបានជ្រើសរើសមកសាងសង់វា សម្រាប់លោក Charles Crocker នៃក្រុមហ៊ុនផ្លូវដែក Central Pacific។ ថ្មនេះឧទ្ទិសដល់ការចងចាំពួកគេ។',
  'វាត្រូវបានដាក់នៅថ្ងៃទី ៣ ខែកក្កដា ឆ្នាំ ២០០៩ ដោយក្រសួងដឹកជញ្ជូនរដ្ឋ California និងសមាគមប្រវត្តិសាស្ត្រខេត្ត Placer។ កម្មករចិនជាកម្លាំងពលកម្មភាគច្រើនរបស់ Central Pacific ដែលបានសាងសង់ផ្លូវដែកឆ្លងកាត់ភ្នំ Sierra Nevada។']),
('On the way','sierra-highways','Sierra Highways','ផ្លូវហាយវេភ្នំ Sierra','Sierra Nevada',_nv('sierra-highways',10),
 ['Driving through the Sierra Nevada: tall pine forests, trucks climbing the grades and ski runs cut into the mountains.',
  'The highways between California, Lake Tahoe and Reno cross some of the highest passes of the Sierra Nevada. In late May there is still snow on the high slopes while the valleys below are green.'],
 ['បើកបរកាត់ជួរភ្នំ Sierra Nevada៖ ព្រៃស្រល់ខ្ពស់ៗ ឡានដឹកទំនិញឡើងភ្នំ និងផ្លូវជិះស្គីកាត់លើភ្នំ។',
  'ផ្លូវហាយវេរវាងរដ្ឋ California បឹង Lake Tahoe និង Reno ឆ្លងកាត់ច្រកភ្នំខ្ពស់បំផុតមួយចំនួននៃជួរភ្នំ Sierra Nevada។ នៅចុងខែឧសភា នៅតែមានព្រិលលើជម្រាលភ្នំខ្ពស់ ខណៈជ្រលងខាងក្រោមពណ៌បៃតង។']),
('On the way','high-desert-views','Geiger Grade & High Desert','ផ្លូវ Geiger Grade និងវាលខ្សាច់ខ្ពស់','Between Reno & Virginia City',_nv('high-desert-views',11),
 ['Big views on the road between Reno and Virginia City: the whole Reno valley far below, dry hills, sagebrush and wide high-desert sky.',
  'The winding road up from Reno is the Geiger Grade (State Route 341). It began as a toll road built in 1862 by Davison Geiger and John Tilton, and it was the most direct way between the silver mines of the Comstock and the Reno area. Lookouts along the way show the city spread out across the valley.'],
 ['ទេសភាពធំៗតាមផ្លូវរវាង Reno និង Virginia City៖ ជ្រលង Reno ទាំងមូលនៅខាងក្រោមឆ្ងាយ ភ្នំស្ងួត រុក្ខជាតិ sagebrush និងមេឃធំទូលាយនៃវាលខ្សាច់ខ្ពស់។',
  'ផ្លូវកោងៗឡើងពី Reno គឺផ្លូវ Geiger Grade (ផ្លូវរដ្ឋលេខ ៣៤១)។ វាចាប់ផ្តើមជាផ្លូវបង់ថ្លៃ សាងសង់ក្នុងឆ្នាំ ១៨៦២ ដោយលោក Davison Geiger និង John Tilton ហើយជាផ្លូវត្រង់បំផុតរវាងអណ្តូងរ៉ែប្រាក់ Comstock និងតំបន់ Reno។ កន្លែងឈប់មើលទេសភាពតាមផ្លូវ បង្ហាញទីក្រុងលាតសន្ធឹងពេញជ្រលង។']),
('On the way','green-golden-hills','Green & Golden Hills','ភ្នំបៃតង និងពណ៌មាស','On the way to Reno',['road-10.jpg','road-16.jpg','road-13.jpg','road-11.jpg','road-12.jpg','road-17.jpg'],
 ['Rolling hills beside the freeway: green in one place, golden in another, dotted with oak and pine trees.',
  'In spring the grass on the California foothills is still green, and it turns golden as the dry summer comes. Oaks grow on the lower hills and pines take over higher up toward the Sierra.'],
 ['ភ្នំរលកៗក្បែរផ្លូវធំ៖ កន្លែងខ្លះពណ៌បៃតង កន្លែងខ្លះពណ៌មាស មានដើមឈើ និងដើមស្រល់ពាសពេញ។',
  'នៅរដូវផ្ការីក ស្មៅលើភ្នំតូចៗនៃរដ្ឋ California នៅតែពណ៌បៃតង ហើយប្រែជាពណ៌មាសពេលរដូវក្តៅស្ងួតមកដល់។ ដើមអូកដុះលើភ្នំទាប ហើយដើមស្រល់ដុះច្រើននៅខ្ពស់ឡើងទៅរកភ្នំ Sierra។']),
('On the way','wetlands-open-sky','Wetlands & Open Sky','វាលភក់ និងមេឃធំទូលាយ','On the way to Reno',['road-2.jpg','road-14.jpg','road-1.jpg'],
 ['Flat marshes, pools of water, wind turbines far away and a huge sky full of clouds.',
  'Low, flat wetlands like these are home to many water birds, and the open land gives a huge view of the sky and clouds.'],
 ['វាលភក់រាបស្មើ ស្រះទឹក ម៉ាស៊ីនខ្យល់នៅឆ្ងាយ និងមេឃធំទូលាយពេញដោយពពក។',
  'វាលភក់រាបទាបបែបនេះ ជាជម្រករបស់សត្វស្លាបទឹកជាច្រើន ហើយដីទំនេរធំទូលាយ ផ្តល់ទេសភាពមេឃ និងពពកដ៏ធំ។']),
('On the way','snowy-mountains','Snowy Mountains','ភ្នំគ្របដោយព្រិល','On the way to Reno',['road-4.jpg','road-5.jpg','road-6.jpg'],
 ['Long white ridges rise above towns, ranches and green neighborhoods.',
  'The snow on these ridges melts slowly through spring and summer and feeds the rivers that the towns below depend on.'],
 ['ជួរភ្នំពណ៌សវែងៗ ឡើងខ្ពស់ពីលើទីក្រុង កសិដ្ឋាន និងសង្កាត់ពណ៌បៃតង។',
  'ព្រិលលើជួរភ្នំទាំងនេះរលាយបន្តិចម្តងៗ ពេញរដូវផ្ការីក និងរដូវក្តៅ ហើយផ្គត់ផ្គង់ទឹកដល់ទន្លេ ដែលទីក្រុងខាងក្រោមពឹងផ្អែក។']),
('On the way','roads-and-signs','Roads & Signs','ផ្លូវ និងស្លាកសញ្ញា','On the way to Reno',['road-3.jpg','road-8.jpg','road-7.jpg','road-15.jpg','road-9.jpg'],
 ['Winding mountain roads, curve signs, a quiet exit and the signs pointing to U.S. 50 and South Lake Tahoe.',
  'U.S. Route 50 is one of the roads that climbs over the mountains to South Lake Tahoe, with sharp curves and big views along the way.'],
 ['ផ្លូវភ្នំកោងៗ ស្លាកសញ្ញាវេន ច្រកចេញស្ងាត់ និងស្លាកសញ្ញាទៅ U.S. 50 និង South Lake Tahoe។',
  'ផ្លូវ U.S. Route 50 គឺជាផ្លូវមួយដែលឡើងឆ្លងភ្នំទៅ South Lake Tahoe មានផ្លូវវេនចោតៗ និងទេសភាពធំៗតាមផ្លូវ។'])]
RLOC={'In Reno':'Reno, Nevada','Lake Tahoe':'Lake Tahoe','Virginia City':'Virginia City, Nevada','Carson City':'Carson City, Nevada','On the way':'on the way to Reno'}
def _loc(s_,sl): return 'Gold Run, California' if sl=='gold-run-rest-area' else RLOC[s_]
def _ps(x): return [x] if isinstance(x,str) else x

# Longer history (owner asked for more, 2026-12-24). Appended after each place's text.
EXT={
'reno-arch':([
 'How Reno began: in 1859 a man named Fuller built a bridge over the Truckee River here, and in 1861 Myron Lake bought it and the spot became known as Lake’s Crossing. When the Central Pacific Railroad came through, Lake gave land for a station, and on May 9, 1868 the railroad sold the first town lots. The town was named after Jesse Lee Reno, a Union general killed in the Civil War in 1862, who never came to Nevada.',
 'Reno became world-famous in 1931, when Nevada made gambling legal and cut the time needed to get a divorce to six weeks. Reno helped invent the big hotel-casino that is now copied all over the world.',
 'The arch has had its own ups and downs. In 1934 some people felt the slogan was old-fashioned, so it was taken down and replaced with just “Reno” in green neon, but people did not like the change. In 1963 a bigger arch with a turning star brought the slogan back. In 2009 its 2,076 old light bulbs were changed to LED bulbs that use much less power.'],
 ['ប្រវត្តិដើមនៃ Reno៖ នៅឆ្នាំ ១៨៥៩ បុរសម្នាក់ឈ្មោះ Fuller បានសង់ស្ពានឆ្លងទន្លេ Truckee នៅទីនេះ ហើយនៅឆ្នាំ ១៨៦១ លោក Myron Lake បានទិញវា ហើយកន្លែងនេះត្រូវបានគេស្គាល់ថា Lake’s Crossing។ ពេលផ្លូវដែក Central Pacific មកដល់ លោក Lake បានផ្តល់ដីសម្រាប់សង់ស្ថានីយ ហើយនៅថ្ងៃទី ៩ ខែឧសភា ឆ្នាំ ១៨៦៨ ក្រុមហ៊ុនផ្លូវដែកបានលក់ដីឡូតិ៍ទីក្រុងដំបូង។ ទីក្រុងនេះដាក់ឈ្មោះតាមលោក Jesse Lee Reno ជាឧត្តមសេនីយ៍ខាងសហភាព ដែលបានស្លាប់ក្នុងសង្គ្រាមស៊ីវិលឆ្នាំ ១៨៦២ ហើយមិនដែលមក Nevada ទេ។',
  'Reno ល្បីទូទាំងពិភពលោកនៅឆ្នាំ ១៩៣១ ពេលរដ្ឋ Nevada អនុញ្ញាតល្បែងស៊ីសងស្របច្បាប់ ហើយកាត់បន្ថយពេលវេលាត្រូវការដើម្បីលែងលះមកត្រឹម ៦ សប្តាហ៍។ Reno បានជួយបង្កើតគំរូសណ្ឋាគារ-កាស៊ីណូធំៗ ដែលឥឡូវគេយកតម្រាប់ទូទាំងពិភពលោក។',
  'ខ្លោងទ្វារនេះក៏មានរឿងរ៉ាវរបស់វាដែរ។ នៅឆ្នាំ ១៩៣៤ មនុស្សខ្លះយល់ថាពាក្យស្លោកនេះហួសសម័យ ដូច្នេះគេដកវាចេញ ហើយដាក់តែពាក្យ «Reno» ជាភ្លើងនីអុងពណ៌បៃតង ប៉ុន្តែមនុស្សមិនចូលចិត្តការផ្លាស់ប្តូរនេះទេ។ នៅឆ្នាំ ១៩៦៣ ខ្លោងទ្វារធំជាងមុន ដែលមានផ្កាយវិល បាននាំពាក្យស្លោកមកវិញ។ នៅឆ្នាំ ២០០៩ អំពូលចាស់ៗចំនួន ២០៧៦ ត្រូវបានប្តូរទៅជាអំពូល LED ដែលប្រើថាមពលតិចជាងច្រើន។']),
'truckee-river':([
 'Long before the city, the Washoe and Paiute people lived in this valley, called the Truckee Meadows. The river was the reason Reno grew here: travelers on their way to the California gold fields, and later to the silver mines of Virginia City, needed a place to cross it.',
 'The river is also a lifeline for nature. It is the only big source of water for Pyramid Lake, and it helps protect two rare fish there: the endangered cui-ui and the threatened Lahontan cutthroat trout.',
 'For much of the 1900s Reno was known as the “divorce capital” of America, and the story of rings thrown from the Virginia Street Bridge spread around the world on postcards and in films, even though historians are not sure how often it really happened.'],
 ['យូរមុនពេលមានទីក្រុង ជនជាតិ Washoe និង Paiute បានរស់នៅក្នុងជ្រលងនេះ ដែលហៅថា Truckee Meadows។ ទន្លេនេះជាមូលហេតុដែល Reno រីកចម្រើននៅទីនេះ៖ អ្នកធ្វើដំណើរទៅកាន់កន្លែងរកមាសនៅ California និងក្រោយមកទៅអណ្តូងរ៉ែប្រាក់នៅ Virginia City ត្រូវការកន្លែងឆ្លងទន្លេ។',
  'ទន្លេនេះក៏ជាជីវិតសម្រាប់ធម្មជាតិដែរ។ វាជាប្រភពទឹកធំតែមួយគត់សម្រាប់បឹង Pyramid Lake ហើយជួយការពារត្រីកម្រពីរប្រភេទនៅទីនោះ៖ ត្រី cui-ui ដែលជិតផុតពូជ និងត្រី Lahontan cutthroat trout ដែលកំពុងរងការគំរាមកំហែង។',
  'អស់រយៈពេលជាច្រើនទសវត្សរ៍ក្នុងសតវត្សរ៍ទី ២០ Reno ត្រូវបានគេស្គាល់ថាជា «រាជធានីនៃការលែងលះ» របស់អាមេរិក ហើយរឿងបោះចិញ្ចៀនពីស្ពានផ្លូវ Virginia បានផ្សព្វផ្សាយទូទាំងពិភពលោក តាមកាតប៉ុស្តាល់ និងភាពយន្ត ទោះបីអ្នកប្រវត្តិសាស្ត្រមិនប្រាកដថាវាកើតឡើងញឹកញាប់ប៉ុណ្ណាក៏ដោយ។']),
'glass-whale':([
 'The artists say the whale is about family, our link with nature, time and space, and our duty to protect the environment. It was built in Sparks, right next to Reno.',
 'Being out in the open is hard on glass. By early 2022 about a quarter of the panels had been broken, mostly on the baby whale and the low parts people can reach or climb, so the artists took panels off and repaired the sculpture with new glass and lights.',
 'In the same plaza stands BELIEVE, a giant word sculpture that was also first shown at Burning Man, in 2013. Reno has more than 300 public artworks, and many came from the festival.'],
 ['សិល្បករនិយាយថា ត្រីបាឡែននេះនិយាយពីគ្រួសារ ទំនាក់ទំនងរបស់យើងជាមួយធម្មជាតិ ពេលវេលា និងលំហ និងកាតព្វកិច្ចការពារបរិស្ថាន។ វាត្រូវបានសាងសង់នៅទីក្រុង Sparks ជាប់នឹង Reno។',
  'ការនៅខាងក្រៅពិបាកសម្រាប់កញ្ចក់។ ដល់ដើមឆ្នាំ ២០២២ បន្ទះកញ្ចក់ប្រហែលមួយភាគបួនបានបែក ភាគច្រើននៅលើកូនត្រីបាឡែន និងផ្នែកទាបៗដែលមនុស្សអាចឈោងដល់ ឬឡើងលើ ដូច្នេះសិល្បករបានដោះបន្ទះកញ្ចក់ចេញ ហើយជួសជុលរូបចម្លាក់ជាមួយកញ្ចក់ និងភ្លើងថ្មី។',
  'នៅទីលានដដែល មានរូបចម្លាក់អក្សរយក្ស BELIEVE ដែលក៏បានដាក់តាំងលើកដំបូងនៅ Burning Man ក្នុងឆ្នាំ ២០១៣។ Reno មានស្នាដៃសិល្បៈសាធារណៈជាង ៣០០ ហើយច្រើនមកពីពិធីបុណ្យនេះ។']),
'bowling-stadium':([
 'It took three years to build and cost $47.5 million. It was first planned with 80 lanes, but the builders forgot a center aisle for teams to walk out, so the two middle lanes were turned into an aisle. The pro shop is still called “Lane 81” today.',
 'When it opened in 1995 it welcomed about 100,000 members of the American Bowling Congress for their 100th anniversary. The stadium has also been used as a filming place for bowling scenes in movies.'],
 ['វាចំណាយពេលបីឆ្នាំដើម្បីសាងសង់ និងចំណាយអស់ ៤៧,៥ លានដុល្លារ។ ដំបូងគេគ្រោងធ្វើផ្លូវប៊ូលីង ៨០ ប៉ុន្តែអ្នកសាងសង់ភ្លេចធ្វើផ្លូវដើរកណ្ដាលសម្រាប់ក្រុមដើរចេញ ដូច្នេះផ្លូវកណ្ដាលពីរត្រូវបានប្តូរជាផ្លូវដើរ។ ហាងលក់ឧបករណ៍នៅតែមានឈ្មោះថា «Lane 81» រហូតមកដល់សព្វថ្ងៃ។',
  'ពេលបើកក្នុងឆ្នាំ ១៩៩៥ វាបានស្វាគមន៍សមាជិកប្រហែល ១០០,០០០ នាក់នៃ American Bowling Congress សម្រាប់ខួបលើកទី ១០០ របស់ពួកគេ។ កីឡដ្ឋាននេះក៏ត្រូវបានប្រើជាកន្លែងថតឈុតប៊ូលីងក្នុងភាពយន្តផងដែរ។']),
'downtown-streets':([
 'Nevada made gambling legal on March 19, 1931, during the Great Depression, to bring money into the state. Big hotel-casinos grew up along Virginia Street, and downtown Reno became the model for casino resorts around the world.'],
 ['រដ្ឋ Nevada បានធ្វើឱ្យល្បែងស៊ីសងស្របច្បាប់នៅថ្ងៃទី ១៩ ខែមីនា ឆ្នាំ ១៩៣១ ក្នុងអំឡុងវិបត្តិសេដ្ឋកិច្ចធំ ដើម្បីនាំលុយចូលរដ្ឋ។ សណ្ឋាគារ-កាស៊ីណូធំៗបានកើតឡើងតាមផ្លូវ Virginia ហើយកណ្ដាលទីក្រុង Reno បានក្លាយជាគំរូសម្រាប់រមណីយដ្ឋានកាស៊ីណូនៅជុំវិញពិភពលោក។']),
'city-views':([
 'Reno started as a small railroad town of about 1,000 people in 1870 and became an official city in 1903. Today it is a tourist city known for casinos and for being close to Lake Tahoe and the Sierra Nevada.'],
 ['Reno ចាប់ផ្តើមជាទីប្រជុំជនផ្លូវដែកតូចមួយ មានមនុស្សប្រហែល ១០០០ នាក់នៅឆ្នាំ ១៨៧០ ហើយក្លាយជាទីក្រុងផ្លូវការនៅឆ្នាំ ១៩០៣។ សព្វថ្ងៃ វាជាទីក្រុងទេសចរណ៍ ល្បីដោយកាស៊ីណូ និងនៅជិតបឹង Lake Tahoe និងជួរភ្នំ Sierra Nevada។']),
'heavenly-gondola':([
 'Heavenly opened as “Heavenly Valley” on December 15, 1955, with just one chairlift and a few rope tows. An aerial tram was added in 1962, which opened the mountain to sightseeing all year round.',
 'The gondola itself opened in 2000 and cost about $10 million. It linked the ski area straight to the middle of South Lake Tahoe, and Heavenly Village was built around its base. Since 2002 the resort has been owned by Vail Resorts.',
 'Today Heavenly has 97 runs and 30 lifts spread across California and Nevada. Its top reaches 10,067 feet, the highest of all the Lake Tahoe ski resorts, and from the deck you can see the whole Tahoe Basin, the Desolation Wilderness and the Carson Valley.'],
 ['Heavenly បានបើកក្រោមឈ្មោះ «Heavenly Valley» នៅថ្ងៃទី ១៥ ខែធ្នូ ឆ្នាំ ១៩៥៥ ដោយមានតែកៅអីខ្សែកាបមួយ និងខ្សែពួរអូសពីរបី។ ខ្សែកាបធំ (aerial tram) ត្រូវបានបន្ថែមក្នុងឆ្នាំ ១៩៦២ ដែលបើកភ្នំនេះសម្រាប់ទស្សនាទេសភាពពេញមួយឆ្នាំ។',
  'ខ្សែកាប gondola ខ្លួនឯងបានបើកក្នុងឆ្នាំ ២០០០ ហើយចំណាយប្រហែល ១០ លានដុល្លារ។ វាភ្ជាប់តំបន់ជិះស្គីត្រង់ទៅកណ្ដាលទីក្រុង South Lake Tahoe ហើយភូមិ Heavenly Village ត្រូវបានសាងសង់ជុំវិញជើងរបស់វា។ ចាប់ពីឆ្នាំ ២០០២ រមណីយដ្ឋាននេះជាកម្មសិទ្ធិរបស់ក្រុមហ៊ុន Vail Resorts។',
  'សព្វថ្ងៃ Heavenly មានផ្លូវជិះស្គី ៩៧ និងខ្សែកាប ៣០ នៅទាំងរដ្ឋ California និង Nevada។ កំពូលរបស់វាខ្ពស់ ១០០៦៧ ហ្វីត ខ្ពស់ជាងគេក្នុងចំណោមរមណីយដ្ឋានជិះស្គីទាំងអស់នៅ Lake Tahoe ហើយពីលើវេទិកា អ្នកអាចឃើញអាងទន្លេ Tahoe ទាំងមូល តំបន់ព្រៃ Desolation Wilderness និងជ្រលង Carson Valley។']),
'lake-tahoe-shore':([
 'The Washoe people have lived around the lake for thousands of years and see its water as sacred. Even the name “Tahoe” comes from the Washoe word for the lake, Dáʔaw, which simply means “the lake.”',
 'The first known sighting by an outsider was on February 14, 1844, by the explorer John C. Frémont and his mapmaker Charles Preuss, after Washoe men had told them about it. For about 100 years people argued over its English name, and for a while it was even called Lake Bigler.',
 'Mark Twain visited in the 1860s and wrote in his book “Roughing It” that it must surely be “the fairest picture the whole earth affords.” Some 63 streams flow into the lake, but only the Truckee River flows out.',
 'The lake holds about 39 trillion gallons of water. Its clarity is watched closely by scientists: in 1968 a white dinner plate could be seen 105 feet down, but by 1997 only 70 feet, mostly because of dirt and pollution washing in, and people now work hard to “keep Tahoe blue.”'],
 ['ជនជាតិ Washoe បានរស់នៅជុំវិញបឹងនេះរាប់ពាន់ឆ្នាំមកហើយ ហើយចាត់ទុកទឹករបស់វាថាពិសិដ្ឋ។ សូម្បីតែឈ្មោះ «Tahoe» ក៏មកពីពាក្យ Washoe សម្រាប់បឹងនេះ គឺ Dáʔaw ដែលមានន័យសាមញ្ញថា «បឹង»។',
  'ការឃើញដំបូងដែលគេដឹង ដោយមនុស្សមកពីខាងក្រៅ គឺនៅថ្ងៃទី ១៤ ខែកុម្ភៈ ឆ្នាំ ១៨៤៤ ដោយអ្នករុករក John C. Frémont និងអ្នកគូរផែនទីរបស់គាត់ Charles Preuss បន្ទាប់ពីបុរស Washoe បានប្រាប់ពួកគេពីបឹងនេះ។ អស់រយៈពេលប្រហែល ១០០ ឆ្នាំ មនុស្សបានជជែកគ្នាពីឈ្មោះអង់គ្លេសរបស់វា ហើយមួយរយៈ គេហៅវាថា Lake Bigler ទៀតផង។',
  'Mark Twain បានមកលេងនៅទសវត្សរ៍ ១៨៦០ ហើយបានសរសេរក្នុងសៀវភៅ «Roughing It» ថា វាប្រាកដជា «រូបភាពស្រស់ស្អាតបំផុតដែលផែនដីទាំងមូលមាន»។ មានស្ទឹងប្រហែល ៦៣ ហូរចូលបឹង ប៉ុន្តែមានតែទន្លេ Truckee មួយគត់ដែលហូរចេញ។',
  'បឹងនេះផ្ទុកទឹកប្រហែល ៣៩ ទ្រីលានហ្គាឡុង។ ភាពថ្លារបស់វាត្រូវបានអ្នកវិទ្យាសាស្ត្រតាមដានយ៉ាងដិតដល់៖ នៅឆ្នាំ ១៩៦៨ គេអាចមើលឃើញចានបាយពណ៌សនៅជម្រៅ ១០៥ ហ្វីត ប៉ុន្តែដល់ឆ្នាំ ១៩៩៧ ឃើញតែ ៧០ ហ្វីត ភាគច្រើនដោយសារដី និងការបំពុលហូរចូល ហើយមនុស្សឥឡូវខិតខំ «រក្សា Tahoe ឱ្យនៅពណ៌ខៀវ»។']),
'virginia-city-c-street':([
 'The town grew incredibly fast. Virginia City and nearby Gold Hill had about 4,000 people in 1862 and about 25,000 by the mid-1870s, making it one of the most important cities between Chicago and the West Coast. The wealth of the Comstock also helped Nevada become a state in 1864.',
 'In 1873 miners found the “Big Bonanza,” a huge body of rich ore about 1,200 feet underground in the Consolidated Virginia mine. By 1879 that mine had produced $61 million and its neighbor, the California mine, $44 million, and their four owners, the “Bonanza Kings,” became some of the richest men in America. So much Comstock silver reached world markets that it helped push the U.S. to stop treating silver as equal to gold in 1873.',
 'Early on October 26, 1875, a single lamp started the Great Fire. It burned for about nine hours and destroyed more than 2,000 buildings, but the town rebuilt very quickly, and most of the brick buildings on C Street today date from that rebuilding.',
 'After 1878 the ore began to run out, and many miners left for new strikes such as Bodie in California. By 1881 the Comstock was nearly worked out. Only about 800 people live in Virginia City today, but more than 2 million visitors come every year.'],
 ['ទីក្រុងនេះរីកចម្រើនលឿនមិនគួរឱ្យជឿ។ Virginia City និង Gold Hill ក្បែរនោះ មានមនុស្សប្រហែល ៤០០០ នាក់នៅឆ្នាំ ១៨៦២ និងប្រហែល ២៥,០០០ នាក់នៅពាក់កណ្ដាលទសវត្សរ៍ ១៨៧០ ដែលធ្វើឱ្យវាជាទីក្រុងសំខាន់បំផុតមួយរវាង Chicago និងឆ្នេរខាងលិច។ ទ្រព្យសម្បត្តិរបស់ Comstock ក៏បានជួយឱ្យ Nevada ក្លាយជារដ្ឋមួយក្នុងឆ្នាំ ១៨៦៤។',
  'នៅឆ្នាំ ១៨៧៣ អ្នករុករ៉ែបានរកឃើញ «Big Bonanza» ជាដុំរ៉ែសម្បូរដ៏ធំ នៅជម្រៅប្រហែល ១២០០ ហ្វីតក្រោមដី ក្នុងអណ្តូងរ៉ែ Consolidated Virginia។ ដល់ឆ្នាំ ១៨៧៩ អណ្តូងនោះបានផលិតបាន ៦១ លានដុល្លារ ហើយអណ្តូងជិតខាង California ៤៤ លានដុល្លារ ហើយម្ចាស់ទាំងបួននាក់ ហៅថា «ស្តេច Bonanza» បានក្លាយជាអ្នកមានបំផុតខ្លះនៅអាមេរិក។ ប្រាក់ពី Comstock ច្រើនពេកបានចូលទីផ្សារពិភពលោក រហូតជួយជំរុញឱ្យសហរដ្ឋអាមេរិកឈប់ចាត់ទុកប្រាក់ស្មើនឹងមាសក្នុងឆ្នាំ ១៨៧៣។',
  'ព្រឹកព្រលឹមថ្ងៃទី ២៦ ខែតុលា ឆ្នាំ ១៨៧៥ ចង្កៀងមួយបានបង្កអគ្គិភ័យដ៏ធំ។ វាឆេះប្រហែល ៩ ម៉ោង ហើយបំផ្លាញអគារជាង ២០០០ ប៉ុន្តែទីក្រុងបានសាងសង់ឡើងវិញយ៉ាងលឿន ហើយអគារឥដ្ឋភាគច្រើននៅលើផ្លូវ C សព្វថ្ងៃ គឺមកពីការសាងសង់ឡើងវិញនោះ។',
  'ក្រោយឆ្នាំ ១៨៧៨ រ៉ែចាប់ផ្តើមអស់ ហើយអ្នករុករ៉ែជាច្រើនបានចាកចេញទៅកន្លែងរកឃើញរ៉ែថ្មីៗ ដូចជា Bodie នៅ California។ ដល់ឆ្នាំ ១៨៨១ Comstock ស្ទើរតែអស់រ៉ែ។ សព្វថ្ងៃមានមនុស្សរស់នៅ Virginia City តែប្រហែល ៨០០ នាក់ ប៉ុន្តែមានភ្ញៀវជាង ២ លាននាក់មកលេងជារៀងរាល់ឆ្នាំ។']),
'st-mary-in-the-mountains':([
 'The very first Catholic church in Virginia City was built by Father Hugh Gallagher after he arrived in 1860, but a strong wind blew that simple building down within two years. The first brick church on this spot was built in 1868 under Father Patrick Manogue, and people called it the “Bonanza Church.”',
 'During the Great Fire of 1875, the mining millionaire John Mackay persuaded Father Manogue to let the church be blown up to slow the fire.',
 'The new church was built on the ruins of the old one in Victorian Gothic style, in brick with stone trim. Its spire was raised twelve and a half feet higher than before, and a pipe was added to spray water over the roof in case of another fire. It was dedicated by Bishop O’Connell on September 16, 1877. Its bell was the largest in the region, with a clapper that weighed one hundred pounds.'],
 ['វិហារកាតូលិកដំបូងបង្អស់នៅ Virginia City ត្រូវបានសាងសង់ដោយលោកបូជាចារ្យ Hugh Gallagher បន្ទាប់ពីគាត់មកដល់ក្នុងឆ្នាំ ១៨៦០ ប៉ុន្តែខ្យល់ខ្លាំងបានផ្តួលអគារសាមញ្ញនោះក្នុងរយៈពេលមិនដល់ពីរឆ្នាំ។ វិហារឥដ្ឋដំបូងនៅកន្លែងនេះ ត្រូវបានសាងសង់ក្នុងឆ្នាំ ១៨៦៨ ក្រោមការដឹកនាំរបស់លោកបូជាចារ្យ Patrick Manogue ហើយមនុស្សហៅវាថា «វិហារ Bonanza»។',
  'ក្នុងអំឡុងអគ្គិភ័យដ៏ធំឆ្នាំ ១៨៧៥ សេដ្ឋីរ៉ែ John Mackay បានបញ្ចុះបញ្ចូលលោកបូជាចារ្យ Manogue ឱ្យអនុញ្ញាតបំផ្ទុះវិហារ ដើម្បីបន្ថយល្បឿនភ្លើង។',
  'វិហារថ្មីត្រូវបានសាងសង់លើគំនរបាក់បែកនៃវិហារចាស់ តាមរចនាប័ទ្ម Victorian Gothic ធ្វើពីឥដ្ឋ និងតុបតែងដោយថ្ម។ កំពូលប៉មរបស់វាត្រូវបានលើកខ្ពស់ជាងមុន ១២ ហ្វីតកន្លះ ហើយមានបំពង់មួយសម្រាប់បាញ់ទឹកលើដំបូល ក្រែងមានអគ្គិភ័យទៀត។ វាត្រូវបានសម្ពោធដោយប៊ីស្សព O’Connell នៅថ្ងៃទី ១៦ ខែកញ្ញា ឆ្នាំ ១៨៧៧។ ជួងរបស់វាធំជាងគេក្នុងតំបន់ ដោយអណ្តាតជួងមានទម្ងន់មួយរយផោន។']),
'ponderosa-mine-tour':([
 'The Best & Belcher mine opened in 1869 and closed in 1917. It looked like a good bet but never really made money. Then in the 1970s the saloon owners found that its shaft ran through the hillside right behind their 1864 building, dug a tunnel to it, and started tours. As people joke, the mine finally became profitable 100 years later, as a tourist attraction.',
 'The Comstock rock was soft and broke easily, so ordinary wooden supports could not hold it. In 1860 a young German engineer, Philip Deidesheimer, invented “square-set timbering” at the Ophir Mine: a frame of wooden cubes, inspired by a honeycomb, that could hold up underground rooms of any size. He refused to patent it, and it made deep mining possible all over the world.',
 'Deep down, the mines were very hot and full of water, so huge pumps were needed. Adolph Sutro dug a drainage tunnel nearly four miles long through solid rock, which took eight years to finish. Miners used black powder at first, then dynamite after it was invented in 1866.',
 'The mines swallowed whole forests. Over about 20 years the Comstock used some 600 million board feet of lumber, all from the Sierra Nevada, and the writer Dan De Quille called the Comstock Lode “the tomb of the Sierras.”'],
 ['អណ្តូងរ៉ែ Best & Belcher បានបើកក្នុងឆ្នាំ ១៨៦៩ ហើយបិទក្នុងឆ្នាំ ១៩១៧។ វាហាក់ដូចជាមានសង្ឃឹម ប៉ុន្តែមិនដែលរកប្រាក់ចំណេញបានពិតប្រាកដទេ។ បន្ទាប់មកនៅទសវត្សរ៍ ១៩៧០ ម្ចាស់ហាងស្រាបានរកឃើញថា អណ្តូងរបស់វារត់កាត់ជម្រាលភ្នំនៅខាងក្រោយអគារឆ្នាំ ១៨៦៤ របស់ពួកគេ ក៏ជីករូងទៅដល់វា ហើយចាប់ផ្តើមដំណើរទស្សនា។ ដូចដែលមនុស្សនិយាយលេង អណ្តូងរ៉ែនេះទីបំផុតរកប្រាក់ចំណេញបាន ១០០ ឆ្នាំក្រោយមក ជាកន្លែងទេសចរណ៍។',
  'ថ្មនៅ Comstock ទន់ ហើយងាយបាក់ ដូច្នេះសសរឈើធម្មតាមិនអាចទ្រវាបានទេ។ នៅឆ្នាំ ១៨៦០ វិស្វករអាល្លឺម៉ង់វ័យក្មេងម្នាក់ឈ្មោះ Philip Deidesheimer បានបង្កើត «square-set timbering» នៅអណ្តូងរ៉ែ Ophir៖ គ្រោងឈើរាងគូប ដែលបានគំនិតពីសំបុកឃ្មុំ អាចទ្របន្ទប់ក្រោមដីទំហំប៉ុនណាក៏បាន។ គាត់បដិសេធមិនយកប៉ាតង់ ហើយវាធ្វើឱ្យការជីករ៉ែជ្រៅអាចធ្វើទៅបាននៅទូទាំងពិភពលោក។',
  'នៅជម្រៅខាងក្រោម អណ្តូងរ៉ែក្តៅខ្លាំង ហើយពេញដោយទឹក ដូច្នេះត្រូវការម៉ាស៊ីនបូមទឹកធំៗ។ លោក Adolph Sutro បានជីករូងបង្ហូរទឹកប្រវែងជិតបួនម៉ាយ កាត់ថ្មរឹង ដែលចំណាយពេលប្រាំបីឆ្នាំទើបរួចរាល់។ អ្នករុករ៉ែប្រើម្សៅខ្មៅពីដំបូង បន្ទាប់មកប្រើឌីណាមីត បន្ទាប់ពីវាត្រូវបានបង្កើតក្នុងឆ្នាំ ១៨៦៦។',
  'អណ្តូងរ៉ែបានស៊ីព្រៃឈើទាំងមូល។ ក្នុងរយៈពេលប្រហែល ២០ ឆ្នាំ Comstock បានប្រើឈើប្រហែល ៦០០ លាន board feet ដែលសុទ្ធតែមកពីភ្នំ Sierra Nevada ហើយអ្នកនិពន្ធ Dan De Quille បានហៅ Comstock Lode ថា «ផ្នូររបស់ភ្នំ Sierra»។']),
'virginia-city-saloons':([
 'After the Great Fire of 1875 the burned part of town was rebuilt almost completely by March 1876, so many of the saloon rooms you see today come from that time.',
 'The old vehicles and pictures around town remind visitors how the Comstock was connected to the outside world: by stagecoach and mail coach at first, and later by the Virginia & Truckee Railroad, which was started in 1869 to carry ore and bullion.'],
 ['ក្រោយអគ្គិភ័យដ៏ធំឆ្នាំ ១៨៧៥ ផ្នែកទីក្រុងដែលឆេះ ត្រូវបានសាងសង់ឡើងវិញស្ទើរតែទាំងស្រុងនៅខែមីនា ឆ្នាំ ១៨៧៦ ដូច្នេះបន្ទប់ហាងស្រាជាច្រើនដែលអ្នកឃើញសព្វថ្ងៃ មកពីសម័យនោះ។',
  'យានជំនិះចាស់ៗ និងរូបភាពជុំវិញទីក្រុង រំលឹកភ្ញៀវពីរបៀបដែល Comstock ភ្ជាប់ទៅពិភពខាងក្រៅ៖ ដំបូងដោយរទេះសេះដឹកអ្នកដំណើរ និងរទេះដឹកសំបុត្រ ហើយក្រោយមកដោយផ្លូវដែក Virginia & Truckee ដែលចាប់ផ្តើមសាងសង់ក្នុងឆ្នាំ ១៨៦៩ ដើម្បីដឹករ៉ែ និងដុំប្រាក់។']),
'virginia-city-streets':([
 'The Comstock Lode lies under the eastern slope of Mount Davidson, so the town was built right on top of the mines. The Virginia City Historic District, declared a National Historic Landmark in 1961, also includes Gold Hill, Silver City and Dayton, and it is one of only six such landmarks in Nevada.',
 'Among the old buildings is the brick Storey County Courthouse, finished in 1877 to replace the one destroyed in the 1875 fire. It is still in use today.'],
 ['Comstock Lode ស្ថិតនៅក្រោមជម្រាលខាងកើតនៃភ្នំ Mount Davidson ដូច្នេះទីក្រុងត្រូវបានសាងសង់នៅពីលើអណ្តូងរ៉ែតែម្តង។ តំបន់ប្រវត្តិសាស្ត្រ Virginia City ដែលត្រូវបានប្រកាសជា National Historic Landmark ក្នុងឆ្នាំ ១៩៦១ ក៏រួមបញ្ចូល Gold Hill, Silver City និង Dayton ផងដែរ ហើយវាជាតំបន់មួយក្នុងចំណោមតែប្រាំមួយប៉ុណ្ណោះនៅរដ្ឋ Nevada។',
  'ក្នុងចំណោមអគារចាស់ៗ មានតុលាការខេត្ត Storey ធ្វើពីឥដ្ឋ ដែលបានបញ្ចប់ក្នុងឆ្នាំ ១៨៧៧ ដើម្បីជំនួសអគារដែលត្រូវបានបំផ្លាញក្នុងអគ្គិភ័យឆ្នាំ ១៨៧៥។ វានៅតែប្រើប្រាស់រហូតមកដល់សព្វថ្ងៃ។']),
'nevada-state-capitol':([
 'When the cornerstone was laid on June 9, 1870, a brass box was placed under it as a time capsule. Contractor Peter Cavanaugh had bid $84,000, about half of what the building really cost, which ended up around $170,000, plus $20,000 for furniture. The design itself cost only $250.',
 'The Legislature first met here in 1871 even before the work was finished, and for years all three branches of the state government worked in this one building. In 1875 a woman named Hannah Clapp won the contract to put up the iron fence that still surrounds it.',
 'As the state grew, an octagon-shaped annex was added in 1907 and the north and south wings in 1915, using stone from the same quarry. Inside are walls of Alaskan marble, and today the south wing holds Battle Born Hall, a museum of Nevada history. The Legislature now meets in a newer building just to the south.'],
 ['ពេលដាក់ថ្មគ្រឹះនៅថ្ងៃទី ៩ ខែមិថុនា ឆ្នាំ ១៨៧០ គេបានដាក់ប្រអប់ស្ពាន់មួយនៅខាងក្រោម ជាកញ្ចប់ពេលវេលា (time capsule)។ អ្នកម៉ៅការ Peter Cavanaugh បានដេញថ្លៃ ៨៤,០០០ ដុល្លារ ប្រហែលពាក់កណ្ដាលនៃតម្លៃពិតរបស់អគារ ដែលចុងក្រោយអស់ប្រហែល ១៧០,០០០ ដុល្លារ បូកនឹង ២០,០០០ ដុល្លារសម្រាប់គ្រឿងសង្ហារិម។ ការរចនាខ្លួនឯងចំណាយតែ ២៥០ ដុល្លារប៉ុណ្ណោះ។',
  'សភានីតិបញ្ញត្តិបានប្រជុំនៅទីនេះលើកដំបូងក្នុងឆ្នាំ ១៨៧១ ទោះបីការងារមិនទាន់រួចរាល់ក៏ដោយ ហើយអស់ជាច្រើនឆ្នាំ ស្ថាប័នទាំងបីរបស់រដ្ឋាភិបាលរដ្ឋបានធ្វើការក្នុងអគារតែមួយនេះ។ នៅឆ្នាំ ១៨៧៥ ស្ត្រីម្នាក់ឈ្មោះ Hannah Clapp បានឈ្នះកិច្ចសន្យាដំឡើងរបងដែក ដែលនៅតែព័ទ្ធជុំវិញវារហូតមកដល់សព្វថ្ងៃ។',
  'ពេលរដ្ឋរីកចម្រើន អគារបន្ថែមរាងប្រាំបីជ្រុងត្រូវបានបន្ថែមក្នុងឆ្នាំ ១៩០៧ និងស្លាបខាងជើង និងខាងត្បូងក្នុងឆ្នាំ ១៩១៥ ដោយប្រើថ្មពីកន្លែងយកថ្មដដែល។ ខាងក្នុងមានជញ្ជាំងថ្មម៉ាប Alaska ហើយសព្វថ្ងៃស្លាបខាងត្បូងមាន Battle Born Hall ជាសារមន្ទីរប្រវត្តិសាស្ត្រ Nevada។ សភាឥឡូវប្រជុំក្នុងអគារថ្មីជាងនៅខាងត្បូងបន្តិច។']),
'carson-city-downtown':([
 'Before the town there was Eagle Station, a trading post started in 1851 and named after an eagle skin stretched on its wall. In 1858 Abraham Curry and three partners bought 865 acres of the valley for $500 and a herd of horses and laid out the town. It became the capital of the new Nevada Territory in 1861.',
 'Thanks to the Comstock silver, the U.S. government built a mint here. From 1870 to 1893 it made gold and silver coins stamped with the letters “CC,” which collectors still love today. The old mint building has been the Nevada State Museum since 1941, and its original Coin Press No. 1 is still there.',
 'Carson City was also the hub of the Virginia & Truckee Railroad, which carried silver bullion from the mills to the mint, and part of that railroad has been restored and runs again today.'],
 ['មុនពេលមានទីក្រុង មានស្ថានីយពាណិជ្ជកម្ម Eagle Station ដែលបង្កើតឡើងក្នុងឆ្នាំ ១៨៥១ ហើយដាក់ឈ្មោះតាមស្បែកឥន្ទ្រីមួយដែលលាតព្យួរលើជញ្ជាំងរបស់វា។ នៅឆ្នាំ ១៨៥៨ លោក Abraham Curry និងដៃគូបីនាក់ បានទិញដី ៨៦៥ អា ក្នុងជ្រលងនេះ ក្នុងតម្លៃ ៥០០ ដុល្លារ និងសេះមួយហ្វូង ហើយរៀបចំប្លង់ទីក្រុង។ វាបានក្លាយជារាជធានីនៃដែនដី Nevada ថ្មីក្នុងឆ្នាំ ១៨៦១។',
  'ដោយសារប្រាក់ពី Comstock រដ្ឋាភិបាលអាមេរិកបានសាងសង់រោងបោះពុម្ពកាក់មួយនៅទីនេះ។ ចាប់ពីឆ្នាំ ១៨៧០ ដល់ ១៨៩៣ វាបានផលិតកាក់មាស និងប្រាក់ ដែលមានអក្សរ «CC» ដែលអ្នកប្រមូលកាក់នៅតែចូលចិត្តរហូតមកដល់សព្វថ្ងៃ។ អគាររោងកាក់ចាស់ បានក្លាយជាសារមន្ទីររដ្ឋ Nevada តាំងពីឆ្នាំ ១៩៤១ ហើយម៉ាស៊ីនបោះកាក់លេខ ១ ដើមរបស់វា នៅតែមាននៅទីនោះ។',
  'Carson City ក៏ជាមជ្ឈមណ្ឌលនៃផ្លូវដែក Virginia & Truckee ដែលដឹកដុំប្រាក់ពីរោងចក្រកិនរ៉ែ ទៅរោងបោះពុម្ពកាក់ ហើយផ្នែកមួយនៃផ្លូវដែកនោះត្រូវបានជួសជុល និងដំណើរការម្តងទៀតសព្វថ្ងៃ។']),
'gold-run-rest-area':([
 'The Central Pacific started building east from Sacramento in 1863, and it began hiring Chinese workers in 1865. In the end about 10,000 to 12,000 men worked on it, and at one point about 8,000 of its 10,000 workers were Chinese. Most came from the Pearl River Delta in Guangdong.',
 'The hardest part was the Sierra Nevada. Working in three shifts around the clock, Chinese crews drilled by hand and blasted 13 tunnels through solid granite. The longest, Summit Tunnel (Tunnel No. 6), is 1,659 feet long; it was named a National Historic Landmark in 2025. In winter some workers lived and worked in tunnels under snowdrifts 40 feet deep, and accidents, avalanches and explosions killed an estimated 1,200 Chinese workers.',
 'The Chinese workers were paid about $31 a month, but unlike white workers they had to pay for their own food and housing. In June 1867 about 2,000 of them went on strike for a week, asking for equal pay and shorter shifts in the tunnels; the railroad ended it by cutting off food to their camps.',
 'On April 28, 1869, the crews set a world record by laying 10 miles of track in a single day. On May 10, 1869, the two railroads met at Promontory Summit, Utah, with a golden spike. The Central Pacific had built 690 miles of track, and a trip across America that used to take months now took about eight days.'],
 ['ក្រុមហ៊ុន Central Pacific បានចាប់ផ្តើមសាងសង់ផ្លូវដែកទៅទិសខាងកើតពី Sacramento ក្នុងឆ្នាំ ១៨៦៣ ហើយចាប់ផ្តើមជួលកម្មករចិនក្នុងឆ្នាំ ១៨៦៥។ ចុងក្រោយ មានបុរសប្រហែល ១០,០០០ ទៅ ១២,០០០ នាក់បានធ្វើការលើវា ហើយមានពេលមួយ ប្រហែល ៨,០០០ នាក់ក្នុងចំណោមកម្មករ ១០,០០០ នាក់ជាជនជាតិចិន។ ភាគច្រើនមកពីតំបន់ដីសណ្តទន្លេ Pearl River ក្នុងខេត្តក្វាងទុង។',
  'ផ្នែកលំបាកបំផុតគឺភ្នំ Sierra Nevada។ ដោយធ្វើការបីវេនទាំងយប់ទាំងថ្ងៃ ក្រុមកម្មករចិនបានខួងដោយដៃ ហើយបំផ្ទុះរូងចំនួន ១៣ កាត់ថ្មក្រានីតរឹង។ រូងវែងជាងគេ គឺ Summit Tunnel (រូងលេខ ៦) មានប្រវែង ១៦៥៩ ហ្វីត ហើយត្រូវបានប្រកាសជា National Historic Landmark ក្នុងឆ្នាំ ២០២៥។ នៅរដូវរងា កម្មករខ្លះរស់នៅ និងធ្វើការក្នុងរូងក្រោមគំនរព្រិលជ្រៅ ៤០ ហ្វីត ហើយគ្រោះថ្នាក់ ព្រិលធ្លាក់ និងការផ្ទុះ បានសម្លាប់កម្មករចិនប្រមាណ ១២០០ នាក់។',
  'កម្មករចិនទទួលបានប្រាក់ខែប្រហែល ៣១ ដុល្លារក្នុងមួយខែ ប៉ុន្តែមិនដូចកម្មករស្បែកសទេ ពួកគេត្រូវបង់ថ្លៃអាហារ និងកន្លែងស្នាក់នៅខ្លួនឯង។ នៅខែមិថុនា ឆ្នាំ ១៨៦៧ ពួកគេប្រហែល ២០០០ នាក់បានធ្វើកូដកម្មរយៈពេលមួយសប្តាហ៍ ដោយទាមទារប្រាក់ខែស្មើគ្នា និងវេនការងារខ្លីជាងមុនក្នុងរូង។ ក្រុមហ៊ុនផ្លូវដែកបានបញ្ចប់វាដោយកាត់ផ្តាច់អាហារទៅកាន់ជំរុំរបស់ពួកគេ។',
  'នៅថ្ងៃទី ២៨ ខែមេសា ឆ្នាំ ១៨៦៩ ក្រុមកម្មករបានបង្កើតកំណត់ត្រាពិភពលោក ដោយដាក់ផ្លូវដែកបាន ១០ ម៉ាយក្នុងមួយថ្ងៃ។ នៅថ្ងៃទី ១០ ខែឧសភា ឆ្នាំ ១៨៦៩ ផ្លូវដែកទាំងពីរបានជួបគ្នានៅ Promontory Summit រដ្ឋ Utah ជាមួយដែកគោលមាស។ Central Pacific បានសាងសង់ផ្លូវដែក ៦៩០ ម៉ាយ ហើយការធ្វើដំណើរឆ្លងអាមេរិក ដែលធ្លាប់ចំណាយពេលច្រើនខែ ឥឡូវចំណាយពេលប្រហែលតែប្រាំបីថ្ងៃ។']),
'high-desert-views':([
 'Davison Geiger was a local doctor who helped pay for the road. The largest stop along it was Geiger’s Station, which served wagons and stagecoaches going between the mines and the ranches of the Truckee Meadows.',
 'When the Virginia & Truckee Railroad reached Reno in August 1872, the toll road fell out of use and a few years later became a free public road. The old grade was finally replaced by today’s highway, built under the New Deal, in 1936.'],
 ['លោក Davison Geiger ជាគ្រូពេទ្យក្នុងតំបន់ ដែលបានជួយចេញប្រាក់សាងសង់ផ្លូវនេះ។ កន្លែងឈប់ធំជាងគេតាមផ្លូវ គឺស្ថានីយ Geiger’s Station ដែលបម្រើរទេះ និងរទេះសេះដឹកអ្នកដំណើរ ដែលធ្វើដំណើររវាងអណ្តូងរ៉ែ និងកសិដ្ឋាននៅ Truckee Meadows។',
  'ពេលផ្លូវដែក Virginia & Truckee មកដល់ Reno ក្នុងខែសីហា ឆ្នាំ ១៨៧២ ផ្លូវបង់ថ្លៃនេះលែងមានអ្នកប្រើ ហើយពីរបីឆ្នាំក្រោយមក ក្លាយជាផ្លូវសាធារណៈឥតគិតថ្លៃ។ ផ្លូវចាស់ត្រូវបានជំនួសដោយផ្លូវហាយវេសព្វថ្ងៃ ដែលសាងសង់ក្រោមកម្មវិធី New Deal ក្នុងឆ្នាំ ១៩៣៦។']),
'sierra-highways':([
 'Crossing these mountains was once the hardest part of the journey west. The first transcontinental railroad was pushed over the Sierra at Donner Pass in the 1860s, and today’s Interstate 80 follows much the same route. At ski elevations around Lake Tahoe an average of about 500 inches of snow falls each winter.'],
 ['ការឆ្លងកាត់ភ្នំទាំងនេះ ធ្លាប់ជាផ្នែកលំបាកបំផុតនៃការធ្វើដំណើរទៅទិសខាងលិច។ ផ្លូវដែកឆ្លងទ្វីបដំបូងត្រូវបានសាងសង់ឆ្លងភ្នំ Sierra នៅច្រក Donner Pass ក្នុងទសវត្សរ៍ ១៨៦០ ហើយផ្លូវ Interstate 80 សព្វថ្ងៃ ដើរតាមផ្លូវស្ទើរតែដដែល។ នៅកម្ពស់កន្លែងជិះស្គីជុំវិញ Lake Tahoe ព្រិលធ្លាក់ជាមធ្យមប្រហែល ៥០០ អ៊ីញរៀងរាល់រដូវរងា។']),
'street-art':([
 'During Artown, a month-long arts festival, people tour art all over the city, and you can also walk around on your own to find the murals and sculptures.'],
 ['ក្នុងអំឡុង Artown ដែលជាពិធីបុណ្យសិល្បៈរយៈពេលមួយខែ មនុស្សដើរទស្សនាសិល្បៈនៅទូទាំងទីក្រុង ហើយអ្នកក៏អាចដើរដោយខ្លួនឯង ដើម្បីរកមើលគំនូរជញ្ជាំង និងរូបចម្លាក់។']),
}
RENO=[(a,b,c,d,e,f,_ps(g)+EXT.get(b,([],[]))[0],_ps(h)+EXT.get(b,([],[]))[1]) for (a,b,c,d,e,f,g,h) in RENO]
HUBSTYLE = ('<style>main{max-width:1500px}.list{grid-template-columns:repeat(4,1fr);gap:18px}.c img{height:auto;aspect-ratio:4/3}.c b{font-size:19px}'
            '@media(max-width:900px){.list{grid-template-columns:repeat(2,1fr);gap:12px}.c b{font-size:16px}}</style>')
# Corner photo ad on Reno pages shows Reno photos (owner, 2026-12-11)
_U=[];[_U.append(f'[WS("{r[5][i]}"),{json.dumps(r[2])},"/reno-{r[1]}.html"]') for i in (0,1,2) for r in RENO if i<len(r[5])]
_k=PROMO.index('P=[[WS("al-feature-angkor-wat.jpg")');_k=PROMO.index('];',_k)+2
PROMO_RENO=PROMO[:_k]+'\nif(/^[/]reno/.test(location.pathname))P=['+','.join(_U[:40])+'];'+PROMO[_k:]
def _n(ims): return f'{len(ims)} photo' + ('s' if len(ims) > 1 else '')
def _cards(sec): return ''.join(
    f'<a class="c" href="/reno-{sl}.html"><img loading="lazy" src="{img(ims[0],480)[0]}" alt="{html.escape(t)}, {_loc(s_,sl)}"><b>{html.escape(t)}</b><i>{html.escape(k)}</i><span>{html.escape(sub)} · {_n(ims)}</span></a>'
    for s_, sl, t, k, sub, ims, en, kh in RENO if s_ == sec)
RURL = 'https://www.angkorlens.com/reno-lake-tahoe.html'; SF_URLS.append(RURL)
rd = 'Photos by Samnang Loy from Reno, Lake Tahoe, Virginia City and Carson City, Nevada: the Reno Arch, the Truckee River, the Heavenly Gondola, C Street, St. Mary in the Mountains, the Nevada State Capitol and the drive there.'
rld = {"@context": "https://schema.org", "@type": "CollectionPage", "name": "Reno, Lake Tahoe, Virginia City & Carson City Through My Lens", "description": rd, "url": RURL,
       "hasPart": [{"@type": "ImageGallery", "name": r[2], "url": f"https://www.angkorlens.com/reno-{r[1]}.html"} for r in RENO]}
BANDCSS = (".band{background:#B9532F;color:#fff;padding:34px 16px 120px}.bi{max-width:1500px;margin:0 auto}.band .crumb a{color:#FBE7C6}.band small{letter-spacing:.2em;font-weight:800;font-size:14px}"
 ".band h1{font-family:Georgia,serif;font-size:clamp(34px,6vw,64px);margin:6px 0 4px;color:#fff}.band h1 em{display:block;color:#FBE7C6;font-style:italic}.km2{color:#FBE7C6;font-size:20px;margin:0 0 10px}.bd{max-width:900px;font-size:17px;margin:0}"
 "h2.rh{font-family:Georgia,serif;margin:0 0 14px;padding:10px 16px;background:#fff;border-radius:12px;display:inline-block;box-shadow:0 4px 14px rgba(0,0,0,.08)}main.rm{max-width:1500px;margin-top:-100px;padding-top:0}")
def _rblk(col,sid,kick,title,sec,intro,ik):
    return blk_section(col,'reno-'+sid,kick,title,intro,ik,''.join(blk_card(f'/reno-{sl}.html',img(ims[0],600)[0],t+', '+_loc(s_,sl),t,f'{sub} · {_n(ims)}',k) for s_, sl, t, k, sub, ims, en, kh in RENO if s_==sec))
RENO_SLIDES=[["reno-city-1.jpg","Downtown Reno at night"],["nv-heavenly-gondola-1.jpg","Lake Tahoe from the Heavenly Gondola"],["nv-st-mary-in-the-mountains-1.jpg","St. Mary in the Mountains, Virginia City"],["nv-nevada-state-capitol-1.jpg","Nevada State Capitol, Carson City"],["reno-city-19.jpg","Truckee River in downtown Reno"],["road-5.jpg","Snowy mountains on the way to Reno"],["reno-city-17.jpg","The Reno valley from a hillside"],["reno-city-11.jpg","Reno neon at night"],["road-10.jpg","Golden hills on the way to Reno"]]
_band = ('<main><p class="crumb"><a href="/">Home</a> › Reno &amp; Lake Tahoe</p>'+HERO_CSS+hero_html(RENO_SLIDES,'Reno','<strong>Reno, Lake Tahoe, Virginia City &amp; Carson City</strong> · Reno បឹង Lake Tahoe ទីក្រុង Virginia City និង Carson City<br>'
         'Photos from Reno, “The Biggest Little City in the World,” from Lake Tahoe and the Heavenly Gondola, from the old silver-mining town of Virginia City, from Nevada’s capital Carson City, and from my drive there over the Sierra Nevada. Tap a place to see all its photos.<br>'
         'រូបថតពី Reno «ទីក្រុងតូចដែលធំបំផុតក្នុងលោក» ពីបឹង Lake Tahoe និងខ្សែកាប Heavenly ពីទីក្រុងរ៉ែប្រាក់ចាស់ Virginia City ពីរាជធានីរដ្ឋ Nevada គឺ Carson City និងពីផ្លូវឆ្លងភ្នំ Sierra Nevada។ ចុចលើកន្លែងណាមួយ ដើម្បីមើលរូបទាំងអស់។'))
out['reno-lake-tahoe.html'] = head('Reno, Lake Tahoe, Virginia City & Carson City – Photos | AngkorLens', rd, RURL, img('reno-1.jpg', 1200)[0], rld).replace('<main>', _band, 1) + f'''
{HUBSTYLE}<style>{BANDCSS}</style>
{BLK_CSS}{_rblk(5,'in-reno','NEVADA','Reno','In Reno','Downtown Reno: the river walk, the glass whale, the bowling stadium, neon nights, the casinos, street art and views over the valley.','ក្នុងទីក្រុង Reno៖ ផ្លូវដើរតាមទន្លេ ត្រីបាឡែនកញ្ចក់ កីឡដ្ឋានប៊ូលីង ពន្លឺនីអុងពេលយប់ កាស៊ីណូ សិល្បៈតាមផ្លូវ និងទេសភាពជ្រលងភ្នំ។')}
{_rblk(3,'lake-tahoe','CALIFORNIA · NEVADA','Lake Tahoe','Lake Tahoe','South Lake Tahoe: the Heavenly Gondola high above the lake, and the blue water and snowy peaks from the shore.','South Lake Tahoe៖ ខ្សែកាប Heavenly ខ្ពស់ពីលើបឹង និងទឹកពណ៌ខៀវ និងភ្នំព្រិលពីមាត់បឹង។')}
{_rblk(6,'virginia-city','COMSTOCK LODE','Virginia City','Virginia City','The old silver-mining town: C Street, St. Mary in the Mountains, an underground mine tour, old saloons and steep hillside streets.','ទីក្រុងរ៉ែប្រាក់ចាស់៖ ផ្លូវ C វិហារ St. Mary in the Mountains ដំណើរទស្សនារ៉ែក្រោមដី ហាងស្រាចាស់ និងផ្លូវចោតលើភ្នំ។')}
{_rblk(2,'carson-city','STATE CAPITAL','Carson City','Carson City','Nevada’s capital: the silver-domed State Capitol and the streets around downtown.','រាជធានីរដ្ឋ Nevada៖ អគាររដ្ឋសភាដំបូលពណ៌ប្រាក់ និងផ្លូវជុំវិញកណ្ដាលទីក្រុង។')}
{_rblk(8,'on-the-way','ON THE ROAD','the Road There','On the way','The drive: a Chinese railroad workers memorial, Sierra highways, the Geiger Grade, green and golden hills, open wetlands, snowy mountains and the roads and signs along the way.','តាមផ្លូវ៖ វិមានរំលឹកកម្មករផ្លូវដែកចិន ផ្លូវហាយវេភ្នំ Sierra ផ្លូវ Geiger Grade ភ្នំបៃតង និងពណ៌មាស វាលភក់ធំទូលាយ ភ្នំគ្របដោយព្រិល និងផ្លូវ និងស្លាកសញ្ញាតាមផ្លូវ។')}
<p class="by" style="margin-top:18px">Photographs by Samnang Loy · AngkorLens.</p>
<a class="cta" href="/">← Back to AngkorLens</a></main><footer>© AngkorLens · Samnang Loy · <a href="https://www.facebook.com/UrbanExplorer4K" target="_blank" rel="noopener" style="color:inherit">Facebook: Urban Explorer 4K</a></footer>{BLK_JS}{HERO_JS}</body></html>'''
for s_, sl, t, k, sub, ims, en, kh in RENO:
    u = f'https://www.angkorlens.com/reno-{sl}.html'; SF_URLS.append(u)
    ld = {"@context": "https://schema.org", "@type": "ImageGallery", "name": f"{t}, {_loc(s_,sl)}", "alternateName": k, "description": _ps(en)[0], "url": u,
          "image": img(ims[0], 1200)[0], "author": {"@type": "Person", "name": "Samnang Loy"}}
    thumbs = ''.join(f'<figure class="ph"><img loading="lazy" decoding="async" draggable="false" src="{img(f,480)[0]}" {gset(f)} alt="{html.escape(t)}, {_loc(s_,sl)} – photo {n+2}"><span class="wm">© AngkorLens</span></figure>' for n, f in enumerate(ims[1:]))
    grid = (f'<h2 style="font-family:Georgia,serif">More photos · រូបថតបន្ថែម</h2><p class="lockmsg">🔒 Tap any photo to see it full size or buy the original. · ចុចលើរូប ដើម្បីមើលទំហំធំ ឬទិញរូបដើម។</p><div class="grid">{thumbs}</div>') if thumbs else ''
    more = ''.join(f'<a href="/reno-{o[1]}.html">{html.escape(o[2])}</a>' for o in RENO if o[1] != sl)
    out[f'reno-{sl}.html'] = head(f'{t}, {_loc(s_,sl)} ({k}) – Photos | AngkorLens', _ps(en)[0], u, img(ims[0], 1200)[0], ld) + f'''
<p class="crumb"><a href="/">Home</a> › <a href="/reno-lake-tahoe.html">Reno &amp; Lake Tahoe</a> › {html.escape(t)}</p>
<h1>{html.escape(t)}</h1><p class="km">{html.escape(k)}</p><p class="sub">{html.escape(sub)}</p>
<figure class="ph hero-w">{hero_img(ims[0],html.escape(t)+", "+_loc(s_,sl))}<span class="wm">© AngkorLens · Samnang Loy</span></figure>
<p class="by">Photographs by Samnang Loy · AngkorLens</p>
<section class="story">{"".join(f"<p>{html.escape(p)}</p>" for p in _ps(en))}<hr><div class="kmtxt">{"".join(f"<p>{html.escape(p)}</p>" for p in _ps(kh))}</div></section>
{PROMO_RENO}
{grid}
<a class="cta" href="/reno-lake-tahoe.html">← All places on this trip</a>
<h2 style="font-family:Georgia,serif;margin-top:34px">More from Reno, Lake Tahoe, Virginia City &amp; Carson City</h2><nav class="more">{more}</nav>
</main><footer>© AngkorLens · Samnang Loy · <a href="https://www.facebook.com/UrbanExplorer4K" target="_blank" rel="noopener" style="color:inherit">Facebook: Urban Explorer 4K</a></footer>''' + LB + '</body></html>'
