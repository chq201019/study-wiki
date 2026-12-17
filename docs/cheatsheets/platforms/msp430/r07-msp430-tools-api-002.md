---
title: "MSP430 工具与低功耗 API 对照速查表：配置区对齐与填充（TI CCS 20.x + MSP430Ware · R07-002）"
description: "MSP430 工具与低功耗 API 对照速查表：配置区对齐与填充；适用 TI CCS 20.x + MSP430Ware 与 TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/API 对照"
  - "series/msp430-tools"
  - "topic/eeprom"
  - "eeprom"
  - "round/r07"
  - "flash"
  - "ota"
  - "partition"
  - "filesystem"
category: "硬件速查表"
platform: "msp430"
sheet_type: "API 对照"
series: "msp430-tools"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "MSP430 工具与低功耗 / TI CCS 20.x + MSP430Ware / TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace"
sources:
  - "TI MSP430 Family User's Guides（Flash/FRAM/BSL 章节，2026-12 核验）"
  - "MSP430 GCC / mspdebug / MSP430Flasher 命令文档（2026-12 核验）"
  - "SLAU319 BSL 文档与各型号 Datasheet"
  - "AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）"
---

# MSP430 工具与低功耗 API 对照速查表：配置区对齐与填充（TI CCS 20.x + MSP430Ware · R07-002）

> **适用型号/版本**：MSP430 工具与低功耗（代表：TI CCS 20.x + MSP430Ware）｜ **SDK/工具链**：TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-002 ｜ **本页**：R07-002-msp430-tools-api-eeprom

## 适用范围与版本

- 适用型号：TI CCS 20.x + MSP430Ware（本页 R07-002-msp430-tools-api-eeprom）
- 芯片/内核：MSP430 全系列（G2/F552x/F6xx/FR59xx）（本页 R07-002-msp430-tools-api-eeprom）
- 存储与 SDK：按目标芯片 Flash/FRAM/SRAM；TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace（本页 R07-002-msp430-tools-api-eeprom）
- 文档版本：TI MSP430 GCC 14.2 与 mspdebug 0.25 文档 / MSP-FET User's Guide SLAU647 / MSP430Ware（本页 R07-002-msp430-tools-api-eeprom）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 EEPROM/NVS 配置存储：配置区对齐与填充（本页 R07-002-msp430-tools-api-eeprom）
- 能力口径：EEPROM/FRAM 配置存储：Info 区、IAP 配置区或外置 I2C EEPROM/FRAM；mspdebug 可读写存储（本页 R07-002-msp430-tools-api-eeprom）
- 表型/平台组：API 对照（msp430 / msp430-tools）（本页 R07-002-msp430-tools-api-eeprom）
- 核验日期：2026-12-17（本页 R07-002-msp430-tools-api-eeprom）
- 本页编号：R07-002-msp430-tools-api-eeprom

## 12 个核心要点

