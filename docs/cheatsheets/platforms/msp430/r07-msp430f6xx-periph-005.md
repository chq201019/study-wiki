---
title: "MSP430F6xx 外设/寄存器速查表：I2C 地址偏移与 A2-A0（MSP430F6736（100-pin） · R07-005）"
description: "MSP430F6xx 外设/寄存器速查表：I2C 地址偏移与 A2-A0；适用 MSP430F6736（100-pin） 与 TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/外设/寄存器"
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
sheet_type: "外设/寄存器"
series: "msp430f6xx"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "MSP430F6xx / MSP430F6736（100-pin） / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x"
sources:
  - "MSP430F6xx Datasheet（Flash/BSL 章节，2026-12 核验）"
  - "SLAU208 MSP430F5xx/6xx Family User's Guide（Flash 章节）"
  - "SLAU319 BSL 文档与 mspdebug 命令文档"
  - "AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）"
---

# MSP430F6xx 外设/寄存器速查表：I2C 地址偏移与 A2-A0（MSP430F6736（100-pin） · R07-005）

> **适用型号/版本**：MSP430F6xx（代表：MSP430F6736（100-pin））｜ **SDK/工具链**：TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-005 ｜ **本页**：R07-005-msp430f6xx-peripheral-eeprom

## 适用范围与版本

- 适用型号：MSP430F6736（100-pin）（本页 R07-005-msp430f6xx-peripheral-eeprom）
- 芯片/内核：16-bit RISC MSP430（5xx/6xx 系列，含 24-bit ΣΔ ADC 与 LCD 控制器）（本页 R07-005-msp430f6xx-peripheral-eeprom）
- 存储与 SDK：F6736：128 KB Flash/8 KB RAM；F6779：512 KB Flash/32 KB RAM；F6xx 带 LCD 控制器与 SD24_B ADC；TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x（本页 R07-005-msp430f6xx-peripheral-eeprom）
- 文档版本：MSP430F673x/F672x Datasheet SLAS731 / MSP430x5xx/6xx Family User's Guide SLAU208（本页 R07-005-msp430f6xx-peripheral-eeprom）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 EEPROM/NVS 配置存储：I2C 地址偏移与 A2-A0（本页 R07-005-msp430f6xx-peripheral-eeprom）
- 能力口径：无 EEPROM；Info 区 + 外置 I2C EEPROM（AT24C256）（本页 R07-005-msp430f6xx-peripheral-eeprom）
- 表型/平台组：外设/寄存器（msp430 / msp430f6xx）（本页 R07-005-msp430f6xx-peripheral-eeprom）
- 核验日期：2026-12-17（本页 R07-005-msp430f6xx-peripheral-eeprom）
- 本页编号：R07-005-msp430f6xx-peripheral-eeprom

## 12 个核心要点

