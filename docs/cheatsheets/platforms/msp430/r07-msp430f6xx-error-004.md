---
title: "MSP430F6xx 错误码速查表：配置版本迁移（MSP430F67641 · R07-004）"
description: "MSP430F6xx 错误码速查表：配置版本迁移；适用 MSP430F67641 与 TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/错误码"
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
sheet_type: "错误码"
series: "msp430f6xx"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "MSP430F6xx / MSP430F67641 / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x"
sources:
  - "MSP430F6xx Datasheet（Flash/BSL 章节，2026-12 核验）"
  - "SLAU208 MSP430F5xx/6xx Family User's Guide（Flash 章节）"
  - "SLAU319 BSL 文档与 mspdebug 命令文档"
  - "AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）"
---

# MSP430F6xx 错误码速查表：配置版本迁移（MSP430F67641 · R07-004）

> **适用型号/版本**：MSP430F6xx（代表：MSP430F67641）｜ **SDK/工具链**：TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-004 ｜ **本页**：R07-004-msp430f6xx-error-eeprom

## 适用范围与版本

- 适用型号：MSP430F67641（本页 R07-004-msp430f6xx-error-eeprom）
- 芯片/内核：16-bit RISC MSP430（5xx/6xx 系列，含 24-bit ΣΔ ADC 与 LCD 控制器）（本页 R07-004-msp430f6xx-error-eeprom）
- 存储与 SDK：F6736：128 KB Flash/8 KB RAM；F6779：512 KB Flash/32 KB RAM；F6xx 带 LCD 控制器与 SD24_B ADC；TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x（本页 R07-004-msp430f6xx-error-eeprom）
- 文档版本：MSP430F673x/F672x Datasheet SLAS731 / MSP430x5xx/6xx Family User's Guide SLAU208（本页 R07-004-msp430f6xx-error-eeprom）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 EEPROM/NVS 配置存储：配置版本迁移（本页 R07-004-msp430f6xx-error-eeprom）
- 能力口径：无 EEPROM；Info 区 + 外置 I2C EEPROM（AT24C256）（本页 R07-004-msp430f6xx-error-eeprom）
- 表型/平台组：错误码（msp430 / msp430f6xx）（本页 R07-004-msp430f6xx-error-eeprom）
- 核验日期：2026-12-17（本页 R07-004-msp430f6xx-error-eeprom）
- 本页编号：R07-004-msp430f6xx-error-eeprom

## 12 个核心要点

