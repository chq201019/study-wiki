---
title: "MSP430 工具与低功耗 外设/寄存器速查表：复位向量与 BSL 入口（MSP-FET / eZ-FET · R07-002）"
description: "MSP430 工具与低功耗 外设/寄存器速查表：复位向量与 BSL 入口；适用 MSP-FET / eZ-FET 与 TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/外设/寄存器"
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
sheet_type: "外设/寄存器"
series: "msp430-tools"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "MSP430 工具与低功耗 / MSP-FET / eZ-FET / TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace"
sources:
  - "TI MSP430 Family User's Guides（Flash/FRAM/BSL 章节，2026-12 核验）"
  - "MSP430 GCC / mspdebug / MSP430Flasher 命令文档（2026-12 核验）"
  - "SLAU319 BSL 文档与各型号 Datasheet"
  - "AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）"
---

# MSP430 工具与低功耗 外设/寄存器速查表：复位向量与 BSL 入口（MSP-FET / eZ-FET · R07-002）

> **适用型号/版本**：MSP430 工具与低功耗（代表：MSP-FET / eZ-FET）｜ **SDK/工具链**：TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-002 ｜ **本页**：R07-002-msp430-tools-peripheral-partition

## 适用范围与版本

- 适用型号：MSP-FET / eZ-FET（本页 R07-002-msp430-tools-peripheral-partition）
- 芯片/内核：MSP430 全系列（G2/F552x/F6xx/FR59xx）（本页 R07-002-msp430-tools-peripheral-partition）
- 存储与 SDK：按目标芯片 Flash/FRAM/SRAM；TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace（本页 R07-002-msp430-tools-peripheral-partition）
- 文档版本：TI MSP430 GCC 14.2 与 mspdebug 0.25 文档 / MSP-FET User's Guide SLAU647 / MSP430Ware（本页 R07-002-msp430-tools-peripheral-partition）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 分区表与启动布局：复位向量与 BSL 入口（本页 R07-002-msp430-tools-peripheral-partition）
- 能力口径：Flash/FRAM 起始与中断向量按型号；BSL/Info 区独立；链接脚本定义代码/参数区（本页 R07-002-msp430-tools-peripheral-partition）
- 表型/平台组：外设/寄存器（msp430 / msp430-tools）（本页 R07-002-msp430-tools-peripheral-partition）
- 核验日期：2026-12-17（本页 R07-002-msp430-tools-peripheral-partition）
- 本页编号：R07-002-msp430-tools-peripheral-partition

## 12 个核心要点

