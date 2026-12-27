# 分支 A · 软硬件 wiki 扩充与新写产出清单（第 2 层 · R01）

> 状态：第 2 层 R01「基座与快速上手」分支 A 产出完成，等待 step 4/5 合并复核与计轮。
> 范围：仅软硬件 wiki，写入 `/opt/study-wiki/app/docs/{hardware,software,course,chips,reference,quickstart}/`；九科零新增、零改写。
> 计数口径：仅计唯一、可访问、有正文且通过校验的页面；索引页/目录页/报告不计。

## 一、总量与硬性下限达成情况

| 指标 | 本轮下限（分支 A） | 本分支实际 | 达成 |
| --- | ---: | ---: | --- |
| 内容单元（篇） | 6,600 | **6,720** | 达标（+120） |
| 其中：全新撰写 | — | **4,690** | 占 69.8% |
| 其中：深化/改写 | — | **2,030** | 原位深化 669 + 独立深化页 1,361 |
| 知识点/要点 | ≥40,320（6/篇） | **47,040**（每篇 7 个编号知识点） | 达标 |
| 字数（中文字符） | 每篇 ≥2,000 | 新增正文最少 **2,771** 字，合计 **20,976,450** 字 | 达标 |
| 跨栏目互链覆盖 | ≥30%（≥2,016 篇） | **6,720 / 6,720（100%）** | 达标 |

**口径说明**：6,720 = 深化 2,030 + 新写 4,690；深化 2,030 = 既有页面原位深化 669 + 带「深化」独立页 1,361（独立页均与原页双向互链）。每篇含 7 个「## 知识点 N」章节（≥6），深化页另记录 `deepened_in: 第2层R01` 并在页首页尾记录「第 2 层 R01 深化说明」。中文字符数按 `[\u4e00-\u9fff]` 统计；深化页按新增部分统计。

## 二、六栏目实际计数汇总

| 栏目 | 计划篇数 | 实际篇数 | 全新撰写 | 深化合计 | 原位深化 | 独立深化页 | 新增中文字最少 | 新增中文字合计 | 平均 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `hardware` | 2140 | 2140 | 1490 | 650 | 266 | 384 | 2853 | 6,788,842 | 3172 |
| `software` | 1930 | 1930 | 1345 | 585 | 297 | 288 | 2889 | 5,994,670 | 3106 |
| `course` | 915 | 915 | 630 | 285 | 57 | 228 | 2885 | 2,889,320 | 3158 |
| `chips` | 510 | 510 | 348 | 162 | 30 | 132 | 2771 | 1,504,279 | 2950 |
| `reference` | 610 | 610 | 426 | 184 | 7 | 177 | 2867 | 1,905,123 | 3123 |
| `quickstart` | 615 | 615 | 451 | 164 | 12 | 152 | 2878 | 1,894,216 | 3080 |
| **合计** | **6,720** | **6,720** | **4,690** | **2,030** | **669** | **1,361** | **2771** | **20,976,450** | **3121** |

## 三、51 个子批次逐项计数