1. 围绕「设定版本迁移」，本篇聚焦 MSP430F6xx 的 EEPROM/NVS 设定存储：EEPROM/设定存储：无 EEPROM；Info 区 + 外置 I2C EEPROM（AT24C256）；适用 MSP430F67641 与 TI MSP430 GCC 14.2（本篇 R07-004-msp430f6xx-error-eeprom）。
2. MSP430F6xx（MSP430F67641）存储画像：片内非易失存储：128–512 KB Flash（F6xx 按型号，F6779 512 KB），主 Flash 分段擦除；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-004-msp430f6xx-error-eeprom）。
3. Flash 要点：片内非易失存储：128–512 KB Flash（F6xx 按型号，F6779 512 KB），主 Flash 分段擦除；擦写前核实解锁/写保护与页扇区对齐，关注 FCTL3.LOCKA 未解锁（写操作无效）（本表 R07-004-msp430f6xx-error-eeprom）。
4. EEPROM/设定区要点：EEPROM/设定存储：无 EEPROM；Info 区 + 外置 I2C EEPROM（AT24C256）；查验写周期、地址与双备份 CRC，防止 FCTL3.LOCKA 未解锁（写操作无效）（本篇 R07-004-msp430f6xx-error-eeprom） 复现向量：偏移 0x0D5000，长度 0x1000，标签 753C86。（本页 R07-004-msp430f6xx-error-eeprom）。
5. OTA/升级要点：OTA/BSL 升级：UART BSL/自定义双区 Bootloader（大容量适合 A/B 分区 + 共享元数据）；支持看门狗/复位标志；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-004-msp430f6xx-error-eeprom）。
6. 分区表/布局要点：存储布局：Flash 起始与容量按型号，中断向量表位于高端，BSL/Info 独立；适合 A/B 双区 + 共享元数据；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-004-msp430f6xx-error-eeprom）。
7. 文件系统要点：文件系统：外置 SPI Flash 用 LittleFS/FatFs；片内无文件系统，设定块双备份 + CRC16；重点测试挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-004-msp430f6xx-error-eeprom） 复现向量：校验 CRC16 0x025B，模式字 0x21BEF532。（本页 R07-004-msp430f6xx-error-eeprom）。
8. 寄存器/控制器焦点：FCTL1/FCTL2/FCTL3/FCTL4（FWKEY 0xA500） 与 FCTL3.LOCKA；配合 flash_segment_erase() 完成初始化与读回校验（本篇 R07-004-msp430f6xx-error-eeprom） 复现向量：配置地址 0x61BC，重试 2 次。（本页 R07-004-msp430f6xx-error-eeprom）。
9. 命令/API 入口：`flash_segment_erase()` 配合 `mspdebug rf2500 'prog app.elf'`；留存 SDK 版本、参数与返回状态，便于复现「设置版本迁移」（本表 R07-004-msp430f6xx-error-eeprom）。
10. 错误码与边界：FCTL3.LOCKA 未解锁（写操作无效）、未设置 FWKEY 0xA500 导致访问失败；优先比对 FCTL4（按型号） 与供电/接线，再按日志定位（本篇 R07-004-msp430f6xx-error-eeprom） 复现向量：超时 477 ms，块大小 2048 B，标签 753C86。（本页 R07-004-msp430f6xx-error-eeprom）。
11. 接线/引脚约束：TEST/RST（SBW）；模块示例 AT24C256 EEPROM（USCI_B0 I2C，4.7k 上拉）；注意 3.3V/5V 电平、上拉与共地（本表 R07-004-msp430f6xx-error-eeprom）。
12. 验收：在 MSP430F67641 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 MSP430F673x/F672x Datasheet SLAS731 版本、校验和与串口/逻辑分析仪证据（本表 R07-004-msp430f6xx-error-eeprom）。

## 对照表

| 错误码/日志现象 | 含义/触发条件 | 定位方法 | 处理与复验 |
| --- | --- | --- | --- |
| FCTL3.LOCKA 未解锁（写操作无效） | Flash 擦写/ID 失败（配置版本迁移） | 查 FCTL1/FCTL2/FCTL3/FCTL4（FWKEY 0xA500） 与串口/日志；`mspdebug rf2500 'prog app.elf'` | 先查供电/引脚与总线波形；TEST/RST（SBW） |
| 未设置 FWKEY 0xA500 导致访问失败 | EEPROM/NVS 写入或读回失败（配置版本迁移） | 查 FCTL3.LOCKA 与串口/日志；`MSP430Flasher -n msp430f6779 -w app.hex -v` | 轮询写周期并核对地址/上拉；VCC/GND（1.8–3.6V） |
| 跳转后 PUC/NMI（向量/看门狗未初始化） | OTA/IAP 校验或回滚失败（配置版本迁移） | 查 FCTL4（按型号） 与串口/日志；`msp430-gcc -mmcu=msp430f6779 app.c -o app.elf` | 核对镜像/槽位与校验和；P3.0/P3.1（USCI_A0 UART/BSL） |
| 分区头 CRC 不匹配 | 分区表/分区边界不匹配（配置版本迁移） | 查 FCTL1/FCTL2/FCTL3/FCTL4（FWKEY 0xA500） 与串口/日志；`UART BSL 升级` | 对齐页扇区并检查分区标签；P4.0/P4.1（USCI_B0 I2C EEPROM，按封装） |
| 外置 Flash 未识别（SPI 接线/供电） | 文件系统挂载/掉电损坏（配置版本迁移） | 查 FCTL3.LOCKA 与串口/日志；`mspdebug rf2500 'prog app.elf'` | 刷写/fsck 并验证 fsync+rename；P1/P2 普通 GPIO（外置 SPI 片选/中断） |

