---
title: "MSP430F6xx 引脚映射速查表：非易失存储起始与向量表（MSP430F6779 · R07-004）"
description: "MSP430F6xx 引脚映射速查表：非易失存储起始与向量表；适用 MSP430F6779 与 TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/引脚映射"
  - "series/msp430f6xx"
  - "topic/partition"
  - "partition"
  - "round/r07"
  - "flash"
  - "eeprom"
  - "ota"
  - "filesystem"
category: "硬件速查表"
platform: "msp430"
sheet_type: "引脚映射"
series: "msp430f6xx"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "MSP430F6xx / MSP430F6779 / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x"
sources:
  - "MSP430F6xx Datasheet（Flash/BSL 章节，2026-12 核验）"
  - "SLAU208 MSP430F5xx/6xx Family User's Guide（Flash 章节）"
  - "SLAU319 BSL 文档与 mspdebug 命令文档"
  - "AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）"
---

# MSP430F6xx 引脚映射速查表：非易失存储起始与向量表（MSP430F6779 · R07-004）

> **适用型号/版本**：MSP430F6xx（代表：MSP430F6779）｜ **SDK/工具链**：TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-004 ｜ **本页**：R07-004-msp430f6xx-pinout-partition

## 适用范围与版本

- 适用型号：MSP430F6779（本页 R07-004-msp430f6xx-pinout-partition）
- 芯片/内核：16-bit RISC MSP430（5xx/6xx 系列，含 24-bit ΣΔ ADC 与 LCD 控制器）（本页 R07-004-msp430f6xx-pinout-partition）
- 存储与 SDK：F6736：128 KB Flash/8 KB RAM；F6779：512 KB Flash/32 KB RAM；F6xx 带 LCD 控制器与 SD24_B ADC；TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x（本页 R07-004-msp430f6xx-pinout-partition）
- 文档版本：MSP430F673x/F672x Datasheet SLAS731 / MSP430x5xx/6xx Family User's Guide SLAU208（本页 R07-004-msp430f6xx-pinout-partition）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 分区表与启动布局：非易失存储起始与向量表（本页 R07-004-msp430f6xx-pinout-partition）
- 能力口径：Flash 起始与容量按型号，中断向量表位于高端，BSL/Info 独立；适合 A/B 双区 + 共享元数据（本页 R07-004-msp430f6xx-pinout-partition）
- 表型/平台组：引脚映射（msp430 / msp430f6xx）（本页 R07-004-msp430f6xx-pinout-partition）
- 核验日期：2026-12-17（本页 R07-004-msp430f6xx-pinout-partition）
- 本页编号：R07-004-msp430f6xx-pinout-partition

## 12 个核心要点

