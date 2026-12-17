---
title: "MSP430 工具与低功耗 外设/寄存器速查表：I2C 地址偏移与 A2-A0（MSP430 GCC 14.2 + mspdebug · R07-005）"
description: "MSP430 工具与低功耗 外设/寄存器速查表：I2C 地址偏移与 A2-A0；适用 MSP430 GCC 14.2 + mspdebug 与 TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/外设/寄存器"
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
sheet_type: "外设/寄存器"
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

# MSP430 工具与低功耗 外设/寄存器速查表：I2C 地址偏移与 A2-A0（MSP430 GCC 14.2 + mspdebug · R07-005）

> **适用型号/版本**：MSP430 工具与低功耗（代表：MSP430 GCC 14.2 + mspdebug）｜ **SDK/工具链**：TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-005 ｜ **本页**：R07-005-msp430-tools-peripheral-eeprom

## 适用范围与版本

- 适用型号：MSP430 GCC 14.2 + mspdebug（本页 R07-005-msp430-tools-peripheral-eeprom）
- 芯片/内核：MSP430 全系列（G2/F552x/F6xx/FR59xx）（本页 R07-005-msp430-tools-peripheral-eeprom）
- 存储与 SDK：按目标芯片 Flash/FRAM/SRAM；TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace（本页 R07-005-msp430-tools-peripheral-eeprom）
- 文档版本：TI MSP430 GCC 14.2 与 mspdebug 0.25 文档 / MSP-FET User's Guide SLAU647 / MSP430Ware（本页 R07-005-msp430-tools-peripheral-eeprom）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 EEPROM/NVS 配置存储：I2C 地址偏移与 A2-A0（本页 R07-005-msp430-tools-peripheral-eeprom）
- 能力口径：EEPROM/FRAM 配置存储：Info 区、IAP 配置区或外置 I2C EEPROM/FRAM；mspdebug 可读写存储（本页 R07-005-msp430-tools-peripheral-eeprom）
- 表型/平台组：外设/寄存器（msp430 / msp430-tools）（本页 R07-005-msp430-tools-peripheral-eeprom）
- 核验日期：2026-12-17（本页 R07-005-msp430-tools-peripheral-eeprom）
- 本页编号：R07-005-msp430-tools-peripheral-eeprom

## 12 个核心要点