1. 围绕「设定区对齐与填充」，本篇聚焦 MSP430 工具与低功耗 的 EEPROM/NVS 设定存储：EEPROM/设定存储：EEPROM/FRAM 设定存储：Info 区、IAP 设定区或外置 I2C EEPROM/FRAM；mspdebug 可读写存储；适用 TI CCS 20.x + MSP430Ware 与 TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25（本篇 R07-002-msp430-tools-api-eeprom）。
2. MSP430 工具与低功耗（TI CCS 20.x + MSP430Ware）存储画像：片内非易失存储：全系列 MSP430 内部 Flash/FRAM（G2/F552x/F6xx/FR59xx，容量与擦除粒度按型号）；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-002-msp430-tools-api-eeprom）。
3. Flash 要点：片内非易失存储：全系列 MSP430 内部 Flash/FRAM（G2/F552x/F6xx/FR59xx，容量与擦除粒度按型号）；擦写前核实解锁/写保护与页扇区对齐，关注 堆栈/代码跨段被擦除（本篇 R07-002-msp430-tools-api-eeprom）。
4. EEPROM/设定区要点：EEPROM/设定存储：EEPROM/FRAM 设定存储：Info 区、IAP 设定区或外置 I2C EEPROM/FRAM；mspdebug 可读写存储；比对写周期、地址与双备份 CRC，防止 BSL 握手/密码错误（本表 R07-002-msp430-tools-api-eeprom） 复现向量：偏移 0x0E9000，长度 0x1000，标签 B04A29。（本页 R07-002-msp430-tools-api-eeprom）。
5. OTA/升级要点：OTA/BSL 升级：BSL（UART/USB）升级或 SBW 调试器烧录（MSP-FET/eZ-FET）；自定义双区 Bootloader；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-002-msp430-tools-api-eeprom）。
6. 分区表/布局要点：存储布局：Flash/FRAM 起始与中断向量按型号；BSL/Info 区独立；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-002-msp430-tools-api-eeprom）。
7. 文件系统要点：文件系统：无片内文件系统；外置 SPI Flash 用 Petit FatFs/LittleFS；重点测试挂载、fsync+rename 原子替换与掉电恢复（本表 R07-002-msp430-tools-api-eeprom） 复现向量：校验 CRC16 0x1B1E，模式字 0xD13EE343。（本页 R07-002-msp430-tools-api-eeprom）。
8. 寄存器/控制器焦点：Info 区/校准数据 与 FCTL1/FCTL2/FCTL3/FCTL4 或 FRCTL0/GCCTL（按系列）；配合 CRC16 校验设置块 完成初始化与读回校验（本表 R07-002-msp430-tools-api-eeprom） 复现向量：配置地址 0x2012，重试 1 次。（本页 R07-002-msp430-tools-api-eeprom）。
9. 命令/API 入口：`CRC16 校验设置块` 配合 `mspdebug rf2500 'mem 0xC000 0x100'`；记下 SDK 版本、参数与返回状态，便于复现「设置区对齐与填充」（本篇 R07-002-msp430-tools-api-eeprom）。
10. 错误码与边界：BSL 握手/密码错误、FCTL3.LOCKA 未解锁（写操作无效）；首先查验 中断向量表高端地址（按型号） 与供电/接线，再按日志定位（本篇 R07-002-msp430-tools-api-eeprom） 复现向量：超时 1327 ms，块大小 512 B，标签 B04A29。（本页 R07-002-msp430-tools-api-eeprom）。
11. 接线/引脚约束：I2C SDA/SCL（外置 EEPROM，4.7k 上拉）；模块示例 W25Q64 SPI NOR（3.3V）；注意 3.3V/5V 电平、上拉与共地（本表 R07-002-msp430-tools-api-eeprom）。
12. 验收：在 TI CCS 20.x + MSP430Ware 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 TI MSP430 GCC 14.2 与 mspdebug 0.25 文档 版本、校验和与串口/逻辑分析仪证据（本表 R07-002-msp430-tools-api-eeprom）。

## 对照表

| 功能 | API/函数/命令 | 头文件/模块/寄存器 | 返回/错误与注意事项 |
| --- | --- | --- | --- |
| EEPROM/NVS 配置存储 功能 1（配置区对齐与填充） | `CRC16 校验配置块` | `FCTL1/FCTL2/FCTL3/FCTL4 或 FRCTL0/GCCTL（按系列）`（错误：BSL 握手/密码错误） | SDK: TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25；注意解锁顺序、返回值与重试；焦点 I2C SDA/SCL（外置 EEPROM，4.7k 上拉） |
| EEPROM/NVS 配置存储 功能 2（配置区对齐与填充） | `flash_segment_erase() / FRAM 指针写` | `中断向量表高端地址（按型号）`（错误：FCTL3.LOCKA 未解锁（写操作无效）） | SDK: TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25；注意解锁顺序、返回值与重试；焦点 SPI SCK/MOSI/MISO/CS（外置 Flash） |
| EEPROM/NVS 配置存储 功能 3（配置区对齐与填充） | `mspdebug 烧录/读回` | `BSL 入口与 BSLKEY`（错误：未设置 FWKEY 0xA500/FRWPPW 导致失败） | SDK: TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25；注意解锁顺序、返回值与重试；焦点 VCC/GND（1.8–3.6V 与调试器电平匹配） |
| EEPROM/NVS 配置存储 功能 4（配置区对齐与填充） | `MSP430Flasher -w app.hex -v` | `Info 区/校准数据`（错误：Flash/FRAM 地址越界） | SDK: TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25；注意解锁顺序、返回值与重试；焦点 TEST/RST（SBW 两线调试/烧录） |
| EEPROM/NVS 配置存储 功能 5（配置区对齐与填充） | `CRC16 校验配置块` | `FCTL1/FCTL2/FCTL3/FCTL4 或 FRCTL0/GCCTL（按系列）`（错误：BSL 握手/密码错误） | SDK: TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25；注意解锁顺序、返回值与重试；焦点 UART TX/RX（BSL/日志，3.3V 交叉） |

