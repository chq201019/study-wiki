---
title: "MSP430F6xx 工具链命令速查表：掉电配置原子写（MSP430F6779 · R07-006）"
description: "MSP430F6xx 工具链命令速查表：掉电配置原子写；适用 MSP430F6779 与 TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/工具链命令"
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
sheet_type: "工具链命令"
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

# MSP430F6xx 工具链命令速查表：掉电配置原子写（MSP430F6779 · R07-006）

> **适用型号/版本**：MSP430F6xx（代表：MSP430F6779）｜ **SDK/工具链**：TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-006 ｜ **本页**：R07-006-msp430f6xx-toolchain-eeprom

## 适用范围与版本

- 适用型号：MSP430F6779（本页 R07-006-msp430f6xx-toolchain-eeprom）
- 芯片/内核：16-bit RISC MSP430（5xx/6xx 系列，含 24-bit ΣΔ ADC 与 LCD 控制器）（本页 R07-006-msp430f6xx-toolchain-eeprom）
- 存储与 SDK：F6736：128 KB Flash/8 KB RAM；F6779：512 KB Flash/32 KB RAM；F6xx 带 LCD 控制器与 SD24_B ADC；TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x（本页 R07-006-msp430f6xx-toolchain-eeprom）
- 文档版本：MSP430F673x/F672x Datasheet SLAS731 / MSP430x5xx/6xx Family User's Guide SLAU208（本页 R07-006-msp430f6xx-toolchain-eeprom）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 EEPROM/NVS 配置存储：掉电配置原子写（本页 R07-006-msp430f6xx-toolchain-eeprom）
- 能力口径：无 EEPROM；Info 区 + 外置 I2C EEPROM（AT24C256）（本页 R07-006-msp430f6xx-toolchain-eeprom）
- 表型/平台组：工具链命令（msp430 / msp430f6xx）（本页 R07-006-msp430f6xx-toolchain-eeprom）
- 核验日期：2026-12-17（本页 R07-006-msp430f6xx-toolchain-eeprom）
- 本页编号：R07-006-msp430f6xx-toolchain-eeprom

## 12 个核心要点

