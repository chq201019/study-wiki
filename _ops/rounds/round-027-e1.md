# 第 27 轮 E1 记录（扩充现有页，3 页）

分支：`kettu/session-c92b70-expand-existing-19`；只改 round-027.json 分给 E1 的三个文件，未碰 `sidebars.ts`、未新增/删除页面（docs 仍 748）、未改 `round-027.json`、未改台账。

## 1. 交付页面（gate 口径：frontmatter 后的非空行）

| 页面 | 原 | 现 | 目标 | mermaid | 表格 | 带语言代码块 | 参考资料 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| `docs/course/l2-programming-model/state-machine.mdx` | 196 | 408 | 280～340（硬上限 450） | 3 | 10 | 10 | 4 |
| `docs/course/l3-arduino/02-library.mdx` | 181 | 306 | 280～340 | 2 | 12 | 12 | 5 |
| `docs/course/l6-system/storage.mdx` | 164 | 289 | 280～340 | 1 | 12 | 8 | 6 |

`state-machine` 408 行超目标 340、在硬上限 450 内：round-027 的 focus 列了 11 项（建模、switch、表驱动、状态模式、进入/退出/守卫/层次、超时与看门狗、完整例子可测试性），全部落页后压不到 340；未删任何既有小节，只做了改写与增补。

三页 description 分别 76 / 118 / 74 字（限 40～120）；正文无半角 `~`、无 `<!-- -->`、无 TODO/占位，admonition 全部 `:::tip[标题]` 方言写法；标题层级 H1→H2→H3 无跳级。

## 2. 每页补了什么

### 2.1 状态机（196 → 408）

- 新增 `:::tip[这一课的目标]` 五条。
- 新增 §3「先建模：状态、事件、转移、动作」：四概念表、建模三步、`stateDiagram-v2` 状态图、事件源（轮询/中断/队列）三行表、以及"状态机不进 ISR"的红线。
- §4 换成充电流程（Idle/Trickle/CC/CV/Done/Fault）：新增 `goTo()` 唯一切换入口，把 `onExit`/`onEnter`/时间戳刷新收在一处；关键点表从 4 行扩到 5 行。
- §5 表驱动：新增"状态 × 事件"矩阵表（4 状态 × 5 事件）、未定义事件的处理口径、二维索引与线性扫描的取舍。
- §6 状态模式：给全 `IState`/`Ctx`/`goTo()` 骨架与静态实例写法，补代价与收益两段。
- 新增 §7「层次状态机」：复合状态 `stateDiagram-v2`、进入/退出顺序四行规则表（父 entry 先于子、兄弟切换不重跑祖先、子 exit 先于父、父 run 只在子未处理时跑）、Zephyr SMF 的三函数状态表代码、什么时候值得上的判断。
- 新增 §8「超时、时间与看门狗」：三条纪律、`expired()` 有符号差值写法、Task WDT 默认只告警不复位、长动作的两种处理。
- §9 完整例子改成**纯函数**：`btn_feed(&b, pressed, now_ms)` 只吃输入不碰硬件，配 12 行输入序列表 + 两段断言 + 真机薄壳任务（10 ms 采样、20 ms 消抖两个点）。断言在本机 `clang -std=c11 -Wall -Wextra` 编译运行通过。
- 新增 §10「验证清单」6 条；§11 常见坑从 5 行扩到 8 行；§12 下一步加环形缓冲一页。

### 2.2 Arduino 库（181 → 306）

