import random
import time
import json

# =========================
# 🔰 UTILITAS
# =========================
def slow_print(text, delay=0.03):
    """Print text dengan efek typing"""
    for c in text:
        print(c, end='', flush=True)
        time.sleep(delay)
    print()

def display_status(player, enemy):
    """Display combat status"""
    weapon_name = player['weapon']['name']
    weapon_bonus = player['weapon']['bonus']
    total_attack = player['attack'] + weapon_bonus
    
    items_summary = ", ".join(f"{k}: {v}" for k, v in player['items'].items())
    
    print(f"\n{'='*60}")
    print(f"👾 {enemy['name']} | HP: {enemy['hp']}/{enemy['max_hp']}")
    print(f"🚀 {player['name']} (Lv.{player['level']}) | HP: {player['hp']}/{player['max_hp']} | O2: {player['oxygen']}%")
    print(f"⚡ Energy Cells: {player['energy']} | Weapon: {weapon_name} (+{weapon_bonus} ATK)")
    print(f"🎒 Items: {items_summary}")
    print(f"{'='*60}\n")

# =========================
# 👾 MONSTER & BOSS DATA
# =========================
CHAPTERS_DATA = {
    1: {
        "name": "🔴 Crash Site",
        "location": "Wreckage Zone Alpha-7",
        "mobs": [
            {"name": "Scragg Hatchling", "hp": 30, "attack": 5, "defense": 0, "exp": 20, "energy": 15},
            {"name": "Spitter Bug", "hp": 25, "attack": 7, "defense": 1, "exp": 18, "energy": 12}
        ],
        "boss": {
            "name": "⭐ SCRAGG ALPHA", 
            "hp": 100, 
            "attack": 15, 
            "defense": 4, 
            "exp": 120, 
            "energy": 80,
            "intro": "Seekor Scragg raksasa keluar dari bayang-bayang. Mata merahnya mengunci targetmu!"
        },
        "mobs_to_fight": 3,
        "story_key": "chapter1"
    },
    
    2: {
        "name": "🟠 The Wasteland",
        "location": "Desert Plains",
        "mobs": [
            {"name": "Vex Scout", "hp": 50, "attack": 12, "defense": 3, "exp": 30, "energy": 25},
            {"name": "Rock Crawler", "hp": 55, "attack": 10, "defense": 5, "exp": 28, "energy": 22}
        ],
        "boss": {
            "name": "⭐ VEX WARLORD", 
            "hp": 150, 
            "attack": 22, 
            "defense": 8, 
            "exp": 180, 
            "energy": 120,
            "intro": "Seorang warrior Vex berzirah berat menghadangmu. Dia mengayunkan plasma blade!"
        },
        "mobs_to_fight": 4,
        "story_key": "chapter2"
    },
    
    3: {
        "name": "🟢 Toxic Zones",
        "location": "Contaminated Sector",
        "mobs": [
            {"name": "Spore Zombie", "hp": 70, "attack": 16, "defense": 4, "exp": 40, "energy": 35},
            {"name": "Acid Beetle", "hp": 65, "attack": 18, "defense": 6, "exp": 38, "energy": 32}
        ],
        "boss": {
            "name": "⭐ ZYRAX MUTANT", 
            "hp": 200, 
            "attack": 28, 
            "defense": 10, 
            "exp": 250, 
            "energy": 160,
            "intro": "Makhluk mutan penuh tumor toxic muncul. Asam menetes dari tubuhnya!"
        },
        "mobs_to_fight": 4,
        "story_key": "chapter3"
    },
    
    4: {
        "name": "🔵 The Hive",
        "location": "Queen's Chamber",
        "mobs": [
            {"name": "Hive Drone", "hp": 85, "attack": 20, "defense": 7, "exp": 50, "energy": 45},
            {"name": "Nexara Spawn", "hp": 80, "attack": 22, "defense": 8, "exp": 48, "energy": 42}
        ],
        "boss": {
            "name": "👑 QUEEN NEXARA", 
            "hp": 300, 
            "attack": 35, 
            "defense": 15, 
            "exp": 500, 
            "energy": 250,
            "intro": "Ratu alien raksasa membuka sayapnya. Portal dimensi berputar di belakangnya!"
        },
        "mobs_to_fight": 5,
        "story_key": "final"
    }
}

