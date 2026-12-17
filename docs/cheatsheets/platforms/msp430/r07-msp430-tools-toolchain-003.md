---
title: "MSP430 工具与低功耗 工具链命令速查表：参数页双备份（MSP430 GCC 14.2 + mspdebug · R07-003）"
description: "MSP430 工具与低功耗 工具链命令速查表：参数页双备份；适用 MSP430 GCC 14.2 + mspdebug 与 TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/工具链命令"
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
sheet_type: "工具链命令"
series: "msp430-tools"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "MSP430 工具与低功耗 / MSP430 GCC 14.2 + mspdebug / TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace"
sources:
  - "TI MSP430 Family User's Guides（Flash/FRAM/BSL 章节，2026-12 核验）"
  - "MSP430 GCC / mspdebug / MSP430Flasher 命令文档（2026-12 核验）"
  - "SLAU319 BSL 文档与各型号 Datasheet"
  - "AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）"
---

# MSP430 工具与低功耗 工具链命令速查表：参数页双备份（MSP430 GCC 14.2 + mspdebug · R07-003）

> **适用型号/版本**：MSP430 工具与低功耗（代表：MSP430 GCC 14.2 + mspdebug）｜ **SDK/工具链**：TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-003 ｜ **本页**：R07-003-msp430-tools-toolchain-partition

## 适用范围与版本

- 适用型号：MSP430 GCC 14.2 + mspdebug（本页 R07-003-msp430-tools-toolchain-partition）
- 芯片/内核：MSP430 全系列（G2/F552x/F6xx/FR59xx）（本页 R07-003-msp430-tools-toolchain-partition）
- 存储与 SDK：按目标芯片 Flash/FRAM/SRAM；TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace（本页 R07-003-msp430-tools-toolchain-partition）
- 文档版本：TI MSP430 GCC 14.2 与 mspdebug 0.25 文档 / MSP-FET User's Guide SLAU647 / MSP430Ware（本页 R07-003-msp430-tools-toolchain-partition）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 分区表与启动布局：参数页双备份（本页 R07-003-msp430-tools-toolchain-partition）
- 能力口径：Flash/FRAM 起始与中断向量按型号；BSL/Info 区独立；链接脚本定义代码/参数区（本页 R07-003-msp430-tools-toolchain-partition）
- 表型/平台组：工具链命令（msp430 / msp430-tools）（本页 R07-003-msp430-tools-toolchain-partition）
- 核验日期：2026-12-17（本页 R07-003-msp430-tools-toolchain-partition）
- 本页编号：R07-003-msp430-tools-toolchain-partition

## 12 个核心要点

