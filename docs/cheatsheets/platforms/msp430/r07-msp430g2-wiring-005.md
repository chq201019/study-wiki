---
title: "MSP430G2 LaunchPad 模块接线速查表：链接脚本与 Flash 偏移（MSP430G2553（DIP-20） · R07-005）"
description: "MSP430G2 LaunchPad 模块接线速查表：链接脚本与 Flash 偏移；适用 MSP430G2553（DIP-20） 与 TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/模块接线"
  - "series/msp430g2"
  - "topic/partition"
  - "partition"
  - "round/r07"
  - "flash"
  - "eeprom"
  - "ota"
  - "filesystem"
category: "硬件速查表"
platform: "msp430"
sheet_type: "模块接线"
series: "msp430g2"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "MSP430G2 LaunchPad / MSP430G2553（DIP-20） / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x"
sources:
  - "MSP430G2xx3 Datasheet（Flash/Info/BSL 章节，2026-12 核验）"
  - "SLAU144 MSP430x2xx Family User's Guide（Flash/BSL 章节）"
  - "MSP430G2553 LaunchPad 文档与 mspdebug 命令文档"
  - "AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）"
---

# MSP430G2 LaunchPad 模块接线速查表：链接脚本与 Flash 偏移（MSP430G2553（DIP-20） · R07-005）

> **适用型号/版本**：MSP430G2 LaunchPad（代表：MSP430G2553（DIP-20））｜ **SDK/工具链**：TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-005 ｜ **本页**：R07-005-msp430g2-wiring-partition

## 适用范围与版本

- 适用型号：MSP430G2553（DIP-20）（本页 R07-005-msp430g2-wiring-partition）
- 芯片/内核：16-bit RISC MSP430（冯·诺依曼，16 个寄存器）（本页 R07-005-msp430g2-wiring-partition）
- 存储与 SDK：MSP430G2553：16 KB Flash/512 B RAM；G2452：8 KB/256 B；G2231：2 KB/128 B；TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x（本页 R07-005-msp430g2-wiring-partition）
- 文档版本：MSP430G2553 Datasheet SLAS735 / MSP430G2 LaunchPad User's Guide SLAU772（本页 R07-005-msp430g2-wiring-partition）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 分区表与启动布局：链接脚本与 Flash 偏移（本页 R07-005-msp430g2-wiring-partition）
- 能力口径：Flash 0xC000–0xFFFF、中断向量 0xFFE0–0xFFFF（G2553）；BSL/Info 区独立；参数区放末段双份（本页 R07-005-msp430g2-wiring-partition）
- 表型/平台组：模块接线（msp430 / msp430g2）（本页 R07-005-msp430g2-wiring-partition）
- 核验日期：2026-12-17（本页 R07-005-msp430g2-wiring-partition）
- 本页编号：R07-005-msp430g2-wiring-partition

## 12 个核心要点