# =========================
# 📖 STORY DATA
# =========================
STORY_CHAPTERS = {
    "intro": {
        "title": "🚀 Year 2157: Lost in Space",
        "text": """
Misi Mars-Europa gagal total.

Kapal "Horizon Explorer" tertarik anomali gravitasi.
Black hole? Wormhole? Kamu tidak tahu.

Yang kamu tahu: sudah 20 tahun berlalu.
Life support pod membangunkanmu di planet asing.

Di luar jendela: langit ungu, tiga matahari, vegetasi bioluminescent.

System AI berbisik: "Oxygen: 72 hours remaining."

Misi baru: BERTAHAN HIDUP.
""",
        "choices": [
            {
                "text": "Keluar pod dengan hati-hati, scan area dulu", 
                "alignment": "neutral", 
                "response": "Kamu mengaktifkan scanner. Data mulai masuk... planet ini BERBAHAYA.",
                "bonus": {"energy": 50}
            },
            {
                "text": "Langsung keluar dan cari sumber air", 
                "alignment": "good", 
                "response": "Survival instinct. Air = kehidupan. Kamu menemukan sumber air kristal!",
                "bonus": {"hp": 30}
            },
            {
                "text": "Ambil senjata darurat, siap untuk ancaman", 
                "alignment": "evil", 
                "response": "Kamu grab laser pistol. Di planet asing, kekuatan adalah segalanya.",
                "bonus": {"attack": 5}
            }
        ]
    },
    
    "chapter1": {
        "title": "⚔️ Chapter 1: First Blood",
        "text": """
Kamu mengalahkan Scragg Alpha.

Dari tubuhnya, kamu menemukan... technology chip?
Alien ini punya teknologi. Berarti ada PERADABAN di sini.

Di kejauhan, kamu melihat asap. Settlement?

Tapi kamu juga mendengar suara... seseorang berbicara bahasa manusia?!

"Hello? Is anyone there?" Suara wanita. Accented, but human.
""",
        "choices": [
            {
                "text": "Jawab dengan hati-hati, mungkin dia bisa dipercaya", 
                "alignment": "good", 
                "response": "Dia muncul - Lyra, ilmuwan terbuang dari Earth Colony. Kamu tidak sendirian!",
                "bonus": {"items": {"Nano-heal": 3}}
            },
            {
                "text": "Diam dan ikuti dia secara sembunyi-sembunyi", 
                "alignment": "neutral", 
                "response": "Trust harus dibuktikan. Kamu observe dari jauh, gathering intel.",
                "bonus": {"energy": 80}
            },
            {
                "text": "Arahkan senjata, 'Show yourself! Now!'", 
                "alignment": "evil", 
                "response": "Dia mengangkat tangan. 'Aggressive type, huh?' Takut itu kontrol.",
                "bonus": {"attack": 7}
            }
        ]
    },
    
    "chapter2": {
        "title": "🤝 Chapter 2: Alliances",
        "text": """
Vex Warlord tumbang.

Lyra menjelaskan: "Vex adalah warrior race. Mereka menghormati kekuatan."

Ternyata, ada lebih banyak factions di planet ini:
- Vex (warriors, honor-bound)
- Zyrax (mutants, chaotic)
- Nexara Hive (collective mind, expansionist)

"We need to pick a side... or make our own," kata Lyra.

Di ruins dekat, ada ancient beacon. Mungkin bisa kirim sinyal ke Earth?
Tapi... butuh MASSIVE power source.
""",
        "choices": [
            {
                "text": "Fokus ke beacon. Pulang ke Earth adalah prioritas!", 
                "alignment": "good", 
                "response": "Kamu mulai repair beacon. Ada harapan untuk pulang.",
                "bonus": {"items": {"Signal Booster": 1}}
            },
            {
                "text": "Explore lebih dalam, planet ini punya rahasia", 
                "alignment": "neutral", 
                "response": "Knowledge is power. Kamu menemukan ancient alien technology!",
                "bonus": {"energy": 120, "exp": 100}
            },
            {
                "text": "Manfaatkan konflik alien untuk keuntungan kita", 
                "alignment": "evil", 
                "response": "Kamu mulai supply weapons ke salah satu faction. Profit > morals.",
                "bonus": {"energy": 200, "attack": 10}
            }
        ]
    },
    
    "chapter3": {
        "title": "☠️ Chapter 3: The Truth",
        "text": """
Zyrax Mutant hancur.

Tapi ada sesuatu yang aneh...
Semua alien ini ter-infected oleh SOMETHING.

Lyra menemukan data: "Oh god... ini bukan planet natural."

PLANET INI ADALAH EXPERIMENT.
Ancient alien race menciptakan planet ini sebagai... testing ground.

Dan Queen Nexara? Dia adalah THE FAILED EXPERIMENT yang gain consciousness.

Dia ingin ESCAPE. Beacon yang kamu repair?
DIA BISA PAKAI ITU UNTUK INVASI EARTH.

"We have two choices," Lyra trembles.
"Destroy the beacon and stay here forever..."
"Or kill Nexara and risk her hive going berserk."
""",
        "choices": [
            {
                "text": "We destroy Nexara. Earth tidak boleh terkena ancaman ini!", 
                "alignment": "good", 
                "response": "Kamu make the hard choice. Untuk kemanusiaan.",
                "bonus": {"hp": 50, "items": {"Nano-heal": 5}}
            },
            {
                "text": "Kita bisa control Nexara. Harness her power!", 
                "alignment": "evil", 
                "response": "Power corrupts. Tapi kamu tidak peduli. Kamu MAU power itu.",
                "bonus": {"attack": 15, "defense": 10}
            },
            {
                "text": "Ada jalan ketiga. Kita bisa negosiasi dengan Nexara", 
                "alignment": "neutral", 
                "response": "Diplomacy di saat genting. Berani, tapi mungkin... wise?",
                "bonus": {"energy": 150, "items": {"Shield Generator": 1}}
            }
        ]
    },
    
    "final": {
        "title": "👑 Chapter 4: The Hive",
        "text": """
The Hive. Queen's Chamber.

Queen Nexara menunggumu di tahta biomechanical.
Portal swirling behind her - gateway to dimensional travel.

"Human," her voice echoes in your mind telepathically.
"You have killed my children. Destroyed my armies."

"But I sense... conflict within you."

She stands. Massive. Terrifying. Beautiful in an alien way.

"Join me. Together, we reshape universe."
"Refuse... and die with this dying planet."

Lyra grips your arm. "Whatever you choose... I'm with you."

This is it.
YOUR CHOICE WILL DETERMINE THE FATE OF HUMANITY.
"""
    }
}