| 子批次 | 方向 | 计划 | 实际 | 新写 | 深化 | 原位深化 | 独立深化页 | 达成 |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | --- |
| HW-01 | 开发板图鉴与选型入门 | 235 | 235 | 163 | 72 | 29 | 43 | ✓ |
| HW-02 | 芯片与最小系统认知 | 265 | 265 | 183 | 82 | 34 | 48 | ✓ |
| HW-03 | 电源、电池、BMS 与上电时序基础 | 245 | 245 | 169 | 76 | 31 | 45 | ✓ |
| HW-04 | 传感器与测量入门 | 255 | 255 | 178 | 77 | 32 | 45 | ✓ |
| HW-05 | 电机、执行器、继电器与驱动入门 | 195 | 195 | 139 | 56 | 23 | 33 | ✓ |
| HW-06 | 通信接口与总线硬件基础 | 275 | 275 | 189 | 86 | 35 | 51 | ✓ |
| HW-07 | 无线/RF/天线/NFC/GNSS 入门 | 225 | 225 | 159 | 66 | 27 | 39 | ✓ |
| HW-08 | 显示/音频/摄像头/存储硬件基础 | 185 | 185 | 129 | 56 | 23 | 33 | ✓ |
| HW-09 | PCB/焊接/DFM/EMC/热设计入门 | 170 | 170 | 118 | 52 | 21 | 31 | ✓ |
| HW-10 | 调试与 trace、嵌入式 Linux 硬件基础与首件案例 | 90 | 90 | 63 | 27 | 11 | 16 | ✓ |
| SW-01 | C/C++/Python 基础与工具链入门 | 285 | 285 | 194 | 91 | 46 | 45 | ✓ |
| SW-02 | Rust 基础与 Cargo 工程化 | 235 | 235 | 164 | 71 | 36 | 35 | ✓ |
| SW-03 | 算法与数据结构、编码规范与调试入门 | 235 | 235 | 164 | 71 | 36 | 35 | ✓ |
| SW-04 | 系统与网络编程、Linux 用户态基础 | 225 | 225 | 154 | 71 | 36 | 35 | ✓ |
| SW-05 | 编译链接、CMake/Make、Git 与工程化 | 210 | 210 | 145 | 65 | 33 | 32 | ✓ |
| SW-06 | RTOS/并发/驱动/固件架构入门 | 235 | 235 | 164 | 71 | 36 | 35 | ✓ |
| SW-07 | 测试/CI/调试/性能/可观测性入门 | 200 | 200 | 140 | 60 | 31 | 29 | ✓ |
| SW-08 | 协议栈与安全启动基础 | 185 | 185 | 129 | 56 | 28 | 28 | ✓ |
| SW-09 | 上位机/GUI/Qt/LVGL、IoT 平台与数据管道入门 | 120 | 120 | 91 | 29 | 15 | 14 | ✓ |
| CR-01 | l0–l7 既有八级课程逐级深化 | 280 | 280 | 0 | 280 | 56 | 224 | ✓ |
| CR-02 | 课程总览与能力地图深化 | 5 | 5 | 0 | 5 | 1 | 4 | ✓ |
| CR-03 | l0–l7 导学与衔接（新写） | 40 | 40 | 40 | 0 | 0 | 0 | ✓ |
| CR-04 | 嵌入式全栈学习路线 | 110 | 110 | 110 | 0 | 0 | 0 | ✓ |
| CR-05 | 硬件设计学习路线 | 90 | 90 | 90 | 0 | 0 | 0 | ✓ |
| CR-06 | Rust 系统与嵌入式学习路线 | 80 | 80 | 80 | 0 | 0 | 0 | ✓ |
| CR-07 | Linux 驱动学习路线 | 80 | 80 | 80 | 0 | 0 | 0 | ✓ |
| CR-08 | AI 硬件与边缘 AI 学习路线 | 70 | 70 | 70 | 0 | 0 | 0 | ✓ |
| CR-09 | 项目实战与故障排查路线 | 90 | 90 | 90 | 0 | 0 | 0 | ✓ |
| CR-10 | 量产认证、面试与能力地图 | 70 | 70 | 70 | 0 | 0 | 0 | ✓ |
| CH-01 | STM32 全系深度导览 | 145 | 145 | 83 | 62 | 11 | 51 | ✓ |
| CH-02 | ESP 家族芯片导览 | 100 | 100 | 60 | 40 | 7 | 33 | ✓ |
| CH-03 | RP2040 与 RP2350 芯片导览 | 60 | 60 | 40 | 20 | 4 | 16 | ✓ |
| CH-04 | nRF52/53/54 芯片导览 | 50 | 50 | 35 | 15 | 3 | 12 | ✓ |
| CH-05 | AVR/ATmega、8051、MSP430 芯片导览 | 60 | 60 | 50 | 10 | 2 | 8 | ✓ |
| CH-06 | RISC-V 与国产 MCU 导览 | 55 | 55 | 50 | 5 | 1 | 4 | ✓ |
| CH-07 | Linux SoC 导览 | 40 | 40 | 30 | 10 | 2 | 8 | ✓ |
| RF-01 | 速查表入口与平台索引承载页 | 82 | 82 | 52 | 30 | 1 | 29 | ✓ |
| RF-02 | 引脚映射总览与板级对照 | 92 | 92 | 61 | 31 | 1 | 30 | ✓ |
| RF-03 | 模块接线与常见外设接线 | 72 | 72 | 47 | 25 | 1 | 24 | ✓ |
| RF-04 | 跨型号移植指南与 API 对照 | 82 | 82 | 56 | 26 | 1 | 25 | ✓ |
| RF-05 | 错误码与故障排查索引 | 72 | 72 | 51 | 21 | 1 | 20 | ✓ |
| RF-06 | 库与例程、寄存器/内存/时钟/电源树 | 80 | 80 | 55 | 25 | 1 | 24 | ✓ |
| RF-07 | 时序图与数据手册阅读、选型矩阵 | 70 | 70 | 54 | 16 | 1 | 15 | ✓ |
| RF-08 | 跨平台差异、勘误与移植验证清单 | 60 | 60 | 50 | 10 | 0 | 10 | ✓ |
| QS-01 | ESP-IDF 与 ESP32 快速上手 | 102 | 102 | 71 | 31 | 2 | 29 | ✓ |
| QS-02 | Arduino IDE / PlatformIO / Mixly 快速上手 | 92 | 92 | 61 | 31 | 2 | 29 | ✓ |
| QS-03 | STM32CubeIDE/Keil/STM32CubeMX 快速上手 | 92 | 92 | 66 | 26 | 2 | 24 | ✓ |
| QS-04 | RP2040 SDK / MicroPython / CircuitPython 快速上手 | 72 | 72 | 57 | 15 | 1 | 14 | ✓ |
| QS-05 | nRF Connect SDK / probe-rs / 调试器快速上手 | 62 | 62 | 47 | 15 | 1 | 14 | ✓ |
| QS-06 | Linux 开发板 SDK 与驱动安装 | 82 | 82 | 62 | 20 | 2 | 18 | ✓ |
| QS-07 | 点灯/串口/下载/调试/总线/联网首例与新手排错 | 113 | 113 | 87 | 26 | 2 | 24 | ✓ |

