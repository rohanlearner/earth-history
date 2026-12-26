"""Curated content bank: the history of Earth, in chronological order.

Scripts are written as SUSPENSEFUL narration — a cold-open hook, rising
tension, vivid detail, and a turn — ~95-115 words (~45-60s of speech).
`keywords` drive the (free) Wikimedia Commons image search.
"""

TOPICS = [
    {
        "id": "01-birth-of-earth",
        "title": "The Birth of Earth",
        "keywords": ["protoplanetary disk", "early earth", "solar nebula", "accretion planet"],
        "script": (
            "Four and a half billion years ago, there was no Earth. "
            "No ground to stand on. Nothing but a vast, spinning disk of gas and dust, "
            "glowing around a young and violent Sun. "
            "Then gravity began to pull. Dust clung to dust. Pebbles became boulders, "
            "boulders became mountains hurtling through the dark — and every collision "
            "released staggering heat. Out of that chaos, a world took shape: "
            "a molten sphere, oceans of liquid rock, no air you could breathe, "
            "no place that wouldn't kill you in an instant. "
            "This burning ball was our planet. And its story was only beginning."
        ),
    },
    {
        "id": "02-the-giant-impact",
        "title": "How the Moon Was Born",
        "keywords": ["giant impact theia", "moon formation", "early moon", "lunar surface"],
        "script": (
            "The newborn Earth was not alone. "
            "Another planet, the size of Mars, was on a collision course — "
            "and nothing could stop it. We call it Theia. "
            "When it struck, the impact was almost beyond imagining: "
            "rock vaporized, the surface turned to an ocean of magma, "
            "and a ring of molten debris was flung into orbit. "
            "Over time, that ring pulled itself together into a single glowing sphere — "
            "the Moon. It steadied our planet's tilt, pulled the tides, "
            "lit the darkness. The most violent day in Earth's history "
            "gave us the quiet companion we see every night."
        ),
    },
    {
        "id": "03-the-first-oceans",
        "title": "Earth's First Oceans",
        "keywords": ["early ocean earth", "hadean", "volcanic steam", "ancient sea"],
        "script": (
            "For millions of years, the surface was too hot for a single drop of water. "
            "Then, slowly, the fire began to fade. "
            "And something impossible started to happen in the sky. "
            "Steam from erupting volcanoes, ice from crashing comets — "
            "all of it rose, cooled, and began to fall. "
            "It rained. Not for days. For centuries. "
            "A deluge across the entire planet, filling every low place on Earth. "
            "When the storms finally eased, the world had changed completely: "
            "warm, dark, mineral-rich oceans now covered the globe. "
            "And in that water, the greatest mystery of all was about to begin."
        ),
    },
    {
        "id": "04-origin-of-life",
        "title": "The Origin of Life",
        "keywords": ["hydrothermal vent", "stromatolites", "origin of life", "microbial mat"],
        "script": (
            "Somewhere in those ancient seas, chemistry did something it had never done before. "
            "Maybe in a warm pool. Maybe in the crushing dark beside a deep-sea vent. "
            "Ordinary molecules linked into a chain — and that chain made a copy of itself. "
            "It was the first spark of life: a single cell, too small to see. "
            "No eyes. No brain. Just the ability to grow, to copy, to survive. "
            "From that one lineage, every living thing would descend — "
            "the dinosaurs, the forests, the whales, and you. "
            "Three and a half billion years later, we are still that first cell's children."
        ),
    },
    {
        "id": "05-great-oxidation",
        "title": "The Day the Air Turned Toxic",
        "keywords": ["cyanobacteria", "great oxidation event", "banded iron formation", "early atmosphere"],
        "script": (
            "For over a billion years, the air held almost no oxygen — "
            "and that was fine, because nothing needed it. "
            "Then tiny microbes learned to catch sunlight and make food, "
            "releasing a strange new gas as waste: oxygen. "
            "At first the oceans swallowed it, rusting red. "
            "But it kept building. And for most life on Earth, "
            "this gas was a poison. One of the largest die-offs in history began — "
            "a mass extinction caused not by fire or ice, but by pollution. "
            "Yet that same poison would one day fill the lungs of every animal alive. "
            "Including ours."
        ),
    },
    {
        "id": "06-snowball-earth",
        "title": "When Earth Froze Over",
        "keywords": ["snowball earth", "glaciation", "ice age ancient", "frozen planet"],
        "script": (
            "Picture the entire planet locked in ice. "
            "Not just the poles — everything. Oceans frozen solid from pole to pole. "
            "It sounds impossible. It happened, more than once. "
            "Around seven hundred million years ago, the cold ran away with itself. "
            "White ice reflected the Sun's warmth back into space, "
            "which made it colder, which made more ice — a death spiral toward a frozen world. "
            "Life clung on in tiny warm refuges near volcanoes. "
            "For millions of years, Earth was a pale, silent snowball. "
            "What finally thawed it would set the stage for the explosion of life to come."
        ),
    },
    {
        "id": "07-cambrian-explosion",
        "title": "The Cambrian Explosion",
        "keywords": ["cambrian explosion", "trilobite", "anomalocaris", "burgess shale"],
        "script": (
            "For three billion years, life stayed small, soft, and simple. "
            "And then, in a geological heartbeat, the oceans erupted with monsters. "
            "Animals evolved eyes for the first time — and with eyes came hunting. "
            "Predators grew claws and armor; prey grew shells and spines. "
            "Creatures appeared that look almost alien today: "
            "the five-eyed Opabinia, the metre-long hunter Anomalocaris. "
            "In just a few million years, nearly every major group of animals alive today "
            "burst into existence. Scientists still argue about what lit the fuse. "
            "But this was the moment Earth's oceans truly came alive — "
            "an arms race that has never stopped."
        ),
    },
    {
        "id": "08-life-on-land",
        "title": "Life Crawls Onto Land",
        "keywords": ["first plants land", "tiktaalik", "devonian", "early forest"],
        "script": (
            "For most of history, the land was a dead world. "
            "Bare rock. Blowing dust. Not a single living thing. "
            "All life hid in the safety of the sea. "
            "To leave the water was to risk everything — "
            "to be crushed by your own weight, to dry out and die. "
            "But the shallows were crowded and dangerous, and the empty land was a frontier. "
            "First came the plants, greening the shoreline. "
            "Then, around three hundred and seventy-five million years ago, "
            "a fish with sturdy, bone-filled fins dragged itself onto the mud. "
            "Every creature that has ever walked, run, or flown began with that first, "
            "desperate crawl."
        ),
    },
    {
        "id": "09-carboniferous-giants",
        "title": "The Age of Giant Insects",
        "keywords": ["carboniferous forest", "meganeura", "coal swamp", "giant dragonfly"],
        "script": (
            "Imagine walking into a forest where the dragonflies are the size of hawks "
            "and the millipedes are longer than you are tall. "
            "This was the real world, three hundred million years ago. "
            "Towering swamp forests smothered the land, "
            "and they pumped the air so full of oxygen that insects could grow to monstrous sizes. "
            "It should feel like a nightmare — but there's a twist. "
            "When those endless forests died and sank into the swamps, "
            "they were buried, pressed, and transformed over ages into coal. "
            "The fuel that built our modern world was sunlight, "
            "captured by giants, hundreds of millions of years ago."
        ),
    },
    {
        "id": "10-great-dying",
        "title": "The Great Dying",
        "keywords": ["permian extinction", "siberian traps", "volcanic eruption", "mass extinction"],
        "script": (
            "The deadliest moment in the history of life was not the asteroid "
            "that killed the dinosaurs. It was worse. Far worse. "
            "Two hundred and fifty-two million years ago, "
            "volcanoes in Siberia tore open and did not stop — not for days, "
            "but for thousands of years. They poisoned the sky, "
            "boiled the oceans, and acidified the seas. "
            "One by one, the ecosystems of the world collapsed. "
            "When it was over, nine out of every ten species were simply gone. "
            "Life came within a whisper of ending entirely. "
            "We call it the Great Dying. And somehow, from the ashes, "
            "a new age was about to rise."
        ),
    },
    {
        "id": "11-rise-of-dinosaurs",
        "title": "The Rise of the Dinosaurs",
        "keywords": ["triassic dinosaur", "early dinosaur", "pangaea", "coelophysis"],
        "script": (
            "In the ruins of the Great Dying, nobody would have bet on the dinosaurs. "
            "They started small — fast little reptiles, easy to overlook, "
            "surrounded by bigger, fiercer rivals. "
            "But they had hidden advantages: upright legs, light bones, "
            "lungs that squeezed energy from thin, harsh air. "
            "As the supercontinent Pangaea baked under a brutal climate, "
            "their competitors died away — and the dinosaurs inherited the world. "
            "They grew. They spread. They became giants. "
            "The underdogs of a broken planet would go on to rule the land "
            "for an astonishing hundred and sixty-five million years."
        ),
    },
    {
        "id": "12-jurassic-world",
        "title": "Giants of the Jurassic",
        "keywords": ["jurassic", "brachiosaurus", "sauropod", "allosaurus"],
        "script": (
            "The ground is shaking. Not from an earthquake — from footsteps. "
            "Welcome to the Jurassic, the age of the largest animals "
            "ever to walk the Earth. Long-necked sauropods like Brachiosaurus "
            "stretched longer than three buses, reaching into treetops "
            "no other creature could touch. "
            "But where there are giants, there are hunters. "
            "Predators like Allosaurus stalked the herds, waiting for the weak. "
            "Overhead, leathery-winged reptiles rode the wind, "
            "and the very first birds took flight. "
            "For tens of millions of years, this was their world. "
            "And it seemed like it would last forever."
        ),
    },
    {
        "id": "13-day-dinosaurs-died",
        "title": "The Day the Dinosaurs Died",
        "keywords": ["chicxulub impact", "asteroid dinosaur extinction", "cretaceous", "tyrannosaurus"],
        "script": (
            "It was an ordinary day. The dinosaurs had ruled for over a hundred million years. "
            "They had no reason to look up. "
            "But an asteroid six miles wide was falling toward the Earth — "
            "and in a few seconds, everything would change. "
            "The impact hit with the force of billions of bombs. "
            "Firestorms swept the continents. Tsunamis drowned the coasts. "
            "Dust choked the sky and the Sun went out for years. "
            "The plants died. The giants starved. "
            "Three-quarters of all life vanished. "
            "But in the dark, a few small, feathered survivors held on. "
            "Today, we call them birds."
        ),
    },
    {
        "id": "14-age-of-mammals",
        "title": "The Age of Mammals",
        "keywords": ["early mammals", "paleocene", "prehistoric mammal", "mammal evolution"],
        "script": (
            "For over a hundred million years, our ancestors had been hiding. "
            "Small, furry, mostly nocturnal — scurrying in the shadows of the dinosaurs, "
            "waiting for a chance that never came. "
            "Then the asteroid fell, the giants died, "
            "and suddenly the whole world was empty. "
            "The mammals stepped out of the dark. "
            "Freed at last, they exploded into every shape imaginable — "
            "some climbed into the trees, some grew enormous, "
            "some walked back into the sea and became whales. "
            "Warm-blooded, clever, and fiercely protective of their young, "
            "they took over a wounded planet. The age of mammals had begun — "
            "and it was ours."
        ),
    },
    {
        "id": "15-ice-ages",
        "title": "The Great Ice Ages",
        "keywords": ["ice age", "mammoth", "glacier", "pleistocene"],
        "script": (
            "The world turned cold — and then it did it again, and again. "
            "Over the last few million years, Earth fell into a rhythm of ice ages, "
            "walls of ice grinding across whole continents, "
            "carving the mountains and valleys we know today. "
            "So much water froze that the seas dropped, "
            "opening land bridges between distant lands. "
            "This was the world of the woolly mammoth and the sabre-toothed cat — "
            "and of us. Early humans hunted these giants, "
            "huddled against the cold, and painted them by firelight on cave walls. "
            "And here's the unsettling part: that ice age never truly ended. "
            "We are simply living in one of its warm pauses."
        ),
    },
    {
        "id": "16-rise-of-humans",
        "title": "The Rise of Humans",
        "keywords": ["human evolution", "homo erectus", "early human", "hominid"],
        "script": (
            "In Africa, a few million years ago, an ape did something strange. "
            "It stood up and walked on two legs. "
            "That single change freed its hands — to carry, to craft, to create. "
            "Brains swelled. Tools sharpened. "
            "And then came the most dangerous discovery of all: fire. "
            "With it, our ancestors cooked, fought off the dark, and survived the cold. "
            "We were not alone — other human species rose and fell beside us, "
            "the Neanderthals among them. "
            "But one species spread to every corner of the planet. "
            "Fragile, clever, and relentless, they would reshape the Earth itself. "
            "They were us."
        ),
    },
    {
        "id": "17-dawn-of-civilization",
        "title": "The Dawn of Civilization",
        "keywords": ["ancient civilization", "sumer", "agriculture neolithic", "ancient city"],
        "script": (
            "For almost all of human history, we were wanderers — "
            "chasing herds, following the seasons, owning nothing we couldn't carry. "
            "Then, around twelve thousand years ago, someone planted a seed on purpose. "
            "It changed everything. "
            "Farming meant staying put. Staying put meant storing food. "
            "Stored food meant cities, kings, armies, and writing. "
            "In just a few thousand years, scattered bands of hunters "
            "built temples that still stand, empires that shook the world, "
            "and the foundations of everything around you right now. "
            "The whole of recorded history — every name you've ever heard — "
            "fits into that final, astonishing blink of time."
        ),
    },
    {
        "id": "18-pangaea",
        "title": "The Supercontinent Pangaea",
        "keywords": ["pangaea", "continental drift", "plate tectonics", "supercontinent"],
        "script": (
            "Pull up a map of the world. Now tear it apart and push it back together. "
            "Three hundred million years ago, there was just one continent — "
            "a single colossal landmass called Pangaea. "
            "You could have walked from the South Pole to the equator "
            "without ever crossing an ocean. "
            "But the ground beneath your feet is not solid and still. "
            "It floats on slow, churning currents deep inside the Earth. "
            "Over millions of years, Pangaea cracked, split, and drifted apart "
            "into the continents we know. "
            "And they haven't stopped. Right now, beneath you, "
            "the world is still slowly tearing itself apart."
        ),
    },
    {
        "id": "19-earths-magnetic-shield",
        "title": "Earth's Invisible Shield",
        "keywords": ["earth magnetic field", "aurora", "magnetosphere", "solar wind"],
        "script": (
            "Right now, the Sun is trying to strip our planet bare. "
            "A storm of deadly radiation streams toward Earth every second — "
            "enough to tear away our atmosphere and leave the surface lifeless. "
            "Something is stopping it. "
            "Deep underground, an ocean of molten iron churns and spins, "
            "and that motion wraps the whole planet in an invisible magnetic shield. "
            "It deflects the Sun's fury out into space. "
            "We know what happens without one — just look at Mars, "
            "a cold, airless world that lost its shield long ago. "
            "When that invisible force field flickers near the poles, "
            "it paints the sky in light. We call it the aurora."
        ),
    },
    {
        "id": "20-the-moon-and-tides",
        "title": "The Moon and the Tides",
        "keywords": ["ocean tide", "full moon", "coastline", "moon earth"],
        "script": (
            "Twice a day, the sea rises and falls as if the whole ocean is breathing. "
            "What moves that unimaginable weight of water? "
            "A world a quarter million miles away. "
            "The Moon's gravity pulls the oceans into great bulges "
            "that sweep around the planet as the tides. "
            "Those restless shorelines may have been the cradle of life itself, "
            "the ever-changing pools where sea first met land. "
            "The Moon even holds our planet steady, keeping our seasons mild. "
            "But it is quietly slipping away — a few centimetres every year. "
            "Far in the future, the tides will weaken, "
            "and our nights will grow a little darker."
        ),
    },
    {
        "id": "21-deep-time",
        "title": "The Terrifying Scale of Deep Time",
        "keywords": ["geologic time", "rock strata", "grand canyon", "fossil layers"],
        "script": (
            "Try to feel how old the Earth really is. You can't. No one can. "
            "So shrink it down. Squeeze all four and a half billion years "
            "into a single twenty-four-hour day. "
            "Earth forms at midnight. Life appears before dawn. "
            "But animals don't show up until nine at night. "
            "The dinosaurs arrive around eleven — and are gone before midnight. "
            "And all of human history, every empire, every person who has ever lived, "
            "fills only the last fraction of the final second. "
            "We arrived a heartbeat ago, in a story billions of years long. "
            "Remember that the next time you think a century is a long time."
        ),
    },
    {
        "id": "22-oxygen-and-fire",
        "title": "Oxygen, Fire, and Life",
        "keywords": ["forest fire", "oxygen atmosphere", "wildfire", "green forest"],
        "script": (
            "Take a breath. That invisible gas keeping you alive "
            "also shaped the entire history of this planet — "
            "and it hasn't always been here. "
            "For half of Earth's existence, there was almost no oxygen at all. "
            "Once it flooded the air, everything changed. "
            "Animals could grow large, move fast, and power hungry brains. "
            "But oxygen unlocked something else, too: fire. "
            "Only when the air grew rich enough could a lightning strike "
            "set a forest ablaze. Fire reshaped the land itself — "
            "and far in the future, one clever species would learn to tame it, "
            "and change the world forever."
        ),
    },
    {
        "id": "23-mass-extinctions",
        "title": "The Five Great Extinctions",
        "keywords": ["mass extinction", "fossil record", "extinct species", "asteroid"],
        "script": (
            "Five times, life on Earth has almost been erased. "
            "We call them the Big Five. "
            "Ice, fire, poisoned seas, and a city-sized asteroid "
            "have each wiped out the majority of all living things. "
            "Each time, the world fell silent — "
            "and each time, against the odds, life clawed its way back, "
            "often stranger and more diverse than before. "
            "After every disaster, a new cast of creatures inherited the Earth. "
            "But here is the warning hidden in the rocks: "
            "many scientists believe a sixth extinction is beginning now, "
            "and this time the cause is us. "
            "The difference is, this time, someone understands what's happening."
        ),
    },
    {
        "id": "24-return-to-the-sea",
        "title": "The Whales That Walked",
        "keywords": ["whale evolution", "ambulocetus", "prehistoric whale", "ocean mammal"],
        "script": (
            "The largest animal that has ever existed is alive right now — "
            "the blue whale, bigger than any dinosaur. "
            "But here's the secret buried in its bones. "
            "Fifty million years ago, the ancestors of whales "
            "walked on four legs along the water's edge, no bigger than a dog. "
            "Slowly, generation by generation, they returned to the sea. "
            "Their legs shrank away. Their nostrils crept to the tops of their heads "
            "and became blowholes. Their bodies swelled to giants. "
            "And deep inside a whale today, hidden and useless, "
            "lie tiny leg bones — the ghostly memory of the day "
            "whales could walk on land."
        ),
    },
    {
        "id": "25-green-revolution-flowers",
        "title": "When Flowers Conquered the World",
        "keywords": ["flowering plants", "cretaceous flowers", "bee pollination", "wildflowers"],
        "script": (
            "For most of Earth's history, the world never bloomed. "
            "It was green, but there was not a single flower anywhere. "
            "Then, in the age of the dinosaurs, flowers appeared — "
            "and quietly took over the planet. "
            "Their weapon was seduction. "
            "By offering sweet nectar, they tricked insects into carrying their pollen, "
            "spreading faster than any plant before them. "
            "In their wake came bees, butterflies, and fruit. "
            "Without that silent, beautiful revolution, "
            "there would be no orchards, no grasslands, no honey — "
            "and much of the food on your plate "
            "would simply never have existed."
        ),
    },
    {
        "id": "26-breathing-planet",
        "title": "Earth, the Living Planet",
        "keywords": ["earth from space", "blue marble", "biosphere", "planet earth"],
        "script": (
            "From space, Earth doesn't look like a rock. It looks alive. "
            "A swirling marble of blue oceans, white storms, and green land. "
            "And in a way, it is alive. "
            "Forests breathe in carbon and breathe out the air we need. "
            "Oceans store heat and drive the weather. "
            "Living things, rock, water, and sky are locked together "
            "in a vast, delicate balance, recycling the same atoms for billions of years. "
            "The carbon in your body was once in the sky, "
            "once inside a plant, perhaps once inside a dinosaur. "
            "Earth isn't just a planet with life on it. "
            "It's a planet shaped by life."
        ),
    },
    {
        "id": "27-future-of-earth",
        "title": "The Far Future of Earth",
        "keywords": ["red giant sun", "future earth", "distant future", "sun expanding"],
        "script": (
            "Earth's story is far from over — but it does have an ending. "
            "In the distant future, the continents will crash together "
            "into a new supercontinent, then tear apart once more. "
            "The Sun, slowly and relentlessly, is growing hotter. "
            "In about a billion years, it will boil away the oceans. "
            "And in five billion years, it will swell into a vast red giant, "
            "perhaps swallowing our planet whole. "
            "It sounds like doom — but that is billions of years away, "
            "longer than life has existed so far. "
            "The truth is thrilling: Earth's greatest chapters "
            "may still be unwritten. We are only at the beginning."
        ),
    },
    {
        "id": "28-water-the-time-traveler",
        "title": "The Ancient Journey of Water",
        "keywords": ["water cycle", "comet ice", "ocean waves", "raindrops"],
        "script": (
            "The next glass of water you drink is older than the dinosaurs — "
            "older, perhaps, than the Earth itself. "
            "Much of our water may have arrived billions of years ago, "
            "frozen inside comets and asteroids that slammed into the young planet. "
            "And not a single drop has ever been lost. "
            "The same water rises into clouds, falls as rain, "
            "flows to the sea, and rises again, over and over, "
            "for billions of years. "
            "The water in your body has been an ocean, a storm cloud, "
            "a glacier, a river. "
            "Every time you take a sip, "
            "you are drinking the deep past of the whole planet."
        ),
    },
    {
        "id": "29-the-first-forests",
        "title": "The First Forests",
        "keywords": ["ancient forest", "archaeopteris", "devonian plants", "prehistoric trees"],
        "script": (
            "Trees feel timeless — but there was an age when not a single one existed. "
            "The first real forests rose around three hundred and eighty-five million years ago, "
            "and when they did, they transformed the planet with terrifying power. "
            "Their roots cracked solid rock into soil. "
            "Their leaves pulled so much carbon from the air "
            "that they cooled the entire climate. "
            "They even reshaped the rivers, trapping mud with their roots. "
            "These silent giants rebuilt the land, the water, and the sky — "
            "preparing a world that complex life could finally call home. "
            "Every forest you've ever walked through began with them."
        ),
    },
    {
        "id": "30-why-earth-is-special",
        "title": "Why Earth Is So Special",
        "keywords": ["earth from space", "habitable planet", "blue planet", "goldilocks zone"],
        "script": (
            "We have searched the sky for thousands of worlds. "
            "We have found nothing like Earth. "
            "It sits in a narrow band around the Sun — not too hot, not too cold — "
            "where water can stay liquid. "
            "It has a magnetic shield, a steadying Moon, "
            "an atmosphere we can breathe, and a restless crust that renews itself. "
            "Any one of these might be common across the universe. "
            "But all of them together, on a single world, for billions of years? "
            "That may be extraordinarily rare. "
            "Whether there are other Earths waiting in the dark, "
            "or whether we are truly alone, "
            "is the greatest question we have ever asked."
        ),
    },
]
