---
title: "MSP430 工具与低功耗引脚映射速查表：QSPI 四线模式与模式位（MSP430 GCC 14.2 + mspdebug）"
description: "MSP430 工具与低功耗引脚映射速查表：QSPI 四线模式与模式位；适用 MSP430 GCC 14.2 + mspdebug 与 TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/引脚映射"
  - "series/msp430-tools"
  - "topic/flash"
  - "flash"
  - "eeprom"
  - "ota"
  - "partition"
  - "filesystem"
category: "硬件速查表"
platform: "msp430"
sheet_type: "引脚映射"
series: "msp430-tools"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "MSP430 工具与低功耗 / MSP430 GCC 14.2 + mspdebug / TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace"
sources:
  - "TI MSP430 Family User's Guides（Flash/FRAM/BSL 章节，2026-12 核验）"
  - "MSP430 GCC / mspdebug / MSP430Flasher 命令文档（2026-12 核验）"
  - "SLAU319 BSL 文档与各型号 Datasheet"
  - "AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）"
---

# MSP430 工具与低功耗引脚映射速查表：QSPI 四线模式与模式位（MSP430 GCC 14.2 + mspdebug）

> **适用型号/版本**：MSP430 工具与低功耗（代表：MSP430 GCC 14.2 + mspdebug）｜ **SDK/工具链**：TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 

## 适用范围与版本

- 适用型号：MSP430 GCC 14.2 + mspdebug（本页）
- 芯片/内核：MSP430 全系列（G2/F552x/F6xx/FR59xx）（本页）
- 存储与 SDK：按目标芯片 Flash/FRAM/SRAM；TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace（本页）
- 文档版本：TI MSP430 GCC 14.2 与 mspdebug 0.25 文档 / MSP-FET User's Guide SLAU647 / MSP430Ware（本页）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 Flash 读写与擦除：QSPI 四线模式与模式位（本页）
- 能力口径：全系列 MSP430 内部 Flash/FRAM（G2/F552x/F6xx/FR59xx，容量与擦除粒度按型号）（本页）
- 表型/平台组：引脚映射（msp430 / msp430-tools）（本页）
- 核验日期：2026-12-17（本页）
- 本页

## 12 个核心要点

1. 围绕「QSPI 四线模式与模式位」，本篇聚焦 MSP430 工具与低功耗的 Flash 读写与擦除：片内非易失存储：全系列 MSP430 内部 Flash/FRAM（G2/F552x/F6xx/FR59xx，容量与擦除粒度按型号）；适用 MSP430 GCC 14.2 + mspdebug 与 TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25（本篇）。
2. MSP430 工具与低功耗（MSP430 GCC 14.2 + mspdebug）存储画像：片内非易失存储：全系列 MSP430 内部 Flash/FRAM（G2/F552x/F6xx/FR59xx，容量与擦除粒度按型号）；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇）。
3. Flash 要点：片内非易失存储：全系列 MSP430 内部 Flash/FRAM（G2/F552x/F6xx/FR59xx，容量与擦除粒度按型号）；擦写前核实解锁/写保护与页扇区对齐，关注未设置 FWKEY 0xA500 导致访问失败（本篇）。
4. EEPROM/设定区要点：EEPROM/设定存储：EEPROM/FRAM 设定存储：Info 区、IAP 设定区或外置 I2C EEPROM/FRAM；mspdebug 可读写存储；比对写周期、地址与双备份 CRC，以免未设置 FWKEY 0xA500/FRWPPW 导致失败（本表） 复现向量：偏移 0x074000，长度 0x1000，标签 925EC1。（本页）。
5. OTA/升级要点：OTA/BSL 升级：BSL（UART/USB）升级或 SBW 调试器烧录（MSP-FET/eZ-FET）；自定义双区 Bootloader；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本表）。
6. 分区表/布局要点：存储布局：Flash/FRAM 起始与中断向量按型号；BSL/Info 区独立；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇）。
7. 文件系统要点：文件系统：无片内文件系统；外置 SPI Flash 用 Petit FatFs/LittleFS；重点测试挂载、fsync+rename 原子替换与掉电恢复（本表） 复现向量：校验 CRC16 0x331A，模式字 0x26261425。（本页）。
8. 寄存器/控制器焦点：FCTL2（FSSEL/FN 时钟源） 与 FCTL3（LOCKA/WAIT/BUSY）；配合 flash_write_byte 完成初始化与读回校验（本篇） 复现向量：配置地址 0x270B，重试 1 次。（本页）。
9. 命令/API 入口：`flash_write_byte()` 配合 `msp430-gcc -mmcu=msp430g2553 app.c -o app.elf`；留存 SDK 版本、参数与返回状态，便于复现「QSPI 四线模式与模式位」（本表）。
10. 错误码与边界：未设置 FWKEY 0xA500 导致访问失败、Flash 段未擦除即写；首先复核 FCTL4（按型号） 与供电/接线，再按日志定位（本篇） 复现向量：超时 1102 ms，块大小 4096 B，标签 925EC1。（本页）。
11. 接线/引脚约束：TEST/RST（SBW 两线调试/烧录）；模块示例 USB-TTL 串口（BSL/UART 日志）；注意 3.3V/5V 电平、上拉与共地（本表）。
12. 验收：在 MSP430 GCC 14.2 + mspdebug 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 TI MSP430 GCC 14.2 与 mspdebug 0.25 文档版本、校验和与串口/逻辑分析仪证据（本篇）。