# =========================
# 🎭 STORY FUNCTIONS
# =========================
def init_story_state(player):
    """Initialize story tracking"""
    player['story'] = {
        'alignment': {'good': 0, 'evil': 0, 'neutral': 0},
        'choices_made': [],
        'has_lyra': False
    }

def show_story(chapter_key, player):
    """Tampilkan chapter story"""
    if chapter_key not in STORY_CHAPTERS:
        return
    
    chapter = STORY_CHAPTERS[chapter_key]
    slow_print("\n" + "="*60)
    slow_print(chapter['title'].center(60))
    slow_print("="*60 + "\n")
    
    text = chapter['text'].format(name=player['name'])
    slow_print(text)
    time.sleep(1)

def story_choice(chapter_key, player):
    """Player membuat pilihan story"""
    if chapter_key not in STORY_CHAPTERS:
        return
    
    chapter = STORY_CHAPTERS[chapter_key]
    
    if 'choices' not in chapter:
        return
    
    slow_print("\n💭 What will you do?\n")
    
    for i, choice in enumerate(chapter['choices'], 1):
        slow_print(f"{i}. {choice['text']}")
    
    while True:
        try:
            choice_num = int(input("\nYour choice: ")) - 1
            if 0 <= choice_num < len(chapter['choices']):
                break
            slow_print("❌ Invalid choice!")
        except ValueError:
            slow_print("❌ Enter a number!")
    
    chosen = chapter['choices'][choice_num]
    
    # Track alignment
    player['story']['alignment'][chosen['alignment']] += 1
    player['story']['choices_made'].append({
        'chapter': chapter_key,
        'choice': chosen['text'],
        'alignment': chosen['alignment']
    })
    
    # Show response
    slow_print(f"\n✨ {chosen['response']}\n")
    time.sleep(2)
    
    # Apply bonuses
    if 'bonus' in chosen:
        for key, value in chosen['bonus'].items():
            if key == 'hp':
                player['hp'] = min(player['max_hp'], player['hp'] + value)
                slow_print(f"💚 +{value} HP!")
            elif key == 'attack':
                player['attack'] += value
                slow_print(f"⚔️ +{value} Attack!")
            elif key == 'defense':
                player['defense'] += value
                slow_print(f"🛡️ +{value} Defense!")
            elif key == 'energy':
                player['energy'] += value
                slow_print(f"⚡ +{value} Energy Cells!")
            elif key == 'items':
                for item_name, item_count in value.items():
                    player['items'][item_name] = player['items'].get(item_name, 0) + item_count
                    slow_print(f"🎁 +{item_count} {item_name}!")
            elif key == 'exp':
                player['exp'] += value
                slow_print(f"⭐ +{value} EXP!")
    
    time.sleep(1)

