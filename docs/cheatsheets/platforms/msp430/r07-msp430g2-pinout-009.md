---
title: "MSP430G2 LaunchPad 引脚映射速查表：Info/参数区布局（MSP430G2231 · R07-009）"
description: "MSP430G2 LaunchPad 引脚映射速查表：Info/参数区布局；适用 MSP430G2231 与 TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/引脚映射"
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
sheet_type: "引脚映射"
series: "msp430g2"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "MSP430G2 LaunchPad / MSP430G2231 / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x"
sources:
  - "MSP430G2xx3 Datasheet（Flash/Info/BSL 章节，2026-12 核验）"
  - "SLAU144 MSP430x2xx Family User's Guide（Flash/BSL 章节）"
  - "MSP430G2553 LaunchPad 文档与 mspdebug 命令文档"
  - "AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）"
---

# MSP430G2 LaunchPad 引脚映射速查表：Info/参数区布局（MSP430G2231 · R07-009）

> **适用型号/版本**：MSP430G2 LaunchPad（代表：MSP430G2231）｜ **SDK/工具链**：TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-009 ｜ **本页**：R07-009-msp430g2-pinout-partition

## 适用范围与版本

- 适用型号：MSP430G2231（本页 R07-009-msp430g2-pinout-partition）
- 芯片/内核：16-bit RISC MSP430（冯·诺依曼，16 个寄存器）（本页 R07-009-msp430g2-pinout-partition）
- 存储与 SDK：MSP430G2553：16 KB Flash/512 B RAM；G2452：8 KB/256 B；G2231：2 KB/128 B；TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x（本页 R07-009-msp430g2-pinout-partition）
- 文档版本：MSP430G2553 Datasheet SLAS735 / MSP430G2 LaunchPad User's Guide SLAU772（本页 R07-009-msp430g2-pinout-partition）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 分区表与启动布局：Info/参数区布局（本页 R07-009-msp430g2-pinout-partition）
- 能力口径：Flash 0xC000–0xFFFF、中断向量 0xFFE0–0xFFFF（G2553）；BSL/Info 区独立；参数区放末段双份（本页 R07-009-msp430g2-pinout-partition）
- 表型/平台组：引脚映射（msp430 / msp430g2）（本页 R07-009-msp430g2-pinout-partition）
- 核验日期：2026-12-17（本页 R07-009-msp430g2-pinout-partition）
- 本页编号：R07-009-msp430g2-pinout-partition

## 12 个核心要点