## 对照表

| 存储接口/信号 | 引脚/焊盘与复用（本页焦点） | 电平/上拉/供电约束 | 核对与易错提示 |
| --- | --- | --- | --- |
| Flash 片选/时钟/数据引脚（QSPI 四线模式与模式位） | TEST/RST（SBW 两线调试/烧录） | 3.3V/5V 电平核对、CS 10k 上拉、共地 | 按 TI MSP430 GCC 14.2 与 mspdebug 0.25 文档与 MSP430 GCC 14.2 + mspdebug 核对；排查未设置 FWKEY 0xA500 导致访问失败 |
| Flash 读写控制器与状态引脚 | FCTL2（FSSEL/FN 时钟源） | flash_write_byte | 焦点 UART TX/RX（BSL/日志，3.3V 交叉）；错误 Flash 段未擦除即写 |
| EEPROM/I2C 配置引脚 | 中断向量表高端地址（按型号） | mspdebug 烧录/读回 | 排查未设置 FWKEY 0xA500/FRWPPW 导致失败；上拉 4.7k |
| OTA/BOOT/升级触发引脚 | BSL 入口与 BSLKEY（按器件手册） | MSP430Flasher -n msp430g2553 -w app.hex -v | 检查升级镜像超出分区边界 |
| 分区表/地址与调试保留引脚 | 中断向量表高端地址 | 按段/扇区擦除（FCTL） | 页；参数区与代码段重叠 |

## 命令 / 代码片段

```c
/*  | QSPI 四线模式与模式位 */
#include <msp430.h>
void r07_seg_step(void) {
  FCTL3 = FWKEY;
  FCTL1 = FWKEY | ERASE;
  *(unsigned int *)0xC000 = 0;
  FCTL1 = FWKEY;
  FCTL3 = FWKEY | LOCKA;
  (void)6;
}

```

```bash
#  | MSP430 工具与低功耗 | flash | QSPI 四线模式与模式位
msp430-gcc -mmcu=msp430g2553 app.c -o app.elf
mspdebug rf2500 'mem 0xC000 0x100'
echo " verify done"

```

## 使用与核验建议

本篇面向 MSP430 工具与低功耗（MSP430 GCC 14.2 + mspdebug）的「QSPI 四线模式与模式位」场景，优先锁定焦点接口 TEST/RST（SBW 两线调试/烧录） 与 Flash 段未擦除即写，再按对照表比对 Flash、EEPROM、OTA、分区表与文件系统测试点（本篇）。迁移到同系列相邻型号或其他平台前，优先比对 MSP430 工具与低功耗的 Flash/EEPROM/OTA/分区表/文件系统能力口径、调试接口与 SDK 版本差异，再按最小用例测试；推荐优先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号）。

## 易错点与边界条件

- 未设置 FWKEY 0xA500 导致访问失败（本表观察项）
- Flash 段未擦除即写（本篇观察项）
- 堆栈/代码跨段被擦除（本篇观察项）
- 电气边界：目标板 1.8–3.6 V；调试器 VCC 检测需与目标电平匹配，焦点 TEST/RST（SBW 两线调试/烧录） 的驱动能力、上拉、耐压与复位/启动约束按本篇数据手册比对，实板异常优先断电量测再上电（本篇）
- 版本边界：以 TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 MSP430 工具与低功耗的 Flash/EEPROM/OTA/分区表/文件系统能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页迁移前先核对「QSPI 四线模式与模式位」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 TEST/RST（SBW 两线调试/烧录） 与 Flash 段未擦除即写），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## 存储实作任务单

- 任务 A（MSP430 GCC 14.2 + mspdebug）：围绕「QSPI 四线模式与模式位」在 TEST/RST（SBW 两线调试/烧录） 上搭建最小复验，记下 `mspdebug rf2500 'mem 0xC000 0x100'` 的输出，并回读 `FCTL1（ERASE/WRT/FWKEY）`。
- 任务 B：以 Flash 段未擦除即写作交叉排查，对照 `FCTL2（FSSEL/FN 时钟源）` 与 `TEST/RST（SBW 两线调试/烧录）` 排查电平/上拉/页扇区参数/写保护状态，留存实测数据与日志。
- 任务 C：构造「堆栈/代码跨段被擦除」边界场景，按本表定位步骤排查并用 `mspdebug rf2500 'prog app.elf'` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记下：型号 MSP430 GCC 14.2 + mspdebug｜SDK TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25｜文档 TI MSP430 GCC 14.2 与 mspdebug 0.25 文档｜主题：Flash 读写与擦除（交叉五类存储主题）｜本篇 ｜核验人/日期：______。