def get_alignment(player):
    """Get dominant alignment"""
    align = player['story']['alignment']
    if align['good'] > align['evil'] and align['good'] > align['neutral']:
        return 'good'
    elif align['evil'] > align['good'] and align['evil'] > align['neutral']:
        return 'evil'
    else:
        return 'neutral'

# =========================
# ⚔️ COMBAT SYSTEM
# =========================
def player_attack(player, enemy):
    """Player attacks enemy"""
    base_attack = player['attack'] + player['weapon']['bonus']
    
    # 15% miss chance
    if random.random() < 0.15:
        slow_print("❌ Your shot missed!")
        return False
    
    # Calculate damage
    raw_damage = random.randint(base_attack - 5, base_attack + 5)
    defense_factor = 100 / (100 + enemy.get('defense', 0))
    damage = int(raw_damage * defense_factor)
    
    # 20% critical chance
    if random.random() < 0.2:
        damage *= 2
        slow_print("💥 CRITICAL HIT!")
    
    enemy['hp'] = max(0, enemy['hp'] - damage)
    slow_print(f"⚡ You blast {enemy['name']} for {damage} damage!")
    
    if enemy['hp'] <= 0:
        slow_print(f"💀 {enemy['name']} is eliminated!")
        return True
    
    slow_print(f"   {enemy['name']} HP: {enemy['hp']}/{enemy['max_hp']}")
    return False

def enemy_turn(enemy, player):
    """Enemy attacks or heals"""
    action = random.randint(1, 10)
    
    if action <= 7:  # 70% attack
        raw_damage = random.randint(enemy['attack'] - 3, enemy['attack'] + 3)
        defense_factor = 100 / (100 + player.get('defense', 0))
        damage = int(raw_damage * defense_factor)
        player['hp'] = max(0, player['hp'] - damage)
        slow_print(f"💥 {enemy['name']} attacks you for {damage} damage!")
    else:  # 30% heal
        heal = random.randint(15, 30)
        enemy['hp'] = min(enemy['max_hp'], enemy['hp'] + heal)
        slow_print(f"💚 {enemy['name']} regenerates +{heal} HP!")

def use_item(player, item_name):
    """Use consumable item"""
    if player['items'].get(item_name, 0) <= 0:
        slow_print(f"❌ You don't have any {item_name}!")
        return False
    
    player['items'][item_name] -= 1
    
    if item_name == "Nano-heal":
        heal = 40
        player['hp'] = min(player['max_hp'], player['hp'] + heal)
        slow_print(f"💉 Nano-heal injected! +{heal} HP!")
    elif item_name == "Shield Generator":
        player['defense'] += 5
        slow_print(f"🛡️ Shield activated! +5 Defense (permanent)!")
    
    return True

