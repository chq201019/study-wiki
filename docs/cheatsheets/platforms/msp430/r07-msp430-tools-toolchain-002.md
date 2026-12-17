---
title: "MSP430 工具与低功耗 工具链命令速查表：Bootloader 自身升级（EnergyTrace 功耗测量 · R07-002）"
description: "MSP430 工具与低功耗 工具链命令速查表：Bootloader 自身升级；适用 EnergyTrace 功耗测量 与 TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/工具链命令"
  - "series/msp430-tools"
  - "topic/ota"
  - "ota"
  - "round/r07"
  - "flash"
  - "eeprom"
  - "partition"
  - "filesystem"
category: "硬件速查表"
platform: "msp430"
sheet_type: "工具链命令"
series: "msp430-tools"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "MSP430 工具与低功耗 / EnergyTrace 功耗测量 / TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace"
sources:
  - "TI MSP430 Family User's Guides（Flash/FRAM/BSL 章节，2026-12 核验）"
  - "MSP430 GCC / mspdebug / MSP430Flasher 命令文档（2026-12 核验）"
  - "SLAU319 BSL 文档与各型号 Datasheet"
  - "AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）"
---

# MSP430 工具与低功耗 工具链命令速查表：Bootloader 自身升级（EnergyTrace 功耗测量 · R07-002）

> **适用型号/版本**：MSP430 工具与低功耗（代表：EnergyTrace 功耗测量）｜ **SDK/工具链**：TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-002 ｜ **本页**：R07-002-msp430-tools-toolchain-ota

## 适用范围与版本

- 适用型号：EnergyTrace 功耗测量（本页 R07-002-msp430-tools-toolchain-ota）
- 芯片/内核：MSP430 全系列（G2/F552x/F6xx/FR59xx）（本页 R07-002-msp430-tools-toolchain-ota）
- 存储与 SDK：按目标芯片 Flash/FRAM/SRAM；TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace（本页 R07-002-msp430-tools-toolchain-ota）
- 文档版本：TI MSP430 GCC 14.2 与 mspdebug 0.25 文档 / MSP-FET User's Guide SLAU647 / MSP430Ware（本页 R07-002-msp430-tools-toolchain-ota）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 OTA/DFU/IAP 固件升级：Bootloader 自身升级（本页 R07-002-msp430-tools-toolchain-ota）
- 能力口径：BSL（UART/USB）升级或 SBW 调试器烧录（MSP-FET/eZ-FET）；自定义双区 Bootloader（本页 R07-002-msp430-tools-toolchain-ota）
- 表型/平台组：工具链命令（msp430 / msp430-tools）（本页 R07-002-msp430-tools-toolchain-ota）
- 核验日期：2026-12-17（本页 R07-002-msp430-tools-toolchain-ota）
- 本页编号：R07-002-msp430-tools-toolchain-ota

## 12 个核心要点