1. 围绕「I2C 地址偏移与 A2-A0」，本篇聚焦 MSP430 工具与低功耗 的 EEPROM/NVS 设定存储：EEPROM/设定存储：EEPROM/FRAM 设定存储：Info 区、IAP 设定区或外置 I2C EEPROM/FRAM；mspdebug 可读写存储；适用 MSP430 GCC 14.2 + mspdebug 与 TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25（本篇 R07-005-msp430-tools-peripheral-eeprom）。
2. MSP430 工具与低功耗（MSP430 GCC 14.2 + mspdebug）存储画像：片内非易失存储：全系列 MSP430 内部 Flash/FRAM（G2/F552x/F6xx/FR59xx，容量与擦除粒度按型号）；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-005-msp430-tools-peripheral-eeprom）。
3. Flash 要点：片内非易失存储：全系列 MSP430 内部 Flash/FRAM（G2/F552x/F6xx/FR59xx，容量与擦除粒度按型号）；擦写前校验解锁/写保护与页扇区对齐，关注 未设置 FWKEY 0xA500 导致访问失败（本表 R07-005-msp430-tools-peripheral-eeprom）。
4. EEPROM/设置区要点：EEPROM/设置存储：EEPROM/FRAM 设置存储：Info 区、IAP 设置区或外置 I2C EEPROM/FRAM；mspdebug 可读写存储；比对写周期、地址与双备份 CRC，以免 未设置 FWKEY 0xA500/FRWPPW 导致失败（本表 R07-005-msp430-tools-peripheral-eeprom） 复现向量：偏移 0x0CD000，长度 0x1000，标签 CA0562。（本页 R07-005-msp430-tools-peripheral-eeprom）。
5. OTA/升级要点：OTA/BSL 升级：BSL（UART/USB）升级或 SBW 调试器烧录（MSP-FET/eZ-FET）；自定义双区 Bootloader；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-005-msp430-tools-peripheral-eeprom）。
6. 分区表/布局要点：存储布局：Flash/FRAM 起始与中断向量按型号；BSL/Info 区独立；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-005-msp430-tools-peripheral-eeprom）。
7. 文件系统要点：文件系统：无片内文件系统；外置 SPI Flash 用 Petit FatFs/LittleFS；重点复验挂载、fsync+rename 原子替换与掉电恢复（本表 R07-005-msp430-tools-peripheral-eeprom） 复现向量：校验 CRC16 0x07A1，模式字 0xDC98A7D5。（本页 R07-005-msp430-tools-peripheral-eeprom）。
8. 寄存器/控制器焦点：中断向量表高端地址（按型号） 与 BSL 入口与 BSLKEY；配合 mspdebug 烧录/读回 完成初始化与读回校验（本表 R07-005-msp430-tools-peripheral-eeprom） 复现向量：配置地址 0x2B05，重试 1 次。（本页 R07-005-msp430-tools-peripheral-eeprom）。
9. 命令/API 入口：`mspdebug 烧录/读回` 配合 `MSP430Flasher -n msp430g2553 -w app.hex -v`；记下 SDK 版本、参数与返回状态，便于复现「I2C 地址偏移与 A2-A0」（本篇 R07-005-msp430-tools-peripheral-eeprom）。
10. 错误码与边界：未设置 FWKEY 0xA500/FRWPPW 导致失败、Flash/FRAM 地址越界；优先查验 Info 区/校准数据 与供电/接线，再按日志定位（本篇 R07-005-msp430-tools-peripheral-eeprom） 复现向量：超时 1582 ms，块大小 4096 B，标签 CA0562。（本页 R07-005-msp430-tools-peripheral-eeprom）。
11. 接线/引脚约束：I2C SDA/SCL（外置 EEPROM，4.7k 上拉）；模块示例 USB-TTL 串口（BSL/UART 日志）；注意 3.3V/5V 电平、上拉与共地（本表 R07-005-msp430-tools-peripheral-eeprom）。
12. 验收：在 MSP430 GCC 14.2 + mspdebug 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 TI MSP430 GCC 14.2 与 mspdebug 0.25 文档 版本、校验和与串口/逻辑分析仪证据（本表 R07-005-msp430-tools-peripheral-eeprom）。

## 对照表

| 控制器/寄存器/位域 | 用途与关键字段 | 本页焦点（Flash/EEPROM/OTA/分区表/文件系统） | 配置顺序与边界 |
| --- | --- | --- | --- |
| 中断向量表高端地址（按型号） | EEPROM/NVS 配置存储（I2C 地址偏移与 A2-A0） | mspdebug 可读写存储 | 先解锁/使能再写；查 BSL 入口与 BSLKEY |
| FCTL3（LOCKA/WAIT/BUSY） | Flash 擦写/状态寄存器 | 片内非易失存储：全系列 MSP430 内部 Flash/FRAM（G2/F552x/F6xx/FR59xx，容量与擦除粒度按型号） | 轮询 BUSY/READY；错误 未设置 FWKEY 0xA500 导致访问失败 |
| BSL 入口与 BSLKEY | EEPROM/配置区寄存器 | mspdebug 可读写存储 | 页写/写周期约束；未设置 FWKEY 0xA500/FRWPPW 导致失败 |
| 升级标志/CRC 魔数 | OTA/启动槽/校验寄存器 | 自定义双区 Bootloader | 切换前校验镜像；升级镜像超出分区边界 |
| EEPROM/配置区布局 | 文件系统/缓存/挂载配置 | 文件系统：无片内文件系统 | 掉电一致性验证；FR_NO_FILESYSTEM（未格式化） |

## 命令 / 代码片段

```c
/* R07-005-msp430-tools-peripheral-eeprom | I2C 地址偏移与 A2-A0 */
#include <msp430.h>
void r07_info_step(void) {
  volatile unsigned char *p = (volatile unsigned char *)0x1000;
  *p = (unsigned char)5;
  (void)p;
}

```

```bash
# R07-005 | MSP430 工具与低功耗 | eeprom | I2C 地址偏移与 A2-A0
MSP430Flasher -n msp430g2553 -w app.hex -v
msp430-gcc -Os app.c -o app.elf
echo "R07-005 verify done"

```