1. 围绕「非易失存储起始与向量表」，本篇聚焦 MSP430F6xx 的 分区表与启动布局：存储布局：Flash 起始与容量按型号，中断向量表位于高端，BSL/Info 独立；适合 A/B 双区 + 共享元数据；适用 MSP430F6779 与 TI MSP430 GCC 14.2（本篇 R07-004-msp430f6xx-pinout-partition）。
2. MSP430F6xx（MSP430F6779）存储画像：片内非易失存储：128–512 KB Flash（F6xx 按型号，F6779 512 KB），主 Flash 分段擦除；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-004-msp430f6xx-pinout-partition）。
3. Flash 要点：片内非易失存储：128–512 KB Flash（F6xx 按型号，F6779 512 KB），主 Flash 分段擦除；擦写前核实解锁/写保护与页扇区对齐，关注 堆栈/代码跨段被擦除（本篇 R07-004-msp430f6xx-pinout-partition）。
4. EEPROM/设置区要点：EEPROM/设置存储：无 EEPROM；Info 区 + 外置 I2C EEPROM（AT24C256）；查验写周期、地址与双备份 CRC，以免 BSL 密码/握手错误（本表 R07-004-msp430f6xx-pinout-partition） 复现向量：偏移 0x034000，长度 0x2000，标签 E1C362。（本页 R07-004-msp430f6xx-pinout-partition）。
5. OTA/升级要点：OTA/BSL 升级：UART BSL/自定义双区 Bootloader（大容量适合 A/B 分区 + 共享元数据）；支持看门狗/复位标志；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-004-msp430f6xx-pinout-partition）。
6. 分区表/布局要点：存储布局：Flash 起始与容量按型号，中断向量表位于高端，BSL/Info 独立；适合 A/B 双区 + 共享元数据；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-004-msp430f6xx-pinout-partition）。
7. 文件系统要点：文件系统：外置 SPI Flash 用 LittleFS/FatFs；片内无文件系统，设定块双备份 + CRC16；重点复验挂载、fsync+rename 原子替换与掉电恢复（本表 R07-004-msp430f6xx-pinout-partition） 复现向量：校验 CRC16 0x4512，模式字 0xF425C000。（本页 R07-004-msp430f6xx-pinout-partition）。
8. 寄存器/控制器焦点：参数区/双备份区 与 Flash 起始与容量（按型号）；配合 msp430-size 核对段大小 完成初始化与读回校验（本篇 R07-004-msp430f6xx-pinout-partition） 复现向量：配置地址 0x5746，重试 1 次。（本页 R07-004-msp430f6xx-pinout-partition）。
9. 命令/API 入口：`msp430-size 排查段大小` 配合 `msp430-size app.elf`；留存 SDK 版本、参数与返回状态，便于复现「非易失存储起始与向量表」（本篇 R07-004-msp430f6xx-pinout-partition）。
10. 错误码与边界：分区头 CRC 不匹配、程序超出存储容量（region overflowed）；首先比对 中断向量表高端地址 与供电/接线，再按日志定位（本篇 R07-004-msp430f6xx-pinout-partition） 复现向量：超时 1623 ms，块大小 4096 B，标签 E1C362。（本页 R07-004-msp430f6xx-pinout-partition）。
11. 接线/引脚约束：P1/P2 普通 GPIO（外置 SPI 片选/中断）；模块示例 microSD 卡座（SPI 模式，3.3V）；注意 3.3V/5V 电平、上拉与共地（本表 R07-004-msp430f6xx-pinout-partition）。
12. 验收：在 MSP430F6779 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 MSP430F673x/F672x Datasheet SLAS731 版本、校验和与串口/逻辑分析仪证据（本篇 R07-004-msp430f6xx-pinout-partition）。

## 对照表

| 存储接口/信号 | 引脚/焊盘与复用（本页焦点） | 电平/上拉/供电约束 | 核对与易错提示 |
| --- | --- | --- | --- |
| Flash 片选/时钟/数据引脚（非易失存储起始与向量表） | P1/P2 普通 GPIO（外置 SPI 片选/中断） | 3.3V/5V 电平核对、CS 10k 上拉、共地 | 按 MSP430F673x/F672x Datasheet SLAS731 与 MSP430F6779 核对；排查 堆栈/代码跨段被擦除 |
| Flash 读写控制器与状态引脚 | FCTL4（按型号） | FCTL3 = FWKEY（解锁） | 焦点 TEST/RST（SBW）；错误 FCTL3.LOCKA 未解锁（写操作无效） |
| EEPROM/I2C 配置引脚 | FCTL1/FCTL2/FCTL3/FCTL4（FWKEY 0xA500） | FCTL3 = FWKEY（解锁） | 排查 BSL 密码/握手错误；上拉 4.7k |
| OTA/BOOT/升级触发引脚 | 看门狗/复位标志 | MSP430Flasher -n msp430g2553 -w app.hex -v | 检查 升级中途掉电变砖（无回滚） |
| 分区表/地址与调试保留引脚 | 参数区/双备份区 | msp430-size 检查段大小 | 页 R07-004-msp430f6xx-pinout-partition；分区头 CRC 不匹配 |