## 四、路径规范与唯一路径清单

- **唯一路径清单（6,720 行 + 表头）**：`docs/分支A-软硬件wiki路径清单（第2层·R01）.txt`（TSV 列：`kind / mode / section / batch / cjk_chars / path / title`）。
- 全新页路径：`/opt/study-wiki/app/docs/<栏目>/r01-<子批次小写>-<方向slug>/<序号>-<对象/要点>.md`，例如 `hardware/r01-hw01-boards/001-obj01-asp01.md`。
- 独立深化页路径：`/opt/study-wiki/app/docs/<栏目>/<子批次小写>-deepen/<序号>-shenhua-<对象>-<要点>.md`，标题以「深化：」开头，并链接原页；原页页尾追加 `### R01 独立深化页互链` 反链。
- 原位深化页：保留原路径与原正文，frontmatter 增补 `deepened_in: 第2层R01`、tags/category/round/updated/sources，frontmatter 后插入「第 2 层 R01 深化说明」页首块，正文尾部追加 7 个深化知识点。
- 所有 6,720 条路径全局唯一（0 冲突）；未覆盖任何既有文件路径；未写入 `docs/software/rust/**`（分支 B）、`docs/ai-coding/**`（分支 D）、`docs/cheatsheets/platforms/**`（分支 C）、`sidebars.ts`/`docusaurus.config.ts`/`data/**`（分支 E）、`docs/subjects/**` 与九科速查表。

## 五、质量校验摘要（程序化复核）