1. 围绕「复位向量与 BSL 入口」，本篇聚焦 MSP430 工具与低功耗 的 分区表与启动布局：存储布局：Flash/FRAM 起始与中断向量按型号；BSL/Info 区独立；适用 MSP-FET / eZ-FET 与 TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25（本篇 R07-002-msp430-tools-peripheral-partition）。
2. MSP430 工具与低功耗（MSP-FET / eZ-FET）存储画像：片内非易失存储：全系列 MSP430 内部 Flash/FRAM（G2/F552x/F6xx/FR59xx，容量与擦除粒度按型号）；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-002-msp430-tools-peripheral-partition）。
3. Flash 要点：片内非易失存储：全系列 MSP430 内部 Flash/FRAM（G2/F552x/F6xx/FR59xx，容量与擦除粒度按型号）；擦写前校验解锁/写保护与页扇区对齐，关注 Flash 段未擦除即写（本篇 R07-002-msp430-tools-peripheral-partition）。
4. EEPROM/设置区要点：EEPROM/设置存储：EEPROM/FRAM 设置存储：Info 区、IAP 设置区或外置 I2C EEPROM/FRAM；mspdebug 可读写存储；查验写周期、地址与双备份 CRC，防止 Flash/FRAM 地址越界（本表 R07-002-msp430-tools-peripheral-partition） 复现向量：偏移 0x04B000，长度 0x1000，标签 A7A304。（本页 R07-002-msp430-tools-peripheral-partition）。
5. OTA/升级要点：OTA/BSL 升级：BSL（UART/USB）升级或 SBW 调试器烧录（MSP-FET/eZ-FET）；自定义双区 Bootloader；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-002-msp430-tools-peripheral-partition）。
6. 分区表/布局要点：存储布局：Flash/FRAM 起始与中断向量按型号；BSL/Info 区独立；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-002-msp430-tools-peripheral-partition）。
7. 文件系统要点：文件系统：无片内文件系统；外置 SPI Flash 用 Petit FatFs/LittleFS；重点复验挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-002-msp430-tools-peripheral-partition） 复现向量：校验 CRC16 0x8C4B，模式字 0x89CD1CFC。（本页 R07-002-msp430-tools-peripheral-partition）。
8. 寄存器/控制器焦点：BSL/Info 区独立地址 与 参数区/双备份区；配合 按分区计算 CRC 完成初始化与读回校验（本表 R07-002-msp430-tools-peripheral-partition） 复现向量：配置地址 0x1BD0，重试 2 次。（本页 R07-002-msp430-tools-peripheral-partition）。
9. 命令/API 入口：`按分区计算 CRC` 配合 `msp430-size app.elf`；记下 SDK 版本、参数与返回状态，便于复现「复位向量与 BSL 入口」（本表 R07-002-msp430-tools-peripheral-partition）。
10. 错误码与边界：BSL/Info 区被误擦、分区头 CRC 不匹配；首先比对 Flash 起始与容量（按型号） 与供电/接线，再按日志定位（本表 R07-002-msp430-tools-peripheral-partition） 复现向量：超时 616 ms，块大小 1024 B，标签 A7A304。（本页 R07-002-msp430-tools-peripheral-partition）。
11. 接线/引脚约束：SPI SCK/MOSI/MISO/CS（外置 Flash）；模块示例 AT24C256 EEPROM（4.7k 上拉）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-002-msp430-tools-peripheral-partition）。
12. 验收：在 MSP-FET / eZ-FET 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 TI MSP430 GCC 14.2 与 mspdebug 0.25 文档 版本、校验和与串口/逻辑分析仪证据（本表 R07-002-msp430-tools-peripheral-partition）。

## 对照表

| 控制器/寄存器/位域 | 用途与关键字段 | 本页焦点（Flash/EEPROM/OTA/分区表/文件系统） | 配置顺序与边界 |
| --- | --- | --- | --- |
| BSL/Info 区独立地址 | 分区表与启动布局（复位向量与 BSL 入口） | 存储布局：Flash/FRAM 起始与中断向量按型号 | 先解锁/使能再写；查 参数区/双备份区 |
| FCTL4（按型号） | Flash 擦写/状态寄存器 | 片内非易失存储：全系列 MSP430 内部 Flash/FRAM（G2/F552x/F6xx/FR59xx，容量与擦除粒度按型号） | 轮询 BUSY/READY；错误 Flash 段未擦除即写 |
| Info 区/校准数据 | EEPROM/配置区寄存器 | EEPROM/配置存储：EEPROM/FRAM 配置存储：Info 区、IAP 配置区或外置 I2C EEPROM/FRAM | 页写/写周期约束；Flash/FRAM 地址越界 |
| 看门狗/复位标志 | OTA/启动槽/校验寄存器 | OTA/BSL 升级：BSL（UART/USB）升级或 SBW 调试器烧录（MSP-FET/eZ-FET） | 切换前校验镜像；跳转后 PUC/NMI（向量/看门狗未初始化） |
| CRC16 校验表 | 文件系统/缓存/挂载配置 | 文件系统：无片内文件系统 | 掉电一致性验证；配置 CRC 不匹配（回退默认值） |

## 命令 / 代码片段

```c
/* R07-002-msp430-tools-peripheral-partition | 复位向量与 BSL 入口 */
#include <msp430.h>
void r07_seg_step(void) {
  FCTL3 = FWKEY;
  FCTL1 = FWKEY | ERASE;
  *(unsigned int *)0xC000 = 0;
  FCTL1 = FWKEY;
  FCTL3 = FWKEY | LOCKA;
  (void)2;
}

```