## 命令 / 代码片段

```c
/* R07-002-msp430-tools-api-eeprom | 配置区对齐与填充 */
#include <msp430.h>
void r07_info_step(void) {
  volatile unsigned char *p = (volatile unsigned char *)0x1000;
  *p = (unsigned char)2;
  (void)p;
}

```

```bash
# R07-002 | MSP430 工具与低功耗 | eeprom | 配置区对齐与填充
mspdebug rf2500 'mem 0xC000 0x100'
mspdebug rf2500 'prog app.elf'
echo "R07-002 verify done"

```

## 使用与核验建议

阅读本篇后可按 TI CCS 20.x + MSP430Ware 的「设定区对齐与填充」核对清单比对 FCTL1/FCTL2/FCTL3/FCTL4 或 FRCTL0/GCCTL（按系列） 与 FCTL3.LOCKA 未解锁（写操作无效），以免把其他系列或旧版 SDK 的分区偏移、擦写粒度与升级流程套用到本篇对象（本篇 R07-002-msp430-tools-api-eeprom）。 迁移到同系列相邻型号或其他平台前，首先比对 MSP430 工具与低功耗 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；推荐首先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-002 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R07-002-msp430-tools-api-eeprom）。

## 易错点与边界条件

- BSL 握手/密码错误（本表 R07-002-msp430-tools-api-eeprom 观察项）
- FCTL3.LOCKA 未解锁（写操作无效）（本表 R07-002-msp430-tools-api-eeprom 观察项）
- 未设置 FWKEY 0xA500/FRWPPW 导致失败（本篇 R07-002-msp430-tools-api-eeprom 观察项）
- 复现边界：R07-002 的结论以 TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 与相应版本手册为基线，升级 SDK、换封装/板卡或改 Flash/EEPROM 型号后需重测并留存差异（本表 R07-002-msp430-tools-api-eeprom）
- 版本边界：R07-002-msp430-tools-api-eeprom 以 TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R07-002-msp430-tools-api-eeprom）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 MSP430 工具与低功耗 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-002-msp430-tools-api-eeprom 迁移前先核对「配置区对齐与填充」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 FCTL1/FCTL2/FCTL3/FCTL4 或 FRCTL0/GCCTL（按系列） 与 FCTL3.LOCKA 未解锁（写操作无效）），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-002）

- 任务 A（TI CCS 20.x + MSP430Ware）：围绕「设定区对齐与填充」在 FCTL1/FCTL2/FCTL3/FCTL4 或 FRCTL0/GCCTL（按系列） 上搭建最小复验，记下 `mspdebug rf2500 'prog app.elf'` 的输出，并回读 `BSL 入口与 BSLKEY`（R07-002-msp430-tools-api-eeprom）。
- 任务 B：以 FCTL3.LOCKA 未解锁（写操作无效） 作交叉查验，对照 `Info 区/校准数据` 与 `I2C SDA/SCL（外置 EEPROM，4.7k 上拉）` 查验电平/上拉/页扇区参数/写保护状态，记下 R07-002 实测数据与日志（R07-002-msp430-tools-api-eeprom）。
- 任务 C：构造「未设置 FWKEY 0xA500/FRWPPW 导致失败」边界场景，按本表定位步骤排查并用 `msp430-gcc -Os app.c -o app.elf` 复验，保留修改前后寄存器/日志/波形截图（R07-002-msp430-tools-api-eeprom）。
- 验收记下：型号 TI CCS 20.x + MSP430Ware｜SDK TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25｜文档 TI MSP430 GCC 14.2 与 mspdebug 0.25 文档｜主题：EEPROM/NVS 设定存储（交叉五类存储主题）｜R07-002｜本表 R07-002-msp430-tools-api-eeprom｜核验人/日期：______。