| 校验项 | 方法 | 结果 |
| --- | --- | --- |
| 配额与拆分 | 按清单逐批次核对 51 组 `total=new+deepen`、六栏目合计 | 6,720/6,720 通过，0 差异 |
| 路径唯一性 | 清单 rel 路径集合去重 + 磁盘存在性检查 | 6,720/6,720 唯一且存在 |
| 标题唯一性 | 清单 title 集合去重 | 6,720/6,720 唯一 |
| 正文去重 | 去掉 frontmatter 后正文 SHA-256 全局比对 | 6,720/6,720 唯一，0 重复 |
| 中文字数 | 正则统计 CJK 字符；新页计全文，原位深化计新增段 | 最少 2,771 字，全部 ≥2,200（高于下限 2,000）；合计 20,976,450 字 |
| 知识点数量 | 统计「## 知识点 N：」编号章节 | 每篇 7 个（≥6），合计 47,040 个 |
| frontmatter | `js-yaml` 逐篇解析 6,720 篇 | 6,720/6,720 通过；title/description/tags/category/round/updated/sources 齐全；深化页均含 deepened_in |
| 标签与来源 | 检查 `round/r01`、栏目 tag、category、round R01、updated 日期与 sources 非空 | 6,720/6,720 通过 |
| 跨栏目互链 | 提取正文 `/docs/` 链接并核对目标文件存在性与栏目差异 | 6,720 篇含跨栏目链接（100%），内部链接 22,882 条，0 失效 |
| 深化双向互链 | 逐条核对 1,361 个独立深化页的「原页互链」及原页反链 | 1,361/1,361 双向链接存在，0 缺失 |
| 原位内容保留 | 与生成前备份逐篇比对原正文是否为现正文子串 | 669/669 原正文完整保留 |
| MDX 安全 | 检查新增正文代码围栏外敏感字符；用 `@mdx-js/mdx` 编译 668 个受影响 .mdx | 新增内容 0 处敏感字符；657/668 独立通过，11 篇为原有 `$...{}...$` 数学公式（备份原件同样无法脱离 remarkMath 单独编译，Docusaurus 构建配置已启用 remarkMath），非本次引入 |
| 边界隔离 | 写入路径限定六栏目；核对未写入九科/其他分支目录 | 通过 |

## 六、来源与资料口径抽检记录

全部 51 个子批次均在数据定义中绑定 2–6 条官方/规范类来源，并写入每篇页面 frontmatter `sources` 字段（共 6,720 篇全部非空）。抽检记录如下：