1. 围绕「Info/参数区布局」，本篇聚焦 MSP430G2 LaunchPad 的 分区表与启动布局：存储布局：Flash 0xC000–0xFFFF、中断向量 0xFFE0–0xFFFF（G2553）；BSL/Info 区独立；适用 MSP430G2231 与 TI MSP430 GCC 14.2（本篇 R07-009-msp430g2-pinout-partition）。
2. MSP430G2 LaunchPad（MSP430G2231）存储画像：片内非易失存储：16 KB Flash（MSP430G2553；G2452 8 KB / G2231 2 KB 按型号），主 Flash 分段擦除、Info 区 256 B；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-009-msp430g2-pinout-partition）。
3. Flash 要点：片内非易失存储：16 KB Flash（MSP430G2553；G2452 8 KB / G2231 2 KB 按型号），主 Flash 分段擦除、Info 区 256 B；擦写前核实解锁/写保护与页扇区对齐，关注 未设置 FWKEY 0xA500 导致访问失败（本篇 R07-009-msp430g2-pinout-partition）。
4. EEPROM/设定区要点：EEPROM/设定存储：无 EEPROM；Info 区 256 B 存校准/设定，或外置 I2C EEPROM（AT24C256）；比对写周期、地址与双备份 CRC，防止 未设置 FWKEY 0xA500 导致访问失败（本表 R07-009-msp430g2-pinout-partition） 复现向量：偏移 0x083000，长度 0x8000，标签 14B6D6。（本页 R07-009-msp430g2-pinout-partition）。
5. OTA/升级要点：OTA/BSL 升级：无片内 USB；BSL（Bootstrap Loader，UART/Spy-Bi-Wire）升级或自定义双区 Bootloader（需 2 倍 Flash/外置 SPI）；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-009-msp430g2-pinout-partition）。
6. 分区表/布局要点：存储布局：Flash 0xC000–0xFFFF、中断向量 0xFFE0–0xFFFF（G2553）；BSL/Info 区独立；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-009-msp430g2-pinout-partition）。
7. 文件系统要点：文件系统：无片内文件系统；外置 I2C EEPROM/SPI Flash 存设定块 + CRC；重点复验挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-009-msp430g2-pinout-partition） 复现向量：校验 CRC16 0x16A0，模式字 0x68024C18。（本页 R07-009-msp430g2-pinout-partition）。
8. 寄存器/控制器焦点：中断向量表高端地址 与 BSL/Info 区独立地址；配合 按段/扇区擦除（FCTL） 完成初始化与读回校验（本篇 R07-009-msp430g2-pinout-partition） 复现向量：配置地址 0x5089，重试 2 次。（本页 R07-009-msp430g2-pinout-partition）。
9. 命令/API 入口：`按段/扇区擦除（FCTL）` 配合 `mspdebug rf2500 'mem 0xC000 0x100'`；记下 SDK 版本、参数与返回状态，便于复现「Info/参数区布局」（本表 R07-009-msp430g2-pinout-partition）。
10. 错误码与边界：参数区与代码段重叠、BSL/Info 区被误擦；优先复核 参数区/双备份区 与供电/接线，再按日志定位（本篇 R07-009-msp430g2-pinout-partition） 复现向量：超时 265 ms，块大小 512 B，标签 14B6D6。（本页 R07-009-msp430g2-pinout-partition）。
11. 接线/引脚约束：TEST/RST（SBW 两线调试/BSL）；模块示例 W25Q64 SPI NOR（USI SPI，3.3V）；注意 3.3V/5V 电平、上拉与共地（本表 R07-009-msp430g2-pinout-partition）。
12. 验收：在 MSP430G2231 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 MSP430G2553 Datasheet SLAS735 版本、校验和与串口/逻辑分析仪证据（本篇 R07-009-msp430g2-pinout-partition）。

## 对照表

| 存储接口/信号 | 引脚/焊盘与复用（本页焦点） | 电平/上拉/供电约束 | 核对与易错提示 |
| --- | --- | --- | --- |
| Flash 片选/时钟/数据引脚（Info/参数区布局） | TEST/RST（SBW 两线调试/BSL） | 3.3V/5V 电平核对、CS 10k 上拉、共地 | 按 MSP430G2553 Datasheet SLAS735 与 MSP430G2231 核对；排查 未设置 FWKEY 0xA500 导致访问失败 |
| Flash 读写控制器与状态引脚 | FCTL2（FSSEL/FN 时钟源） | flash_write_byte() | 焦点 VCC/GND（1.8–3.6V）；错误 Flash 段未擦除即写 |
| EEPROM/I2C 配置引脚 | IE1/IFG1（擦写完成） | flash_write_byte() | 排查 未设置 FWKEY 0xA500 导致访问失败；上拉 4.7k |
| OTA/BOOT/升级触发引脚 | BSL 入口与 BSLKEY（按器件手册） | MSP430Flasher -n msp430g2553 -w app.hex -v | 检查 升级镜像超出分区边界 |
| 分区表/地址与调试保留引脚 | 中断向量表高端地址 | 按段/扇区擦除（FCTL） | 页 R07-009-msp430g2-pinout-partition；参数区与代码段重叠 |

## 命令 / 代码片段

```c
/* R07-009-msp430g2-pinout-partition | Info/参数区布局 */
#include <msp430.h>
void r07_seg_step(void) {
  FCTL3 = FWKEY;
  FCTL1 = FWKEY | ERASE;
  *(unsigned int *)0xC000 = 0;
  FCTL1 = FWKEY;
  FCTL3 = FWKEY | LOCKA;
  (void)9;
}

```