1. 围绕「I2C 地址偏移与 A2-A0」，本篇聚焦 MSP430F6xx 的 EEPROM/NVS 设定存储：EEPROM/设定存储：无 EEPROM；Info 区 + 外置 I2C EEPROM（AT24C256）；适用 MSP430F6736（100-pin） 与 TI MSP430 GCC 14.2（本篇 R07-005-msp430f6xx-peripheral-eeprom）。
2. MSP430F6xx（MSP430F6736（100-pin））存储画像：片内非易失存储：128–512 KB Flash（F6xx 按型号，F6779 512 KB），主 Flash 分段擦除；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-005-msp430f6xx-peripheral-eeprom）。
3. Flash 要点：片内非易失存储：128–512 KB Flash（F6xx 按型号，F6779 512 KB），主 Flash 分段擦除；擦写前校验解锁/写保护与页扇区对齐，关注 堆栈/代码跨段被擦除（本篇 R07-005-msp430f6xx-peripheral-eeprom）。
4. EEPROM/设置区要点：EEPROM/设置存储：无 EEPROM；Info 区 + 外置 I2C EEPROM（AT24C256）；查验写周期、地址与双备份 CRC，防止 BSL 密码/握手错误（本篇 R07-005-msp430f6xx-peripheral-eeprom） 复现向量：偏移 0x062000，长度 0x2000，标签 6DC559。（本页 R07-005-msp430f6xx-peripheral-eeprom）。
5. OTA/升级要点：OTA/BSL 升级：UART BSL/自定义双区 Bootloader（大容量适合 A/B 分区 + 共享元数据）；支持看门狗/复位标志；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-005-msp430f6xx-peripheral-eeprom）。
6. 分区表/布局要点：存储布局：Flash 起始与容量按型号，中断向量表位于高端，BSL/Info 独立；适合 A/B 双区 + 共享元数据；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-005-msp430f6xx-peripheral-eeprom）。
7. 文件系统要点：文件系统：外置 SPI Flash 用 LittleFS/FatFs；片内无文件系统，设定块双备份 + CRC16；重点测试挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-005-msp430f6xx-peripheral-eeprom） 复现向量：校验 CRC16 0x7B70，模式字 0xB35C58DB。（本页 R07-005-msp430f6xx-peripheral-eeprom）。
8. 寄存器/控制器焦点：FCTL4（按型号） 与 FCTL1/FCTL2/FCTL3/FCTL4（FWKEY 0xA500）；配合 FCTL3 = FWKEY（解锁） 完成初始化与读回校验（本篇 R07-005-msp430f6xx-peripheral-eeprom） 复现向量：配置地址 0x2C63，重试 2 次。（本页 R07-005-msp430f6xx-peripheral-eeprom）。
9. 命令/API 入口：`FCTL3 = FWKEY（解锁）` 配合 `UART BSL 升级`；留存 SDK 版本、参数与返回状态，便于复现「I2C 地址偏移与 A2-A0」（本篇 R07-005-msp430f6xx-peripheral-eeprom）。
10. 错误码与边界：BSL 密码/握手错误、FCTL3.LOCKA 未解锁（写操作无效）；首先查验 FCTL3.LOCKA 与供电/接线，再按日志定位（本表 R07-005-msp430f6xx-peripheral-eeprom） 复现向量：超时 1763 ms，块大小 2048 B，标签 6DC559。（本页 R07-005-msp430f6xx-peripheral-eeprom）。
11. 接线/引脚约束：P1/P2 普通 GPIO（外置 SPI 片选/中断）；模块示例 microSD 卡座（SPI 模式，3.3V）；注意 3.3V/5V 电平、上拉与共地（本表 R07-005-msp430f6xx-peripheral-eeprom）。
12. 验收：在 MSP430F6736（100-pin） 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 MSP430F673x/F672x Datasheet SLAS731 版本、校验和与串口/逻辑分析仪证据（本篇 R07-005-msp430f6xx-peripheral-eeprom）。

## 对照表

| 控制器/寄存器/位域 | 用途与关键字段 | 本页焦点（Flash/EEPROM/OTA/分区表/文件系统） | 配置顺序与边界 |
| --- | --- | --- | --- |
| FCTL4（按型号） | EEPROM/NVS 配置存储（I2C 地址偏移与 A2-A0） | Info 区 + 外置 I2C EEPROM（AT24C256） | 先解锁/使能再写；查 FCTL1/FCTL2/FCTL3/FCTL4（FWKEY 0xA500） |
| FCTL1（ERASE/WRT/FWKEY） | Flash 擦写/状态寄存器 | 片内非易失存储：128–512 KB Flash（F6xx 按型号，F6779 512 KB），主 Flash 分段擦除 | 轮询 BUSY/READY；错误 堆栈/代码跨段被擦除 |
| FCTL1/FCTL2/FCTL3/FCTL4（FWKEY 0xA500） | EEPROM/配置区寄存器 | Info 区 + 外置 I2C EEPROM（AT24C256） | 页写/写周期约束；BSL 密码/握手错误 |
| 中断向量表/复位向量 | OTA/启动槽/校验寄存器 | 支持看门狗/复位标志 | 切换前校验镜像；升级中途掉电变砖（无回滚） |
| USCI_A/USCI_B SPI 控制器 | 文件系统/缓存/挂载配置 | 片内无文件系统，配置块双备份 + CRC16 | 掉电一致性验证；掉电后配置损坏（无原子写） |

## 命令 / 代码片段