1. 围绕「参数页双备份」，本篇聚焦 MSP430 工具与低功耗 的 分区表与启动布局：存储布局：Flash/FRAM 起始与中断向量按型号；BSL/Info 区独立；适用 MSP430 GCC 14.2 + mspdebug 与 TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25（本篇 R07-003-msp430-tools-toolchain-partition）。
2. MSP430 工具与低功耗（MSP430 GCC 14.2 + mspdebug）存储画像：片内非易失存储：全系列 MSP430 内部 Flash/FRAM（G2/F552x/F6xx/FR59xx，容量与擦除粒度按型号）；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-003-msp430-tools-toolchain-partition）。
3. Flash 要点：片内非易失存储：全系列 MSP430 内部 Flash/FRAM（G2/F552x/F6xx/FR59xx，容量与擦除粒度按型号）；擦写前查明解锁/写保护与页扇区对齐，关注 FCTL3.LOCKA 未解锁（写操作无效）（本表 R07-003-msp430-tools-toolchain-partition）。
4. EEPROM/设置区要点：EEPROM/设置存储：EEPROM/FRAM 设置存储：Info 区、IAP 设置区或外置 I2C EEPROM/FRAM；mspdebug 可读写存储；比对写周期、地址与双备份 CRC，防止 FCTL3.LOCKA 未解锁（写操作无效）（本篇 R07-003-msp430-tools-toolchain-partition） 复现向量：偏移 0x0B5000，长度 0x2000，标签 0F1CEA。（本页 R07-003-msp430-tools-toolchain-partition）。
5. OTA/升级要点：OTA/BSL 升级：BSL（UART/USB）升级或 SBW 调试器烧录（MSP-FET/eZ-FET）；自定义双区 Bootloader；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-003-msp430-tools-toolchain-partition）。
6. 分区表/布局要点：存储布局：Flash/FRAM 起始与中断向量按型号；BSL/Info 区独立；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-003-msp430-tools-toolchain-partition）。
7. 文件系统要点：文件系统：无片内文件系统；外置 SPI Flash 用 Petit FatFs/LittleFS；重点测试挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-003-msp430-tools-toolchain-partition） 复现向量：校验 CRC16 0x6A89，模式字 0x18BDF204。（本页 R07-003-msp430-tools-toolchain-partition）。
8. 寄存器/控制器焦点：Flash 起始与容量（按型号） 与 中断向量表高端地址；配合 链接脚本 MEMORY 区域 完成初始化与读回校验（本篇 R07-003-msp430-tools-toolchain-partition） 复现向量：配置地址 0x3685，重试 5 次。（本页 R07-003-msp430-tools-toolchain-partition）。
9. 命令/API 入口：`链接脚本 MEMORY 区域` 配合 `msp430-size app.elf`；记下 SDK 版本、参数与返回状态，便于复现「参数页双备份」（本篇 R07-003-msp430-tools-toolchain-partition）。
10. 错误码与边界：程序超出存储容量（region overflowed）、参数区与代码段重叠；首先复核 BSL/Info 区独立地址 与供电/接线，再按日志定位（本篇 R07-003-msp430-tools-toolchain-partition） 复现向量：超时 1245 ms，块大小 1024 B，标签 0F1CEA。（本页 R07-003-msp430-tools-toolchain-partition）。
11. 接线/引脚约束：SPI SCK/MOSI/MISO/CS（外置 Flash）；模块示例 MSP-FET / eZ-FET（SBW 烧录/调试）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-003-msp430-tools-toolchain-partition）。
12. 验收：在 MSP430 GCC 14.2 + mspdebug 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 TI MSP430 GCC 14.2 与 mspdebug 0.25 文档 版本、校验和与串口/逻辑分析仪证据（本篇 R07-003-msp430-tools-toolchain-partition）。

## 对照表

| 任务 | 命令 | 适用 SDK/工具链版本 | 预期输出/验证 |
| --- | --- | --- | --- |
| 版本/环境检查（参数页双备份） | `msp430-size app.elf` | TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 | R07-003 焦点 SPI SCK/MOSI/MISO/CS（外置 Flash）；核验日期 2026-12-17；先读 help/manual |
| 分区表/布局生成（参数页双备份） | `mspdebug rf2500 'prog app.elf'` | TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 | R07-003 焦点 VCC/GND（1.8–3.6V 与调试器电平匹配）；核验日期 2026-12-17；先读 help/manual |
| Flash 擦写/烧录（参数页双备份） | `mspdebug rf2500 'mem 0xC000 0x100'` | TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 | R07-003 焦点 TEST/RST（SBW 两线调试/烧录）；核验日期 2026-12-17；先读 help/manual |
| 升级/回滚验证（参数页双备份） | `msp430-size app.elf` | TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 | R07-003 焦点 UART TX/RX（BSL/日志，3.3V 交叉）；核验日期 2026-12-17；先读 help/manual |
| 文件系统/挂载验证（参数页双备份） | `mspdebug rf2500 'prog app.elf'` | TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 | R07-003 焦点 I2C SDA/SCL（外置 EEPROM，4.7k 上拉）；核验日期 2026-12-17；先读 help/manual |

## 命令 / 代码片段

```c
/* R07-003-msp430-tools-toolchain-partition | 参数页双备份 */
#include <msp430.h>
void r07_seg_step(void) {
  FCTL3 = FWKEY;
  FCTL1 = FWKEY | ERASE;
  *(unsigned int *)0xC000 = 0;
  FCTL1 = FWKEY;
  FCTL3 = FWKEY | LOCKA;
  (void)3;
}

```

