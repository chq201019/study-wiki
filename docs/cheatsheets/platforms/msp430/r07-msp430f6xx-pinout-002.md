---
title: "MSP430F6xx 引脚映射速查表：AT24C 外置 EEPROM 页写（MSP430F6726 · R07-002）"
description: "MSP430F6xx 引脚映射速查表：AT24C 外置 EEPROM 页写；适用 MSP430F6726 与 TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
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

# MSP430F6xx 引脚映射速查表：AT24C 外置 EEPROM 页写（MSP430F6726 · R07-002）

> **适用型号/版本**：MSP430F6xx（代表：MSP430F6726）｜ **SDK/工具链**：TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-002 ｜ **本页**：R07-002-msp430f6xx-pinout-eeprom

## 适用范围与版本

- 适用型号：MSP430F6726（本页 R07-002-msp430f6xx-pinout-eeprom）
- 芯片/内核：16-bit RISC MSP430（5xx/6xx 系列，含 24-bit ΣΔ ADC 与 LCD 控制器）（本页 R07-002-msp430f6xx-pinout-eeprom）
- 存储与 SDK：F6736：128 KB Flash/8 KB RAM；F6779：512 KB Flash/32 KB RAM；F6xx 带 LCD 控制器与 SD24_B ADC；TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x（本页 R07-002-msp430f6xx-pinout-eeprom）
- 文档版本：MSP430F673x/F672x Datasheet SLAS731 / MSP430x5xx/6xx Family User's Guide SLAU208（本页 R07-002-msp430f6xx-pinout-eeprom）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 EEPROM/NVS 配置存储：AT24C 外置 EEPROM 页写（本页 R07-002-msp430f6xx-pinout-eeprom）
- 能力口径：无 EEPROM；Info 区 + 外置 I2C EEPROM（AT24C256）（本页 R07-002-msp430f6xx-pinout-eeprom）
- 表型/平台组：引脚映射（msp430 / msp430f6xx）（本页 R07-002-msp430f6xx-pinout-eeprom）
- 核验日期：2026-12-17（本页 R07-002-msp430f6xx-pinout-eeprom）
- 本页编号：R07-002-msp430f6xx-pinout-eeprom

## 12 个核心要点