# =========================
# 💰 SUPPLY POD (Shop)
# =========================
def supply_pod(player):
    """Supply pod shop"""
    slow_print("\n📦 SUPPLY POD - Salvaged Equipment")
    slow_print("="*40)
    slow_print("1. Nano-heal (+40 HP) - 40 Energy")
    slow_print("2. Plasma Pistol (+8 ATK) - 120 Energy")
    slow_print("3. Plasma Rifle (+15 ATK) - 250 Energy")
    slow_print("4. Exo-Armor (+10 DEF) - 200 Energy")
    slow_print("5. Exit")
    
    choice = input("\nSelect: ")
    
    if choice == "1":
        if player['energy'] >= 40:
            player['energy'] -= 40
            player['items']['Nano-heal'] = player['items'].get('Nano-heal', 0) + 1
            slow_print("✅ Purchased Nano-heal!")
        else:
            slow_print("❌ Insufficient Energy Cells!")
    
    elif choice == "2":
        if player['energy'] >= 120 and player['weapon']['bonus'] < 8:
            player['energy'] -= 120
            player['weapon'] = {"name": "Plasma Pistol", "bonus": 8}
            slow_print("⚡ Equipped Plasma Pistol! +8 ATK")
        elif player['weapon']['bonus'] >= 8:
            slow_print("❌ You already have better weapon!")
        else:
            slow_print("❌ Insufficient Energy!")
    
    elif choice == "3":
        if player['energy'] >= 250:
            player['energy'] -= 250
            player['weapon'] = {"name": "Plasma Rifle", "bonus": 15}
            slow_print("🔥 Equipped Plasma Rifle! +15 ATK")
        else:
            slow_print("❌ Insufficient Energy!")
    
    elif choice == "4":
        if player['energy'] >= 200:
            player['energy'] -= 200
            player['defense'] += 10
            slow_print("🛡️ Exo-Armor installed! +10 DEF")
        else:
            slow_print("❌ Insufficient Energy!")

# =========================
# 📊 PROGRESSION
# =========================
def level_up(player):
    """Check and apply level up"""
    needed = player['level'] * 60
    if player['exp'] >= needed:
        player['level'] += 1
        player['exp'] -= needed
        player['max_hp'] += 15
        player['attack'] += 3
        player['defense'] += 2
        player['hp'] = player['max_hp']
        slow_print(f"\n🌟 LEVEL UP! Now Level {player['level']}!")
        slow_print(f"   +15 Max HP | +3 ATK | +2 DEF\n")

def reward(player, enemy):
    """Give rewards after combat"""
    energy_earned = enemy.get('energy', 20)
    exp_earned = enemy.get('exp', 30)
    
    player['energy'] += energy_earned
    player['exp'] += exp_earned
    
    slow_print(f"🏆 Gained {energy_earned} Energy Cells and {exp_earned} EXP!")
    level_up(player)