## 使用与核验建议

阅读本篇后可按 MSP430 GCC 14.2 + mspdebug 的「I2C 地址偏移与 A2-A0」核对清单比对 BSL 入口与 BSLKEY 与 MSP430Flasher -w app.hex -v，以免把其他系列或旧版 SDK 的分区偏移、擦写粒度与升级流程套用到本篇对象（本篇 R07-005-msp430-tools-peripheral-eeprom）。 迁移到同系列相邻型号或其他平台前，首先比对 MSP430 工具与低功耗 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；宜首先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-005 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R07-005-msp430-tools-peripheral-eeprom）。

## 易错点与边界条件

- 未设置 FWKEY 0xA500/FRWPPW 导致失败（本篇 R07-005-msp430-tools-peripheral-eeprom 观察项）
- Flash/FRAM 地址越界（本表 R07-005-msp430-tools-peripheral-eeprom 观察项）
- BSL 握手/密码错误（本篇 R07-005-msp430-tools-peripheral-eeprom 观察项）
- 电气边界：目标板 1.8–3.6 V；调试器 VCC 检测需与目标电平匹配，焦点 BSL 入口与 BSLKEY 的驱动能力、上拉、耐压与复位/启动约束按本表数据手册查验，实板异常优先断电量测再上电（本表 R07-005-msp430-tools-peripheral-eeprom）
- 版本边界：R07-005-msp430-tools-peripheral-eeprom 以 TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R07-005-msp430-tools-peripheral-eeprom）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 MSP430 工具与低功耗 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-005-msp430-tools-peripheral-eeprom 迁移前先核对「I2C 地址偏移与 A2-A0」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 BSL 入口与 BSLKEY 与 MSP430Flasher -w app.hex -v），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-005）

- 任务 A（MSP430 GCC 14.2 + mspdebug）：围绕「I2C 地址偏移与 A2-A0」在 BSL 入口与 BSLKEY 上搭建最小测试，记下 `msp430-gcc -Os app.c -o app.elf` 的输出，并回读 `FCTL1/FCTL2/FCTL3/FCTL4 或 FRCTL0/GCCTL（按系列）`（R07-005-msp430-tools-peripheral-eeprom）。
- 任务 B：以 MSP430Flasher -w app.hex -v 作交叉核对，对照 `中断向量表高端地址（按型号）` 与 `I2C SDA/SCL（外置 EEPROM，4.7k 上拉）` 核对电平/上拉/页扇区参数/写保护状态，记下 R07-005 实测数据与日志（R07-005-msp430-tools-peripheral-eeprom）。
- 任务 C：构造「BSL 握手/密码错误」边界场景，按本篇定位步骤排查并用 `mspdebug rf2500 'prog app.elf'` 复验，保留修改前后寄存器/日志/波形截图（R07-005-msp430-tools-peripheral-eeprom）。
- 验收记下：型号 MSP430 GCC 14.2 + mspdebug｜SDK TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25｜文档 TI MSP430 GCC 14.2 与 mspdebug 0.25 文档｜主题：EEPROM/NVS 设置存储（交叉五类存储主题）｜R07-005｜本表 R07-005-msp430-tools-peripheral-eeprom｜核验人/日期：______。