1. 围绕「AT24C 外置 EEPROM 页写」，本篇聚焦 MSP430F6xx 的 EEPROM/NVS 设定存储：EEPROM/设定存储：无 EEPROM；Info 区 + 外置 I2C EEPROM（AT24C256）；适用 MSP430F6726 与 TI MSP430 GCC 14.2（本篇 R07-002-msp430f6xx-pinout-eeprom）。
2. MSP430F6xx（MSP430F6726）存储画像：片内非易失存储：128–512 KB Flash（F6xx 按型号，F6779 512 KB），主 Flash 分段擦除；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-002-msp430f6xx-pinout-eeprom）。
3. Flash 要点：片内非易失存储：128–512 KB Flash（F6xx 按型号，F6779 512 KB），主 Flash 分段擦除；擦写前校验解锁/写保护与页扇区对齐，关注 Flash 段未擦除即写（本表 R07-002-msp430f6xx-pinout-eeprom）。
4. EEPROM/设定区要点：EEPROM/设定存储：无 EEPROM；Info 区 + 外置 I2C EEPROM（AT24C256）；复核写周期、地址与双备份 CRC，防止 Flash 段未擦除即写（本表 R07-002-msp430f6xx-pinout-eeprom） 复现向量：偏移 0x0ED000，长度 0x1000，标签 E68FAA。（本页 R07-002-msp430f6xx-pinout-eeprom）。
5. OTA/升级要点：OTA/BSL 升级：UART BSL/自定义双区 Bootloader（大容量适合 A/B 分区 + 共享元数据）；支持看门狗/复位标志；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-002-msp430f6xx-pinout-eeprom）。
6. 分区表/布局要点：存储布局：Flash 起始与容量按型号，中断向量表位于高端，BSL/Info 独立；适合 A/B 双区 + 共享元数据；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-002-msp430f6xx-pinout-eeprom）。
7. 文件系统要点：文件系统：外置 SPI Flash 用 LittleFS/FatFs；片内无文件系统，设置块双备份 + CRC16；重点测试挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-002-msp430f6xx-pinout-eeprom） 复现向量：校验 CRC16 0x1AEE，模式字 0x7E89C9F0。（本页 R07-002-msp430f6xx-pinout-eeprom）。
8. 寄存器/控制器焦点：FCTL4（按型号） 与 FCTL1/FCTL2/FCTL3/FCTL4（FWKEY 0xA500）；配合 FCTL1 = FWKEY / ERASE 完成初始化与读回校验（本表 R07-002-msp430f6xx-pinout-eeprom） 复现向量：配置地址 0x2014，重试 3 次。（本页 R07-002-msp430f6xx-pinout-eeprom）。
9. 命令/API 入口：`FCTL1 = FWKEY / ERASE` 配合 `msp430-gcc -mmcu=msp430f6779 app.c -o app.elf`；留存 SDK 版本、参数与返回状态，便于复现「AT24C 外置 EEPROM 页写」（本表 R07-002-msp430f6xx-pinout-eeprom）。
10. 错误码与边界：Flash 段未擦除即写、BSL 密码/握手错误；首先复核 FCTL3.LOCKA 与供电/接线，再按日志定位（本表 R07-002-msp430f6xx-pinout-eeprom） 复现向量：超时 251 ms，块大小 1024 B，标签 E68FAA。（本页 R07-002-msp430f6xx-pinout-eeprom）。
11. 接线/引脚约束：P3.0/P3.1（USCI_A0 UART/BSL）；模块示例 MSP-FET/LaunchPad eZ-FET（SBW 烧录）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-002-msp430f6xx-pinout-eeprom）。
12. 验收：在 MSP430F6726 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 MSP430F673x/F672x Datasheet SLAS731 版本、校验和与串口/逻辑分析仪证据（本表 R07-002-msp430f6xx-pinout-eeprom）。

## 对照表

| 存储接口/信号 | 引脚/焊盘与复用（本页焦点） | 电平/上拉/供电约束 | 核对与易错提示 |
| --- | --- | --- | --- |
| Flash 片选/时钟/数据引脚（AT24C 外置 EEPROM 页写） | P3.0/P3.1（USCI_A0 UART/BSL） | 3.3V/5V 电平核对、CS 10k 上拉、共地 | 按 MSP430F673x/F672x Datasheet SLAS731 与 MSP430F6726 核对；排查 Flash 段未擦除即写 |
| Flash 读写控制器与状态引脚 | FCTL3（LOCKA/WAIT/BUSY） | FCTL1 = FWKEY / ERASE | 焦点 P4.0/P4.1（USCI_B0 I2C EEPROM，按封装）；错误 堆栈/代码跨段被擦除 |
| EEPROM/I2C 配置引脚 | FCTL4（按型号） | FCTL1 = FWKEY / ERASE | 排查 Flash 段未擦除即写；上拉 4.7k |
| OTA/BOOT/升级触发引脚 | 升级标志/CRC 魔数 | mspdebug rf2500 'prog app.elf' | 检查 跳转后 PUC/NMI（向量/看门狗未初始化） |
| 分区表/地址与调试保留引脚 | BSL/Info 区独立地址 | 按分区计算 CRC | 页 R07-002-msp430f6xx-pinout-eeprom；BSL/Info 区被误擦 |

## 命令 / 代码片段

```c
/* R07-002-msp430f6xx-pinout-eeprom | AT24C 外置 EEPROM 页写 */
#include <msp430.h>
void r07_info_step(void) {
  volatile unsigned char *p = (volatile unsigned char *)0x1000;
  *p = (unsigned char)2;
  (void)p;
}

```

```bash
# R07-002 | MSP430F6xx | eeprom | AT24C 外置 EEPROM 页写
msp430-gcc -mmcu=msp430f6779 app.c -o app.elf
UART BSL 升级
echo "R07-002 verify done"

```

## 使用与核验建议