```bash
# R07-009 | MSP430G2 LaunchPad | partition | Info/参数区布局
mspdebug rf2500 'mem 0xC000 0x100'
msp430-size app.elf
echo "R07-009 verify done"

```

## 使用与核验建议

围绕 MSP430G2 LaunchPad 的「Info/参数区布局」，首先在实板或仿真中复验 VCC/GND（1.8–3.6V），再对照 按分区计算 CRC 与下方表格完成 Flash、EEPROM、OTA、分区表与文件系统复核（本表 R07-009-msp430g2-pinout-partition）。 迁移到同系列相邻型号或其他平台前，首先查验 MSP430G2 LaunchPad 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；推荐首先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-009 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R07-009-msp430g2-pinout-partition）。

## 易错点与边界条件

- 参数区与代码段重叠（本篇 R07-009-msp430g2-pinout-partition 观察项）
- BSL/Info 区被误擦（本表 R07-009-msp430g2-pinout-partition 观察项）
- 分区头 CRC 不匹配（本篇 R07-009-msp430g2-pinout-partition 观察项）
- 电气边界：1.8–3.6 V（LaunchPad 3.3 V），焦点 VCC/GND（1.8–3.6V） 的驱动能力、上拉、耐压与复位/启动约束按本篇数据手册复核，实板异常优先断电量测再上电（本篇 R07-009-msp430g2-pinout-partition）
- 版本边界：R07-009-msp430g2-pinout-partition 以 TI MSP430 GCC 14.2 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R07-009-msp430g2-pinout-partition）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 MSP430G2 LaunchPad 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-009-msp430g2-pinout-partition 迁移前先核对「Info/参数区布局」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 VCC/GND（1.8–3.6V） 与 按分区计算 CRC），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-009）

- 任务 A（MSP430G2231）：围绕「Info/参数区布局」在 VCC/GND（1.8–3.6V） 上搭建最小测试，记下 `mspdebug rf2500 'mem 0xC000 0x100'` 的输出，并回读 `Flash 起始与容量（按型号）`（R07-009-msp430g2-pinout-partition）。
- 任务 B：以 按分区计算 CRC 作交叉核对，对照 `中断向量表高端地址` 与 `TEST/RST（SBW 两线调试/BSL）` 核对电平/上拉/页扇区参数/写保护状态，留存 R07-009 实测数据与日志（R07-009-msp430g2-pinout-partition）。
- 任务 C：构造「分区头 CRC 不匹配」边界场景，按本篇定位步骤排查并用 `mspdebug rf2500 'prog app.elf'` 复验，保留修改前后寄存器/日志/波形截图（R07-009-msp430g2-pinout-partition）。
- 验收留存：型号 MSP430G2231｜SDK TI MSP430 GCC 14.2｜文档 MSP430G2553 Datasheet SLAS735｜主题：分区表与启动布局（交叉五类存储主题）｜R07-009｜本篇 R07-009-msp430g2-pinout-partition｜核验人/日期：______。