# =========================
# 🎬 ENDINGS
# =========================
def show_ending(player):
    """Show ending based on alignment"""
    alignment = get_alignment(player)
    
    slow_print("\n" + "="*60)
    slow_print("🎬 E N D I N G".center(60))
    slow_print("="*60 + "\n")
    time.sleep(2)
    
    if alignment == 'good':
        slow_print("""
🌟 HERO'S RETURN 🌟

You defeated Queen Nexara and closed the dimensional portal.

With Lyra's help, you repaired the beacon.
Earth Alliance received your signal.

3 months later, a rescue ship arrived.

You returned to Earth as a HERO.
The one who stopped an alien invasion before it began.

But sometimes, you look at the stars...
And wonder about that strange, beautiful, deadly planet.

Lyra chose to stay on Xylor-7.
"Someone has to make sure this never happens again," she said.

You visit her grave every year.
She died protecting the planet she loved.

THE UNIVERSE IS SAFE.
THANKS TO YOU.
""")
    
    elif alignment == 'evil':
        slow_print("""
🔥 WARLORD ENDING 🔥

You killed Queen Nexara... and absorbed her power.

The Hive Mind connected to yours.
Thousands of aliens now obey YOUR will.

You didn't return to Earth.
Why would you?

Here, you are GOD.

You used the beacon not to call for rescue...
But to send a MESSAGE to Earth:

"A new power has risen. Bow... or be destroyed."

Lyra tried to stop you.
She failed.

PLANET XYLOR-7 NOW HAS A NEW RULER.
AND EARTH... WILL SOON KNEEL.
""")
    
    else:  # neutral
        slow_print("""
⚖️ NEW WORLD ENDING ⚖️

You defeated Nexara through diplomacy and strategy.

Rather than destroying the Hive, you REFORMED it.
With Lyra's science and your leadership, you created...

A NEW CIVILIZATION.

Humans, Vex, and reformed Hive Drones living together.
A hybrid society. A new beginning.

You sent signal to Earth:
"Found habitable planet. Peaceful colonization possible."

Earth Colony Ship arrived 5 years later.

You became Governor of XYLOR-7 COLONY.

The first INTERSPECIES COLONY in human history.

It's not perfect. There are conflicts.
But you built something BEAUTIFUL from chaos.

A BRIDGE BETWEEN WORLDS.
A HOPE FOR THE FUTURE.
""")
    
    slow_print(f"\n📊 YOUR JOURNEY:")
    slow_print(f"   Final Level: {player['level']}")
    slow_print(f"   Alignment: {alignment.upper()}")
    slow_print(f"   Good Choices: {player['story']['alignment']['good']}")
    slow_print(f"   Evil Choices: {player['story']['alignment']['evil']}")
    slow_print(f"   Neutral Choices: {player['story']['alignment']['neutral']}")
    slow_print(f"\n   Total Energy Collected: {player['energy']}")
    slow_print(f"   Chapters Completed: 4/4")

# =========================
# 💾 SAVE/LOAD
# =========================
def save_game(player, current_chapter, mobs_defeated):
    """Save game progress"""
    data = {
        "player": player,
        "chapter": current_chapter,
        "mobs_defeated": mobs_defeated
    }
    with open("astronaut_save.json", "w") as f:
        json.dump(data, f, indent=2)
    slow_print("💾 Progress saved!")

def load_game():
    """Load saved game"""
    try:
        with open("astronaut_save.json", "r") as f:
            data = json.load(f)
        slow_print("📂 Save file found! Loading progress...")
        time.sleep(1)
        return data["player"], data["chapter"], data["mobs_defeated"]
    except FileNotFoundError:
        return None, 1, 0

