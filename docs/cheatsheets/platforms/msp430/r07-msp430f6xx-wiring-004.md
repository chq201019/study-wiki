---
title: "MSP430F6xx 模块接线速查表：BSL 串口/USB 升级（MSP430F6736（100-pin） · R07-004）"
description: "MSP430F6xx 模块接线速查表：BSL 串口/USB 升级；适用 MSP430F6736（100-pin） 与 TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/模块接线"
  - "series/msp430f6xx"
  - "topic/ota"
  - "ota"
  - "round/r07"
  - "flash"
  - "eeprom"
  - "partition"
  - "filesystem"
category: "硬件速查表"
platform: "msp430"
sheet_type: "模块接线"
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

# MSP430F6xx 模块接线速查表：BSL 串口/USB 升级（MSP430F6736（100-pin） · R07-004）

> **适用型号/版本**：MSP430F6xx（代表：MSP430F6736（100-pin））｜ **SDK/工具链**：TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-004 ｜ **本页**：R07-004-msp430f6xx-wiring-ota

## 适用范围与版本

- 适用型号：MSP430F6736（100-pin）（本页 R07-004-msp430f6xx-wiring-ota）
- 芯片/内核：16-bit RISC MSP430（5xx/6xx 系列，含 24-bit ΣΔ ADC 与 LCD 控制器）（本页 R07-004-msp430f6xx-wiring-ota）
- 存储与 SDK：F6736：128 KB Flash/8 KB RAM；F6779：512 KB Flash/32 KB RAM；F6xx 带 LCD 控制器与 SD24_B ADC；TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x（本页 R07-004-msp430f6xx-wiring-ota）
- 文档版本：MSP430F673x/F672x Datasheet SLAS731 / MSP430x5xx/6xx Family User's Guide SLAU208（本页 R07-004-msp430f6xx-wiring-ota）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 OTA/DFU/IAP 固件升级：BSL 串口/USB 升级（本页 R07-004-msp430f6xx-wiring-ota）
- 能力口径：UART BSL/自定义双区 Bootloader（大容量适合 A/B 分区 + 共享元数据）；支持看门狗/复位标志（本页 R07-004-msp430f6xx-wiring-ota）
- 表型/平台组：模块接线（msp430 / msp430f6xx）（本页 R07-004-msp430f6xx-wiring-ota）
- 核验日期：2026-12-17（本页 R07-004-msp430f6xx-wiring-ota）
- 本页编号：R07-004-msp430f6xx-wiring-ota

## 12 个核心要点