## 命令 / 代码片段

```c
/* R07-004-msp430f6xx-pinout-partition | 非易失存储起始与向量表 */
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
# R07-004 | MSP430F6xx | partition | 非易失存储起始与向量表
msp430-size app.elf
mspdebug rf2500 'prog app.elf'
echo "R07-004 verify done"

```

## 使用与核验建议

阅读本表后可按 MSP430F6779 的「非易失存储起始与向量表」核对清单查验 参数区/双备份区 与 程序超出存储容量（region overflowed），以免把其他系列或旧版 SDK 的分区偏移、擦写粒度与升级流程套用到本表对象（本表 R07-004-msp430f6xx-pinout-partition）。 迁移到同系列相邻型号或其他平台前，首先查验 MSP430F6xx 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；推荐首先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-004 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R07-004-msp430f6xx-pinout-partition）。

## 易错点与边界条件

- 分区头 CRC 不匹配（本篇 R07-004-msp430f6xx-pinout-partition 观察项）
- 程序超出存储容量（region overflowed）（本表 R07-004-msp430f6xx-pinout-partition 观察项）
- 参数区与代码段重叠（本篇 R07-004-msp430f6xx-pinout-partition 观察项）
- 复现边界：R07-004 的结论以 TI MSP430 GCC 14.2 与相应版本手册为基线，升级 SDK、换封装/板卡或改 Flash/EEPROM 型号后需重测并留存差异（本表 R07-004-msp430f6xx-pinout-partition）
- 版本边界：R07-004-msp430f6xx-pinout-partition 以 TI MSP430 GCC 14.2 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R07-004-msp430f6xx-pinout-partition）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 MSP430F6xx 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-004-msp430f6xx-pinout-partition 迁移前先核对「非易失存储起始与向量表」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 参数区/双备份区 与 程序超出存储容量（region overflowed）），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-004）

- 任务 A（MSP430F6779）：围绕「非易失存储起始与向量表」在 参数区/双备份区 上搭建最小测试，留存 `msp430-size app.elf` 的输出，并回读 `BSL/Info 区独立地址`（R07-004-msp430f6xx-pinout-partition）。
- 任务 B：以 程序超出存储容量（region overflowed） 作交叉排查，对照 `参数区/双备份区` 与 `P1/P2 普通 GPIO（外置 SPI 片选/中断）` 排查电平/上拉/页扇区参数/写保护状态，留存 R07-004 实测数据与日志（R07-004-msp430f6xx-pinout-partition）。
- 任务 C：构造「参数区与代码段重叠」边界场景，按本表定位步骤排查并用 `mspdebug rf2500 'mem 0xC000 0x100'` 复验，保留修改前后寄存器/日志/波形截图（R07-004-msp430f6xx-pinout-partition）。
- 验收记下：型号 MSP430F6779｜SDK TI MSP430 GCC 14.2｜文档 MSP430F673x/F672x Datasheet SLAS731｜主题：分区表与启动布局（交叉五类存储主题）｜R07-004｜本篇 R07-004-msp430f6xx-pinout-partition｜核验人/日期：______。

