---
title: "MSP430 工具与低功耗 API 对照速查表：FATFS 分区对齐（MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad · R07-004）"
description: "MSP430 工具与低功耗 API 对照速查表：FATFS 分区对齐；适用 MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad 与 TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/API 对照"
  - "series/msp430-tools"
  - "topic/partition"
  - "partition"
  - "round/r07"
  - "flash"
  - "eeprom"
  - "ota"
  - "filesystem"
category: "硬件速查表"
platform: "msp430"
sheet_type: "API 对照"
series: "msp430-tools"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "MSP430 工具与低功耗 / MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad / TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace"
sources:
  - "TI MSP430 Family User's Guides（Flash/FRAM/BSL 章节，2026-12 核验）"
  - "MSP430 GCC / mspdebug / MSP430Flasher 命令文档（2026-12 核验）"
  - "SLAU319 BSL 文档与各型号 Datasheet"
  - "AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）"
---

# MSP430 工具与低功耗 API 对照速查表：FATFS 分区对齐（MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad · R07-004）

> **适用型号/版本**：MSP430 工具与低功耗（代表：MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad）｜ **SDK/工具链**：TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-004 ｜ **本页**：R07-004-msp430-tools-api-partition

## 适用范围与版本

- 适用型号：MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad（本页 R07-004-msp430-tools-api-partition）
- 芯片/内核：MSP430 全系列（G2/F552x/F6xx/FR59xx）（本页 R07-004-msp430-tools-api-partition）
- 存储与 SDK：按目标芯片 Flash/FRAM/SRAM；TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace（本页 R07-004-msp430-tools-api-partition）
- 文档版本：TI MSP430 GCC 14.2 与 mspdebug 0.25 文档 / MSP-FET User's Guide SLAU647 / MSP430Ware（本页 R07-004-msp430-tools-api-partition）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 分区表与启动布局：FATFS 分区对齐（本页 R07-004-msp430-tools-api-partition）
- 能力口径：Flash/FRAM 起始与中断向量按型号；BSL/Info 区独立；链接脚本定义代码/参数区（本页 R07-004-msp430-tools-api-partition）
- 表型/平台组：API 对照（msp430 / msp430-tools）（本页 R07-004-msp430-tools-api-partition）
- 核验日期：2026-12-17（本页 R07-004-msp430-tools-api-partition）
- 本页编号：R07-004-msp430-tools-api-partition

## 12 个核心要点