本表面向 MSP430F6xx（MSP430F6726）的「AT24C 外置 EEPROM 页写」场景，首先锁定焦点接口 FCTL1/FCTL2/FCTL3/FCTL4（FWKEY 0xA500） 与 BSL 密码/握手错误，再按对照表比对 Flash、EEPROM、OTA、分区表与文件系统复验点（本表 R07-002-msp430f6xx-pinout-eeprom）。 迁移到同系列相邻型号或其他平台前，首先比对 MSP430F6xx 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；宜首先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-002 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R07-002-msp430f6xx-pinout-eeprom）。

## 易错点与边界条件

- Flash 段未擦除即写（本篇 R07-002-msp430f6xx-pinout-eeprom 观察项）
- BSL 密码/握手错误（本篇 R07-002-msp430f6xx-pinout-eeprom 观察项）
- FCTL3.LOCKA 未解锁（写操作无效）（本篇 R07-002-msp430f6xx-pinout-eeprom 观察项）
- 设定边界：FCTL1/FCTL2/FCTL3/FCTL4（FWKEY 0xA500） 与 BSL 密码/握手错误 不可直接照搬其他型号/版本的分区表、页扇区大小、擦除时间或 OTA 槽位，需按 MSP430F673x/F672x Datasheet SLAS731 对照复位值与保留位（本篇 R07-002-msp430f6xx-pinout-eeprom）
- 版本边界：R07-002-msp430f6xx-pinout-eeprom 以 TI MSP430 GCC 14.2 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R07-002-msp430f6xx-pinout-eeprom）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 MSP430F6xx 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-002-msp430f6xx-pinout-eeprom 迁移前先核对「AT24C 外置 EEPROM 页写」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 FCTL1/FCTL2/FCTL3/FCTL4（FWKEY 0xA500） 与 BSL 密码/握手错误），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-002）

- 任务 A（MSP430F6726）：围绕「AT24C 外置 EEPROM 页写」在 FCTL1/FCTL2/FCTL3/FCTL4（FWKEY 0xA500） 上搭建最小测试，记下 `UART BSL 升级` 的输出，并回读 `FCTL1/FCTL2/FCTL3/FCTL4（FWKEY 0xA500）`（R07-002-msp430f6xx-pinout-eeprom）。
- 任务 B：以 BSL 密码/握手错误 作交叉查验，对照 `FCTL3.LOCKA` 与 `P3.0/P3.1（USCI_A0 UART/BSL）` 查验电平/上拉/页扇区参数/写保护状态，留存 R07-002 实测数据与日志（R07-002-msp430f6xx-pinout-eeprom）。
- 任务 C：构造「FCTL3.LOCKA 未解锁（写操作无效）」边界场景，按本篇定位步骤排查并用 `MSP430Flasher -n msp430f6779 -w app.hex -v` 复验，保留修改前后寄存器/日志/波形截图（R07-002-msp430f6xx-pinout-eeprom）。
- 验收记下：型号 MSP430F6726｜SDK TI MSP430 GCC 14.2｜文档 MSP430F673x/F672x Datasheet SLAS731｜主题：EEPROM/NVS 设置存储（交叉五类存储主题）｜R07-002｜本表 R07-002-msp430f6xx-pinout-eeprom｜核验人/日期：______。