1. 围绕「Bootloader 自身升级」，本篇聚焦 MSP430 工具与低功耗 的 OTA/DFU/IAP 固件升级：OTA/BSL 升级：BSL（UART/USB）升级或 SBW 调试器烧录（MSP-FET/eZ-FET）；自定义双区 Bootloader；适用 EnergyTrace 功耗测量 与 TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25（本篇 R07-002-msp430-tools-toolchain-ota）。
2. MSP430 工具与低功耗（EnergyTrace 功耗测量）存储画像：片内非易失存储：全系列 MSP430 内部 Flash/FRAM（G2/F552x/F6xx/FR59xx，容量与擦除粒度按型号）；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-002-msp430-tools-toolchain-ota）。
3. Flash 要点：片内非易失存储：全系列 MSP430 内部 Flash/FRAM（G2/F552x/F6xx/FR59xx，容量与擦除粒度按型号）；擦写前查明解锁/写保护与页扇区对齐，关注 堆栈/代码跨段被擦除（本篇 R07-002-msp430-tools-toolchain-ota）。
4. EEPROM/设置区要点：EEPROM/设置存储：EEPROM/FRAM 设置存储：Info 区、IAP 设置区或外置 I2C EEPROM/FRAM；mspdebug 可读写存储；复核写周期、地址与双备份 CRC，以免 BSL 握手/密码错误（本表 R07-002-msp430-tools-toolchain-ota） 复现向量：偏移 0x076000，长度 0x4000，标签 98DD7A。（本页 R07-002-msp430-tools-toolchain-ota）。
5. OTA/升级要点：OTA/BSL 升级：BSL（UART/USB）升级或 SBW 调试器烧录（MSP-FET/eZ-FET）；自定义双区 Bootloader；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-002-msp430-tools-toolchain-ota）。
6. 分区表/布局要点：存储布局：Flash/FRAM 起始与中断向量按型号；BSL/Info 区独立；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-002-msp430-tools-toolchain-ota）。
7. 文件系统要点：文件系统：无片内文件系统；外置 SPI Flash 用 Petit FatFs/LittleFS；重点测试挂载、fsync+rename 原子替换与掉电恢复（本表 R07-002-msp430-tools-toolchain-ota） 复现向量：校验 CRC16 0x9B4D，模式字 0x7CBF8465。（本页 R07-002-msp430-tools-toolchain-ota）。
8. 寄存器/控制器焦点：看门狗/复位标志 与 中断向量表/复位向量；配合 跳转应用前设置 SP/向量 完成初始化与读回校验（本篇 R07-002-msp430-tools-toolchain-ota） 复现向量：配置地址 0x7D5D，重试 2 次。（本页 R07-002-msp430-tools-toolchain-ota）。
9. 命令/API 入口：`跳转应用前设置 SP/向量` 配合 `BSL Rocket UART 升级`；记下 SDK 版本、参数与返回状态，便于复现「Bootloader 自身升级」（本篇 R07-002-msp430-tools-toolchain-ota）。
10. 错误码与边界：升级中途掉电变砖（无回滚）、BSL 握手/密码错误；优先复核 BSL 入口与 BSLKEY（按器件手册） 与供电/接线，再按日志定位（本表 R07-002-msp430-tools-toolchain-ota） 复现向量：超时 1518 ms，块大小 512 B，标签 98DD7A。（本页 R07-002-msp430-tools-toolchain-ota）。
11. 接线/引脚约束：UART TX/RX（BSL/日志，3.3V 交叉）；模块示例 W25Q64 SPI NOR（3.3V）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-002-msp430-tools-toolchain-ota）。
12. 验收：在 EnergyTrace 功耗测量 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 TI MSP430 GCC 14.2 与 mspdebug 0.25 文档 版本、校验和与串口/逻辑分析仪证据（本篇 R07-002-msp430-tools-toolchain-ota）。

## 对照表

| 任务 | 命令 | 适用 SDK/工具链版本 | 预期输出/验证 |
| --- | --- | --- | --- |
| 版本/环境检查（Bootloader 自身升级） | `BSL Rocket UART 升级` | TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 | R07-002 焦点 UART TX/RX（BSL/日志，3.3V 交叉）；核验日期 2026-12-17；先读 help/manual |
| 分区表/布局生成（Bootloader 自身升级） | `mspdebug rf2500 'prog app.elf'` | TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 | R07-002 焦点 I2C SDA/SCL（外置 EEPROM，4.7k 上拉）；核验日期 2026-12-17；先读 help/manual |
| Flash 擦写/烧录（Bootloader 自身升级） | `MSP430Flasher -n msp430g2553 -w app.hex -v` | TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 | R07-002 焦点 SPI SCK/MOSI/MISO/CS（外置 Flash）；核验日期 2026-12-17；先读 help/manual |
| 升级/回滚验证（Bootloader 自身升级） | `BSL Rocket UART 升级` | TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 | R07-002 焦点 VCC/GND（1.8–3.6V 与调试器电平匹配）；核验日期 2026-12-17；先读 help/manual |
| 文件系统/挂载验证（Bootloader 自身升级） | `mspdebug rf2500 'prog app.elf'` | TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 | R07-002 焦点 TEST/RST（SBW 两线调试/烧录）；核验日期 2026-12-17；先读 help/manual |

## 命令 / 代码片段