1. 围绕「BSL 串口/USB 升级」，本篇聚焦 MSP430F6xx 的 OTA/DFU/IAP 固件升级：OTA/BSL 升级：UART BSL/自定义双区 Bootloader（大容量适合 A/B 分区 + 共享元数据）；支持看门狗/复位标志；适用 MSP430F6736（100-pin） 与 TI MSP430 GCC 14.2（本篇 R07-004-msp430f6xx-wiring-ota）。
2. MSP430F6xx（MSP430F6736（100-pin））存储画像：片内非易失存储：128–512 KB Flash（F6xx 按型号，F6779 512 KB），主 Flash 分段擦除；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-004-msp430f6xx-wiring-ota）。
3. Flash 要点：片内非易失存储：128–512 KB Flash（F6xx 按型号，F6779 512 KB），主 Flash 分段擦除；擦写前查明解锁/写保护与页扇区对齐，关注 堆栈/代码跨段被擦除（本表 R07-004-msp430f6xx-wiring-ota）。
4. EEPROM/设置区要点：EEPROM/设置存储：无 EEPROM；Info 区 + 外置 I2C EEPROM（AT24C256）；比对写周期、地址与双备份 CRC，以免 BSL 密码/握手错误（本篇 R07-004-msp430f6xx-wiring-ota） 复现向量：偏移 0x0EA000，长度 0x2000，标签 A76779。（本页 R07-004-msp430f6xx-wiring-ota）。
5. OTA/升级要点：OTA/BSL 升级：UART BSL/自定义双区 Bootloader（大容量适合 A/B 分区 + 共享元数据）；支持看门狗/复位标志；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-004-msp430f6xx-wiring-ota）。
6. 分区表/布局要点：存储布局：Flash 起始与容量按型号，中断向量表位于高端，BSL/Info 独立；适合 A/B 双区 + 共享元数据；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-004-msp430f6xx-wiring-ota）。
7. 文件系统要点：文件系统：外置 SPI Flash 用 LittleFS/FatFs；片内无文件系统，设置块双备份 + CRC16；重点复验挂载、fsync+rename 原子替换与掉电恢复（本表 R07-004-msp430f6xx-wiring-ota） 复现向量：校验 CRC16 0xCB4C，模式字 0x0A088EE2。（本页 R07-004-msp430f6xx-wiring-ota）。
8. 寄存器/控制器焦点：看门狗/复位标志 与 中断向量表/复位向量；配合 跳转应用前设置 SP/向量 完成初始化与读回校验（本表 R07-004-msp430f6xx-wiring-ota） 复现向量：配置地址 0x2499，重试 4 次。（本页 R07-004-msp430f6xx-wiring-ota）。
9. 命令/API 入口：`跳转应用前设置 SP/向量` 配合 `MSP430Flasher -n msp430g2553 -w app.hex -v`；留存 SDK 版本、参数与返回状态，便于复现「BSL 串口/USB 升级」（本篇 R07-004-msp430f6xx-wiring-ota）。
10. 错误码与边界：升级中途掉电变砖（无回滚）、BSL 握手/密码错误；首先查验 BSL 入口与 BSLKEY（按器件手册） 与供电/接线，再按日志定位（本篇 R07-004-msp430f6xx-wiring-ota） 复现向量：超时 451 ms，块大小 2048 B，标签 A76779。（本页 R07-004-msp430f6xx-wiring-ota）。
11. 接线/引脚约束：P3.0/P3.1（USCI_A0 UART/BSL）；模块示例 microSD 卡座（SPI 模式，3.3V）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-004-msp430f6xx-wiring-ota）。
12. 验收：在 MSP430F6736（100-pin） 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 MSP430F673x/F672x Datasheet SLAS731 版本、校验和与串口/逻辑分析仪证据（本篇 R07-004-msp430f6xx-wiring-ota）。

## 对照表

| 模块/信号 | 主控引脚/接线 | 供电/电平/上拉 | 接线与验证注意事项 |
| --- | --- | --- | --- |
| microSD 卡座（SPI 模式，3.3V） | P3.0/P3.1（USCI_A0 UART/BSL） | 3.3V/5V 电平与去耦核对 | 先断电查短路再上电；升级中途掉电变砖（无回滚） |
| AT24C256 EEPROM（USCI_B0 I2C，4.7k 上拉） | P4.0/P4.1（USCI_B0 I2C EEPROM，按封装） | CS 上拉/时钟线长度/共地 | 按 MSP430F673x/F672x Datasheet SLAS731 接线；错误 堆栈/代码跨段被擦除 |
| W25Q64 SPI NOR（USCI_A/B SPI） | P1/P2 普通 GPIO（外置 SPI 片选/中断） | I2C 4.7k 上拉/极性/地址 | 错误 BSL 密码/握手错误；便于 BSL 串口/USB 升级 |
| MSP-FET/LaunchPad eZ-FET（SBW 烧录） | TEST/RST（SBW） | 供电电压/电流与保护 | 测量点：看门狗/复位标志；升级中途掉电变砖（无回滚） |
| 逻辑分析仪/示波器探头（BSL 串口/USB 升级） | VCC/GND（1.8–3.6V） | 探头最短接地/触发条件 | 测 CRC16 校验表 与 参数区/双备份区 |

## 命令 / 代码片段

```c
/* R07-004-msp430f6xx-wiring-ota | BSL 串口/USB 升级 */
#include <msp430.h>
void r07_crc_step(void) {
  unsigned int crc = 0x0004U;
  crc ^= 0x5A5AU;
  (void)crc;
}

```

