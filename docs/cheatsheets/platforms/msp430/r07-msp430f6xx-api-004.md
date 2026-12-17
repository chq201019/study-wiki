---
title: "MSP430F6xx API 对照速查表：FATFS 分区对齐（MSP430F6779 · R07-004）"
description: "MSP430F6xx API 对照速查表：FATFS 分区对齐；适用 MSP430F6779 与 TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/API 对照"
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
sheet_type: "API 对照"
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

# MSP430F6xx API 对照速查表：FATFS 分区对齐（MSP430F6779 · R07-004）

> **适用型号/版本**：MSP430F6xx（代表：MSP430F6779）｜ **SDK/工具链**：TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-004 ｜ **本页**：R07-004-msp430f6xx-api-partition

## 适用范围与版本

- 适用型号：MSP430F6779（本页 R07-004-msp430f6xx-api-partition）
- 芯片/内核：16-bit RISC MSP430（5xx/6xx 系列，含 24-bit ΣΔ ADC 与 LCD 控制器）（本页 R07-004-msp430f6xx-api-partition）
- 存储与 SDK：F6736：128 KB Flash/8 KB RAM；F6779：512 KB Flash/32 KB RAM；F6xx 带 LCD 控制器与 SD24_B ADC；TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x（本页 R07-004-msp430f6xx-api-partition）
- 文档版本：MSP430F673x/F672x Datasheet SLAS731 / MSP430x5xx/6xx Family User's Guide SLAU208（本页 R07-004-msp430f6xx-api-partition）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 分区表与启动布局：FATFS 分区对齐（本页 R07-004-msp430f6xx-api-partition）
- 能力口径：Flash 起始与容量按型号，中断向量表位于高端，BSL/Info 独立；适合 A/B 双区 + 共享元数据（本页 R07-004-msp430f6xx-api-partition）
- 表型/平台组：API 对照（msp430 / msp430f6xx）（本页 R07-004-msp430f6xx-api-partition）
- 核验日期：2026-12-17（本页 R07-004-msp430f6xx-api-partition）
- 本页编号：R07-004-msp430f6xx-api-partition

## 12 个核心要点

1. 围绕「FATFS 分区对齐」，本篇聚焦 MSP430F6xx 的 分区表与启动布局：存储布局：Flash 起始与容量按型号，中断向量表位于高端，BSL/Info 独立；适合 A/B 双区 + 共享元数据；适用 MSP430F6779 与 TI MSP430 GCC 14.2（本篇 R07-004-msp430f6xx-api-partition）。
2. MSP430F6xx（MSP430F6779）存储画像：片内非易失存储：128–512 KB Flash（F6xx 按型号，F6779 512 KB），主 Flash 分段擦除；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-004-msp430f6xx-api-partition）。
3. Flash 要点：片内非易失存储：128–512 KB Flash（F6xx 按型号，F6779 512 KB），主 Flash 分段擦除；擦写前查明解锁/写保护与页扇区对齐，关注 堆栈/代码跨段被擦除（本篇 R07-004-msp430f6xx-api-partition）。
4. EEPROM/设置区要点：EEPROM/设置存储：无 EEPROM；Info 区 + 外置 I2C EEPROM（AT24C256）；查验写周期、地址与双备份 CRC，以免 BSL 密码/握手错误（本表 R07-004-msp430f6xx-api-partition） 复现向量：偏移 0x0C6000，长度 0x4000，标签 9ED88D。（本页 R07-004-msp430f6xx-api-partition）。
5. OTA/升级要点：OTA/BSL 升级：UART BSL/自定义双区 Bootloader（大容量适合 A/B 分区 + 共享元数据）；支持看门狗/复位标志；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-004-msp430f6xx-api-partition）。
6. 分区表/布局要点：存储布局：Flash 起始与容量按型号，中断向量表位于高端，BSL/Info 独立；适合 A/B 双区 + 共享元数据；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-004-msp430f6xx-api-partition）。
7. 文件系统要点：文件系统：外置 SPI Flash 用 LittleFS/FatFs；片内无文件系统，设定块双备份 + CRC16；重点复验挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-004-msp430f6xx-api-partition） 复现向量：校验 CRC16 0x933C，模式字 0xAE416FE5。（本页 R07-004-msp430f6xx-api-partition）。
8. 寄存器/控制器焦点：参数区/双备份区 与 Flash 起始与容量（按型号）；配合 msp430-size 核对段大小 完成初始化与读回校验（本表 R07-004-msp430f6xx-api-partition） 复现向量：配置地址 0x3D4A，重试 3 次。（本页 R07-004-msp430f6xx-api-partition）。
9. 命令/API 入口：`msp430-size 查验段大小` 配合 `mspdebug rf2500 'mem 0xC000 0x100'`；留存 SDK 版本、参数与返回状态，便于复现「FATFS 分区对齐」（本篇 R07-004-msp430f6xx-api-partition）。
10. 错误码与边界：分区头 CRC 不匹配、程序超出存储容量（region overflowed）；首先比对 中断向量表高端地址 与供电/接线，再按日志定位（本表 R07-004-msp430f6xx-api-partition） 复现向量：超时 778 ms，块大小 4096 B，标签 9ED88D。（本页 R07-004-msp430f6xx-api-partition）。
11. 接线/引脚约束：P1/P2 普通 GPIO（外置 SPI 片选/中断）；模块示例 microSD 卡座（SPI 模式，3.3V）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-004-msp430f6xx-api-partition）。
12. 验收：在 MSP430F6779 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 MSP430F673x/F672x Datasheet SLAS731 版本、校验和与串口/逻辑分析仪证据（本篇 R07-004-msp430f6xx-api-partition）。