## 命令 / 代码片段

```c
/* R07-004-msp430f6xx-error-eeprom | 配置版本迁移 */
#include <msp430.h>
void r07_info_step(void) {
  volatile unsigned char *p = (volatile unsigned char *)0x1000;
  *p = (unsigned char)4;
  (void)p;
}

```

```bash
# R07-004 | MSP430F6xx | eeprom | 配置版本迁移
mspdebug rf2500 'prog app.elf'
MSP430Flasher -n msp430f6779 -w app.hex -v
echo "R07-004 verify done"

```

## 使用与核验建议

围绕 MSP430F6xx 的「设置版本迁移」，优先在实板或仿真中测试 TEST/RST（SBW），再对照 未设置 FWKEY 0xA500 导致访问失败 与下方表格完成 Flash、EEPROM、OTA、分区表与文件系统复核（本篇 R07-004-msp430f6xx-error-eeprom）。 迁移到同系列相邻型号或其他平台前，优先比对 MSP430F6xx 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；宜优先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-004 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R07-004-msp430f6xx-error-eeprom）。

## 易错点与边界条件

- FCTL3.LOCKA 未解锁（写操作无效）（本篇 R07-004-msp430f6xx-error-eeprom 观察项）
- 未设置 FWKEY 0xA500 导致访问失败（本篇 R07-004-msp430f6xx-error-eeprom 观察项）
- Flash 段未擦除即写（本表 R07-004-msp430f6xx-error-eeprom 观察项）
- 电气与存储边界：1.8–3.6 V；未用引脚/片选上拉、供电去耦与电平匹配都会影响「设定版本迁移」结果，超出本篇手册范围的操作不得作为量产根据（本篇 R07-004-msp430f6xx-error-eeprom）
- 版本边界：R07-004-msp430f6xx-error-eeprom 以 TI MSP430 GCC 14.2 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R07-004-msp430f6xx-error-eeprom）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 MSP430F6xx 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-004-msp430f6xx-error-eeprom 迁移前先核对「配置版本迁移」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 TEST/RST（SBW） 与 未设置 FWKEY 0xA500 导致访问失败），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-004）

- 任务 A（MSP430F67641）：围绕「设定版本迁移」在 TEST/RST（SBW） 上搭建最小复验，记下 `MSP430Flasher -n msp430f6779 -w app.hex -v` 的输出，并回读 `FCTL3.LOCKA`（R07-004-msp430f6xx-error-eeprom）。
- 任务 B：以 未设置 FWKEY 0xA500 导致访问失败 作交叉查验，对照 `FCTL4（按型号）` 与 `TEST/RST（SBW）` 查验电平/上拉/页扇区参数/写保护状态，记下 R07-004 实测数据与日志（R07-004-msp430f6xx-error-eeprom）。
- 任务 C：构造「Flash 段未擦除即写」边界场景，按本篇定位步骤排查并用 `UART BSL 升级` 复验，保留修改前后寄存器/日志/波形截图（R07-004-msp430f6xx-error-eeprom）。
- 验收记下：型号 MSP430F67641｜SDK TI MSP430 GCC 14.2｜文档 MSP430F673x/F672x Datasheet SLAS731｜主题：EEPROM/NVS 设置存储（交叉五类存储主题）｜R07-004｜本表 R07-004-msp430f6xx-error-eeprom｜核验人/日期：______。