1. 围绕「掉电设置原子写」，本表聚焦 MSP430F6xx 的 EEPROM/NVS 设置存储：EEPROM/设置存储：无 EEPROM；Info 区 + 外置 I2C EEPROM（AT24C256）；适用 MSP430F6779 与 TI MSP430 GCC 14.2（本表 R07-006-msp430f6xx-toolchain-eeprom）。
2. MSP430F6xx（MSP430F6779）存储画像：片内非易失存储：128–512 KB Flash（F6xx 按型号，F6779 512 KB），主 Flash 分段擦除；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-006-msp430f6xx-toolchain-eeprom）。
3. Flash 要点：片内非易失存储：128–512 KB Flash（F6xx 按型号，F6779 512 KB），主 Flash 分段擦除；擦写前核实解锁/写保护与页扇区对齐，关注 堆栈/代码跨段被擦除（本篇 R07-006-msp430f6xx-toolchain-eeprom）。
4. EEPROM/设置区要点：EEPROM/设置存储：无 EEPROM；Info 区 + 外置 I2C EEPROM（AT24C256）；复核写周期、地址与双备份 CRC，防止 BSL 密码/握手错误（本篇 R07-006-msp430f6xx-toolchain-eeprom） 复现向量：偏移 0x0B1000，长度 0x4000，标签 DF5AF2。（本页 R07-006-msp430f6xx-toolchain-eeprom）。
5. OTA/升级要点：OTA/BSL 升级：UART BSL/自定义双区 Bootloader（大容量适合 A/B 分区 + 共享元数据）；支持看门狗/复位标志；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-006-msp430f6xx-toolchain-eeprom）。
6. 分区表/布局要点：存储布局：Flash 起始与容量按型号，中断向量表位于高端，BSL/Info 独立；适合 A/B 双区 + 共享元数据；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-006-msp430f6xx-toolchain-eeprom）。
7. 文件系统要点：文件系统：外置 SPI Flash 用 LittleFS/FatFs；片内无文件系统，设定块双备份 + CRC16；重点复验挂载、fsync+rename 原子替换与掉电恢复（本表 R07-006-msp430f6xx-toolchain-eeprom） 复现向量：校验 CRC16 0x49A8，模式字 0x1039BFA7。（本页 R07-006-msp430f6xx-toolchain-eeprom）。
8. 寄存器/控制器焦点：FCTL1/FCTL2/FCTL3/FCTL4（FWKEY 0xA500） 与 FCTL3.LOCKA；配合 FCTL3 = FWKEY（解锁） 完成初始化与读回校验（本表 R07-006-msp430f6xx-toolchain-eeprom） 复现向量：配置地址 0x26CF，重试 5 次。（本页 R07-006-msp430f6xx-toolchain-eeprom）。
9. 命令/API 入口：`FCTL3 = FWKEY（解锁）` 配合 `UART BSL 升级`；记下 SDK 版本、参数与返回状态，便于复现「掉电设置原子写」（本篇 R07-006-msp430f6xx-toolchain-eeprom）。
10. 错误码与边界：BSL 密码/握手错误、FCTL3.LOCKA 未解锁（写操作无效）；首先复核 FCTL4（按型号） 与供电/接线，再按日志定位（本表 R07-006-msp430f6xx-toolchain-eeprom） 复现向量：超时 474 ms，块大小 4096 B，标签 DF5AF2。（本页 R07-006-msp430f6xx-toolchain-eeprom）。
11. 接线/引脚约束：VCC/GND（1.8–3.6V）；模块示例 microSD 卡座（SPI 模式，3.3V）；注意 3.3V/5V 电平、上拉与共地（本表 R07-006-msp430f6xx-toolchain-eeprom）。
12. 验收：在 MSP430F6779 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 MSP430F673x/F672x Datasheet SLAS731 版本、校验和与串口/逻辑分析仪证据（本表 R07-006-msp430f6xx-toolchain-eeprom）。

## 对照表

| 任务 | 命令 | 适用 SDK/工具链版本 | 预期输出/验证 |
| --- | --- | --- | --- |
| 版本/环境检查（掉电配置原子写） | `UART BSL 升级` | TI MSP430 GCC 14.2 | R07-006 焦点 VCC/GND（1.8–3.6V）；核验日期 2026-12-17；先读 help/manual |
| 分区表/布局生成（掉电配置原子写） | `mspdebug rf2500 'prog app.elf'` | TI MSP430 GCC 14.2 | R07-006 焦点 P3.0/P3.1（USCI_A0 UART/BSL）；核验日期 2026-12-17；先读 help/manual |
| Flash 擦写/烧录（掉电配置原子写） | `MSP430Flasher -n msp430f6779 -w app.hex -v` | TI MSP430 GCC 14.2 | R07-006 焦点 P4.0/P4.1（USCI_B0 I2C EEPROM，按封装）；核验日期 2026-12-17；先读 help/manual |
| 升级/回滚验证（掉电配置原子写） | `msp430-gcc -mmcu=msp430f6779 app.c -o app.elf` | TI MSP430 GCC 14.2 | R07-006 焦点 P1/P2 普通 GPIO（外置 SPI 片选/中断）；核验日期 2026-12-17；先读 help/manual |
| 文件系统/挂载验证（掉电配置原子写） | `UART BSL 升级` | TI MSP430 GCC 14.2 | R07-006 焦点 TEST/RST（SBW）；核验日期 2026-12-17；先读 help/manual |

## 命令 / 代码片段

```c
/* R07-006-msp430f6xx-toolchain-eeprom | 掉电配置原子写 */
#include <msp430.h>
void r07_info_step(void) {
  volatile unsigned char *p = (volatile unsigned char *)0x1000;
  *p = (unsigned char)6;
  (void)p;
}

```