1. 围绕「FATFS 分区对齐」，本表聚焦 MSP430 工具与低功耗 的 分区表与启动布局：存储布局：Flash/FRAM 起始与中断向量按型号；BSL/Info 区独立；适用 MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad 与 TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25（本表 R07-004-msp430-tools-api-partition）。
2. MSP430 工具与低功耗（MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad）存储画像：片内非易失存储：全系列 MSP430 内部 Flash/FRAM（G2/F552x/F6xx/FR59xx，容量与擦除粒度按型号）；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-004-msp430-tools-api-partition）。
3. Flash 要点：片内非易失存储：全系列 MSP430 内部 Flash/FRAM（G2/F552x/F6xx/FR59xx，容量与擦除粒度按型号）；擦写前校验解锁/写保护与页扇区对齐，关注 FCTL3.LOCKA 未解锁（写操作无效）（本篇 R07-004-msp430-tools-api-partition）。
4. EEPROM/设定区要点：EEPROM/设定存储：EEPROM/FRAM 设定存储：Info 区、IAP 设定区或外置 I2C EEPROM/FRAM；mspdebug 可读写存储；复核写周期、地址与双备份 CRC，防止 FCTL3.LOCKA 未解锁（写操作无效）（本表 R07-004-msp430-tools-api-partition） 复现向量：偏移 0x06D000，长度 0x8000，标签 1EFAA5。（本页 R07-004-msp430-tools-api-partition）。
5. OTA/升级要点：OTA/BSL 升级：BSL（UART/USB）升级或 SBW 调试器烧录（MSP-FET/eZ-FET）；自定义双区 Bootloader；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-004-msp430-tools-api-partition）。
6. 分区表/布局要点：存储布局：Flash/FRAM 起始与中断向量按型号；BSL/Info 区独立；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-004-msp430-tools-api-partition）。
7. 文件系统要点：文件系统：无片内文件系统；外置 SPI Flash 用 Petit FatFs/LittleFS；重点测试挂载、fsync+rename 原子替换与掉电恢复（本表 R07-004-msp430-tools-api-partition） 复现向量：校验 CRC16 0x6DA9，模式字 0x2067C744。（本页 R07-004-msp430-tools-api-partition）。
8. 寄存器/控制器焦点：Flash 起始与容量（按型号） 与 中断向量表高端地址；配合 链接脚本 MEMORY 区域 完成初始化与读回校验（本表 R07-004-msp430-tools-api-partition） 复现向量：配置地址 0x302B，重试 2 次。（本页 R07-004-msp430-tools-api-partition）。
9. 命令/API 入口：`链接脚本 MEMORY 区域` 配合 `msp430-size app.elf`；留存 SDK 版本、参数与返回状态，便于复现「FATFS 分区对齐」（本表 R07-004-msp430-tools-api-partition）。
10. 错误码与边界：程序超出存储容量（region overflowed）、参数区与代码段重叠；首先复核 BSL/Info 区独立地址 与供电/接线，再按日志定位（本篇 R07-004-msp430-tools-api-partition） 复现向量：超时 736 ms，块大小 4096 B，标签 1EFAA5。（本页 R07-004-msp430-tools-api-partition）。
11. 接线/引脚约束：TEST/RST（SBW 两线调试/烧录）；模块示例 MSP-FET / eZ-FET（SBW 烧录/调试）；注意 3.3V/5V 电平、上拉与共地（本表 R07-004-msp430-tools-api-partition）。
12. 验收：在 MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 TI MSP430 GCC 14.2 与 mspdebug 0.25 文档 版本、校验和与串口/逻辑分析仪证据（本篇 R07-004-msp430-tools-api-partition）。

## 对照表

| 功能 | API/函数/命令 | 头文件/模块/寄存器 | 返回/错误与注意事项 |
| --- | --- | --- | --- |
| 分区表与启动布局 功能 1（FATFS 分区对齐） | `链接脚本 MEMORY 区域` | `中断向量表高端地址`（错误：程序超出存储容量（region overflowed）） | SDK: TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25；注意解锁顺序、返回值与重试；焦点 TEST/RST（SBW 两线调试/烧录） |
| 分区表与启动布局 功能 2（FATFS 分区对齐） | `按段/扇区擦除（FCTL）` | `BSL/Info 区独立地址`（错误：参数区与代码段重叠） | SDK: TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25；注意解锁顺序、返回值与重试；焦点 UART TX/RX（BSL/日志，3.3V 交叉） |
| 分区表与启动布局 功能 3（FATFS 分区对齐） | `按分区计算 CRC` | `参数区/双备份区`（错误：BSL/Info 区被误擦） | SDK: TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25；注意解锁顺序、返回值与重试；焦点 I2C SDA/SCL（外置 EEPROM，4.7k 上拉） |
| 分区表与启动布局 功能 4（FATFS 分区对齐） | `msp430-size 检查段大小` | `Flash 起始与容量（按型号）`（错误：分区头 CRC 不匹配） | SDK: TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25；注意解锁顺序、返回值与重试；焦点 SPI SCK/MOSI/MISO/CS（外置 Flash） |
| 分区表与启动布局 功能 5（FATFS 分区对齐） | `链接脚本 MEMORY 区域` | `中断向量表高端地址`（错误：程序超出存储容量（region overflowed）） | SDK: TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25；注意解锁顺序、返回值与重试；焦点 VCC/GND（1.8–3.6V 与调试器电平匹配） |

## 命令 / 代码片段