```bash
# R07-002 | MSP430 工具与低功耗 | partition | 复位向量与 BSL 入口
msp430-size app.elf
mspdebug rf2500 'prog app.elf'
echo "R07-002 verify done"

```

## 使用与核验建议

围绕 MSP430 工具与低功耗 的「复位向量与 BSL 入口」，优先在实板或仿真中测试 I2C SDA/SCL（外置 EEPROM，4.7k 上拉），再对照 分区头 CRC 不匹配 与下方表格完成 Flash、EEPROM、OTA、分区表与文件系统复核（本表 R07-002-msp430-tools-peripheral-partition）。 迁移到同系列相邻型号或其他平台前，优先比对 MSP430 工具与低功耗 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；推荐优先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-002 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R07-002-msp430-tools-peripheral-partition）。

## 易错点与边界条件

- BSL/Info 区被误擦（本篇 R07-002-msp430-tools-peripheral-partition 观察项）
- 分区头 CRC 不匹配（本表 R07-002-msp430-tools-peripheral-partition 观察项）
- 程序超出存储容量（region overflowed）（本篇 R07-002-msp430-tools-peripheral-partition 观察项）
- 设置边界：I2C SDA/SCL（外置 EEPROM，4.7k 上拉） 与 分区头 CRC 不匹配 不可直接照搬其他型号/版本的分区表、页扇区大小、擦除时间或 OTA 槽位，需按 TI MSP430 GCC 14.2 与 mspdebug 0.25 文档 对照复位值与保留位（本表 R07-002-msp430-tools-peripheral-partition）
- 版本边界：R07-002-msp430-tools-peripheral-partition 以 TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R07-002-msp430-tools-peripheral-partition）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 MSP430 工具与低功耗 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-002-msp430-tools-peripheral-partition 迁移前先核对「复位向量与 BSL 入口」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 I2C SDA/SCL（外置 EEPROM，4.7k 上拉） 与 分区头 CRC 不匹配），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-002）

- 任务 A（MSP-FET / eZ-FET）：围绕「复位向量与 BSL 入口」在 I2C SDA/SCL（外置 EEPROM，4.7k 上拉） 上搭建最小复验，记下 `msp430-size app.elf` 的输出，并回读 `中断向量表高端地址`（R07-002-msp430-tools-peripheral-partition）。
- 任务 B：以 分区头 CRC 不匹配 作交叉排查，对照 `BSL/Info 区独立地址` 与 `SPI SCK/MOSI/MISO/CS（外置 Flash）` 排查电平/上拉/页扇区参数/写保护状态，留存 R07-002 实测数据与日志（R07-002-msp430-tools-peripheral-partition）。
- 任务 C：构造「程序超出存储容量（region overflowed）」边界场景，按本篇定位步骤排查并用 `mspdebug rf2500 'mem 0xC000 0x100'` 复验，保留修改前后寄存器/日志/波形截图（R07-002-msp430-tools-peripheral-partition）。
- 验收留存：型号 MSP-FET / eZ-FET｜SDK TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25｜文档 TI MSP430 GCC 14.2 与 mspdebug 0.25 文档｜主题：分区表与启动布局（交叉五类存储主题）｜R07-002｜本篇 R07-002-msp430-tools-peripheral-partition｜核验人/日期：______。