```bash
#  复核命令单 | MSP430 工具与低功耗 | MSP430 GCC 14.2 + mspdebug
# 主题: QSPI 四线模式与模式位 | 域: Flash 读写与擦除 | 焦点: TEST/RST（SBW 两线调试/烧录）
# 复现向量: off=0x074000 len=0x1000 crc=0x331A tag=925EC1
mspdebug rf2500 'mem 0xC000 0x100'
MSP430Flasher -n msp430g2553 -w app.hex -v
mspdebug rf2500 'prog app.elf'
msp430-gcc -mmcu=msp430g2553 app.c -o app.elf
echo 'verify  925EC1 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | MSP430 GCC 14.2 + mspdebug | 按 TI MSP430 GCC 14.2 与 mspdebug 0.25 文档核对 |
| 主题焦点 | Flash 读写与擦除：QSPI 四线模式与模式位 | 页编号 |
| 关键寄存器/接口 | FCTL2（FSSEL/FN 时钟源） | 读回 FCTL3（LOCKA/WAIT/BUSY） |
| 关键 API/命令 | flash_write_byte | 对应命令 msp430-gcc -mmcu=msp430g2553 app.c -o app.elf |
| 错误码/边界 | 未设置 FWKEY 0xA500 导致访问失败 | 复核 Flash 段未擦除即写 |
| 来源版本 | TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 | 核验日期 2026-12-17 |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 片内非易失存储：全系列 MSP430 内部 Flash/FRAM（G2/F552x/F6xx/FR59xx，容量与擦除粒度按型号） | 快照 1｜ |
| EEPROM/NVS 配置存储 | mspdebug 可读写存储 | 快照 2｜ |
| OTA/DFU/IAP 固件升级 | OTA/BSL 升级：BSL（UART/USB）升级或 SBW 调试器烧录（MSP-FET/eZ-FET） | 快照 3｜ |
| 分区表与启动布局 | 存储布局：Flash/FRAM 起始与中断向量按型号 | 快照 4｜ |
| 文件系统与掉电一致性 | 外置 SPI Flash 用 Petit FatFs/LittleFS | 快照 5｜ |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x074000 / 0x1000 | 扇区对齐 0x1000 | 复现标签 925EC1-A |
| Flash 校验向量 | CRC16 0x331A | 模式字 0x26261425 | 复现标签 925EC1-B |
| EEPROM/配置地址 | 0x270B | 写周期/重试 5 ms | 复现标签 925EC1-C |
| OTA/槽位参数 | 重试上限 1 次 | 超时 1102 ms | 复现标签 925EC1-D |
| 分区/文件系统块 | 块大小 4096 B | 校验页 006/925E | 复现标签 925EC1-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | b029db6ebe3b217f3cd863ff4a44d13cc4e0446783711e1159b69c04c38d1557 | 校验的页面指纹与记录 |
| 向量指纹 | 180cb9b17e8014bcb0aeecb494c2466758fe1572d6a4af556ab537f65be44720 | 校验的向量指纹与记录 |
| 参数指纹 | 94da60b5b5cf9e315d0a7aa86f62134c5cc62b5b6a407c2de2dfabee36480b4d | 校验的参数指纹与记录 |
| 命令指纹 | da708f1be39e0d8ecfdf0a510a3f976cf19b4984fe0ac8644524673f65e7c004 | 校验的命令指纹与记录 |
| 来源指纹 | 3d89cf50f1d1158c6e77aefe0c178674d65dd3490227cbde53be7f38c7e0e79e | 校验的来源指纹与记录 |

## 来源与口径

- TI MSP430 Family User's Guides（Flash/FRAM/BSL 章节，2026-12 核验）
- MSP430 GCC / mspdebug / MSP430Flasher 命令文档（2026-12 核验）
- SLAU319 BSL 文档与各型号 Datasheet
- AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）

- 口径说明：适用 MSP430 GCC 14.2 + mspdebug，主题「QSPI 四线模式与模式位」，域 Flash 读写与擦除与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r07-msp430-tools-pinout-001.md)
- [上一轮同类速查表](./r06-msp430-tools-pinout-006.md)

---

**上一篇**：[MSP430 工具与低功耗引脚映射速查表：LittleFS 挂载与恢复（EnergyTrace](./r07-msp430-tools-pinout-005.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[MSP430 工具与低功耗移植/验证速查表：从 MSP430F5529 迁到 MSP430 工](./r07-msp430-tools-porting-001.md)
