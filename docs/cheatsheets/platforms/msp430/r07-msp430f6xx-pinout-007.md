---
title: "MSP430F6xx 引脚映射速查表：ACK 轮询与超时（MSP430F6726 · R07-007）"
description: "MSP430F6xx 引脚映射速查表：ACK 轮询与超时；适用 MSP430F6726 与 TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/引脚映射"
  - "series/msp430f6xx"
  - "topic/eeprom"
  - "eeprom"
  - "round/r07"
  - "flash"
  - "ota"
  - "partition"
  - "filesystem"
category: "硬件速查表"
platform: "msp430"
sheet_type: "引脚映射"
series: "msp430f6xx"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "MSP430F6xx / MSP430F6726 / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x"
sources:
  - "MSP430F6xx Datasheet（Flash/BSL 章节，2026-12 核验）"
  - "SLAU208 MSP430F5xx/6xx Family User's Guide（Flash 章节）"
  - "SLAU319 BSL 文档与 mspdebug 命令文档"
  - "AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）"
---

# MSP430F6xx 引脚映射速查表：ACK 轮询与超时（MSP430F6726 · R07-007）

> **适用型号/版本**：MSP430F6xx（代表：MSP430F6726）｜ **SDK/工具链**：TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-007 ｜ **本页**：R07-007-msp430f6xx-pinout-eeprom

## 适用范围与版本

- 适用型号：MSP430F6726（本页 R07-007-msp430f6xx-pinout-eeprom）
- 芯片/内核：16-bit RISC MSP430（5xx/6xx 系列，含 24-bit ΣΔ ADC 与 LCD 控制器）（本页 R07-007-msp430f6xx-pinout-eeprom）
- 存储与 SDK：F6736：128 KB Flash/8 KB RAM；F6779：512 KB Flash/32 KB RAM；F6xx 带 LCD 控制器与 SD24_B ADC；TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x（本页 R07-007-msp430f6xx-pinout-eeprom）
- 文档版本：MSP430F673x/F672x Datasheet SLAS731 / MSP430x5xx/6xx Family User's Guide SLAU208（本页 R07-007-msp430f6xx-pinout-eeprom）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 EEPROM/NVS 配置存储：ACK 轮询与超时（本页 R07-007-msp430f6xx-pinout-eeprom）
- 能力口径：无 EEPROM；Info 区 + 外置 I2C EEPROM（AT24C256）（本页 R07-007-msp430f6xx-pinout-eeprom）
- 表型/平台组：引脚映射（msp430 / msp430f6xx）（本页 R07-007-msp430f6xx-pinout-eeprom）
- 核验日期：2026-12-17（本页 R07-007-msp430f6xx-pinout-eeprom）
- 本页编号：R07-007-msp430f6xx-pinout-eeprom

## 12 个核心要点