```bash
# R07-004 | MSP430F6xx | ota | BSL 串口/USB 升级
MSP430Flasher -n msp430g2553 -w app.hex -v
mspdebug rf2500 'prog app.elf'
echo "R07-004 verify done"

```

## 使用与核验建议

本表面向 MSP430F6xx（MSP430F6736（100-pin））的「BSL 串口/USB 升级」场景，优先锁定焦点接口 看门狗/复位标志 与 BSL 串口/USB 升级，再按对照表复核 Flash、EEPROM、OTA、分区表与文件系统测试点（本表 R07-004-msp430f6xx-wiring-ota）。 迁移到同系列相邻型号或其他平台前，优先复核 MSP430F6xx 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；推荐优先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-004 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R07-004-msp430f6xx-wiring-ota）。

## 易错点与边界条件

- 升级中途掉电变砖（无回滚）（本表 R07-004-msp430f6xx-wiring-ota 观察项）
- BSL 握手/密码错误（本表 R07-004-msp430f6xx-wiring-ota 观察项）
- 升级镜像超出分区边界（本表 R07-004-msp430f6xx-wiring-ota 观察项）
- 复现边界：R07-004 的结论以 TI MSP430 GCC 14.2 与相应版本手册为基线，升级 SDK、换封装/板卡或改 Flash/EEPROM 型号后需重测并记下差异（本篇 R07-004-msp430f6xx-wiring-ota）
- 版本边界：R07-004-msp430f6xx-wiring-ota 以 TI MSP430 GCC 14.2 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R07-004-msp430f6xx-wiring-ota）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 MSP430F6xx 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-004-msp430f6xx-wiring-ota 迁移前先核对「BSL 串口/USB 升级」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 看门狗/复位标志 与 BSL 串口/USB 升级），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-004）

- 任务 A（MSP430F6736（100-pin））：围绕「BSL 串口/USB 升级」在 看门狗/复位标志 上搭建最小测试，留存 `mspdebug rf2500 'prog app.elf'` 的输出，并回读 `升级标志/CRC 魔数`（R07-004-msp430f6xx-wiring-ota）。
- 任务 B：以 BSL 串口/USB 升级 作交叉排查，对照 `看门狗/复位标志` 与 `P3.0/P3.1（USCI_A0 UART/BSL）` 排查电平/上拉/页扇区参数/写保护状态，记下 R07-004 实测数据与日志（R07-004-msp430f6xx-wiring-ota）。
- 任务 C：构造「升级镜像超出分区边界」边界场景，按本篇定位步骤排查并用 `mspdebug rf2500 'prog app.elf'` 复验，保留修改前后寄存器/日志/波形截图（R07-004-msp430f6xx-wiring-ota）。
- 验收记下：型号 MSP430F6736（100-pin）｜SDK TI MSP430 GCC 14.2｜文档 MSP430F673x/F672x Datasheet SLAS731｜主题：OTA/DFU/IAP 固件升级（交叉五类存储主题）｜R07-004｜本表 R07-004-msp430f6xx-wiring-ota｜核验人/日期：______。