- 新增目标 tip；§1 目录树后补 5 行硬规则表（src 递归编译、只有 src 在 include 路径、examples 必须小写、根目录名 ≤63 字符、extras 被忽略）。
- 新增 §2「library.properties 的每个字段」：14 个字段各一行（必填/可选、语义、写错的后果），补 `category` 允许值、semver 允许与不允许的写法、`name` 不能以 `Arduino` 开头。
- §5 写库骨架：三条设计约定表（头文件即兼容性承诺、`extern "C"`、构造函数不碰硬件、`begin()` 返回 bool 可重入）、`MyDHT.h` + `MyDHT.cpp` 完整骨架（带 `Err` 枚举与校验和）。
- 新增 §6「examples 与 keywords.txt」：例程目录约定 + `keywords.txt` 四字段表 + 真正的 tab 分隔示例（KEYWORD1/2、LITERAL1）。
- 新增 §7「版本号与发布」：`library.properties → tag → 索引器 → lib install` 的 mermaid、5 步检查表、`.development` 会让索引器跳过该版本、`dot_a_linkage`/`precompiled` 的适用边界。
- 新增 §8「兼容矩阵与 CI」：四维矩阵表、`ARDUINO_ARCH_ESP32` 分支 + `#error` 的写法。
- §9 与 IDF 的关系：保留原有分层表与 IDF API 示例，新增 `idf_component_register()` 参数表（SRCS/INCLUDE_DIRS/PRIV_INCLUDE_DIRS/REQUIRES/PRIV_REQUIRES/LDFRAGMENTS/EMBED_TXTFILES、`COMPONENT_LIB`）、Arduino as component 的 `idf.py add-dependency "espressif/arduino-esp32^4.0.0"` 与三条硬约束（`CONFIG_FREERTOS_HZ` 必须 1000、Autostart setup/loop 或 `initArduino()`、`.c` 改 `.cpp`）。
- §12 常见坑从 5 行扩到 6 行（发布搜不到、begin 只做 pinMode）。

### 2.3 存储（164 → 289）

- 新增目标 tip；§1 选型表后补分区 subtype 表（nvs 0x02、nvs_keys 0x04、fat 0x81、spiffs 0x82、littlefs 0x83 及各自实现来源）。
- §2 拆成 2.1 原理 / 2.2 配额 / 2.3 开销：新增三级结构表（分区 → 页 4096 B → 126 条 × 32 B，页头 32 B 分解）、9 行配额表（键名/命名空间 15 字符、254 个命名空间、string 4000 B、blob 508 000 B 或 97.6%−4000 B、默认 0x6000、最小 0x3000、只读 0x1000）、3 行开销表（RAM 22 KB/MB 与 5.5 KB/1000 键、初始化 0.5 s/1000 键、PSRAM 慢 2.5 倍）。
- §3 用法：保留原有 init/set/commit/get 代码，新增 4 行返回码处置表、`length` 是输入输出参数的两段式读法、"什么时候不该用 NVS"。
- 新增 §3.1「多分区与出厂默认值」：`nvs_flash_init_partition()`/`nvs_open_from_partition()`、label ≤16 字符、`nvs_create_partition_image()` 构建期生成镜像、`readonly` 分区写模式返回 `ESP_ERR_NOT_ALLOWED`。
- §4 LittleFS：**点明它不在 IDF 核心里**（外部组件 `joltwallet/littlefs`，subtype 仍是 0x83），补挂载参数表 4 行、三个掉电机制表（成对元数据 + CRC32、CObW 树、全局状态与原子 rename）、挂载首次分配扫孤儿的 O(n²) 代价、小日志最坏 4 倍元数据开销。
- §5 掉电安全：新增原子替换代码（临时文件 + `fsync` + `rename`）与四种写入场景对照表。
- §6 磨损均衡：把"10 万次"从事实陈述改为"E 由芯片手册给出"，示例值明确标注为代入值；保留原有两段算术；新增 `wear_levelling` 组件说明（`wl_mount`、默认 512 B 扇区与性能/安全模式、小分区不建议）。
- §7 SD 卡：保留 `format_if_mount_failed` 的 danger 提示与四条必配，新增 FAT 六条边界表（link 复制、unlink 打开文件 EBUSY、`.`/`..` 不支持、IMMEDIATE_FSYNC、带 WL 的最小分区 32/20/28 KB、长名 255 字符）。
- 新增 §8「验证清单」6 条（掉电、首启、配额边界、写满、挂载失败、时间账）；§9 故障表从 6 行扩到 9 行；下一步加分区表与安全两页链接。