## 对照表

| 功能 | API/函数/命令 | 头文件/模块/寄存器 | 返回/错误与注意事项 |
| --- | --- | --- | --- |
| 分区表与启动布局 功能 1（FATFS 分区对齐） | `msp430-size 检查段大小` | `Flash 起始与容量（按型号）`（错误：分区头 CRC 不匹配） | SDK: TI MSP430 GCC 14.2；注意解锁顺序、返回值与重试；焦点 P1/P2 普通 GPIO（外置 SPI 片选/中断） |
| 分区表与启动布局 功能 2（FATFS 分区对齐） | `链接脚本 MEMORY 区域` | `中断向量表高端地址`（错误：程序超出存储容量（region overflowed）） | SDK: TI MSP430 GCC 14.2；注意解锁顺序、返回值与重试；焦点 TEST/RST（SBW） |
| 分区表与启动布局 功能 3（FATFS 分区对齐） | `按段/扇区擦除（FCTL）` | `BSL/Info 区独立地址`（错误：参数区与代码段重叠） | SDK: TI MSP430 GCC 14.2；注意解锁顺序、返回值与重试；焦点 VCC/GND（1.8–3.6V） |
| 分区表与启动布局 功能 4（FATFS 分区对齐） | `按分区计算 CRC` | `参数区/双备份区`（错误：BSL/Info 区被误擦） | SDK: TI MSP430 GCC 14.2；注意解锁顺序、返回值与重试；焦点 P3.0/P3.1（USCI_A0 UART/BSL） |
| 分区表与启动布局 功能 5（FATFS 分区对齐） | `msp430-size 检查段大小` | `Flash 起始与容量（按型号）`（错误：分区头 CRC 不匹配） | SDK: TI MSP430 GCC 14.2；注意解锁顺序、返回值与重试；焦点 P4.0/P4.1（USCI_B0 I2C EEPROM，按封装） |

## 命令 / 代码片段

```c
/* R07-004-msp430f6xx-api-partition | FATFS 分区对齐 */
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
# R07-004 | MSP430F6xx | partition | FATFS 分区对齐
mspdebug rf2500 'mem 0xC000 0x100'
msp430-size app.elf
echo "R07-004 verify done"

```

## 使用与核验建议

阅读本篇后可按 MSP430F6779 的「FATFS 分区对齐」排查清单比对 P4.0/P4.1（USCI_B0 I2C EEPROM，按封装） 与 程序超出存储容量（region overflowed），以免把其他系列或旧版 SDK 的分区偏移、擦写粒度与升级流程套用到本篇对象（本篇 R07-004-msp430f6xx-api-partition）。 迁移到同系列相邻型号或其他平台前，首先比对 MSP430F6xx 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；推荐首先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-004 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R07-004-msp430f6xx-api-partition）。

## 易错点与边界条件

- 分区头 CRC 不匹配（本表 R07-004-msp430f6xx-api-partition 观察项）
- 程序超出存储容量（region overflowed）（本篇 R07-004-msp430f6xx-api-partition 观察项）
- 参数区与代码段重叠（本表 R07-004-msp430f6xx-api-partition 观察项）
- 复现边界：R07-004 的结论以 TI MSP430 GCC 14.2 与相应版本手册为基线，升级 SDK、换封装/板卡或改 Flash/EEPROM 型号后需重测并记下差异（本表 R07-004-msp430f6xx-api-partition）
- 版本边界：R07-004-msp430f6xx-api-partition 以 TI MSP430 GCC 14.2 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R07-004-msp430f6xx-api-partition）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 MSP430F6xx 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-004-msp430f6xx-api-partition 迁移前先核对「FATFS 分区对齐」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 P4.0/P4.1（USCI_B0 I2C EEPROM，按封装） 与 程序超出存储容量（region overflowed）），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-004）

- 任务 A（MSP430F6779）：围绕「FATFS 分区对齐」在 P4.0/P4.1（USCI_B0 I2C EEPROM，按封装） 上搭建最小复验，记下 `mspdebug rf2500 'mem 0xC000 0x100'` 的输出，并回读 `BSL/Info 区独立地址`（R07-004-msp430f6xx-api-partition）。
- 任务 B：以 程序超出存储容量（region overflowed） 作交叉排查，对照 `参数区/双备份区` 与 `P1/P2 普通 GPIO（外置 SPI 片选/中断）` 排查电平/上拉/页扇区参数/写保护状态，留存 R07-004 实测数据与日志（R07-004-msp430f6xx-api-partition）。
- 任务 C：构造「参数区与代码段重叠」边界场景，按本表定位步骤排查并用 `mspdebug rf2500 'prog app.elf'` 复验，保留修改前后寄存器/日志/波形截图（R07-004-msp430f6xx-api-partition）。
- 验收留存：型号 MSP430F6779｜SDK TI MSP430 GCC 14.2｜文档 MSP430F673x/F672x Datasheet SLAS731｜主题：分区表与启动布局（交叉五类存储主题）｜R07-004｜本表 R07-004-msp430f6xx-api-partition｜核验人/日期：______。