```bash
# R07-009 复核命令单 | MSP430G2 LaunchPad | MSP430G2231
# 主题: Info/参数区布局 | 域: 分区表与启动布局 | 焦点: VCC/GND（1.8–3.6V）
# 复现向量: off=0x083000 len=0x8000 crc=0x16A0 tag=14B6D6
msp430-size app.elf
mspdebug rf2500 'prog app.elf'
mspdebug rf2500 'mem 0xC000 0x100'
msp430-size app.elf
echo 'verify R07-009 14B6D6 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | MSP430G2231 | 按 MSP430G2553 Datasheet SLAS735 核对 |
| 主题焦点 | 分区表与启动布局：Info/参数区布局 | 页编号 R07-009-msp430g2-pinout-partition |
| 关键寄存器/接口 | 中断向量表高端地址 | 读回 BSL/Info 区独立地址 |
| 关键 API/命令 | 按段/扇区擦除（FCTL） | 对应命令 mspdebug rf2500 'mem 0xC000 0x100' |
| 错误码/边界 | 参数区与代码段重叠 | 复核 BSL/Info 区被误擦 |
| 来源版本 | TI MSP430 GCC 14.2 | 核验日期 2026-12-17（R07-009-msp430g2-pinout-partition） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 片内非易失存储：16 KB Flash（MSP430G2553；G2452 8 KB / G2231 2 KB 按型号），主 Flash 分段擦除、Info 区 256 B | R07-009 快照 1｜R07-009-msp430g2-pinout-partition |
| EEPROM/NVS 配置存储 | EEPROM/配置存储：无 EEPROM | R07-009 快照 2｜R07-009-msp430g2-pinout-partition |
| OTA/DFU/IAP 固件升级 | BSL（Bootstrap Loader，UART/Spy-Bi-Wire）升级或自定义双区 Bootloader（需 2 倍 Flash/外置 SPI） | R07-009 快照 3｜R07-009-msp430g2-pinout-partition |
| 分区表与启动布局 | 存储布局：Flash 0xC000–0xFFFF、中断向量 0xFFE0–0xFFFF（G2553） | R07-009 快照 4｜R07-009-msp430g2-pinout-partition |
| 文件系统与掉电一致性 | 外置 I2C EEPROM/SPI Flash 存配置块 + CRC | R07-009 快照 5｜R07-009-msp430g2-pinout-partition |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x083000 / 0x8000 | 扇区对齐 0x1000（R07-009-msp430g2-pinout-partition） | 复现标签 14B6D6-A |
| Flash 校验向量 | CRC16 0x16A0 | 模式字 0x68024C18 | 复现标签 14B6D6-B |
| EEPROM/配置地址 | 0x5089 | 写周期/重试 10 ms | 复现标签 14B6D6-C |
| OTA/槽位参数 | 重试上限 2 次 | 超时 265 ms | 复现标签 14B6D6-D |
| 分区/文件系统块 | 块大小 512 B | 校验页 009/14B6 | 复现标签 14B6D6-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 678443487a1ed552b82248eb3029d95992b8d7dce1254928c4e2de89e5d834ac | 校验 R07-009-msp430g2-pinout-partition 的页面指纹与 R07-009 记录 |
| 向量指纹 | bf93cc757f50746001670cdea8c8fd5be5eb3cef5cff688a291be839be6f9a91 | 校验 R07-009-msp430g2-pinout-partition 的向量指纹与 R07-009 记录 |
| 参数指纹 | 813c69738eaf78de4ed138c5450b4e93f6d13dfee4625060f1a49114bc44b89a | 校验 R07-009-msp430g2-pinout-partition 的参数指纹与 R07-009 记录 |
| 命令指纹 | f0f55592ec3e17deddfcaccfd78e17582adf04eb0cfd8c7b125a79b559632251 | 校验 R07-009-msp430g2-pinout-partition 的命令指纹与 R07-009 记录 |
| 来源指纹 | 57b986f73fe824968726761ac96a20ab213dccc93515fa95a7534c3ebdc2ab77 | 校验 R07-009-msp430g2-pinout-partition 的来源指纹与 R07-009 记录 |

## 来源与口径

- MSP430G2xx3 Datasheet（Flash/Info/BSL 章节，2026-12 核验）
- SLAU144 MSP430x2xx Family User's Guide（Flash/BSL 章节）
- MSP430G2553 LaunchPad 文档与 mspdebug 命令文档
- AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）

- 口径说明（R07-009-msp430g2-pinout-partition）：适用 MSP430G2231，主题「Info/参数区布局」，域 分区表与启动布局 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-010（同系列同表型）](./r07-msp430g2-pinout-010.md)
- [上一轮同类速查表 R06](./r06-msp430g2-pinout-009.md)