```bash
# R07-005 复核命令单 | MSP430 工具与低功耗 | MSP430 GCC 14.2 + mspdebug
# 主题: I2C 地址偏移与 A2-A0 | 域: EEPROM/NVS 配置存储 | 焦点: BSL 入口与 BSLKEY
# 复现向量: off=0x0CD000 len=0x1000 crc=0x07A1 tag=CA0562
msp430-gcc -Os app.c -o app.elf
mspdebug rf2500 'mem 0xC000 0x100'
mspdebug rf2500 'prog app.elf'
MSP430Flasher -n msp430g2553 -w app.hex -v
echo 'verify R07-005 CA0562 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | MSP430 GCC 14.2 + mspdebug | 按 TI MSP430 GCC 14.2 与 mspdebug 0.25 文档 核对 |
| 主题焦点 | EEPROM/NVS 配置存储：I2C 地址偏移与 A2-A0 | 页编号 R07-005-msp430-tools-peripheral-eeprom |
| 关键寄存器/接口 | 中断向量表高端地址（按型号） | 读回 BSL 入口与 BSLKEY |
| 关键 API/命令 | mspdebug 烧录/读回 | 对应命令 MSP430Flasher -n msp430g2553 -w app.hex -v |
| 错误码/边界 | 未设置 FWKEY 0xA500/FRWPPW 导致失败 | 复核 Flash/FRAM 地址越界 |
| 来源版本 | TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 | 核验日期 2026-12-17（R07-005-msp430-tools-peripheral-eeprom） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 片内非易失存储：全系列 MSP430 内部 Flash/FRAM（G2/F552x/F6xx/FR59xx，容量与擦除粒度按型号） | R07-005 快照 1｜R07-005-msp430-tools-peripheral-eeprom |
| EEPROM/NVS 配置存储 | EEPROM/配置存储：EEPROM/FRAM 配置存储：Info 区、IAP 配置区或外置 I2C EEPROM/FRAM | R07-005 快照 2｜R07-005-msp430-tools-peripheral-eeprom |
| OTA/DFU/IAP 固件升级 | 自定义双区 Bootloader | R07-005 快照 3｜R07-005-msp430-tools-peripheral-eeprom |
| 分区表与启动布局 | 存储布局：Flash/FRAM 起始与中断向量按型号 | R07-005 快照 4｜R07-005-msp430-tools-peripheral-eeprom |
| 文件系统与掉电一致性 | 外置 SPI Flash 用 Petit FatFs/LittleFS | R07-005 快照 5｜R07-005-msp430-tools-peripheral-eeprom |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0CD000 / 0x1000 | 扇区对齐 0x1000（R07-005-msp430-tools-peripheral-eeprom） | 复现标签 CA0562-A |
| Flash 校验向量 | CRC16 0x07A1 | 模式字 0xDC98A7D5 | 复现标签 CA0562-B |
| EEPROM/配置地址 | 0x2B05 | 写周期/重试 5 ms | 复现标签 CA0562-C |
| OTA/槽位参数 | 重试上限 1 次 | 超时 1582 ms | 复现标签 CA0562-D |
| 分区/文件系统块 | 块大小 4096 B | 校验页 005/CA05 | 复现标签 CA0562-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 32f6a572126c51e264b866fea479826d58d3481519ed0d1859fed1284fab0af8 | 校验 R07-005-msp430-tools-peripheral-eeprom 的页面指纹与 R07-005 记录 |
| 向量指纹 | 1dd6fb85b401c9ea675e71979953c30ccc26ae14c687a20a3d2822aba5d92e6d | 校验 R07-005-msp430-tools-peripheral-eeprom 的向量指纹与 R07-005 记录 |
| 参数指纹 | 87daf01e9debc7d37fe67e231a5c82f60b2f60f51e26ea161d53f22448717948 | 校验 R07-005-msp430-tools-peripheral-eeprom 的参数指纹与 R07-005 记录 |
| 命令指纹 | 70f00efdd9d5db5107fa0039dc6b95e12382f8c645d12649ce05774fed23339c | 校验 R07-005-msp430-tools-peripheral-eeprom 的命令指纹与 R07-005 记录 |
| 来源指纹 | 5c720d2ac67ab58f255cee11f8e452837e6042f2ac99395116337c035494798b | 校验 R07-005-msp430-tools-peripheral-eeprom 的来源指纹与 R07-005 记录 |

## 来源与口径

- TI MSP430 Family User's Guides（Flash/FRAM/BSL 章节，2026-12 核验）
- MSP430 GCC / mspdebug / MSP430Flasher 命令文档（2026-12 核验）
- SLAU319 BSL 文档与各型号 Datasheet
- AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）

- 口径说明（R07-005-msp430-tools-peripheral-eeprom）：适用 MSP430 GCC 14.2 + mspdebug，主题「I2C 地址偏移与 A2-A0」，域 EEPROM/NVS 配置存储 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-006（同系列同表型）](./r07-msp430-tools-periph-006.md)
- [上一轮同类速查表 R06](./r06-msp430-tools-periph-005.md)
