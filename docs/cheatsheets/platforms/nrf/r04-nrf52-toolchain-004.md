---
title: "nRF52 工具链命令速查表：电机电流采样（命令与验证）（nRF52833-DK · R04-004）"
description: "nRF52 工具链命令速查表：电机电流采样（命令与验证）；适用 nRF52833-DK 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/工具链命令"
  - "series/nrf52"
  - "topic/motor"
  - "motor"
  - "round/r04"
category: "硬件速查表"
platform: "nrf"
sheet_type: "工具链命令"
series: "nrf52"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "nRF52 / nRF52833-DK / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）"
sources:
  - "Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）"
  - "Nordic nRF52832 Product Specification v1.8 与 nRF52833 PS v1.4"
  - "nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档"
  - "Nordic nRF52 系列 Errata 与 PCN（2026-12 核验）"
---

# nRF52 工具链命令速查表：电机电流采样（命令与验证）（nRF52833-DK · R04-004）

> **适用型号/版本**：nRF52（代表：nRF52833-DK）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-004 ｜ **本页**：R04-004-nrf52-toolchain-motor

## 适用范围与版本

- 适用型号：nRF52833-DK
- 芯片/内核：Cortex-M4F 64 MHz（nRF52840/52833/52832；nRF52810 为 M4 64 MHz）
- 存储与 SDK：nRF52840 1 MB Flash/256 KB RAM；nRF52832 512 KB/64 KB；nRF52833 512 KB/128 KB；nRF52810 192 KB/24 KB；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）
- 文档版本：nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 电机/执行器：nRF52 电机/执行器驱动：PWM 外设 + GPIOTE/PPI（或 DPPIC）同步 + 外置 H 桥/舵机
- 表型/平台组：工具链命令（nrf / nrf52）
- 核验日期：2026-12-16
- 本表编号：R04-004-nrf52-toolchain-motor

## 12 个核心要点