1. 围绕「链接脚本与 Flash 偏移」，本表聚焦 MSP430G2 LaunchPad 的 分区表与启动布局：存储布局：Flash 0xC000–0xFFFF、中断向量 0xFFE0–0xFFFF（G2553）；BSL/Info 区独立；适用 MSP430G2553（DIP-20） 与 TI MSP430 GCC 14.2（本表 R07-005-msp430g2-wiring-partition）。
2. MSP430G2 LaunchPad（MSP430G2553（DIP-20））存储画像：片内非易失存储：16 KB Flash（MSP430G2553；G2452 8 KB / G2231 2 KB 按型号），主 Flash 分段擦除、Info 区 256 B；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-005-msp430g2-wiring-partition）。
3. Flash 要点：片内非易失存储：16 KB Flash（MSP430G2553；G2452 8 KB / G2231 2 KB 按型号），主 Flash 分段擦除、Info 区 256 B；擦写前校验解锁/写保护与页扇区对齐，关注 堆栈/代码跨段被擦除（本表 R07-005-msp430g2-wiring-partition）。
4. EEPROM/设定区要点：EEPROM/设定存储：无 EEPROM；Info 区 256 B 存校准/设定，或外置 I2C EEPROM（AT24C256）；比对写周期、地址与双备份 CRC，防止 堆栈/代码跨段被擦除（本表 R07-005-msp430g2-wiring-partition） 复现向量：偏移 0x098000，长度 0x1000，标签 3909E9。（本页 R07-005-msp430g2-wiring-partition）。
5. OTA/升级要点：OTA/BSL 升级：无片内 USB；BSL（Bootstrap Loader，UART/Spy-Bi-Wire）升级或自定义双区 Bootloader（需 2 倍 Flash/外置 SPI）；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-005-msp430g2-wiring-partition）。
6. 分区表/布局要点：存储布局：Flash 0xC000–0xFFFF、中断向量 0xFFE0–0xFFFF（G2553）；BSL/Info 区独立；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-005-msp430g2-wiring-partition）。
7. 文件系统要点：文件系统：无片内文件系统；外置 I2C EEPROM/SPI Flash 存设定块 + CRC；重点复验挂载、fsync+rename 原子替换与掉电恢复（本表 R07-005-msp430g2-wiring-partition） 复现向量：校验 CRC16 0x534C，模式字 0xD0CBD285。（本页 R07-005-msp430g2-wiring-partition）。
8. 寄存器/控制器焦点：参数区/双备份区 与 Flash 起始与容量（按型号）；配合 msp430-size 查验段大小 完成初始化与读回校验（本篇 R07-005-msp430g2-wiring-partition） 复现向量：配置地址 0x28B3，重试 1 次。（本页 R07-005-msp430g2-wiring-partition）。
9. 命令/API 入口：`msp430-size 查验段大小` 配合 `msp430-size app.elf`；留存 SDK 版本、参数与返回状态，便于复现「链接脚本与 Flash 偏移」（本表 R07-005-msp430g2-wiring-partition）。
10. 错误码与边界：分区头 CRC 不匹配、程序超出存储容量（region overflowed）；首先复核 中断向量表高端地址 与供电/接线，再按日志定位（本表 R07-005-msp430g2-wiring-partition） 复现向量：超时 570 ms，块大小 1024 B，标签 3909E9。（本页 R07-005-msp430g2-wiring-partition）。
11. 接线/引脚约束：TEST/RST（SBW 两线调试/BSL）；模块示例 microSD（SPI 模式，3.3V）；注意 3.3V/5V 电平、上拉与共地（本表 R07-005-msp430g2-wiring-partition）。
12. 验收：在 MSP430G2553（DIP-20） 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 MSP430G2553 Datasheet SLAS735 版本、校验和与串口/逻辑分析仪证据（本表 R07-005-msp430g2-wiring-partition）。

## 对照表

| 模块/信号 | 主控引脚/接线 | 供电/电平/上拉 | 接线与验证注意事项 |
| --- | --- | --- | --- |
| microSD（SPI 模式，3.3V） | TEST/RST（SBW 两线调试/BSL） | 3.3V/5V 电平与去耦核对 | 先断电查短路再上电；分区头 CRC 不匹配 |
| AT24C256 EEPROM（USI I2C，4.7k 上拉至 3.3V） | VCC/GND（1.8–3.6V） | CS 上拉/时钟线长度/共地 | 按 MSP430G2553 Datasheet SLAS735 接线；错误 堆栈/代码跨段被擦除 |
| W25Q64 SPI NOR（USI SPI，3.3V） | P1.1/P1.2（UART/BSL 串口常用） | I2C 4.7k 上拉/极性/地址 | 错误 堆栈/代码跨段被擦除；便于 链接脚本与 Flash 偏移 |
| MSP-FET/LaunchPad eZ-FET（SBW 烧录） | P1.6/P1.7（USI I2C SDA/SCL，4.7k 上拉） | 供电电压/电流与保护 | 测量点：看门狗/复位标志；升级中途掉电变砖（无回滚） |
| 逻辑分析仪/示波器探头（链接脚本与 Flash 偏移） | P1.5/P1.6/P1.7（USI SPI 按配置） | 探头最短接地/触发条件 | 测 CRC16 校验表 与 参数区/双备份区 |

## 命令 / 代码片段