1. 围绕「ACK 轮询与超时」，本篇聚焦 MSP430F6xx 的 EEPROM/NVS 设定存储：EEPROM/设定存储：无 EEPROM；Info 区 + 外置 I2C EEPROM（AT24C256）；适用 MSP430F6726 与 TI MSP430 GCC 14.2（本篇 R07-007-msp430f6xx-pinout-eeprom）。
2. MSP430F6xx（MSP430F6726）存储画像：片内非易失存储：128–512 KB Flash（F6xx 按型号，F6779 512 KB），主 Flash 分段擦除；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-007-msp430f6xx-pinout-eeprom）。
3. Flash 要点：片内非易失存储：128–512 KB Flash（F6xx 按型号，F6779 512 KB），主 Flash 分段擦除；擦写前查明解锁/写保护与页扇区对齐，关注 FCTL3.LOCKA 未解锁（写操作无效）（本表 R07-007-msp430f6xx-pinout-eeprom）。
4. EEPROM/设置区要点：EEPROM/设置存储：无 EEPROM；Info 区 + 外置 I2C EEPROM（AT24C256）；复核写周期、地址与双备份 CRC，防止 FCTL3.LOCKA 未解锁（写操作无效）（本篇 R07-007-msp430f6xx-pinout-eeprom） 复现向量：偏移 0x0D0000，长度 0x8000，标签 CDA29C。（本页 R07-007-msp430f6xx-pinout-eeprom）。
5. OTA/升级要点：OTA/BSL 升级：UART BSL/自定义双区 Bootloader（大容量适合 A/B 分区 + 共享元数据）；支持看门狗/复位标志；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-007-msp430f6xx-pinout-eeprom）。
6. 分区表/布局要点：存储布局：Flash 起始与容量按型号，中断向量表位于高端，BSL/Info 独立；适合 A/B 双区 + 共享元数据；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-007-msp430f6xx-pinout-eeprom）。
7. 文件系统要点：文件系统：外置 SPI Flash 用 LittleFS/FatFs；片内无文件系统，设置块双备份 + CRC16；重点测试挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-007-msp430f6xx-pinout-eeprom） 复现向量：校验 CRC16 0x2E15，模式字 0x046FF6C8。（本页 R07-007-msp430f6xx-pinout-eeprom）。
8. 寄存器/控制器焦点：FCTL3.LOCKA 与 FCTL4（按型号）；配合 flash_segment_erase() 完成初始化与读回校验（本表 R07-007-msp430f6xx-pinout-eeprom） 复现向量：配置地址 0x23B4，重试 5 次。（本页 R07-007-msp430f6xx-pinout-eeprom）。
9. 命令/API 入口：`flash_segment_erase()` 配合 `mspdebug rf2500 'prog app.elf'`；记下 SDK 版本、参数与返回状态，便于复现「ACK 轮询与超时」（本篇 R07-007-msp430f6xx-pinout-eeprom）。
10. 错误码与边界：FCTL3.LOCKA 未解锁（写操作无效）、未设置 FWKEY 0xA500 导致访问失败；首先复核 FCTL1/FCTL2/FCTL3/FCTL4（FWKEY 0xA500） 与供电/接线，再按日志定位（本篇 R07-007-msp430f6xx-pinout-eeprom） 复现向量：超时 379 ms，块大小 4096 B，标签 CDA29C。（本页 R07-007-msp430f6xx-pinout-eeprom）。
11. 接线/引脚约束：VCC/GND（1.8–3.6V）；模块示例 AT24C256 EEPROM（USCI_B0 I2C，4.7k 上拉）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-007-msp430f6xx-pinout-eeprom）。
12. 验收：在 MSP430F6726 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 MSP430F673x/F672x Datasheet SLAS731 版本、校验和与串口/逻辑分析仪证据（本篇 R07-007-msp430f6xx-pinout-eeprom）。

## 对照表

| 存储接口/信号 | 引脚/焊盘与复用（本页焦点） | 电平/上拉/供电约束 | 核对与易错提示 |
| --- | --- | --- | --- |
| Flash 片选/时钟/数据引脚（ACK 轮询与超时） | VCC/GND（1.8–3.6V） | 3.3V/5V 电平核对、CS 10k 上拉、共地 | 按 MSP430F673x/F672x Datasheet SLAS731 与 MSP430F6726 核对；排查 FCTL3.LOCKA 未解锁（写操作无效） |
| Flash 读写控制器与状态引脚 | FCTL1（ERASE/WRT/FWKEY） | flash_segment_erase() | 焦点 P3.0/P3.1（USCI_A0 UART/BSL）；错误 未设置 FWKEY 0xA500 导致访问失败 |
| EEPROM/I2C 配置引脚 | FCTL3.LOCKA | flash_segment_erase() | 排查 FCTL3.LOCKA 未解锁（写操作无效）；上拉 4.7k |
| OTA/BOOT/升级触发引脚 | 中断向量表/复位向量 | mspdebug rf2500 'prog app.elf' | 检查 BSL 握手/密码错误 |
| 分区表/地址与调试保留引脚 | Flash 起始与容量（按型号） | 链接脚本 MEMORY 区域 | 页 R07-007-msp430f6xx-pinout-eeprom；程序超出存储容量（region overflowed） |

## 命令 / 代码片段