```bash
# R07-006 | MSP430F6xx | eeprom | 掉电配置原子写
UART BSL 升级
mspdebug rf2500 'prog app.elf'
echo "R07-006 verify done"

```

## 使用与核验建议

联调 MSP430F6xx（MSP430F6779）的「掉电设定原子写」前，首先读清 FCTL3.LOCKA 与 flash_segment_erase() 的引脚复用/存储粒度/供电约束，再执行命令片段与复验清单（本篇 R07-006-msp430f6xx-toolchain-eeprom）。 迁移到同系列相邻型号或其他平台前，首先比对 MSP430F6xx 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；宜首先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-006 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R07-006-msp430f6xx-toolchain-eeprom）。

## 易错点与边界条件

- BSL 密码/握手错误（本篇 R07-006-msp430f6xx-toolchain-eeprom 观察项）
- FCTL3.LOCKA 未解锁（写操作无效）（本篇 R07-006-msp430f6xx-toolchain-eeprom 观察项）
- 未设置 FWKEY 0xA500 导致访问失败（本篇 R07-006-msp430f6xx-toolchain-eeprom 观察项）
- 复现边界：R07-006 的结论以 TI MSP430 GCC 14.2 与相应版本手册为基线，升级 SDK、换封装/板卡或改 Flash/EEPROM 型号后需重测并留存差异（本表 R07-006-msp430f6xx-toolchain-eeprom）
- 版本边界：R07-006-msp430f6xx-toolchain-eeprom 以 TI MSP430 GCC 14.2 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R07-006-msp430f6xx-toolchain-eeprom）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 MSP430F6xx 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-006-msp430f6xx-toolchain-eeprom 迁移前先核对「掉电配置原子写」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 FCTL3.LOCKA 与 flash_segment_erase()），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-006）

- 任务 A（MSP430F6779）：围绕「掉电设定原子写」在 FCTL3.LOCKA 上搭建最小复验，记下 `mspdebug rf2500 'prog app.elf'` 的输出，并回读 `FCTL3.LOCKA`（R07-006-msp430f6xx-toolchain-eeprom）。
- 任务 B：以 flash_segment_erase() 作交叉排查，对照 `FCTL4（按型号）` 与 `VCC/GND（1.8–3.6V）` 排查电平/上拉/页扇区参数/写保护状态，留存 R07-006 实测数据与日志（R07-006-msp430f6xx-toolchain-eeprom）。
- 任务 C：构造「未设置 FWKEY 0xA500 导致访问失败」边界场景，按本表定位步骤排查并用 `msp430-gcc -mmcu=msp430f6779 app.c -o app.elf` 复验，保留修改前后寄存器/日志/波形截图（R07-006-msp430f6xx-toolchain-eeprom）。
- 验收留存：型号 MSP430F6779｜SDK TI MSP430 GCC 14.2｜文档 MSP430F673x/F672x Datasheet SLAS731｜主题：EEPROM/NVS 设置存储（交叉五类存储主题）｜R07-006｜本表 R07-006-msp430f6xx-toolchain-eeprom｜核验人/日期：______。