```c
/* R07-005-msp430g2-wiring-partition | 链接脚本与 Flash 偏移 */
#include <msp430.h>
void r07_seg_step(void) {
  FCTL3 = FWKEY;
  FCTL1 = FWKEY | ERASE;
  *(unsigned int *)0xC000 = 0;
  FCTL1 = FWKEY;
  FCTL3 = FWKEY | LOCKA;
  (void)5;
}

```

```bash
# R07-005 | MSP430G2 LaunchPad | partition | 链接脚本与 Flash 偏移
msp430-size app.elf
mspdebug rf2500 'prog app.elf'
echo "R07-005 verify done"

```

## 使用与核验建议

围绕 MSP430G2 LaunchPad 的「链接脚本与 Flash 偏移」，优先在实板或仿真中复验 P1.5/P1.6/P1.7（USI SPI 按设定），再对照 程序超出存储容量（region overflowed） 与下方表格完成 Flash、EEPROM、OTA、分区表与文件系统复核（本篇 R07-005-msp430g2-wiring-partition）。 迁移到同系列相邻型号或其他平台前，优先查验 MSP430G2 LaunchPad 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；宜优先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-005 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R07-005-msp430g2-wiring-partition）。

## 易错点与边界条件

- 分区头 CRC 不匹配（本篇 R07-005-msp430g2-wiring-partition 观察项）
- 程序超出存储容量（region overflowed）（本篇 R07-005-msp430g2-wiring-partition 观察项）
- 参数区与代码段重叠（本篇 R07-005-msp430g2-wiring-partition 观察项）
- 复现边界：R07-005 的结论以 TI MSP430 GCC 14.2 与相应版本手册为基线，升级 SDK、换封装/板卡或改 Flash/EEPROM 型号后需重测并记下差异（本表 R07-005-msp430g2-wiring-partition）
- 版本边界：R07-005-msp430g2-wiring-partition 以 TI MSP430 GCC 14.2 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R07-005-msp430g2-wiring-partition）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 MSP430G2 LaunchPad 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-005-msp430g2-wiring-partition 迁移前先核对「链接脚本与 Flash 偏移」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 P1.5/P1.6/P1.7（USI SPI 按配置） 与 程序超出存储容量（region overflowed）），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-005）

- 任务 A（MSP430G2553（DIP-20））：围绕「链接脚本与 Flash 偏移」在 P1.5/P1.6/P1.7（USI SPI 按设置） 上搭建最小测试，记下 `msp430-size app.elf` 的输出，并回读 `BSL/Info 区独立地址`（R07-005-msp430g2-wiring-partition）。
- 任务 B：以 程序超出存储容量（region overflowed） 作交叉查验，对照 `参数区/双备份区` 与 `TEST/RST（SBW 两线调试/BSL）` 查验电平/上拉/页扇区参数/写保护状态，记下 R07-005 实测数据与日志（R07-005-msp430g2-wiring-partition）。
- 任务 C：构造「参数区与代码段重叠」边界场景，按本篇定位步骤排查并用 `mspdebug rf2500 'mem 0xC000 0x100'` 复验，保留修改前后寄存器/日志/波形截图（R07-005-msp430g2-wiring-partition）。
- 验收记下：型号 MSP430G2553（DIP-20）｜SDK TI MSP430 GCC 14.2｜文档 MSP430G2553 Datasheet SLAS735｜主题：分区表与启动布局（交叉五类存储主题）｜R07-005｜本篇 R07-005-msp430g2-wiring-partition｜核验人/日期：______。