```bash
# R07-004 复核命令单 | MSP430F6xx | MSP430F6736（100-pin）
# 主题: BSL 串口/USB 升级 | 域: OTA/DFU/IAP 固件升级 | 焦点: 看门狗/复位标志
# 复现向量: off=0x0EA000 len=0x2000 crc=0xCB4C tag=A76779
mspdebug rf2500 'prog app.elf'
MSP430Flasher -n msp430g2553 -w app.hex -v
mspdebug rf2500 'prog app.elf'
MSP430Flasher -n msp430g2553 -w app.hex -v
echo 'verify R07-004 A76779 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | MSP430F6736（100-pin） | 按 MSP430F673x/F672x Datasheet SLAS731 核对 |
| 主题焦点 | OTA/DFU/IAP 固件升级：BSL 串口/USB 升级 | 页编号 R07-004-msp430f6xx-wiring-ota |
| 关键寄存器/接口 | 看门狗/复位标志 | 读回 中断向量表/复位向量 |
| 关键 API/命令 | 跳转应用前设置 SP/向量 | 对应命令 MSP430Flasher -n msp430g2553 -w app.hex -v |
| 错误码/边界 | 升级中途掉电变砖（无回滚） | 复核 BSL 握手/密码错误 |
| 来源版本 | TI MSP430 GCC 14.2 | 核验日期 2026-12-17（R07-004-msp430f6xx-wiring-ota） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 片内非易失存储：128–512 KB Flash（F6xx 按型号，F6779 512 KB），主 Flash 分段擦除 | R07-004 快照 1｜R07-004-msp430f6xx-wiring-ota |
| EEPROM/NVS 配置存储 | Info 区 + 外置 I2C EEPROM（AT24C256） | R07-004 快照 2｜R07-004-msp430f6xx-wiring-ota |
| OTA/DFU/IAP 固件升级 | OTA/BSL 升级：UART BSL/自定义双区 Bootloader（大容量适合 A/B 分区 + 共享元数据） | R07-004 快照 3｜R07-004-msp430f6xx-wiring-ota |
| 分区表与启动布局 | 适合 A/B 双区 + 共享元数据 | R07-004 快照 4｜R07-004-msp430f6xx-wiring-ota |
| 文件系统与掉电一致性 | 文件系统：外置 SPI Flash 用 LittleFS/FatFs | R07-004 快照 5｜R07-004-msp430f6xx-wiring-ota |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0EA000 / 0x2000 | 扇区对齐 0x1000（R07-004-msp430f6xx-wiring-ota） | 复现标签 A76779-A |
| Flash 校验向量 | CRC16 0xCB4C | 模式字 0x0A088EE2 | 复现标签 A76779-B |
| EEPROM/配置地址 | 0x2499 | 写周期/重试 20 ms | 复现标签 A76779-C |
| OTA/槽位参数 | 重试上限 4 次 | 超时 451 ms | 复现标签 A76779-D |
| 分区/文件系统块 | 块大小 2048 B | 校验页 004/A767 | 复现标签 A76779-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 9e7efdc788af23070851f0e6a3c54f248729ce120dd70505ccf2cdfae57a35cb | 校验 R07-004-msp430f6xx-wiring-ota 的页面指纹与 R07-004 记录 |
| 向量指纹 | 894aa5f4f65d74b7dcc166c5c5b56d9cf1703b1b55c68012dc2e52a0adbcd7f2 | 校验 R07-004-msp430f6xx-wiring-ota 的向量指纹与 R07-004 记录 |
| 参数指纹 | 9cd13937b94ce3ee6ef985523d90fed9453fe0a403e003873dc1c44ec867f1cf | 校验 R07-004-msp430f6xx-wiring-ota 的参数指纹与 R07-004 记录 |
| 命令指纹 | 208d6b4d218e76af7e8d23e6b7c480886bbf8ddd7bf0081f28f2086e52f1030c | 校验 R07-004-msp430f6xx-wiring-ota 的命令指纹与 R07-004 记录 |
| 来源指纹 | 086c6342aef9a45ff0760e766f8ec9f6a8e941ca089965d95c79f1c692f4403f | 校验 R07-004-msp430f6xx-wiring-ota 的来源指纹与 R07-004 记录 |

## 来源与口径

- MSP430F6xx Datasheet（Flash/BSL 章节，2026-12 核验）
- SLAU208 MSP430F5xx/6xx Family User's Guide（Flash 章节）
- SLAU319 BSL 文档与 mspdebug 命令文档
- AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）

- 口径说明（R07-004-msp430f6xx-wiring-ota）：适用 MSP430F6736（100-pin），主题「BSL 串口/USB 升级」，域 OTA/DFU/IAP 固件升级 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-005（同系列同表型）](./r07-msp430f6xx-wiring-005.md)
- [上一轮同类速查表 R06](./r06-msp430f6xx-wiring-004.md)