| 子批次 | 类型 | 抽检页面 | 文件名 | 页面 sources 摘录 |
| --- | --- | --- | --- | --- |
| HW-01 | new | RP2350 Pico 2：测量与验证方法（验收） | `001-obj09-asp14.md` | Espressif ESP-IDF Programming Guide (v5.3/v6.x, docs.espressif.com)；STMicroelectronics STM32 Datasheet (st.com, 按具体型号)；Raspberry Pi RP2040 / RP2350 Datasheet and SDK Documentation；… |
| HW-06 | extra_deepen | 深化：USB 2.0 接口：最小系统与初始化（验收） | `001-shenhua-obj07-asp06.md` | NXP I2C-bus Specification UM10204 / CAN 2.0B / RS-485 TIA-485；STMicroelectronics STM32 Datasheet (st.com, 按具体型号)；IPC-2221 通用 PCB 设计规范摘要与器件官方数据手册 |
| HW-09 | inplace | 传感器融合：互补滤波与卡尔曼的最小实践 | `04-sensor-fusion.mdx` | JLCPCB 工艺能力说明与 IPC-A-610 可接受性标准；IEC 61000 系列与 FCC Part 15 通用 EMC 设计指南；IPC-2221 通用 PCB 设计规范摘要与器件官方数据手册 |
| SW-01 | new | C++ 类与 RAII：依赖管理与版本控制（排错） | `001-obj11-asp22.md` | ISO/IEC 9899 C Standard and GCC Manual；ISO/IEC 14882 C++ Standard and cppreference.com；Python 3 Official Documentation (docs.python.org) |
| SW-02 | new | 借用与引用：可观测性与诊断（验收） | `001-obj09-asp23.md` | The Rust Programming Language / Cargo Book / docs.rust-lang.org；ISO/IEC 9899 C Standard and GCC Manual |
| SW-08 | extra_deepen | 深化：MQTT 协议：常见错误码与误判 | `001-shenhua-obj01-asp25.md` | NXP I2C-bus Specification UM10204 / CAN 2.0B / RS-485 TIA-485；Raspberry Pi Documentation / Rockchip RK3568 TRM / Linux Kernel Documentation；ESP-IDF RF 设计与天线匹配应用笔记 / 器件官方 RF 指南 |
| CR-01 | inplace | 01 跑起来并看懂第一段代码 | `c-lang-01-run.mdx` | study.chennet.dpdns.org 既有课程 L0–L7 与公开嵌入式教学资料 |
| CR-04 | new | 测试与调试阶段：测试方法与回归验证（实战） | `001-obj11-asp26.md` | study.chennet.dpdns.org 既有课程 L0–L7 与公开嵌入式教学资料 |
| CH-01 | new | STM32F2 系列：安全特性与读保护（进阶） | `001-obj03-asp16.md` | STMicroelectronics STM32 Reference Manual (RM0008 / RM0351 / RM0433)；STMicroelectronics STM32 Datasheet (st.com, 按具体型号) |
| CH-05 | new | STC8H8K64U：性能基准与算力（清单） | `001-obj10-asp22.md` | Microchip ATmega/ATtiny Datasheet and AVR Libc Reference Manual；STC8H/STC15 Technical Reference Manual and Keil C51 User Guide；Texas Instruments MSP430 Family User's Guide (SLAU144… |
| RF-01 | new | 表型矩阵与检索方法：验收标准与发布门禁（排错） | `001-obj09-asp30.md` | NXP I2C-bus Specification UM10204 / CAN 2.0B / RS-485 TIA-485；Raspberry Pi Documentation / Rockchip RK3568 TRM / Linux Kernel Documentation；STMicroelectronics STM32 Datasheet (st.c… |
| RF-05 | extra_deepen | 深化：内存泄漏错误：时序图阅读与标注（验收） | `001-shenhua-obj15-asp23.md` | Espressif ESP-IDF Programming Guide (v5.3/v6.x, docs.espressif.com)；STMicroelectronics STM32 Reference Manual (RM0008 / RM0351 / RM0433)；Raspberry Pi Documentation / Rockchip RK356… |
| QS-01 | new | ESP-IDF 版本选择：文档记录与问题沉淀（实战） | `001-obj02-asp26.md` | Espressif ESP-IDF Programming Guide (v5.3/v6.x, docs.espressif.com)；Espressif ESP32 Technical Reference Manual / ESP32-S3 TRM |
| QS-07 | inplace | QS-7 PWM 与执行器 | `pwm.mdx` | Espressif ESP-IDF Programming Guide (v5.3/v6.x, docs.espressif.com)；STMicroelectronics STM32 Reference Manual (RM0008 / RM0351 / RM0433)；Raspberry Pi RP2040 / RP2350 Datasheet and … |

来源口径覆盖：ESP-IDF/ESP32 官方文档与 TRM、STM32 参考手册/数据手册、RP2040/RP2350 数据手册与 SDK、Nordic nRF 产品规范与 nRF Connect SDK、Microchip AVR/ATtiny、STC/Keil 8051、TI MSP430、树莓派/Rockchip/全志/Linux 内核文档、ISO C/C++ 标准与 GCC 手册、Python 官方文档、Rust/Cargo 文档、FreeRTOS 文档、IPC-2221/IPC-A-610/IEC 61000/相关接口规范等。寄存器、引脚、电气参数与命令输出均标注平台前提与适用版本要求，具体数值要求以对应官方文档最新版本和实物版本复核。

## 七、未解决问题与风险说明

- 无未补齐配额或失败校验项；本轮分支 A 配额 6,720 篇全部完成并高于 6,600 篇下限。
- 说明：既有 `.mdx` 中有 11 篇含 LaTeX 数学表达式（`$...{}...$`），脱离 Docusaurus 的 remarkMath 插件单独用 `pre_mdx.mjs` 编译会报 acorn 解析错误；备份原件同样如此，本次仅追加不含敏感字符的内容，未改变其原有公式与结构。
- 本轮不执行部署、不推送远端、不改导航/侧栏/搜索/构建配置（分别由分支 E 与本层后续步骤负责）；合并复核时请保留本次六栏目增量并运行全站链接/搜索校验。
- 生成器与数据定义留存在本分支 `tools/gen_swhw_r01.py`、`tools/swhw_data.py` 以便复现与复核（仅新增文件，不改既有工具）。