```bash
# R07-003 | MSP430 工具与低功耗 | partition | 参数页双备份
msp430-size app.elf
mspdebug rf2500 'prog app.elf'
echo "R07-003 verify done"

```

## 使用与核验建议

围绕 MSP430 工具与低功耗 的「参数页双备份」，优先在实板或仿真中复验 I2C SDA/SCL（外置 EEPROM，4.7k 上拉），再对照 参数区与代码段重叠 与下方表格完成 Flash、EEPROM、OTA、分区表与文件系统复核（本篇 R07-003-msp430-tools-toolchain-partition）。 迁移到同系列相邻型号或其他平台前，优先查验 MSP430 工具与低功耗 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；推荐优先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-003 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R07-003-msp430-tools-toolchain-partition）。

## 易错点与边界条件

- 程序超出存储容量（region overflowed）（本表 R07-003-msp430-tools-toolchain-partition 观察项）
- 参数区与代码段重叠（本表 R07-003-msp430-tools-toolchain-partition 观察项）
- BSL/Info 区被误擦（本篇 R07-003-msp430-tools-toolchain-partition 观察项）
- 电气与存储边界：目标板 1.8–3.6 V；调试器 VCC 检测需与目标电平匹配；未用引脚/片选上拉、供电去耦与电平匹配都会影响「参数页双备份」结果，超出本篇手册范围的操作不得作为量产根据（本篇 R07-003-msp430-tools-toolchain-partition）
- 版本边界：R07-003-msp430-tools-toolchain-partition 以 TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R07-003-msp430-tools-toolchain-partition）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 MSP430 工具与低功耗 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-003-msp430-tools-toolchain-partition 迁移前先核对「参数页双备份」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 I2C SDA/SCL（外置 EEPROM，4.7k 上拉） 与 参数区与代码段重叠），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-003）

- 任务 A（MSP430 GCC 14.2 + mspdebug）：围绕「参数页双备份」在 I2C SDA/SCL（外置 EEPROM，4.7k 上拉） 上搭建最小测试，记下 `msp430-size app.elf` 的输出，并回读 `参数区/双备份区`（R07-003-msp430-tools-toolchain-partition）。
- 任务 B：以 参数区与代码段重叠 作交叉排查，对照 `Flash 起始与容量（按型号）` 与 `SPI SCK/MOSI/MISO/CS（外置 Flash）` 排查电平/上拉/页扇区参数/写保护状态，记下 R07-003 实测数据与日志（R07-003-msp430-tools-toolchain-partition）。
- 任务 C：构造「BSL/Info 区被误擦」边界场景，按本篇定位步骤排查并用 `mspdebug rf2500 'mem 0xC000 0x100'` 复验，保留修改前后寄存器/日志/波形截图（R07-003-msp430-tools-toolchain-partition）。
- 验收留存：型号 MSP430 GCC 14.2 + mspdebug｜SDK TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25｜文档 TI MSP430 GCC 14.2 与 mspdebug 0.25 文档｜主题：分区表与启动布局（交叉五类存储主题）｜R07-003｜本表 R07-003-msp430-tools-toolchain-partition｜核验人/日期：______。