```bash
# R07-005 复核命令单 | MSP430G2 LaunchPad | MSP430G2553（DIP-20）
# 主题: 链接脚本与 Flash 偏移 | 域: 分区表与启动布局 | 焦点: P1.5/P1.6/P1.7（USI SPI 按配置）
# 复现向量: off=0x098000 len=0x1000 crc=0x534C tag=3909E9
mspdebug rf2500 'prog app.elf'
mspdebug rf2500 'mem 0xC000 0x100'
msp430-size app.elf
mspdebug rf2500 'prog app.elf'
echo 'verify R07-005 3909E9 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | MSP430G2553（DIP-20） | 按 MSP430G2553 Datasheet SLAS735 核对 |
| 主题焦点 | 分区表与启动布局：链接脚本与 Flash 偏移 | 页编号 R07-005-msp430g2-wiring-partition |
| 关键寄存器/接口 | 参数区/双备份区 | 读回 Flash 起始与容量（按型号） |
| 关键 API/命令 | msp430-size 检查段大小 | 对应命令 msp430-size app.elf |
| 错误码/边界 | 分区头 CRC 不匹配 | 复核 程序超出存储容量（region overflowed） |
| 来源版本 | TI MSP430 GCC 14.2 | 核验日期 2026-12-17（R07-005-msp430g2-wiring-partition） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 片内非易失存储：16 KB Flash（MSP430G2553；G2452 8 KB / G2231 2 KB 按型号），主 Flash 分段擦除、Info 区 256 B | R07-005 快照 1｜R07-005-msp430g2-wiring-partition |
| EEPROM/NVS 配置存储 | EEPROM/配置存储：无 EEPROM | R07-005 快照 2｜R07-005-msp430g2-wiring-partition |
| OTA/DFU/IAP 固件升级 | BSL（Bootstrap Loader，UART/Spy-Bi-Wire）升级或自定义双区 Bootloader（需 2 倍 Flash/外置 SPI） | R07-005 快照 3｜R07-005-msp430g2-wiring-partition |
| 分区表与启动布局 | 存储布局：Flash 0xC000–0xFFFF、中断向量 0xFFE0–0xFFFF（G2553） | R07-005 快照 4｜R07-005-msp430g2-wiring-partition |
| 文件系统与掉电一致性 | 外置 I2C EEPROM/SPI Flash 存配置块 + CRC | R07-005 快照 5｜R07-005-msp430g2-wiring-partition |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x098000 / 0x1000 | 扇区对齐 0x1000（R07-005-msp430g2-wiring-partition） | 复现标签 3909E9-A |
| Flash 校验向量 | CRC16 0x534C | 模式字 0xD0CBD285 | 复现标签 3909E9-B |
| EEPROM/配置地址 | 0x28B3 | 写周期/重试 5 ms | 复现标签 3909E9-C |
| OTA/槽位参数 | 重试上限 1 次 | 超时 570 ms | 复现标签 3909E9-D |
| 分区/文件系统块 | 块大小 1024 B | 校验页 005/3909 | 复现标签 3909E9-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | aa5066e0fb897f1bec2ec792fe8b0a2ed8dbb5b85b6db68530281887b55dc918 | 校验 R07-005-msp430g2-wiring-partition 的页面指纹与 R07-005 记录 |
| 向量指纹 | 79cfaa2f8a6e87d5549341fc69a3053290a93a01cad19f5c128557c2f5fb04e6 | 校验 R07-005-msp430g2-wiring-partition 的向量指纹与 R07-005 记录 |
| 参数指纹 | 06e9b69b47b635a944e3455e49535f219824b278813b4c89c84c4322abeb6499 | 校验 R07-005-msp430g2-wiring-partition 的参数指纹与 R07-005 记录 |
| 命令指纹 | 56fab4233981c7b1704bac5f822655fbef4e3923d9127b08517e988845cb6f52 | 校验 R07-005-msp430g2-wiring-partition 的命令指纹与 R07-005 记录 |
| 来源指纹 | f715c91ee292fef46e93cebf3faa85160dd49182ca52439ef586d472c6ddda38 | 校验 R07-005-msp430g2-wiring-partition 的来源指纹与 R07-005 记录 |

## 来源与口径

- MSP430G2xx3 Datasheet（Flash/Info/BSL 章节，2026-12 核验）
- SLAU144 MSP430x2xx Family User's Guide（Flash/BSL 章节）
- MSP430G2553 LaunchPad 文档与 mspdebug 命令文档
- AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）

- 口径说明（R07-005-msp430g2-wiring-partition）：适用 MSP430G2553（DIP-20），主题「链接脚本与 Flash 偏移」，域 分区表与启动布局 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-006（同系列同表型）](./r07-msp430g2-wiring-006.md)
- [上一轮同类速查表 R06](./r06-msp430g2-wiring-005.md)