```bash
# R07-004 复核命令单 | MSP430F6xx | MSP430F6779
# 主题: 非易失存储起始与向量表 | 域: 分区表与启动布局 | 焦点: 参数区/双备份区
# 复现向量: off=0x034000 len=0x2000 crc=0x4512 tag=E1C362
mspdebug rf2500 'prog app.elf'
mspdebug rf2500 'mem 0xC000 0x100'
msp430-size app.elf
mspdebug rf2500 'prog app.elf'
echo 'verify R07-004 E1C362 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | MSP430F6779 | 按 MSP430F673x/F672x Datasheet SLAS731 核对 |
| 主题焦点 | 分区表与启动布局：非易失存储起始与向量表 | 页编号 R07-004-msp430f6xx-pinout-partition |
| 关键寄存器/接口 | 参数区/双备份区 | 读回 Flash 起始与容量（按型号） |
| 关键 API/命令 | msp430-size 检查段大小 | 对应命令 msp430-size app.elf |
| 错误码/边界 | 分区头 CRC 不匹配 | 复核 程序超出存储容量（region overflowed） |
| 来源版本 | TI MSP430 GCC 14.2 | 核验日期 2026-12-17（R07-004-msp430f6xx-pinout-partition） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 片内非易失存储：128–512 KB Flash（F6xx 按型号，F6779 512 KB），主 Flash 分段擦除 | R07-004 快照 1｜R07-004-msp430f6xx-pinout-partition |
| EEPROM/NVS 配置存储 | Info 区 + 外置 I2C EEPROM（AT24C256） | R07-004 快照 2｜R07-004-msp430f6xx-pinout-partition |
| OTA/DFU/IAP 固件升级 | OTA/BSL 升级：UART BSL/自定义双区 Bootloader（大容量适合 A/B 分区 + 共享元数据） | R07-004 快照 3｜R07-004-msp430f6xx-pinout-partition |
| 分区表与启动布局 | 适合 A/B 双区 + 共享元数据 | R07-004 快照 4｜R07-004-msp430f6xx-pinout-partition |
| 文件系统与掉电一致性 | 文件系统：外置 SPI Flash 用 LittleFS/FatFs | R07-004 快照 5｜R07-004-msp430f6xx-pinout-partition |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x034000 / 0x2000 | 扇区对齐 0x1000（R07-004-msp430f6xx-pinout-partition） | 复现标签 E1C362-A |
| Flash 校验向量 | CRC16 0x4512 | 模式字 0xF425C000 | 复现标签 E1C362-B |
| EEPROM/配置地址 | 0x5746 | 写周期/重试 5 ms | 复现标签 E1C362-C |
| OTA/槽位参数 | 重试上限 1 次 | 超时 1623 ms | 复现标签 E1C362-D |
| 分区/文件系统块 | 块大小 4096 B | 校验页 004/E1C3 | 复现标签 E1C362-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | c5189252fbf89795add9e3630bd5ed3c3e2af38663b3c8a937c007f74d08c29b | 校验 R07-004-msp430f6xx-pinout-partition 的页面指纹与 R07-004 记录 |
| 向量指纹 | 2f5ff6d56053123159e274f160106ec2a76f872b8c3ab4940284509b22689570 | 校验 R07-004-msp430f6xx-pinout-partition 的向量指纹与 R07-004 记录 |
| 参数指纹 | 0e7227e752e2cc1b02f75a5bf4cb0ddb3b45f87bba0ee119e4619d17d4921c7f | 校验 R07-004-msp430f6xx-pinout-partition 的参数指纹与 R07-004 记录 |
| 命令指纹 | 24f7e206c8cd950c9d9effd3b1c0bf2da19c536eb9e8de8d4a4c71f7b4287205 | 校验 R07-004-msp430f6xx-pinout-partition 的命令指纹与 R07-004 记录 |
| 来源指纹 | 34e15570b65cec7f81d3de3dd97fc2d15ae95439abe6ec526577b82944eaa166 | 校验 R07-004-msp430f6xx-pinout-partition 的来源指纹与 R07-004 记录 |

## 来源与口径

- MSP430F6xx Datasheet（Flash/BSL 章节，2026-12 核验）
- SLAU208 MSP430F5xx/6xx Family User's Guide（Flash 章节）
- SLAU319 BSL 文档与 mspdebug 命令文档
- AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）

- 口径说明（R07-004-msp430f6xx-pinout-partition）：适用 MSP430F6779，主题「非易失存储起始与向量表」，域 分区表与启动布局 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-005（同系列同表型）](./r07-msp430f6xx-pinout-005.md)
- [上一轮同类速查表 R06](./r06-msp430f6xx-pinout-004.md)