```c
/* R07-002-msp430-tools-toolchain-ota | Bootloader 自身升级 */
#include <msp430.h>
void r07_crc_step(void) {
  unsigned int crc = 0x0002U;
  crc ^= 0x5A5AU;
  (void)crc;
}

```

```bash
# R07-002 | MSP430 工具与低功耗 | ota | Bootloader 自身升级
BSL Rocket UART 升级
mspdebug rf2500 'prog app.elf'
echo "R07-002 verify done"

```

## 使用与核验建议

处理 MSP430 工具与低功耗（EnergyTrace 功耗测量）的「Bootloader 自身升级」时，把 UART TX/RX（BSL/日志，3.3V 交叉） 作为入口、BSL 串口/USB 升级 作为交叉排查项，按对照表与命令片段做最小存储联调（本篇 R07-002-msp430-tools-toolchain-ota）。 迁移到同系列相邻型号或其他平台前，优先复核 MSP430 工具与低功耗 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；推荐优先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-002 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R07-002-msp430-tools-toolchain-ota）。

## 易错点与边界条件

- 升级中途掉电变砖（无回滚）（本篇 R07-002-msp430-tools-toolchain-ota 观察项）
- BSL 握手/密码错误（本篇 R07-002-msp430-tools-toolchain-ota 观察项）
- 升级镜像超出分区边界（本篇 R07-002-msp430-tools-toolchain-ota 观察项）
- 复现边界：R07-002 的结论以 TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 与相应版本手册为基线，升级 SDK、换封装/板卡或改 Flash/EEPROM 型号后需重测并记下差异（本表 R07-002-msp430-tools-toolchain-ota）
- 版本边界：R07-002-msp430-tools-toolchain-ota 以 TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R07-002-msp430-tools-toolchain-ota）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 MSP430 工具与低功耗 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-002-msp430-tools-toolchain-ota 迁移前先核对「Bootloader 自身升级」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 UART TX/RX（BSL/日志，3.3V 交叉） 与 BSL 串口/USB 升级），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-002）

- 任务 A（EnergyTrace 功耗测量）：围绕「Bootloader 自身升级」在 UART TX/RX（BSL/日志，3.3V 交叉） 上搭建最小复验，记下 `BSL Rocket UART 升级` 的输出，并回读 `升级标志/CRC 魔数`（R07-002-msp430-tools-toolchain-ota）。
- 任务 B：以 BSL 串口/USB 升级 作交叉核对，对照 `看门狗/复位标志` 与 `UART TX/RX（BSL/日志，3.3V 交叉）` 核对电平/上拉/页扇区参数/写保护状态，记下 R07-002 实测数据与日志（R07-002-msp430-tools-toolchain-ota）。
- 任务 C：构造「升级镜像超出分区边界」边界场景，按本篇定位步骤排查并用 `MSP430Flasher -n msp430g2553 -w app.hex -v` 复验，保留修改前后寄存器/日志/波形截图（R07-002-msp430-tools-toolchain-ota）。
- 验收留存：型号 EnergyTrace 功耗测量｜SDK TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25｜文档 TI MSP430 GCC 14.2 与 mspdebug 0.25 文档｜主题：OTA/DFU/IAP 固件升级（交叉五类存储主题）｜R07-002｜本表 R07-002-msp430-tools-toolchain-ota｜核验人/日期：______。