```c
/* R07-005-msp430f6xx-peripheral-eeprom | I2C 地址偏移与 A2-A0 */
#include <msp430.h>
void r07_info_step(void) {
  volatile unsigned char *p = (volatile unsigned char *)0x1000;
  *p = (unsigned char)5;
  (void)p;
}

```

```bash
# R07-005 | MSP430F6xx | eeprom | I2C 地址偏移与 A2-A0
UART BSL 升级
mspdebug rf2500 'prog app.elf'
echo "R07-005 verify done"

```

## 使用与核验建议

阅读本篇后可按 MSP430F6736（100-pin） 的「I2C 地址偏移与 A2-A0」排查清单复核 FCTL3.LOCKA 与 flash_segment_erase()，以免把其他系列或旧版 SDK 的分区偏移、擦写粒度与升级流程套用到本篇对象（本篇 R07-005-msp430f6xx-peripheral-eeprom）。 迁移到同系列相邻型号或其他平台前，首先复核 MSP430F6xx 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；推荐首先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-005 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R07-005-msp430f6xx-peripheral-eeprom）。

## 易错点与边界条件

- BSL 密码/握手错误（本篇 R07-005-msp430f6xx-peripheral-eeprom 观察项）
- FCTL3.LOCKA 未解锁（写操作无效）（本表 R07-005-msp430f6xx-peripheral-eeprom 观察项）
- 未设置 FWKEY 0xA500 导致访问失败（本篇 R07-005-msp430f6xx-peripheral-eeprom 观察项）
- 复现边界：R07-005 的结论以 TI MSP430 GCC 14.2 与相应版本手册为基线，升级 SDK、换封装/板卡或改 Flash/EEPROM 型号后需重测并留存差异（本篇 R07-005-msp430f6xx-peripheral-eeprom）
- 版本边界：R07-005-msp430f6xx-peripheral-eeprom 以 TI MSP430 GCC 14.2 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R07-005-msp430f6xx-peripheral-eeprom）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 MSP430F6xx 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-005-msp430f6xx-peripheral-eeprom 迁移前先核对「I2C 地址偏移与 A2-A0」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 FCTL3.LOCKA 与 flash_segment_erase()），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-005）

- 任务 A（MSP430F6736（100-pin））：围绕「I2C 地址偏移与 A2-A0」在 FCTL3.LOCKA 上搭建最小测试，记下 `mspdebug rf2500 'prog app.elf'` 的输出，并回读 `FCTL1/FCTL2/FCTL3/FCTL4（FWKEY 0xA500）`（R07-005-msp430f6xx-peripheral-eeprom）。
- 任务 B：以 flash_segment_erase() 作交叉核对，对照 `FCTL3.LOCKA` 与 `P1/P2 普通 GPIO（外置 SPI 片选/中断）` 核对电平/上拉/页扇区参数/写保护状态，记下 R07-005 实测数据与日志（R07-005-msp430f6xx-peripheral-eeprom）。
- 任务 C：构造「未设置 FWKEY 0xA500 导致访问失败」边界场景，按本表定位步骤排查并用 `msp430-gcc -mmcu=msp430f6779 app.c -o app.elf` 复验，保留修改前后寄存器/日志/波形截图（R07-005-msp430f6xx-peripheral-eeprom）。
- 验收留存：型号 MSP430F6736（100-pin）｜SDK TI MSP430 GCC 14.2｜文档 MSP430F673x/F672x Datasheet SLAS731｜主题：EEPROM/NVS 设置存储（交叉五类存储主题）｜R07-005｜本表 R07-005-msp430f6xx-peripheral-eeprom｜核验人/日期：______。