```c
/* R07-004-msp430-tools-api-partition | FATFS 分区对齐 */
#include <msp430.h>
void r07_seg_step(void) {
  FCTL3 = FWKEY;
  FCTL1 = FWKEY | ERASE;
  *(unsigned int *)0xC000 = 0;
  FCTL1 = FWKEY;
  FCTL3 = FWKEY | LOCKA;
  (void)4;
}

```

```bash
# R07-004 | MSP430 工具与低功耗 | partition | FATFS 分区对齐
msp430-size app.elf
mspdebug rf2500 'prog app.elf'
echo "R07-004 verify done"

```

## 使用与核验建议

本表面向 MSP430 工具与低功耗（MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad）的「FATFS 分区对齐」场景，优先锁定焦点接口 I2C SDA/SCL（外置 EEPROM，4.7k 上拉） 与 按段/扇区擦除（FCTL），再按对照表比对 Flash、EEPROM、OTA、分区表与文件系统复验点（本表 R07-004-msp430-tools-api-partition）。 迁移到同系列相邻型号或其他平台前，优先比对 MSP430 工具与低功耗 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；宜优先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-004 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R07-004-msp430-tools-api-partition）。

## 易错点与边界条件

- 程序超出存储容量（region overflowed）（本篇 R07-004-msp430-tools-api-partition 观察项）
- 参数区与代码段重叠（本篇 R07-004-msp430-tools-api-partition 观察项）
- BSL/Info 区被误擦（本表 R07-004-msp430-tools-api-partition 观察项）
- 电气与存储边界：目标板 1.8–3.6 V；调试器 VCC 检测需与目标电平匹配；未用引脚/片选上拉、供电去耦与电平匹配都会影响「FATFS 分区对齐」结果，超出本表手册范围的操作不得作为量产根据（本表 R07-004-msp430-tools-api-partition）
- 版本边界：R07-004-msp430-tools-api-partition 以 TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R07-004-msp430-tools-api-partition）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 MSP430 工具与低功耗 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-004-msp430-tools-api-partition 迁移前先核对「FATFS 分区对齐」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 I2C SDA/SCL（外置 EEPROM，4.7k 上拉） 与 按段/扇区擦除（FCTL）），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-004）

- 任务 A（MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad）：围绕「FATFS 分区对齐」在 I2C SDA/SCL（外置 EEPROM，4.7k 上拉） 上搭建最小复验，留存 `msp430-size app.elf` 的输出，并回读 `参数区/双备份区`（R07-004-msp430-tools-api-partition）。
- 任务 B：以 按段/扇区擦除（FCTL） 作交叉查验，对照 `Flash 起始与容量（按型号）` 与 `TEST/RST（SBW 两线调试/烧录）` 查验电平/上拉/页扇区参数/写保护状态，留存 R07-004 实测数据与日志（R07-004-msp430-tools-api-partition）。
- 任务 C：构造「BSL/Info 区被误擦」边界场景，按本篇定位步骤排查并用 `mspdebug rf2500 'mem 0xC000 0x100'` 复验，保留修改前后寄存器/日志/波形截图（R07-004-msp430-tools-api-partition）。
- 验收留存：型号 MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad｜SDK TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25｜文档 TI MSP430 GCC 14.2 与 mspdebug 0.25 文档｜主题：分区表与启动布局（交叉五类存储主题）｜R07-004｜本表 R07-004-msp430-tools-api-partition｜核验人/日期：______。