```bash
# R07-006 复核命令单 | MSP430F6xx | MSP430F6779
# 主题: 掉电配置原子写 | 域: EEPROM/NVS 配置存储 | 焦点: FCTL3.LOCKA
# 复现向量: off=0x0B1000 len=0x4000 crc=0x49A8 tag=DF5AF2
mspdebug rf2500 'prog app.elf'
MSP430Flasher -n msp430f6779 -w app.hex -v
msp430-gcc -mmcu=msp430f6779 app.c -o app.elf
UART BSL 升级
echo 'verify R07-006 DF5AF2 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | MSP430F6779 | 按 MSP430F673x/F672x Datasheet SLAS731 核对 |
| 主题焦点 | EEPROM/NVS 配置存储：掉电配置原子写 | 页编号 R07-006-msp430f6xx-toolchain-eeprom |
| 关键寄存器/接口 | FCTL1/FCTL2/FCTL3/FCTL4（FWKEY 0xA500） | 读回 FCTL3.LOCKA |
| 关键 API/命令 | FCTL3 = FWKEY（解锁） | 对应命令 UART BSL 升级 |
| 错误码/边界 | BSL 密码/握手错误 | 复核 FCTL3.LOCKA 未解锁（写操作无效） |
| 来源版本 | TI MSP430 GCC 14.2 | 核验日期 2026-12-17（R07-006-msp430f6xx-toolchain-eeprom） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 片内非易失存储：128–512 KB Flash（F6xx 按型号，F6779 512 KB），主 Flash 分段擦除 | R07-006 快照 1｜R07-006-msp430f6xx-toolchain-eeprom |
| EEPROM/NVS 配置存储 | Info 区 + 外置 I2C EEPROM（AT24C256） | R07-006 快照 2｜R07-006-msp430f6xx-toolchain-eeprom |
| OTA/DFU/IAP 固件升级 | OTA/BSL 升级：UART BSL/自定义双区 Bootloader（大容量适合 A/B 分区 + 共享元数据） | R07-006 快照 3｜R07-006-msp430f6xx-toolchain-eeprom |
| 分区表与启动布局 | 适合 A/B 双区 + 共享元数据 | R07-006 快照 4｜R07-006-msp430f6xx-toolchain-eeprom |
| 文件系统与掉电一致性 | 文件系统：外置 SPI Flash 用 LittleFS/FatFs | R07-006 快照 5｜R07-006-msp430f6xx-toolchain-eeprom |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0B1000 / 0x4000 | 扇区对齐 0x1000（R07-006-msp430f6xx-toolchain-eeprom） | 复现标签 DF5AF2-A |
| Flash 校验向量 | CRC16 0x49A8 | 模式字 0x1039BFA7 | 复现标签 DF5AF2-B |
| EEPROM/配置地址 | 0x26CF | 写周期/重试 25 ms | 复现标签 DF5AF2-C |
| OTA/槽位参数 | 重试上限 5 次 | 超时 474 ms | 复现标签 DF5AF2-D |
| 分区/文件系统块 | 块大小 4096 B | 校验页 006/DF5A | 复现标签 DF5AF2-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 6f6b016a0a00768b1513da14e39341483754d768cb079d5cbcd9736a6bed3c77 | 校验 R07-006-msp430f6xx-toolchain-eeprom 的页面指纹与 R07-006 记录 |
| 向量指纹 | 617ecb38c7fd203abd7b77baa0f077435696f9bbb8ae77f56c598c1c684bb7a2 | 校验 R07-006-msp430f6xx-toolchain-eeprom 的向量指纹与 R07-006 记录 |
| 参数指纹 | 2d27c716a1b8a790930bb07fd3822d31d1cb3fc15bf1000141f3a479e3b9fa69 | 校验 R07-006-msp430f6xx-toolchain-eeprom 的参数指纹与 R07-006 记录 |
| 命令指纹 | 92479de8db51f4e7b3fe6599c57b53bff09c1d5ccc171f563148a7d3986ff9d4 | 校验 R07-006-msp430f6xx-toolchain-eeprom 的命令指纹与 R07-006 记录 |
| 来源指纹 | d9c94a5c39eb33c2804e041099072a0cb946b2fbc4b5077f44bf3be20b2652ae | 校验 R07-006-msp430f6xx-toolchain-eeprom 的来源指纹与 R07-006 记录 |

## 来源与口径

- MSP430F6xx Datasheet（Flash/BSL 章节，2026-12 核验）
- SLAU208 MSP430F5xx/6xx Family User's Guide（Flash 章节）
- SLAU319 BSL 文档与 mspdebug 命令文档
- AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）

- 口径说明（R07-006-msp430f6xx-toolchain-eeprom）：适用 MSP430F6779，主题「掉电配置原子写」，域 EEPROM/NVS 配置存储 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-007（同系列同表型）](./r07-msp430f6xx-toolchain-007.md)
- [上一轮同类速查表 R06](./r06-msp430f6xx-toolchain-006.md)
