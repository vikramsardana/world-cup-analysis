# Four More Years: A comparison between the 2022 and 2026 World Cups

For a link to the data visualization, click [here](https://vikramsardana.github.io/world-cup-analysis/team-profiles/)

The World Cup is the pinnacle of international football, with the stakes heightened by the long break leading to a short number of matches.
Years of strategizing, media hype, and grueling qualification battles can come crashing down in 180 minutes (plus stoppage time).

I was interested in a few questions

* How much does a team's strategy and playstyle change between two World Cups?
* How much of that change is dependent on who their opponents are, compared to the team's own decisions about how they want to approach the games?
* Similar to the above, do teams tend to coalesce to the same style of play when trying to survive against the biggest opponents? Or to put it another way, for the top ranked teams, do they see a normal variety in how their opponents approach the game, or do they end up playing against the same tactics constantly?

Because most teams only play a few matches in each tournament, finding statistically significance in the changes is hard to come by. Instead, most of the comparisons
are simply descriptive statistics - useful (maybe) and interesting, but which have to be considered in the context of the changes between the World Cups, including
differences in the quality of a team's opponents due to the expanded field and the addition of mandatory hydration breaks in each half of play across all games.

## Overall strategy changes

There were a few tactical changes that were noted across the entire World Cup field. These included

* More dribbling. Teams tried 4.0 take-ons for every 100 passes, up from 1.7.
* Higher lines and shorter shapes in attack. With the ball in the final third, teams' back lines sat 57.2 m from their own goal, up from 53.3 m. The team was also 33.5 m from back to front, down from 36.2 m. When building up through midfield, the back line sat a bit higher too at 42.6 m, up from 40.4 m.
* Less pressing. Teams made 54.6 pressures for every 100 opponent passes, down from 59.2. They also spent less of the game pressing in midfield (FIFA's "mid press" phase): 3.7% of ball-in-play time, down from 5.4%. **This is contradictory to some other analysis that has been conducted on the 2026 World Cup.**
* More time defending deep, and tighter when they did. Teams spent 23.2% of ball-in-play time in a low block, up from 19.1%. In a low block, the distance from the deepest to the highest outfield player shrank from 25.2 m to 22.5 m.
* Less high-speed running. Players covered 618 m above 20 km/h per 90 minutes played, down from 733 m.
* Goalkeepers played "beyond" more often. Of goalkeepers' kicks off the ground, 4.0% were played "beyond" the opposition, up from 1.2%. 

Each of these held up after accounting for the weaker 2026 field, and again when looking only at the 26 teams that played in both tournaments.


## Team by Team comparisons

An interactive, visual look at team by team differences in approaches between the two World Cups is present [here](https://vikramsardana.github.io/world-cup-analysis/team-profiles/). Some notable changes were
* England defended deeper and much tighter. They spent 25.0% of ball-in-play time in a low block, up from 14.2%, while the field went from 19.1% to 23.2%. In that low block, their deepest and highest outfield players were 18.3 m apart, down from 25.2 m (field: 25.2 m to 22.5 m). All eight of England's 2026 matches were more compact than any of their five in 2022.
* In an average match France took 59% of their corners short, up from 10% and the most of any team in 2026. The field barely moved (20% to 19%). Spain, who favored short corners the most in 2022 (61%), did so only 23% of the time.
* Twenty of the 26 returning teams spent more time in a low block, led by Saudi Arabia, which went from 13.7% to 30.7% of ball-in-play time (field: 19.1% to 23.2%). Six spent less time in a low block this World Cup. France (16.6% to 11.6%) and Uruguay (22.0% to 13.3%) did so against opponents about as strong as in 2022. Canada's 4.4% was the lowest of all 48 teams, though its opponents were much weaker than in 2022 (due to being a 2026 host nation with a favorable draw).
* High-speed running fell for all 26 returning teams, most of all for the USA. In 2022, US players ran more above 20 km/h than any other team: 904 m per 90 minutes. In 2026 that fell to 672 m, a drop of more than 230 m and twice the field's 115 m (733 m to 618 m). Ecuador's drop was the smallest, from 666 m to 645 m. Even so, the USA spent more of the game counter-pressing and high pressing. Counter-pressing rose from 10.3% to 15.4% of ball-in-play time, the most of any team in 2026 (field: 9.5% to 9.8%), and high pressing rose from 5.8% to 7.2% while the field's fell (5.5% to 5.1%). Their pressures per 100 opponent passes still fell, from 63.2 to 55.4, more than the field's drop.

## What drives the changes

I analyzed across the field in both World Cups to determine how much a team's changes were motivated by their own change in approach, as opposed to being reactive to their opponent's perceived skill level or strategic approach.
Because this involved analyzing significantly more matches, I was able to find a level of statistical significance in the findings.
My findings were that

* Teams mostly play their own way. Pooling all 168 matches from both World Cups, I split the variation in each stat into three parts: the team, the opponent, and what changes from game to game. I looked at 20 stats that are mostly a team's own choice (listed under Methodology). For 17 of them, the team part was bigger than the opponent part, though usually within the margin of error. For example, 29% of the variation in how far a goalkeeper's kicks and throws traveled came from the team, and only 6% from the opponent. Still, for 7 of the 20, at least three-quarters of the variation was game to game.
* Teams do adjust to stronger opponents, mostly by going longer. I compared each team only with its own matches in the same tournament, allowing for the score and red cards. Fourteen of the 20 stats shifted significantly with the opponent's pre-tournament Elo rating (a strength score built from past results). Against an opponent 100 points stronger (the average gap between two teams in a match was about 200), the goalkeeper's kicks and throws went 1.5 m further, and the team spent 0.6 percentage points more of ball-in-play time in FIFA's long-ball phase (the average is 4.1%). Without the ball, teams spent 3.5 points more in a low block and 0.9 fewer counter-pressing.
* The opponent matters most for pressing. Time spent counter-pressing depended more on the opponent (38% of the variation) than on the team (20%).
* For the seven stats where the opponent accounted for at least a fifth of the variation, the opponent's Elo rating explained less than half of that part (rough estimates with wide margins of error). It explained the most for counter-pressing (46% of the opponent's 38%, or about 17% of all the variation), the direct share of pressures (43%) and the length of the mid block (38%). It explained the least for time in unopposed build-up (12%), pressures per 100 opponent passes (14%) and line breaks aimed past the last line (15%). The rest is something else about the opponent that a rating doesn't capture.


### Methodology

The following stats were used to analyze how teams approached the game. I intentionally focused on attempts, rather than outcomes, as outcomes are more dependent on the opponent's strength. The stats were:

* Goalkeeper distribution (FIFA's Goalkeeping Distribution page)
  * Average length of the goalkeeper's distributions.
  * Share of those distributions that travelled 40 m or more.
  * Share of kicks off the ground that FIFA classes as played "onto", "into", "around", "through" or "beyond" the opposition (five stats, one per type).
* Going long
  * Share of ball-in-play time in FIFA's long-ball phase (Phases of Play page), as printed.
  * Switches of play per 100 passes (In Possession - Distributions page).
* Breaking lines (Line Breaks pages)
  * Line breaks attempted per 100 passes.
  * Share of attempted line breaks played over a line, rather than through or around it.
  * Share aimed past the opponent's last line.
  * Share played outside the opponent's shape.
* Crossing
  * Open-play crosses attempted per 100 passes (Crosses (Open Play) page). Crosses from set pieces are not included.
* Shooting (Attempts at Goal pages, every attempt including set pieces and penalties)
  * Median distance of the team's shots from the centre of the goal, measured from the shot map.
  * Share of shots taken from outside the box.
  * Share of attempts that were headers.
* Dribbling
  * Take-ons per 100 passes (In Possession - Distributions page).
* Corners (Set Plays page)
  * Share of corners taken short.
  * Share of corners that were inswingers, out of inswingers and outswingers.

Some stats present in the 2026 data were not included as they were measured differently in 2022. These stats, such as offers to receive,  runs in behind, and step-ins were automatically detected in 2026 but were measured by hand in the 2022 World Cup. As a result changes in these metrics between the World Cups cannot be fully relied upon.

To split each stat into team, opponent and game-to-game parts, I used a crossed random-effects model. Each match gives two rows, one for each team (USA's numbers against Paraguay, and Paraguay's against the USA), so 168 matches give 336 rows. A "team" here is a team in one tournament, so Spain 2022 and Spain 2026 count separately. Each stat was first rescaled within its tournament, so that a tournament-wide shift, like the rise in take-ons, doesn't count as a difference between teams.

The model treats each row as the sum of independent pieces:

```
value = tournament average + team effect + opponent effect + game-to-game leftover
```

The team effect is the same in every match a team plays. The opponent effect is the same for every team that faces that opponent. Because the pieces are independent, their variances add up to the total, and the percentages above are each part's share of that total.

This works because the schedule is crossed: every team plays several opponents, and every opponent faces several teams. Two rows by the same team share only the team effect, so how closely they move together measures the team part. Two rows against the same opponent share only the opponent effect, which measures the opponent part. The goalkeeper data shows this directly. Multiplying the rescaled values of every pair of rows by the same team and averaging gives 0.295. Doing the same for pairs against the same opponent gives 0.055. The fitted model, which uses all of these overlaps at once (by restricted maximum likelihood), gives 0.294 and 0.057, the 29% and 6% above. In metres, the typical spread in keeper distance is 4.6 m from the team, 2.0 m from the opponent and 6.8 m from game to game.

For the margin of error, I simulated 300 new sets of results for the same fixtures from the fitted model, refit the model each time, and took the middle 95% of the results. For keeper distance, the team part ranged from 17% to 40% and the opponent part from 0% to 16%.

To see how much of the opponent part comes from strength, I refit the model with the opponent's Elo rating added and measured how much the opponent part shrank. For keeper distance it fell from 0.057 to 0.016, so strength explained 72% of an opponent part that was small to begin with.

This approach has limits:

* The team part measures how consistent a team was within one tournament, not whether it kept its style from 2022 to 2026.
* The game-to-game part isn't only noise. It also holds the particular matchup, the score, red cards, conditions on the day and measurement error.
* With about four matches per team, the estimates are loose.

I also checked the results using Nate Silver's [PELE](https://www.natesilver.net/p/pele-international-football-rankings-soccer-ratings-projections) rankings, and the findings held up with either Elo type methodology.

## Kings of the hill

I was also interested specifically in what matches looked like involving the elite teams (which I defined as Brazil, Argentina, Spain, England, France, and Germany).
Did opponents who were coming into the match as theoretical underdogs adopt an aberration of a strategy, playing differently than they did in their other games?
Did the elite teams, when facing underdogs, tend to face the same strategy over and over, more so than other teams (for example, always facing an opponent who was parking the bus)?

I analyzed this by looking at matches across the two World Cups between one of the elite teams and an underdog team, which I defined as any other team whose pre-tournament Elo rating was at least 100 points below the elite team's (at that gap, the stronger team has an expected result of 0.64).
That leaves out the 7 matches between two elite teams and 5 closer ones, such as Denmark v France in 2022 and Norway v Brazil in 2026.
Each underdog was compared with its own matches against non-elite teams at the same World Cup, with a minimum of two eligible matches, which excluded Costa Rica (2022).
That left 51 matches, with a median gap of 268 points.
Here I used the same 20 stats as above, the ones that reflect a team's own choices. I looked separately at a few stats from out of possession, where a team is more reactive to their opponent.

On those 20 stats, underdogs didn't detectably play differently against the elite teams.

* Only one of the 20 listed stats had a statistically significant difference: underdogs had fewer open-play crosses against elite teams. However one out of 20 stats being significant is about what we would expect from pure luck.
* Some stats barely moved. On average, goalkeepers' distributions were 0.1 m longer than usual, and line breaks attempted were up 0.3 per 100 passes.
* Nor were the changes detectably bigger than a team's normal swing from one match to the next. (I checked this by shuffling, 10,000 times, which of each team's matches counted as the elite one.) For example, an underdog's average goalkeeper distribution against an elite team was typically 8.6 m away from its usual level, against the 9.5 m you'd expect if it were just another match.

Out of possession the underdogs did change, in the way you'd expect from the weaker side, likely because the elite team had more of the ball.

* On average, they spent 8.0 percentage points more of ball-in-play time in a low block and 2.2 points less counter-pressing, and their low block was 2.9 m shorter from back to front.
* Most moved the same way: 36 of the 51 spent more time in a low block than usual, and 41 counter-pressed less.
* These shifts are far too consistent to be chance, but even they weren't detectably bigger than a team's normal swing between matches. For time in a low block, the typical change against an elite team was 13.1 points, against 12.8 for just another match.

Measuring how alike underdogs were needs at least 3 of them per elite team in a tournament. Spain in 2022 and Germany in both tournaments fell short, so these checks use the other 9 elite teams (counting each tournament separately). Underdogs looked more alike against the elite teams than in their other matches on only 2 of the 20 stats. For the share of attempted line breaks played outside the opponent's shape, the variation among underdogs facing an elite team was 53% of what it would have been had each played one of its non-elite matches instead. For the share of goalkeeper kicks played "beyond" the opposition, it was 57%. Only the line-break one held up after allowing for strength.

Is that special to the elite teams? To find out, I ran the same check with every team in turn as the shared opponent.
I counted only opponents that weren't elite teams (and, for the elite teams, only underdogs).
That gave 9 elite teams and 46 others for most stats.
As before, 100% means opponents varied as much as in their other matches, and lower means they were more alike.

Overall, the elite teams' opponents weren't more alike than other teams' opponents. On 13 of the 20 stats, they actually varied more.
A few stats stood out. With only 9 elite teams, none of these gaps is big enough to rule out chance, so they're descriptive:

* More alike against the elite teams: goalkeeper kicks played "beyond" the opposition (57% of usual, against 96% for other teams' opponents), take-ons (73% against 119%) and line breaks played outside the shape (53% against 72%).
* More varied against the elite teams: short corners (165% against 95%), median shot distance (148% against 92%) and line breaks aimed past the last line (114% against 78%).
* Out of possession, underdogs facing the elite teams were more alike in how much they counter-pressed (34% against 70%) and in how long their low block was from back to front (52% against 98%). But they varied more in how much time they spent in a low block (126% against 74%).

So against the elite teams, underdogs kept their own way of playing, and mainly defended deeper and counter-pressed less. Overall, the elite teams didn't face less variety than other teams did, though their opponents were more alike on a few stats, such as counter-pressing.