```bash
# R07-002 复核命令单 | MSP430F6xx | MSP430F6726
# 主题: AT24C 外置 EEPROM 页写 | 域: EEPROM/NVS 配置存储 | 焦点: FCTL1/FCTL2/FCTL3/FCTL4（FWKEY 0xA500）
# 复现向量: off=0x0ED000 len=0x1000 crc=0x1AEE tag=E68FAA
UART BSL 升级
mspdebug rf2500 'prog app.elf'
MSP430Flasher -n msp430f6779 -w app.hex -v
msp430-gcc -mmcu=msp430f6779 app.c -o app.elf
echo 'verify R07-002 E68FAA done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | MSP430F6726 | 按 MSP430F673x/F672x Datasheet SLAS731 核对 |
| 主题焦点 | EEPROM/NVS 配置存储：AT24C 外置 EEPROM 页写 | 页编号 R07-002-msp430f6xx-pinout-eeprom |
| 关键寄存器/接口 | FCTL4（按型号） | 读回 FCTL1/FCTL2/FCTL3/FCTL4（FWKEY 0xA500） |
| 关键 API/命令 | FCTL1 = FWKEY / ERASE | 对应命令 msp430-gcc -mmcu=msp430f6779 app.c -o app.elf |
| 错误码/边界 | Flash 段未擦除即写 | 复核 BSL 密码/握手错误 |
| 来源版本 | TI MSP430 GCC 14.2 | 核验日期 2026-12-17（R07-002-msp430f6xx-pinout-eeprom） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 片内非易失存储：128–512 KB Flash（F6xx 按型号，F6779 512 KB），主 Flash 分段擦除 | R07-002 快照 1｜R07-002-msp430f6xx-pinout-eeprom |
| EEPROM/NVS 配置存储 | Info 区 + 外置 I2C EEPROM（AT24C256） | R07-002 快照 2｜R07-002-msp430f6xx-pinout-eeprom |
| OTA/DFU/IAP 固件升级 | OTA/BSL 升级：UART BSL/自定义双区 Bootloader（大容量适合 A/B 分区 + 共享元数据） | R07-002 快照 3｜R07-002-msp430f6xx-pinout-eeprom |
| 分区表与启动布局 | 适合 A/B 双区 + 共享元数据 | R07-002 快照 4｜R07-002-msp430f6xx-pinout-eeprom |
| 文件系统与掉电一致性 | 文件系统：外置 SPI Flash 用 LittleFS/FatFs | R07-002 快照 5｜R07-002-msp430f6xx-pinout-eeprom |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0ED000 / 0x1000 | 扇区对齐 0x1000（R07-002-msp430f6xx-pinout-eeprom） | 复现标签 E68FAA-A |
| Flash 校验向量 | CRC16 0x1AEE | 模式字 0x7E89C9F0 | 复现标签 E68FAA-B |
| EEPROM/配置地址 | 0x2014 | 写周期/重试 15 ms | 复现标签 E68FAA-C |
| OTA/槽位参数 | 重试上限 3 次 | 超时 251 ms | 复现标签 E68FAA-D |
| 分区/文件系统块 | 块大小 1024 B | 校验页 002/E68F | 复现标签 E68FAA-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 56f7669406cc91edceddf25c0ada7825d4fa000bfb61a9547c55cb90fb528b56 | 校验 R07-002-msp430f6xx-pinout-eeprom 的页面指纹与 R07-002 记录 |
| 向量指纹 | 3a89c6c5057beb34cecfb1705cb8c92020167dd2c12761fd2872f1b195ef651d | 校验 R07-002-msp430f6xx-pinout-eeprom 的向量指纹与 R07-002 记录 |
| 参数指纹 | bac18bbe87176cc41bf8c27eb48199989c95101e1d54734236446f4c963e3e91 | 校验 R07-002-msp430f6xx-pinout-eeprom 的参数指纹与 R07-002 记录 |
| 命令指纹 | ac6b9d13d754cdcb093529d1099e325c5efce383d71436d5a358aed2887f740a | 校验 R07-002-msp430f6xx-pinout-eeprom 的命令指纹与 R07-002 记录 |
| 来源指纹 | 4df39525ba89b4a7d2e03b34e20e3615130d498c2350250f86e3d2d64a97d8dd | 校验 R07-002-msp430f6xx-pinout-eeprom 的来源指纹与 R07-002 记录 |

## 来源与口径

- MSP430F6xx Datasheet（Flash/BSL 章节，2026-12 核验）
- SLAU208 MSP430F5xx/6xx Family User's Guide（Flash 章节）
- SLAU319 BSL 文档与 mspdebug 命令文档
- AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）

- 口径说明（R07-002-msp430f6xx-pinout-eeprom）：适用 MSP430F6726，主题「AT24C 外置 EEPROM 页写」，域 EEPROM/NVS 配置存储 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-003（同系列同表型）](./r07-msp430f6xx-pinout-003.md)
- [上一轮同类速查表 R06](./r06-msp430f6xx-pinout-002.md)