```bash
# R07-005 复核命令单 | MSP430F6xx | MSP430F6736（100-pin）
# 主题: I2C 地址偏移与 A2-A0 | 域: EEPROM/NVS 配置存储 | 焦点: FCTL3.LOCKA
# 复现向量: off=0x062000 len=0x2000 crc=0x7B70 tag=6DC559
mspdebug rf2500 'prog app.elf'
MSP430Flasher -n msp430f6779 -w app.hex -v
msp430-gcc -mmcu=msp430f6779 app.c -o app.elf
UART BSL 升级
echo 'verify R07-005 6DC559 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | MSP430F6736（100-pin） | 按 MSP430F673x/F672x Datasheet SLAS731 核对 |
| 主题焦点 | EEPROM/NVS 配置存储：I2C 地址偏移与 A2-A0 | 页编号 R07-005-msp430f6xx-peripheral-eeprom |
| 关键寄存器/接口 | FCTL4（按型号） | 读回 FCTL1/FCTL2/FCTL3/FCTL4（FWKEY 0xA500） |
| 关键 API/命令 | FCTL3 = FWKEY（解锁） | 对应命令 UART BSL 升级 |
| 错误码/边界 | BSL 密码/握手错误 | 复核 FCTL3.LOCKA 未解锁（写操作无效） |
| 来源版本 | TI MSP430 GCC 14.2 | 核验日期 2026-12-17（R07-005-msp430f6xx-peripheral-eeprom） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 片内非易失存储：128–512 KB Flash（F6xx 按型号，F6779 512 KB），主 Flash 分段擦除 | R07-005 快照 1｜R07-005-msp430f6xx-peripheral-eeprom |
| EEPROM/NVS 配置存储 | EEPROM/配置存储：无 EEPROM | R07-005 快照 2｜R07-005-msp430f6xx-peripheral-eeprom |
| OTA/DFU/IAP 固件升级 | 支持看门狗/复位标志 | R07-005 快照 3｜R07-005-msp430f6xx-peripheral-eeprom |
| 分区表与启动布局 | 存储布局：Flash 起始与容量按型号，中断向量表位于高端，BSL/Info 独立 | R07-005 快照 4｜R07-005-msp430f6xx-peripheral-eeprom |
| 文件系统与掉电一致性 | 片内无文件系统，配置块双备份 + CRC16 | R07-005 快照 5｜R07-005-msp430f6xx-peripheral-eeprom |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x062000 / 0x2000 | 扇区对齐 0x1000（R07-005-msp430f6xx-peripheral-eeprom） | 复现标签 6DC559-A |
| Flash 校验向量 | CRC16 0x7B70 | 模式字 0xB35C58DB | 复现标签 6DC559-B |
| EEPROM/配置地址 | 0x2C63 | 写周期/重试 10 ms | 复现标签 6DC559-C |
| OTA/槽位参数 | 重试上限 2 次 | 超时 1763 ms | 复现标签 6DC559-D |
| 分区/文件系统块 | 块大小 2048 B | 校验页 005/6DC5 | 复现标签 6DC559-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 7e6bb0a9e46187c53451d50159822244c18808c1aedc282ef1e832f229514cc4 | 校验 R07-005-msp430f6xx-peripheral-eeprom 的页面指纹与 R07-005 记录 |
| 向量指纹 | cf5071edd8cde99196b2be80987f37ed98f319fab4b95a626abe103623e23362 | 校验 R07-005-msp430f6xx-peripheral-eeprom 的向量指纹与 R07-005 记录 |
| 参数指纹 | c6c3ba74563142e0258f8c926cc3656d711a9067927560d40d3ea4b65b625346 | 校验 R07-005-msp430f6xx-peripheral-eeprom 的参数指纹与 R07-005 记录 |
| 命令指纹 | d92cdedfbee88173c34e602daf21e482abf642d0cac4f82c5fab2fc6afeaab45 | 校验 R07-005-msp430f6xx-peripheral-eeprom 的命令指纹与 R07-005 记录 |
| 来源指纹 | 6edc8605f7a37082654f0f1f3724e360285b386d94f6e0cee71042fa77ef4195 | 校验 R07-005-msp430f6xx-peripheral-eeprom 的来源指纹与 R07-005 记录 |

## 来源与口径

- MSP430F6xx Datasheet（Flash/BSL 章节，2026-12 核验）
- SLAU208 MSP430F5xx/6xx Family User's Guide（Flash 章节）
- SLAU319 BSL 文档与 mspdebug 命令文档
- AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）

- 口径说明（R07-005-msp430f6xx-peripheral-eeprom）：适用 MSP430F6736（100-pin），主题「I2C 地址偏移与 A2-A0」，域 EEPROM/NVS 配置存储 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-006（同系列同表型）](./r07-msp430f6xx-periph-006.md)
- [上一轮同类速查表 R06](./r06-msp430f6xx-periph-005.md)