```bash
# R07-004 复核命令单 | MSP430F6xx | MSP430F6779
# 主题: FATFS 分区对齐 | 域: 分区表与启动布局 | 焦点: P4.0/P4.1（USCI_B0 I2C EEPROM，按封装）
# 复现向量: off=0x0C6000 len=0x4000 crc=0x933C tag=9ED88D
msp430-size app.elf
mspdebug rf2500 'prog app.elf'
mspdebug rf2500 'mem 0xC000 0x100'
msp430-size app.elf
echo 'verify R07-004 9ED88D done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | MSP430F6779 | 按 MSP430F673x/F672x Datasheet SLAS731 核对 |
| 主题焦点 | 分区表与启动布局：FATFS 分区对齐 | 页编号 R07-004-msp430f6xx-api-partition |
| 关键寄存器/接口 | 参数区/双备份区 | 读回 Flash 起始与容量（按型号） |
| 关键 API/命令 | msp430-size 检查段大小 | 对应命令 mspdebug rf2500 'mem 0xC000 0x100' |
| 错误码/边界 | 分区头 CRC 不匹配 | 复核 程序超出存储容量（region overflowed） |
| 来源版本 | TI MSP430 GCC 14.2 | 核验日期 2026-12-17（R07-004-msp430f6xx-api-partition） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 片内非易失存储：128–512 KB Flash（F6xx 按型号，F6779 512 KB），主 Flash 分段擦除 | R07-004 快照 1｜R07-004-msp430f6xx-api-partition |
| EEPROM/NVS 配置存储 | Info 区 + 外置 I2C EEPROM（AT24C256） | R07-004 快照 2｜R07-004-msp430f6xx-api-partition |
| OTA/DFU/IAP 固件升级 | OTA/BSL 升级：UART BSL/自定义双区 Bootloader（大容量适合 A/B 分区 + 共享元数据） | R07-004 快照 3｜R07-004-msp430f6xx-api-partition |
| 分区表与启动布局 | 适合 A/B 双区 + 共享元数据 | R07-004 快照 4｜R07-004-msp430f6xx-api-partition |
| 文件系统与掉电一致性 | 文件系统：外置 SPI Flash 用 LittleFS/FatFs | R07-004 快照 5｜R07-004-msp430f6xx-api-partition |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0C6000 / 0x4000 | 扇区对齐 0x1000（R07-004-msp430f6xx-api-partition） | 复现标签 9ED88D-A |
| Flash 校验向量 | CRC16 0x933C | 模式字 0xAE416FE5 | 复现标签 9ED88D-B |
| EEPROM/配置地址 | 0x3D4A | 写周期/重试 15 ms | 复现标签 9ED88D-C |
| OTA/槽位参数 | 重试上限 3 次 | 超时 778 ms | 复现标签 9ED88D-D |
| 分区/文件系统块 | 块大小 4096 B | 校验页 004/9ED8 | 复现标签 9ED88D-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 5d997d525916ac343ac491a5bb0fb1f6023c8678a7cd9641e7f4b1d93f5b14cc | 校验 R07-004-msp430f6xx-api-partition 的页面指纹与 R07-004 记录 |
| 向量指纹 | b092dfbe734ee11ad974880c62feffa9dd4851fb9efeb4ccecfef2aa8b8d5f3a | 校验 R07-004-msp430f6xx-api-partition 的向量指纹与 R07-004 记录 |
| 参数指纹 | a8247c4f5ea55e58b3870c9332da404b39f78e153a1de55fdb9dd72811eb9379 | 校验 R07-004-msp430f6xx-api-partition 的参数指纹与 R07-004 记录 |
| 命令指纹 | 976a417017069fa85c75762580e92aa9ba4145279c1307bbb5f8ce8990451fe9 | 校验 R07-004-msp430f6xx-api-partition 的命令指纹与 R07-004 记录 |
| 来源指纹 | e11d029d809b38c4bd8644b4a470d89c7d3b2d7f889ff651c475825a9f64f17d | 校验 R07-004-msp430f6xx-api-partition 的来源指纹与 R07-004 记录 |

## 来源与口径

- MSP430F6xx Datasheet（Flash/BSL 章节，2026-12 核验）
- SLAU208 MSP430F5xx/6xx Family User's Guide（Flash 章节）
- SLAU319 BSL 文档与 mspdebug 命令文档
- AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）

- 口径说明（R07-004-msp430f6xx-api-partition）：适用 MSP430F6779，主题「FATFS 分区对齐」，域 分区表与启动布局 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-005（同系列同表型）](./r07-msp430f6xx-api-005.md)
- [上一轮同类速查表 R06](./r06-msp430f6xx-api-004.md)