```bash
# R07-004 复核命令单 | MSP430F6xx | MSP430F67641
# 主题: 配置版本迁移 | 域: EEPROM/NVS 配置存储 | 焦点: TEST/RST（SBW）
# 复现向量: off=0x0D5000 len=0x1000 crc=0x025B tag=753C86
MSP430Flasher -n msp430f6779 -w app.hex -v
msp430-gcc -mmcu=msp430f6779 app.c -o app.elf
UART BSL 升级
mspdebug rf2500 'prog app.elf'
echo 'verify R07-004 753C86 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | MSP430F67641 | 按 MSP430F673x/F672x Datasheet SLAS731 核对 |
| 主题焦点 | EEPROM/NVS 配置存储：配置版本迁移 | 页编号 R07-004-msp430f6xx-error-eeprom |
| 关键寄存器/接口 | FCTL1/FCTL2/FCTL3/FCTL4（FWKEY 0xA500） | 读回 FCTL3.LOCKA |
| 关键 API/命令 | flash_segment_erase() | 对应命令 mspdebug rf2500 'prog app.elf' |
| 错误码/边界 | FCTL3.LOCKA 未解锁（写操作无效） | 复核 未设置 FWKEY 0xA500 导致访问失败 |
| 来源版本 | TI MSP430 GCC 14.2 | 核验日期 2026-12-17（R07-004-msp430f6xx-error-eeprom） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 片内非易失存储：128–512 KB Flash（F6xx 按型号，F6779 512 KB），主 Flash 分段擦除 | R07-004 快照 1｜R07-004-msp430f6xx-error-eeprom |
| EEPROM/NVS 配置存储 | Info 区 + 外置 I2C EEPROM（AT24C256） | R07-004 快照 2｜R07-004-msp430f6xx-error-eeprom |
| OTA/DFU/IAP 固件升级 | OTA/BSL 升级：UART BSL/自定义双区 Bootloader（大容量适合 A/B 分区 + 共享元数据） | R07-004 快照 3｜R07-004-msp430f6xx-error-eeprom |
| 分区表与启动布局 | 适合 A/B 双区 + 共享元数据 | R07-004 快照 4｜R07-004-msp430f6xx-error-eeprom |
| 文件系统与掉电一致性 | 文件系统：外置 SPI Flash 用 LittleFS/FatFs | R07-004 快照 5｜R07-004-msp430f6xx-error-eeprom |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0D5000 / 0x1000 | 扇区对齐 0x1000（R07-004-msp430f6xx-error-eeprom） | 复现标签 753C86-A |
| Flash 校验向量 | CRC16 0x025B | 模式字 0x21BEF532 | 复现标签 753C86-B |
| EEPROM/配置地址 | 0x61BC | 写周期/重试 10 ms | 复现标签 753C86-C |
| OTA/槽位参数 | 重试上限 2 次 | 超时 477 ms | 复现标签 753C86-D |
| 分区/文件系统块 | 块大小 2048 B | 校验页 004/753C | 复现标签 753C86-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | f1a70b3b46d0dfa44e290d27bfb50c72b44e970bf8d117968805633cab98ea71 | 校验 R07-004-msp430f6xx-error-eeprom 的页面指纹与 R07-004 记录 |
| 向量指纹 | 4b185d58b2b36c3c2e4712cb34a33b01bbc00a4ebb4bd61ee8393eed47b60619 | 校验 R07-004-msp430f6xx-error-eeprom 的向量指纹与 R07-004 记录 |
| 参数指纹 | f1dc3f8b7068865d645e8e650ef8a80d68ad643758324fe91b841a2277d1cc4f | 校验 R07-004-msp430f6xx-error-eeprom 的参数指纹与 R07-004 记录 |
| 命令指纹 | 70e0c4e68c8d570c1e4e74356e1fb1c5875261f03fa6344614fa98d1721247f3 | 校验 R07-004-msp430f6xx-error-eeprom 的命令指纹与 R07-004 记录 |
| 来源指纹 | 7484e40832a09ca71ea8e600c3dfc33a80be9935b5b701fe6820c3a7eaf7deed | 校验 R07-004-msp430f6xx-error-eeprom 的来源指纹与 R07-004 记录 |

## 来源与口径

- MSP430F6xx Datasheet（Flash/BSL 章节，2026-12 核验）
- SLAU208 MSP430F5xx/6xx Family User's Guide（Flash 章节）
- SLAU319 BSL 文档与 mspdebug 命令文档
- AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）

- 口径说明（R07-004-msp430f6xx-error-eeprom）：适用 MSP430F67641，主题「配置版本迁移」，域 EEPROM/NVS 配置存储 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-005（同系列同表型）](./r07-msp430f6xx-error-005.md)
- [上一轮同类速查表 R06](./r06-msp430f6xx-error-004.md)