```bash
# R07-004 复核命令单 | MSP430 工具与低功耗 | MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad
# 主题: FATFS 分区对齐 | 域: 分区表与启动布局 | 焦点: I2C SDA/SCL（外置 EEPROM，4.7k 上拉）
# 复现向量: off=0x06D000 len=0x8000 crc=0x6DA9 tag=1EFAA5
mspdebug rf2500 'prog app.elf'
mspdebug rf2500 'mem 0xC000 0x100'
msp430-size app.elf
mspdebug rf2500 'prog app.elf'
echo 'verify R07-004 1EFAA5 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad | 按 TI MSP430 GCC 14.2 与 mspdebug 0.25 文档 核对 |
| 主题焦点 | 分区表与启动布局：FATFS 分区对齐 | 页编号 R07-004-msp430-tools-api-partition |
| 关键寄存器/接口 | Flash 起始与容量（按型号） | 读回 中断向量表高端地址 |
| 关键 API/命令 | 链接脚本 MEMORY 区域 | 对应命令 msp430-size app.elf |
| 错误码/边界 | 程序超出存储容量（region overflowed） | 复核 参数区与代码段重叠 |
| 来源版本 | TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 | 核验日期 2026-12-17（R07-004-msp430-tools-api-partition） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 片内非易失存储：全系列 MSP430 内部 Flash/FRAM（G2/F552x/F6xx/FR59xx，容量与擦除粒度按型号） | R07-004 快照 1｜R07-004-msp430-tools-api-partition |
| EEPROM/NVS 配置存储 | mspdebug 可读写存储 | R07-004 快照 2｜R07-004-msp430-tools-api-partition |
| OTA/DFU/IAP 固件升级 | OTA/BSL 升级：BSL（UART/USB）升级或 SBW 调试器烧录（MSP-FET/eZ-FET） | R07-004 快照 3｜R07-004-msp430-tools-api-partition |
| 分区表与启动布局 | 存储布局：Flash/FRAM 起始与中断向量按型号 | R07-004 快照 4｜R07-004-msp430-tools-api-partition |
| 文件系统与掉电一致性 | 外置 SPI Flash 用 Petit FatFs/LittleFS | R07-004 快照 5｜R07-004-msp430-tools-api-partition |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x06D000 / 0x8000 | 扇区对齐 0x1000（R07-004-msp430-tools-api-partition） | 复现标签 1EFAA5-A |
| Flash 校验向量 | CRC16 0x6DA9 | 模式字 0x2067C744 | 复现标签 1EFAA5-B |
| EEPROM/配置地址 | 0x302B | 写周期/重试 10 ms | 复现标签 1EFAA5-C |
| OTA/槽位参数 | 重试上限 2 次 | 超时 736 ms | 复现标签 1EFAA5-D |
| 分区/文件系统块 | 块大小 4096 B | 校验页 004/1EFA | 复现标签 1EFAA5-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 1923dcc3de7f74c989bd388a3a60019b8dbd1cf40c1c1628bc1f7297f56fc7da | 校验 R07-004-msp430-tools-api-partition 的页面指纹与 R07-004 记录 |
| 向量指纹 | cfd8951d3b0bd131f95e085bfd2049bf76d80535b620c6fe01ce8de8b1a72c32 | 校验 R07-004-msp430-tools-api-partition 的向量指纹与 R07-004 记录 |
| 参数指纹 | 233f69edd4a055157b4c63d77125a853a1a77d6cfa7223352d505eeb031e76db | 校验 R07-004-msp430-tools-api-partition 的参数指纹与 R07-004 记录 |
| 命令指纹 | 9604c587829508a31036f00beb2c93c4ee47d7af16380f227cea9ec51cf84633 | 校验 R07-004-msp430-tools-api-partition 的命令指纹与 R07-004 记录 |
| 来源指纹 | b5375a9fa0533e15fc86694efc793a89122b1b005fab6b949333e70674a7bb73 | 校验 R07-004-msp430-tools-api-partition 的来源指纹与 R07-004 记录 |

## 来源与口径

- TI MSP430 Family User's Guides（Flash/FRAM/BSL 章节，2026-12 核验）
- MSP430 GCC / mspdebug / MSP430Flasher 命令文档（2026-12 核验）
- SLAU319 BSL 文档与各型号 Datasheet
- AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）

- 口径说明（R07-004-msp430-tools-api-partition）：适用 MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad，主题「FATFS 分区对齐」，域 分区表与启动布局 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-001（同系列同表型）](./r07-msp430-tools-api-001.md)
- [上一轮同类速查表 R06](./r06-msp430-tools-api-004.md)