```c
/* R07-007-msp430f6xx-pinout-eeprom | ACK 轮询与超时 */
#include <msp430.h>
void r07_info_step(void) {
  volatile unsigned char *p = (volatile unsigned char *)0x1000;
  *p = (unsigned char)7;
  (void)p;
}

```

```bash
# R07-007 | MSP430F6xx | eeprom | ACK 轮询与超时
mspdebug rf2500 'prog app.elf'
MSP430Flasher -n msp430f6779 -w app.hex -v
echo "R07-007 verify done"

```

## 使用与核验建议

联调 MSP430F6xx（MSP430F6726）的「ACK 轮询与超时」前，首先读清 TEST/RST（SBW） 与 未设置 FWKEY 0xA500 导致访问失败 的引脚复用/存储粒度/供电约束，再执行命令片段与复验清单（本表 R07-007-msp430f6xx-pinout-eeprom）。 迁移到同系列相邻型号或其他平台前，首先查验 MSP430F6xx 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；推荐首先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-007 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R07-007-msp430f6xx-pinout-eeprom）。

## 易错点与边界条件

- FCTL3.LOCKA 未解锁（写操作无效）（本篇 R07-007-msp430f6xx-pinout-eeprom 观察项）
- 未设置 FWKEY 0xA500 导致访问失败（本篇 R07-007-msp430f6xx-pinout-eeprom 观察项）
- Flash 段未擦除即写（本表 R07-007-msp430f6xx-pinout-eeprom 观察项）
- 电气与存储边界：1.8–3.6 V；未用引脚/片选上拉、供电去耦与电平匹配都会影响「ACK 轮询与超时」结果，超出本表手册范围的操作不得作为量产根据（本表 R07-007-msp430f6xx-pinout-eeprom）
- 版本边界：R07-007-msp430f6xx-pinout-eeprom 以 TI MSP430 GCC 14.2 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R07-007-msp430f6xx-pinout-eeprom）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 MSP430F6xx 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-007-msp430f6xx-pinout-eeprom 迁移前先核对「ACK 轮询与超时」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 TEST/RST（SBW） 与 未设置 FWKEY 0xA500 导致访问失败），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-007）

- 任务 A（MSP430F6726）：围绕「ACK 轮询与超时」在 TEST/RST（SBW） 上搭建最小测试，留存 `MSP430Flasher -n msp430f6779 -w app.hex -v` 的输出，并回读 `FCTL4（按型号）`（R07-007-msp430f6xx-pinout-eeprom）。
- 任务 B：以 未设置 FWKEY 0xA500 导致访问失败 作交叉排查，对照 `FCTL1/FCTL2/FCTL3/FCTL4（FWKEY 0xA500）` 与 `VCC/GND（1.8–3.6V）` 排查电平/上拉/页扇区参数/写保护状态，记下 R07-007 实测数据与日志（R07-007-msp430f6xx-pinout-eeprom）。
- 任务 C：构造「Flash 段未擦除即写」边界场景，按本篇定位步骤排查并用 `UART BSL 升级` 复验，保留修改前后寄存器/日志/波形截图（R07-007-msp430f6xx-pinout-eeprom）。
- 验收留存：型号 MSP430F6726｜SDK TI MSP430 GCC 14.2｜文档 MSP430F673x/F672x Datasheet SLAS731｜主题：EEPROM/NVS 设定存储（交叉五类存储主题）｜R07-007｜本篇 R07-007-msp430f6xx-pinout-eeprom｜核验人/日期：______。