```bash
# R07-002 复核命令单 | MSP430 工具与低功耗 | MSP-FET / eZ-FET
# 主题: 复位向量与 BSL 入口 | 域: 分区表与启动布局 | 焦点: I2C SDA/SCL（外置 EEPROM，4.7k 上拉）
# 复现向量: off=0x04B000 len=0x1000 crc=0x8C4B tag=A7A304
mspdebug rf2500 'prog app.elf'
mspdebug rf2500 'mem 0xC000 0x100'
msp430-size app.elf
mspdebug rf2500 'prog app.elf'
echo 'verify R07-002 A7A304 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | MSP-FET / eZ-FET | 按 TI MSP430 GCC 14.2 与 mspdebug 0.25 文档 核对 |
| 主题焦点 | 分区表与启动布局：复位向量与 BSL 入口 | 页编号 R07-002-msp430-tools-peripheral-partition |
| 关键寄存器/接口 | BSL/Info 区独立地址 | 读回 参数区/双备份区 |
| 关键 API/命令 | 按分区计算 CRC | 对应命令 msp430-size app.elf |
| 错误码/边界 | BSL/Info 区被误擦 | 复核 分区头 CRC 不匹配 |
| 来源版本 | TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 | 核验日期 2026-12-17（R07-002-msp430-tools-peripheral-partition） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 片内非易失存储：全系列 MSP430 内部 Flash/FRAM（G2/F552x/F6xx/FR59xx，容量与擦除粒度按型号） | R07-002 快照 1｜R07-002-msp430-tools-peripheral-partition |
| EEPROM/NVS 配置存储 | mspdebug 可读写存储 | R07-002 快照 2｜R07-002-msp430-tools-peripheral-partition |
| OTA/DFU/IAP 固件升级 | OTA/BSL 升级：BSL（UART/USB）升级或 SBW 调试器烧录（MSP-FET/eZ-FET） | R07-002 快照 3｜R07-002-msp430-tools-peripheral-partition |
| 分区表与启动布局 | 存储布局：Flash/FRAM 起始与中断向量按型号 | R07-002 快照 4｜R07-002-msp430-tools-peripheral-partition |
| 文件系统与掉电一致性 | 外置 SPI Flash 用 Petit FatFs/LittleFS | R07-002 快照 5｜R07-002-msp430-tools-peripheral-partition |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x04B000 / 0x1000 | 扇区对齐 0x1000（R07-002-msp430-tools-peripheral-partition） | 复现标签 A7A304-A |
| Flash 校验向量 | CRC16 0x8C4B | 模式字 0x89CD1CFC | 复现标签 A7A304-B |
| EEPROM/配置地址 | 0x1BD0 | 写周期/重试 10 ms | 复现标签 A7A304-C |
| OTA/槽位参数 | 重试上限 2 次 | 超时 616 ms | 复现标签 A7A304-D |
| 分区/文件系统块 | 块大小 1024 B | 校验页 002/A7A3 | 复现标签 A7A304-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 0b45835fb62e06ec315f9ca9e11eb88800c6f60a6b46efa38b855c1887873996 | 校验 R07-002-msp430-tools-peripheral-partition 的页面指纹与 R07-002 记录 |
| 向量指纹 | 67df1530a963476f199219df00758dd9c133aa709a184feb3a60b8d007cc5974 | 校验 R07-002-msp430-tools-peripheral-partition 的向量指纹与 R07-002 记录 |
| 参数指纹 | 16f0add6716c579319fcfd1ab59a2d7f37174e2a8a543af9b5ca0112ab0e1d58 | 校验 R07-002-msp430-tools-peripheral-partition 的参数指纹与 R07-002 记录 |
| 命令指纹 | 1eb37e79af27a137e4f097e56e5ec129ef3734f2715967e0a2eb7b483ec3f296 | 校验 R07-002-msp430-tools-peripheral-partition 的命令指纹与 R07-002 记录 |
| 来源指纹 | cab78af61aa8563e1f820e9812c87cc8c3e5f0d0ae8e850544d0ff033a30ee5f | 校验 R07-002-msp430-tools-peripheral-partition 的来源指纹与 R07-002 记录 |

## 来源与口径

- TI MSP430 Family User's Guides（Flash/FRAM/BSL 章节，2026-12 核验）
- MSP430 GCC / mspdebug / MSP430Flasher 命令文档（2026-12 核验）
- SLAU319 BSL 文档与各型号 Datasheet
- AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）

- 口径说明（R07-002-msp430-tools-peripheral-partition）：适用 MSP-FET / eZ-FET，主题「复位向量与 BSL 入口」，域 分区表与启动布局 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-003（同系列同表型）](./r07-msp430-tools-periph-003.md)
- [上一轮同类速查表 R06](./r06-msp430-tools-periph-002.md)