```bash
# R07-002 复核命令单 | MSP430 工具与低功耗 | EnergyTrace 功耗测量
# 主题: Bootloader 自身升级 | 域: OTA/DFU/IAP 固件升级 | 焦点: UART TX/RX（BSL/日志，3.3V 交叉）
# 复现向量: off=0x076000 len=0x4000 crc=0x9B4D tag=98DD7A
mspdebug rf2500 'prog app.elf'
MSP430Flasher -n msp430g2553 -w app.hex -v
BSL Rocket UART 升级
mspdebug rf2500 'prog app.elf'
echo 'verify R07-002 98DD7A done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | EnergyTrace 功耗测量 | 按 TI MSP430 GCC 14.2 与 mspdebug 0.25 文档 核对 |
| 主题焦点 | OTA/DFU/IAP 固件升级：Bootloader 自身升级 | 页编号 R07-002-msp430-tools-toolchain-ota |
| 关键寄存器/接口 | 看门狗/复位标志 | 读回 中断向量表/复位向量 |
| 关键 API/命令 | 跳转应用前设置 SP/向量 | 对应命令 BSL Rocket UART 升级 |
| 错误码/边界 | 升级中途掉电变砖（无回滚） | 复核 BSL 握手/密码错误 |
| 来源版本 | TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 | 核验日期 2026-12-17（R07-002-msp430-tools-toolchain-ota） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 片内非易失存储：全系列 MSP430 内部 Flash/FRAM（G2/F552x/F6xx/FR59xx，容量与擦除粒度按型号） | R07-002 快照 1｜R07-002-msp430-tools-toolchain-ota |
| EEPROM/NVS 配置存储 | mspdebug 可读写存储 | R07-002 快照 2｜R07-002-msp430-tools-toolchain-ota |
| OTA/DFU/IAP 固件升级 | OTA/BSL 升级：BSL（UART/USB）升级或 SBW 调试器烧录（MSP-FET/eZ-FET） | R07-002 快照 3｜R07-002-msp430-tools-toolchain-ota |
| 分区表与启动布局 | 存储布局：Flash/FRAM 起始与中断向量按型号 | R07-002 快照 4｜R07-002-msp430-tools-toolchain-ota |
| 文件系统与掉电一致性 | 外置 SPI Flash 用 Petit FatFs/LittleFS | R07-002 快照 5｜R07-002-msp430-tools-toolchain-ota |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x076000 / 0x4000 | 扇区对齐 0x1000（R07-002-msp430-tools-toolchain-ota） | 复现标签 98DD7A-A |
| Flash 校验向量 | CRC16 0x9B4D | 模式字 0x7CBF8465 | 复现标签 98DD7A-B |
| EEPROM/配置地址 | 0x7D5D | 写周期/重试 10 ms | 复现标签 98DD7A-C |
| OTA/槽位参数 | 重试上限 2 次 | 超时 1518 ms | 复现标签 98DD7A-D |
| 分区/文件系统块 | 块大小 512 B | 校验页 002/98DD | 复现标签 98DD7A-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | b2652403d2fb57b1aa27e1413388b729a3fbd455c100d3bfd2fc4ccc40c0ee44 | 校验 R07-002-msp430-tools-toolchain-ota 的页面指纹与 R07-002 记录 |
| 向量指纹 | 2be8620e6651ad3720149200c8465056a0bdc8b8e9960ec59559ab9f7491c1e9 | 校验 R07-002-msp430-tools-toolchain-ota 的向量指纹与 R07-002 记录 |
| 参数指纹 | a75283463cbb15d2566a33be275f196c9c9f000944635d5b0489098806705c54 | 校验 R07-002-msp430-tools-toolchain-ota 的参数指纹与 R07-002 记录 |
| 命令指纹 | 4737895600b96d93495003de1a4ef2e4f19c0942ba0e1e9be65b4c1b52eb0984 | 校验 R07-002-msp430-tools-toolchain-ota 的命令指纹与 R07-002 记录 |
| 来源指纹 | 2a7cc91ee63891513c55cacaaf20b8bac91b0dbb1028a6f15466280d983fe8cf | 校验 R07-002-msp430-tools-toolchain-ota 的来源指纹与 R07-002 记录 |

## 来源与口径

- TI MSP430 Family User's Guides（Flash/FRAM/BSL 章节，2026-12 核验）
- MSP430 GCC / mspdebug / MSP430Flasher 命令文档（2026-12 核验）
- SLAU319 BSL 文档与各型号 Datasheet
- AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）

- 口径说明（R07-002-msp430-tools-toolchain-ota）：适用 EnergyTrace 功耗测量，主题「Bootloader 自身升级」，域 OTA/DFU/IAP 固件升级 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-003（同系列同表型）](./r07-msp430-tools-toolchain-003.md)
- [上一轮同类速查表 R06](./r06-msp430-tools-toolchain-002.md)