## 3. 有证据的改正（相对原页）

1. **状态机 §8 长按死等**：原示例 `while (digitalRead(BTN_PIN) == LOW) { vTaskDelay(...) }` 注释说"要喂狗"，实际没喂；改为 `LONG_HELD` 状态等松手，并在 §8 说明 ESP-IDF Task WDT 默认只打印警告与回溯、不复位（`CONFIG_ESP_TASK_WDT_PANIC` 才复位）。
2. **状态机 switch 的时间戳**：原 `tStamp` 只在 `Idle` 进入 `Debounce` 时刷新，`Debounce → Pressed` 后不刷新，长按计时基准漂移；改为所有切换走 `goTo()`，进入状态统一刷新。
3. **状态机的枚举混用**：原页同篇出现 `State::{Idle,Debounce,Pressed,Released}` 与 `BtnState::{Idle,Down,WaitLong}` 两套只差字面的枚举；拆成两个独立例子（充电用 `Chg`、按键用 `btn_fsm`）。
4. **状态机表驱动的未定义事件**：原文只有一句注释；补"忽略也是明确决策"与二维索引的取舍，避免把"漏写"当"忽略"。
5. **`src/` 编译范围**：原页说老库"只支持一层，不能有子目录"；按规范补正为 1.0 格式只扫根目录与 `utility/`，1.5 格式 `src/` 递归编译且**只有 src 在 include 搜索路径**。
6. **`library.properties` 字段数**：原页 4 个字段的表格按规范补到 14 个，并把 `name` 的失败原因从"与目录名不一致时 IDE 可能识别失败"改为规范里的硬规则（字符集限制、不能以 `Arduino` 开头）。
7. **`version` 口径**：原页没有 semver 要求；补"1.2.0 正确、1.2 可接受、r5/003/1.1c 无效"。
8. **LittleFS 掉电机制**：原页写"元数据 copy-on-write"；按 littlefs DESIGN 改正为"成对元数据块（two-block log）+ CRC32 校验，回退到上一个一致提交"。
9. **SPIFFS 单文件上限**：原页"单文件不能超 1/2 分区大小"没有来源，改为"受分区容量与页数限制"。
10. **NVS 页内结构**：原页只给"一页 4 KB 能放 126 条"；补页头 32 B（状态 4 + 序号 4 + 版本 1 + 保留 19 + CRC32 4）、条目位图 32 B、条目 32 B 的分解。
11. **Flash 擦写寿命**：原页把"约 10 万次"当事实，无来源；改为符号 E + "查 Flash 数据手册"，示例代入值明确标注。
12. **LittleFS 归属**：原页直接用 `esp_littlefs.h` 但未说明它不在 IDF 核心里；补明为外部组件（`joltwallet/littlefs`），分区 subtype 仍为 `littlefs` 0x83。
13. **FAT 的边界**：原页只讲 `format_if_mount_failed` 与四条硬件必配；补 `link()` 是复制、`unlink()` 打开文件 `EBUSY`、`.`/`..` 不支持、`CONFIG_FATFS_IMMEDIATE_FSYNC`、带 WL 的最小分区尺寸、长文件名 255 字符。

## 4. 来源（15 个去重 URL，`sources` 实测全部 200，失败 0）