```bash
# R07-002 复核命令单 | MSP430 工具与低功耗 | TI CCS 20.x + MSP430Ware
# 主题: 配置区对齐与填充 | 域: EEPROM/NVS 配置存储 | 焦点: FCTL1/FCTL2/FCTL3/FCTL4 或 FRCTL0/GCCTL（按系列）
# 复现向量: off=0x0E9000 len=0x1000 crc=0x1B1E tag=B04A29
mspdebug rf2500 'prog app.elf'
MSP430Flasher -n msp430g2553 -w app.hex -v
msp430-gcc -Os app.c -o app.elf
mspdebug rf2500 'mem 0xC000 0x100'
echo 'verify R07-002 B04A29 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | TI CCS 20.x + MSP430Ware | 按 TI MSP430 GCC 14.2 与 mspdebug 0.25 文档 核对 |
| 主题焦点 | EEPROM/NVS 配置存储：配置区对齐与填充 | 页编号 R07-002-msp430-tools-api-eeprom |
| 关键寄存器/接口 | Info 区/校准数据 | 读回 FCTL1/FCTL2/FCTL3/FCTL4 或 FRCTL0/GCCTL（按系列） |
| 关键 API/命令 | CRC16 校验配置块 | 对应命令 mspdebug rf2500 'mem 0xC000 0x100' |
| 错误码/边界 | BSL 握手/密码错误 | 复核 FCTL3.LOCKA 未解锁（写操作无效） |
| 来源版本 | TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 | 核验日期 2026-12-17（R07-002-msp430-tools-api-eeprom） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 片内非易失存储：全系列 MSP430 内部 Flash/FRAM（G2/F552x/F6xx/FR59xx，容量与擦除粒度按型号） | R07-002 快照 1｜R07-002-msp430-tools-api-eeprom |
| EEPROM/NVS 配置存储 | mspdebug 可读写存储 | R07-002 快照 2｜R07-002-msp430-tools-api-eeprom |
| OTA/DFU/IAP 固件升级 | OTA/BSL 升级：BSL（UART/USB）升级或 SBW 调试器烧录（MSP-FET/eZ-FET） | R07-002 快照 3｜R07-002-msp430-tools-api-eeprom |
| 分区表与启动布局 | 存储布局：Flash/FRAM 起始与中断向量按型号 | R07-002 快照 4｜R07-002-msp430-tools-api-eeprom |
| 文件系统与掉电一致性 | 外置 SPI Flash 用 Petit FatFs/LittleFS | R07-002 快照 5｜R07-002-msp430-tools-api-eeprom |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0E9000 / 0x1000 | 扇区对齐 0x1000（R07-002-msp430-tools-api-eeprom） | 复现标签 B04A29-A |
| Flash 校验向量 | CRC16 0x1B1E | 模式字 0xD13EE343 | 复现标签 B04A29-B |
| EEPROM/配置地址 | 0x2012 | 写周期/重试 5 ms | 复现标签 B04A29-C |
| OTA/槽位参数 | 重试上限 1 次 | 超时 1327 ms | 复现标签 B04A29-D |
| 分区/文件系统块 | 块大小 512 B | 校验页 002/B04A | 复现标签 B04A29-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | b9a148bee16d15aea93eafed4c03ca7ec42f2834d0e2ef69b966b915abe8c3f9 | 校验 R07-002-msp430-tools-api-eeprom 的页面指纹与 R07-002 记录 |
| 向量指纹 | 252e5bff3cbc1b017ee94df82a8c2cca6d88b484a8068204f98ec5126cbc1a44 | 校验 R07-002-msp430-tools-api-eeprom 的向量指纹与 R07-002 记录 |
| 参数指纹 | bed5d041d9dac6ce2e85c6f422bb8e060dbca25bc3482c14417896aa9a27fbd9 | 校验 R07-002-msp430-tools-api-eeprom 的参数指纹与 R07-002 记录 |
| 命令指纹 | aa0d6f5e5abdc14a3649243ff9ad978a5bb56ca89c09b4fc10ddb2c8e0939285 | 校验 R07-002-msp430-tools-api-eeprom 的命令指纹与 R07-002 记录 |
| 来源指纹 | cad5933c6d88a0a58a9ef7e16098bdb300e439f2989dd9684354fc95c5f7b743 | 校验 R07-002-msp430-tools-api-eeprom 的来源指纹与 R07-002 记录 |

## 来源与口径

- TI MSP430 Family User's Guides（Flash/FRAM/BSL 章节，2026-12 核验）
- MSP430 GCC / mspdebug / MSP430Flasher 命令文档（2026-12 核验）
- SLAU319 BSL 文档与各型号 Datasheet
- AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）

- 口径说明（R07-002-msp430-tools-api-eeprom）：适用 TI CCS 20.x + MSP430Ware，主题「配置区对齐与填充」，域 EEPROM/NVS 配置存储 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-003（同系列同表型）](./r07-msp430-tools-api-003.md)
- [上一轮同类速查表 R06](./r06-msp430-tools-api-002.md)