1. **主题定位与适用范围｜电机电流采样（命令与测试）**：nRF52（适用 nRF52833-DK）以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为工具链，本篇聚焦「电机电流采样（命令与测试）」（电机/执行器）；同页交叉查验 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-004-nrf52-toolchain-motor。
2. **电机电流采样（命令与测试）｜工具链与版本基线**：nRF52 使用 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）；Cortex-M4F 64 MHz（nRF52840/52833/52832；nRF52810 为 M4 64 MHz），nRF52840 1 MB Flash/256 KB RAM；nRF52832 512 KB/64 KB；nRF52833 512 KB/128 KB；nRF52810 192 KB/24 KB。命令按 2026-12-16 核验，示例端口/路径需按主机实际设备替换。
3. **电机电流采样（命令与复验）｜安装与版本排查**：west flash --runner nrfjprog；nrfjprog --ids。先查明编译器/SDK/调试器版本与目标芯片匹配，再查 PATH、USB 权限（Linux 串口通常需 dialout 组）。
4. **电机电流采样（命令与测试）｜目标/外设设置**：调试时优先校验 west --version 相应的 电机/执行器 外设启用、引脚与时钟设置；PWM_SEQ0_LEN、GPIOTE_CONFIG[0] 在菜单/设备树/初始化代码中校验。
5. **电机电流采样（命令与复验）｜构建与烧录命令**：nrfjprog --eraseall；nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify --reset。构建目录保持独立，修改设置后重新生成；烧录前校验供电、复位/BOOT 与探针接线。
6. **电机电流采样（命令与复验）｜调试与寄存器查看**：nrfutil device list；用调试器 halt 后读 PWM_SEQ0_LEN 与状态寄存器，在初始化与 ISR 设断点；低功耗测量前断开调试器。
7. **电机电流采样（命令与复验）｜波形与日志复验**：电机 VM 与 VDD 分开供电并共地，感性负载续流，防止电机噪声干扰 2.4GHz 射频（天线与走线隔离）；用示波器/万用表/逻辑分析仪复核 VSS/GND（地，去耦就近回流） 与 DEC1–DEC6（稳压器去耦电容，按参考设计） 的电压、PWM 占空比、ADC 噪声与开关节点波形。
8. **电机电流采样（命令与复验）｜日志与错误定位**：系统复位/Brownout（电机启动电流拉低 VDD）；编码器丢步（无上拉/抖动或 QDEC 设置错）；保留完整报错、退出码、启动日志与寄存器 dump，按错误码对照本平台 SDK 文档定位。
9. **电机电流采样（命令与复验）｜五类主题命令交叉复核**：同页还需查验 ADC/模拟采样：west flash --runner nrfjprog；PWM/定时输出：nrfjprog --ids；电源/低功耗：nrfjprog --eraseall；电池/充电管理：nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify --reset；切换外设时校验引脚复用、时钟与电源域无冲突。
10. **电机电流采样（命令与测试）｜批量复现与回归**：把 nrfjprog --eraseall 与设置版本写入脚本/CI，保存 west flash --runner nrfjprog 输出；每次升级 SDK/换板重跑并对比结果。
11. **电机电流采样（命令与复验）｜迁移与版本切换**：迁移到同系列相邻型号/其他平台前先复核本页模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；切换工具链/SDK 版本时记录编译器、SDK、板级设置与生成命令，用干净构建目录复现；工具链路径与版本写入项目文档。
12. **电机电流采样（命令与测试）｜来源与核验**：核验日期 2026-12-16；根据 nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档 与 Nordic nRF52 系列 Errata 与 PCN（2026-12 核验）；命令选项以相应版本 --help 与官方文档为准，不同主机/驱动版本参数可能变化。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境检查（电机电流采样（命令与验证）） | `west flash --runner nrfjprog` | nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x | R04-004 焦点: VSS/GND（地，去耦就近回流）；版本 2026-12-16 核验 |
| 目标配置/编译（电机电流采样（命令与验证）） | `nrfjprog --ids` | nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x | R04-004 焦点: DEC1–DEC6（稳压器去耦电容，按参考设计）；版本 2026-12-16 核验 |
| 烧录/下载（电机电流采样（命令与验证）） | `nrfjprog --eraseall` | nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x | R04-004 焦点: SW/DCC（DC-DC 电感引脚，按参考设计）；版本 2026-12-16 核验 |
| 调试/寄存器查看（电机电流采样（命令与验证）） | `nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify --reset` | nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x | R04-004 焦点: P0.xx（GPIO 唤醒/SENSE 引脚）；版本 2026-12-16 核验 |
| 波形/日志验证（电机电流采样（命令与验证）） | `nrfutil device list` | nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x | R04-004 焦点: VDD（1.7–3.6V 主电源）；版本 2026-12-16 核验 |

## 命令 / 代码片段

```bash
# R04-004 · nRF52 · 电机/执行器 工具链 | 核验日期 2026-12-16
# SDK/工具: nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）
# 主题: 电机电流采样（命令与验证） | 适用: nRF52833-DK
nrfutil device list
arm-none-eabi-gdb build/zephyr/zephyr.elf -ex 'target extended-remote :2331'
west build -t menuconfig
west build -b <board> -p always
west flash
west --version
echo 'verify R04-004 motor nrf52 done'
```

## 使用与核验建议

阅读本页后可直接按 nRF52833-DK 的「电机电流采样（命令与复验）」排查清单查验 west --version 与 west flash --runner nrfjprog，防止把其他系列或旧版本的设置套用到本页对象。 迁移到同系列相邻型号/其他平台前先查验本页模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-004 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本页编号 R04-004-nrf52-toolchain-motor）。

## 易错点与边界条件

- 系统复位/Brownout（电机启动电流拉低 VDD）（本篇 R04-004-nrf52-toolchain-motor 观察项）。
- 编码器丢步（无上拉/抖动或 QDEC 设置错）（本篇 R04-004-nrf52-toolchain-motor 观察项）。
- PWM EasyDMA 序列缓冲被覆盖导致波形乱（本篇 R04-004-nrf52-toolchain-motor 观察项）。
- 设置边界：west --version 与 west flash --runner nrfjprog 不可直接照搬其他型号的复用、时钟、中断或模拟设置，需按 nRF52840 Product Specification v1.11 对照复位值与保留位。（本页 R04-004-nrf52-toolchain-motor）
- 版本边界：R04-004-nrf52-toolchain-motor 以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本篇 R04-004-nrf52-toolchain-motor 迁移前先查验「电机电流采样（命令与测试）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 west --version 与 west flash --runner nrfjprog），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-004）