- Zephyr《State Machine Framework》：https://docs.zephyrproject.org/latest/services/smf/index.html
- Quantum Leaps《QP/C Reference Manual》：https://www.state-machine.com/qpc/
- FreeRTOS《Tasks and Co-routines》：https://www.freertos.org/Documentation/02-Kernel/02-Kernel-features/01-Tasks-and-co-routines/00-Tasks-and-co-routines
- ESP-IDF《Watchdogs》：https://docs.espressif.com/projects/esp-idf/en/stable/esp32/api-reference/system/wdts.html
- Arduino《Library specification 1.5 rev.2.2》：https://arduino.github.io/arduino-cli/1.6/library-specification/
- Arduino-ESP32《Arduino as an ESP-IDF component》：https://docs.espressif.com/projects/arduino-esp32/en/latest/esp-idf_component.html
- ESP-IDF《Build System》：https://docs.espressif.com/projects/esp-idf/en/stable/esp32/api-guides/build-system.html
- Semantic Versioning 2.0.0：https://semver.org/
- arduino/library-registry：https://github.com/arduino/library-registry
- ESP-IDF《NVS》：https://docs.espressif.com/projects/esp-idf/en/stable/esp32/api-reference/storage/nvs_flash.html
- ESP-IDF《FAT Filesystem Support》：https://docs.espressif.com/projects/esp-idf/en/stable/esp32/api-reference/storage/fatfs.html
- ESP-IDF《Wear Levelling API》：https://docs.espressif.com/projects/esp-idf/en/stable/esp32/api-reference/storage/wear-levelling.html
- ESP-IDF《Partition Tables》：https://docs.espressif.com/projects/esp-idf/en/stable/esp32/api-guides/partition-tables.html
- littlefs《DESIGN.md》：https://github.com/littlefs-project/littlefs/blob/master/DESIGN.md
- ESP 组件注册表 `joltwallet/littlefs`：https://components.espressif.com/components/joltwallet/littlefs

被删掉的一条：`https://www.omg.org/spec/UML/`（实测 403，按红线不进正文），UML 规则改由 Zephyr SMF 文档转述。

## 5. 本机实测（全部 exit 0）

- `node _ops/pipeline.mjs gate --round <只含本线 3 页的临时 round> --strict`：3 页，错误 0，告警 0。
- `node _ops/pipeline.mjs sources --round <同上>`：15 个 URL 全部 200，失败 0（首次 16 个、OMG 403 已删）。
- 六项固定检查：`check_sidebar.js` → `sidebars.ts OK`；`check_docid.py` → 748 文件 id 与文件名一致；`check_jsx_safe.py` 指定 3 页 → 0 处 JSX 风险；`check_links.py` → 全部有效；`check_mdx_all.py` → 748 文件 0 问题；`check_frontmatter.py` → 748 文件 0 问题。
- `check_sidebar` 需要 `typescript`，本 worktree 无 `node_modules`：从主工作区 `D:\项目\study_wiki\node_modules` 临时建 junction 跑完后用 `rmdir` 删除，已确认主工作区 `node_modules\typescript` 仍在。
- 按键状态机断言：临时目录里 `clang -std=c11 -Wall -Wextra` 编译 `btn_fsm.c + test_btn.c` 并运行，输出 `all assertions passed`（exit 0），正文据此写"本机编译运行通过"。
- `git diff --check` 通过；提交只含 3 个 mdx + 本记录。

## 6. 给复核 / 发布

1. **未跑 `npm run build`**（按流程留给复核步统一跑）。本 worktree 没有 `node_modules`，复核步需先装或从主工作区建 junction。
2. docs 仍 748 页，本线不改路由、不改 `sidebars.ts`；构建页数基线维持上一轮的 750（docs 748 + 入口页）。
3. `state-machine` 用了 `stateDiagram-v2`（仓库此前只有 `flowchart`）；`markdown.mermaid` 已开启，语法为 mermaid 10/11 支持的 `stateDiagram-v2`，若构建报图错误优先怀疑这里。
4. 正文代码块均为流程骨架：`btn_feed` 已编译运行；充电/状态模式/IDF/LittleFS/FAT 片段按头文件与官方文档示例裁剪，未在硬件上编译，正文未写"实测"（唯一写"本机编译运行通过"的是按键断言那段）。
5. 发布抽检关键词建议：state-machine 用「stateDiagram-v2」不合适（不在正文文字里），改用「btn_feed」或「LONG_HELD」；02-library 用「library.properties」或「CONFIG_FREERTOS_HZ」；storage 用「metadata pair」或「nvs_create_partition_image」。