# =========================
# 🎮 MAIN GAME
# =========================
def main():
    # Try load save
    loaded_player, current_chapter, mobs_defeated = load_game()
    
    if loaded_player:
        player = loaded_player
        slow_print(f"\nWelcome back, {player['name']}!")
        time.sleep(1)
    else:
        # New game
        slow_print("="*60)
        slow_print("🚀 LOST ASTRONAUT 🚀".center(60))
        slow_print("A Sci-Fi Survival RPG".center(60))
        slow_print("="*60 + "\n")
        time.sleep(1)
        
        name = input("Enter astronaut name: ")
        
        player = {
            "name": name,
            "hp": 100,
            "max_hp": 100,
            "attack": 12,
            "defense": 5,
            "level": 1,
            "exp": 0,
            "energy": 50,
            "oxygen": 100,
            "items": {"Nano-heal": 3},
            "weapon": {"name": "Emergency Laser", "bonus": 0}
        }
        
        init_story_state(player)
        
        # Show intro
        show_story("intro", player)
        story_choice("intro", player)
        
        current_chapter = 1
        mobs_defeated = 0
    
    # Main game loop
    while current_chapter <= 4:
        chapter_data = CHAPTERS_DATA[current_chapter]
        
        # Check if boss time
        if mobs_defeated >= chapter_data['mobs_to_fight']:
            # BOSS BATTLE
            slow_print(f"\n{'='*60}")
            slow_print(f"⚠️  BOSS APPROACHING".center(60))
            slow_print(f"{'='*60}\n")
            time.sleep(2)
            
            # Show story before boss
            show_story(chapter_data['story_key'], player)
            if chapter_data['story_key'] != 'final':
                story_choice(chapter_data['story_key'], player)
            
            boss = chapter_data['boss'].copy()
            boss['max_hp'] = boss['hp']
            
            slow_print(f"\n🔥 {boss['intro']}\n")
            time.sleep(2)
            
            # Boss fight
            while boss['hp'] > 0 and player['hp'] > 0:
                display_status(player, boss)
                
                print("1. Attack")
                print(f"2. Use Nano-heal - Remaining: {player['items'].get('Nano-heal', 0)}")
                print("3. Supply Pod")
                print("4. Save & Quit")
                
                action = input("\nAction: ")
                
                if action == "1":
                    if player_attack(player, boss):
                        slow_print(f"\n🎊 BOSS DEFEATED! Chapter {current_chapter} Complete!")
                        reward(player, boss)
                        current_chapter += 1
                        mobs_defeated = 0
                        save_game(player, current_chapter, mobs_defeated)
                        time.sleep(2)
                        break
                    if boss['hp'] > 0:
                        enemy_turn(boss, player)
                        if player['hp'] <= 0:
                            slow_print("\n💀 MISSION FAILED. You are KIA.")
                            return
                
                elif action == "2":
                    use_item(player, "Nano-heal")
                    if boss['hp'] > 0:
                        enemy_turn(boss, player)
                        if player['hp'] <= 0:
                            slow_print("\n💀 MISSION FAILED. You are KIA.")
                            return
                
                elif action == "3":
                    supply_pod(player)
                
                elif action == "4":
                    save_game(player, current_chapter, mobs_defeated)
                    slow_print("👋 Until next time, Astronaut.")
                    return
        
        else:
            # Random mob encounter
            mob = random.choice(chapter_data['mobs']).copy()
            mob['max_hp'] = mob['hp']
            
            # Scale with progress
            mob['hp'] += mobs_defeated * 3
            mob['attack'] += mobs_defeated * 1
            
            slow_print(f"\n📍 Location: {chapter_data['location']}")
            slow_print(f"🔴 {mob['name']} detected!\n")
            time.sleep(1)
                        # Mulai pertarungan melawan mob biasa
            while mob['hp'] > 0 and player['hp'] > 0:
                display_status(player, mob)
                print("1. Attack")
                print(f"2. Use Nano-heal - Remaining: {player['items'].get('Nano-heal', 0)}")
                print("3. Supply Pod")
                print("4. Save & Quit")

                action = input("\nAction: ")

                if action == "1":
                    if player_attack(player, mob):
                        slow_print(f"✅ {mob['name']} defeated!")
                        reward(player, mob)
                        mobs_defeated += 1
                        save_game(player, current_chapter, mobs_defeated)
                        break
                    else:
                        enemy_turn(mob, player)
                        if player['hp'] <= 0:
                            slow_print("\n💀 MISSION FAILED. You are KIA.")
                            return

                elif action == "2":
                    use_item(player, "Nano-heal")
                    if mob['hp'] > 0:
                        enemy_turn(mob, player)
                        if player['hp'] <= 0:
                            slow_print("\n💀 MISSION FAILED. You are KIA.")
                            return

                elif action == "3":
                    supply_pod(player)

                elif action == "4":
                    save_game(player, current_chapter, mobs_defeated)
                    slow_print("👋 Until next time, Astronaut.")
                    return

                else:
                    slow_print("❌ Invalid action!")

        # Kalau sudah menyelesaikan semua chapter
        if current_chapter > 4:
            show_ending(player)
            slow_print("\n🎉 GAME COMPLETED! Thank you for playing LOST ASTRONAUT.")
            break

# Jalankan game
if __name__ == "__main__":
    main()