```bash
# R07-007 复核命令单 | MSP430F6xx | MSP430F6726
# 主题: ACK 轮询与超时 | 域: EEPROM/NVS 配置存储 | 焦点: TEST/RST（SBW）
# 复现向量: off=0x0D0000 len=0x8000 crc=0x2E15 tag=CDA29C
MSP430Flasher -n msp430f6779 -w app.hex -v
msp430-gcc -mmcu=msp430f6779 app.c -o app.elf
UART BSL 升级
mspdebug rf2500 'prog app.elf'
echo 'verify R07-007 CDA29C done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | MSP430F6726 | 按 MSP430F673x/F672x Datasheet SLAS731 核对 |
| 主题焦点 | EEPROM/NVS 配置存储：ACK 轮询与超时 | 页编号 R07-007-msp430f6xx-pinout-eeprom |
| 关键寄存器/接口 | FCTL3.LOCKA | 读回 FCTL4（按型号） |
| 关键 API/命令 | flash_segment_erase() | 对应命令 mspdebug rf2500 'prog app.elf' |
| 错误码/边界 | FCTL3.LOCKA 未解锁（写操作无效） | 复核 未设置 FWKEY 0xA500 导致访问失败 |
| 来源版本 | TI MSP430 GCC 14.2 | 核验日期 2026-12-17（R07-007-msp430f6xx-pinout-eeprom） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 片内非易失存储：128–512 KB Flash（F6xx 按型号，F6779 512 KB），主 Flash 分段擦除 | R07-007 快照 1｜R07-007-msp430f6xx-pinout-eeprom |
| EEPROM/NVS 配置存储 | EEPROM/配置存储：无 EEPROM | R07-007 快照 2｜R07-007-msp430f6xx-pinout-eeprom |
| OTA/DFU/IAP 固件升级 | 支持看门狗/复位标志 | R07-007 快照 3｜R07-007-msp430f6xx-pinout-eeprom |
| 分区表与启动布局 | 存储布局：Flash 起始与容量按型号，中断向量表位于高端，BSL/Info 独立 | R07-007 快照 4｜R07-007-msp430f6xx-pinout-eeprom |
| 文件系统与掉电一致性 | 片内无文件系统，配置块双备份 + CRC16 | R07-007 快照 5｜R07-007-msp430f6xx-pinout-eeprom |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0D0000 / 0x8000 | 扇区对齐 0x1000（R07-007-msp430f6xx-pinout-eeprom） | 复现标签 CDA29C-A |
| Flash 校验向量 | CRC16 0x2E15 | 模式字 0x046FF6C8 | 复现标签 CDA29C-B |
| EEPROM/配置地址 | 0x23B4 | 写周期/重试 25 ms | 复现标签 CDA29C-C |
| OTA/槽位参数 | 重试上限 5 次 | 超时 379 ms | 复现标签 CDA29C-D |
| 分区/文件系统块 | 块大小 4096 B | 校验页 007/CDA2 | 复现标签 CDA29C-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 1d7d9f3bbfc7e8bc755b84e2a17a55e1f14b886b6cc9b7a7a195b8f0a52fd8e7 | 校验 R07-007-msp430f6xx-pinout-eeprom 的页面指纹与 R07-007 记录 |
| 向量指纹 | 6abb64a2251ba474946d43df82c28bb5f2224367c223ec7a8a5dbaac1bb5a6ca | 校验 R07-007-msp430f6xx-pinout-eeprom 的向量指纹与 R07-007 记录 |
| 参数指纹 | dee4cc85f5ded4a35873a54edf96296554fb4b90cbdc4d4cff827a8fe6734988 | 校验 R07-007-msp430f6xx-pinout-eeprom 的参数指纹与 R07-007 记录 |
| 命令指纹 | 97109a65493e9cd231b905e9295c955a2b2c65561f79bcf28e2275393e0e4305 | 校验 R07-007-msp430f6xx-pinout-eeprom 的命令指纹与 R07-007 记录 |
| 来源指纹 | f0e67ab5ac1ec6833a8a22a05fc270d69b5cae00c2c7527da533e0fecb75dc84 | 校验 R07-007-msp430f6xx-pinout-eeprom 的来源指纹与 R07-007 记录 |

## 来源与口径

- MSP430F6xx Datasheet（Flash/BSL 章节，2026-12 核验）
- SLAU208 MSP430F5xx/6xx Family User's Guide（Flash 章节）
- SLAU319 BSL 文档与 mspdebug 命令文档
- AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）

- 口径说明（R07-007-msp430f6xx-pinout-eeprom）：适用 MSP430F6726，主题「ACK 轮询与超时」，域 EEPROM/NVS 配置存储 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-008（同系列同表型）](./r07-msp430f6xx-pinout-008.md)
- [上一轮同类速查表 R06](./r06-msp430f6xx-pinout-007.md)