- 任务 A（nRF52833-DK）：围绕「电机电流采样（命令与复验）」在 west --version 上搭建最小复验，记录 `west build -b nrf52840dk/nrf52840 -p` 的输出，并复核 `PWM_COUNTERTOP` 的读回值。
- 任务 B：以 west flash --runner nrfjprog 作交叉查验，对照 `PWM_SEQ0_PTR` 与 `VDDH（nRF52840 高压模式最高 5.5V）` 查验波形、电平与状态标志，记录 R04-004 实测数据。
- 任务 C：构造「系统复位/Brownout（电机启动电流拉低 VDD）」边界场景，按本篇定位步骤排查并用 `nrfjprog --ids` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 nRF52833-DK｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF52840 Product Specification v1.11｜主题：电机/执行器（交叉 ADC/PWM/电源/电机/电池）｜R04-004｜本篇 R04-004-nrf52-toolchain-motor｜核验人/日期：______。

```bash
# R04-004 复核命令单 | nRF52 | nRF52833-DK
# 主题: 电机电流采样（命令与验证） | 域: 电机/执行器 | 焦点: west --version
nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify --reset
nrfutil device list
arm-none-eabi-gdb build/zephyr/zephyr.elf -ex 'target extended-remote :2331'
west build -b <board> -p always
echo 'verify R04-004 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | VDDH（nRF52840 高压模式最高 5.5V）；DEC1–DEC6（稳压器去耦电容，按参考设计） | west --version / west flash --runner nrfjprog 复用与电平/量程核对 | R04-004-P905 |
| 寄存器与标志 | SAADC_ENABLE / PWM_MODE | 示例配置值 0x3E；按 nRF52840 Product Specification v1.11 读回 | R04-004-R525 |
| 时序/功率参数（示例） | PWM 示例 950 Hz；占空比 19%；采样周期 24 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-004-T939 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3044 mV；编码器丢步（无上拉/抖动或 QDEC 配置错） | 断电检查接线与极性后重试并记录波形 | R04-004-E024 |
| 复核命令与证据 | `west flash` | nRF52833-DK；保留日志/波形/寄存器读回 | R04-004-C578 |

- 本表复核顺序：VDDH（nRF52840 高压模式最高 5.5V） → SAADC_ENABLE → 编码器丢步（无上拉/抖动或 QDEC 设定错） → `west flash`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-004-nrf52-motor-0078；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明（R04-004-nrf52-toolchain-motor）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 west --version。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电机/执行器） | DEC1–DEC6（稳压器去耦电容，按参考设计） | PWM_PRESCALER | nrf_drv_gpiote_out_set() | 编码器丢步（无上拉/抖动或 QDEC 配置错） | R04-004-nrf52-toolchain-motor-S1-6649 |
| 快照 2（电机/执行器） | SW/DCC（DC-DC 电感引脚，按参考设计） | PWM_COUNTERTOP | nrf_gpio_cfg_output() | PWM EasyDMA 序列缓冲被覆盖导致波形乱 | R04-004-nrf52-toolchain-motor-S2-5113 |
| 快照 3（电机/执行器） | P0.xx（GPIO 唤醒/SENSE 引脚） | PWM_SEQ0_PTR | nrf_saadc_...() (按 nrfx_saadc API) | nRF 引脚超过 VDD 或驱动电流不足（GPIO 最大驱动有限） | R04-004-nrf52-toolchain-motor-S3-9465 |
| 快照 4（电机/执行器） | VDD（1.7–3.6V 主电源） | PWM_SEQ0_LEN | nrfx_ppi_channel_alloc() | 电机不转（H 桥使能/方向错或 PWM sequence 为 0） | R04-004-nrf52-toolchain-motor-S4-9061 |
| 快照 5（电机/执行器） | VDDH（nRF52840 高压模式最高 5.5V） | GPIOTE_CONFIG[0] | nrfx_ppi_channel_enable() | H 桥发烫（无死区/续流或电机超流） | R04-004-nrf52-toolchain-motor-S5-8643 |
| 快照 6（电机/执行器） | VSS/GND（地，去耦就近回流） | PPI_CHEN | nrfx_pwm_init() | 系统复位/Brownout（电机启动电流拉低 VDD） | R04-004-nrf52-toolchain-motor-S6-7784 |
| 快照 7（电机/执行器） | DEC1–DEC6（稳压器去耦电容，按参考设计） | SAADC_ENABLE | nrfx_pwm_simple_playback() | 编码器丢步（无上拉/抖动或 QDEC 配置错） | R04-004-nrf52-toolchain-motor-S7-1027 |
| 快照 8（电机/执行器） | SW/DCC（DC-DC 电感引脚，按参考设计） | PWM_ENABLE | nrfx_pwm_stop() | PWM EasyDMA 序列缓冲被覆盖导致波形乱 | R04-004-nrf52-toolchain-motor-S8-4549 |
| 快照 9（电机/执行器） | P0.xx（GPIO 唤醒/SENSE 引脚） | PWM_MODE | nrfx_gpiote_out_config() | nRF 引脚超过 VDD 或驱动电流不足（GPIO 最大驱动有限） | R04-004-nrf52-toolchain-motor-S9-4511 |
| 快照 10（电机/执行器） | VDD（1.7–3.6V 主电源） | PWM_PRESCALER | nrf_drv_gpiote_out_set() | 电机不转（H 桥使能/方向错或 PWM sequence 为 0） | R04-004-nrf52-toolchain-motor-S10-1634 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `PWM 13012Hz DUTY 59% I 2824mA 0x89` | 电机 PWM/占空比/电流记录模板 | R04-004-V431 |
| V2 | `PWM 10604Hz DUTY 69% I 1701mA 0x38` | 电机 PWM/占空比/电流记录模板 | R04-004-V126 |
| V3 | `PWM 12924Hz DUTY 16% I 1808mA 0x27` | 电机 PWM/占空比/电流记录模板 | R04-004-V387 |
| V4 | `PWM 3001Hz DUTY 33% I 189mA 0x23` | 电机 PWM/占空比/电流记录模板 | R04-004-V769 |
| V5 | `PWM 12408Hz DUTY 24% I 241mA 0xBE` | 电机 PWM/占空比/电流记录模板 | R04-004-V168 |
| V6 | `PWM 14889Hz DUTY 56% I 1426mA 0x2D` | 电机 PWM/占空比/电流记录模板 | R04-004-V371 |
| V7 | `PWM 16541Hz DUTY 11% I 2512mA 0x65` | 电机 PWM/占空比/电流记录模板 | R04-004-V598 |
| V8 | `PWM 8726Hz DUTY 87% I 1902mA 0x2D` | 电机 PWM/占空比/电流记录模板 | R04-004-V698 |
| V9 | `PWM 6912Hz DUTY 37% I 1542mA 0x54` | 电机 PWM/占空比/电流记录模板 | R04-004-V159 |
| V10 | `PWM 15502Hz DUTY 67% I 2267mA 0x5C` | 电机 PWM/占空比/电流记录模板 | R04-004-V852 |

## 来源与口径

- Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）
- Nordic nRF52832 Product Specification v1.8 与 nRF52833 PS v1.4
- nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档
- Nordic nRF52 系列 Errata 与 PCN（2026-12 核验）

- 口径说明（R04-004-nrf52-toolchain-motor）：适用 nRF52833-DK，主题「电机电流采样（命令与复验）」，域 电机/执行器 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-005（同系列同表型）](./r04-nrf52-toolchain-005.md)
- [上一轮同类速查表 R03](./r03-nrf52-toolchain-004.md)