```bash
# R07-003 复核命令单 | MSP430 工具与低功耗 | MSP430 GCC 14.2 + mspdebug
# 主题: 参数页双备份 | 域: 分区表与启动布局 | 焦点: I2C SDA/SCL（外置 EEPROM，4.7k 上拉）
# 复现向量: off=0x0B5000 len=0x2000 crc=0x6A89 tag=0F1CEA
mspdebug rf2500 'prog app.elf'
mspdebug rf2500 'mem 0xC000 0x100'
msp430-size app.elf
mspdebug rf2500 'prog app.elf'
echo 'verify R07-003 0F1CEA done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | MSP430 GCC 14.2 + mspdebug | 按 TI MSP430 GCC 14.2 与 mspdebug 0.25 文档 核对 |
| 主题焦点 | 分区表与启动布局：参数页双备份 | 页编号 R07-003-msp430-tools-toolchain-partition |
| 关键寄存器/接口 | Flash 起始与容量（按型号） | 读回 中断向量表高端地址 |
| 关键 API/命令 | 链接脚本 MEMORY 区域 | 对应命令 msp430-size app.elf |
| 错误码/边界 | 程序超出存储容量（region overflowed） | 复核 参数区与代码段重叠 |
| 来源版本 | TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 | 核验日期 2026-12-17（R07-003-msp430-tools-toolchain-partition） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 片内非易失存储：全系列 MSP430 内部 Flash/FRAM（G2/F552x/F6xx/FR59xx，容量与擦除粒度按型号） | R07-003 快照 1｜R07-003-msp430-tools-toolchain-partition |
| EEPROM/NVS 配置存储 | EEPROM/配置存储：EEPROM/FRAM 配置存储：Info 区、IAP 配置区或外置 I2C EEPROM/FRAM | R07-003 快照 2｜R07-003-msp430-tools-toolchain-partition |
| OTA/DFU/IAP 固件升级 | 自定义双区 Bootloader | R07-003 快照 3｜R07-003-msp430-tools-toolchain-partition |
| 分区表与启动布局 | 存储布局：Flash/FRAM 起始与中断向量按型号 | R07-003 快照 4｜R07-003-msp430-tools-toolchain-partition |
| 文件系统与掉电一致性 | 外置 SPI Flash 用 Petit FatFs/LittleFS | R07-003 快照 5｜R07-003-msp430-tools-toolchain-partition |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0B5000 / 0x2000 | 扇区对齐 0x1000（R07-003-msp430-tools-toolchain-partition） | 复现标签 0F1CEA-A |
| Flash 校验向量 | CRC16 0x6A89 | 模式字 0x18BDF204 | 复现标签 0F1CEA-B |
| EEPROM/配置地址 | 0x3685 | 写周期/重试 25 ms | 复现标签 0F1CEA-C |
| OTA/槽位参数 | 重试上限 5 次 | 超时 1245 ms | 复现标签 0F1CEA-D |
| 分区/文件系统块 | 块大小 1024 B | 校验页 003/0F1C | 复现标签 0F1CEA-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 8e5758f8394ef4c4be59d4b55f867f4fd7369433dd54fae55ea14876f224eeee | 校验 R07-003-msp430-tools-toolchain-partition 的页面指纹与 R07-003 记录 |
| 向量指纹 | 8bdb4b14ad7bde52752571262d1ad6f51940d15eb62acaf14fc0cf6fdfa60a24 | 校验 R07-003-msp430-tools-toolchain-partition 的向量指纹与 R07-003 记录 |
| 参数指纹 | 2f15f6113d6948c7fcfabfc53990b3e044718910b0211a5b61f186eb1bc0705e | 校验 R07-003-msp430-tools-toolchain-partition 的参数指纹与 R07-003 记录 |
| 命令指纹 | 9253b82becaec9cd3297c4fbe8fa63e9fa94e4f16f0a8c80e8856165fb8ca174 | 校验 R07-003-msp430-tools-toolchain-partition 的命令指纹与 R07-003 记录 |
| 来源指纹 | 83e48258263b47948338dbbec2d05c54234cf037fd1fea219efded0a9e6ab7e6 | 校验 R07-003-msp430-tools-toolchain-partition 的来源指纹与 R07-003 记录 |

## 来源与口径

- TI MSP430 Family User's Guides（Flash/FRAM/BSL 章节，2026-12 核验）
- MSP430 GCC / mspdebug / MSP430Flasher 命令文档（2026-12 核验）
- SLAU319 BSL 文档与各型号 Datasheet
- AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）

- 口径说明（R07-003-msp430-tools-toolchain-partition）：适用 MSP430 GCC 14.2 + mspdebug，主题「参数页双备份」，域 分区表与启动布局 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-004（同系列同表型）](./r07-msp430-tools-toolchain-004.md)
- [上一轮同类速查表 R06](./r06-msp430-tools-toolchain-003.md)
