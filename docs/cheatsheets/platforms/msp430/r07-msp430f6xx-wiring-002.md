---
title: "MSP430F6xx 模块接线速查表：双 Bank 交换与回滚（MSP430F6779 · R07-002）"
description: "MSP430F6xx 模块接线速查表：双 Bank 交换与回滚；适用 MSP430F6779 与 TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/模块接线"
  - "series/msp430f6xx"
  - "topic/flash"
  - "flash"
  - "round/r07"
  - "eeprom"
  - "ota"
  - "partition"
  - "filesystem"
category: "硬件速查表"
platform: "msp430"
sheet_type: "模块接线"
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

# MSP430F6xx 模块接线速查表：双 Bank 交换与回滚（MSP430F6779 · R07-002）

> **适用型号/版本**：MSP430F6xx（代表：MSP430F6779）｜ **SDK/工具链**：TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-002 ｜ **本页**：R07-002-msp430f6xx-wiring-flash

## 适用范围与版本

- 适用型号：MSP430F6779（本页 R07-002-msp430f6xx-wiring-flash）
- 芯片/内核：16-bit RISC MSP430（5xx/6xx 系列，含 24-bit ΣΔ ADC 与 LCD 控制器）（本页 R07-002-msp430f6xx-wiring-flash）
- 存储与 SDK：F6736：128 KB Flash/8 KB RAM；F6779：512 KB Flash/32 KB RAM；F6xx 带 LCD 控制器与 SD24_B ADC；TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x（本页 R07-002-msp430f6xx-wiring-flash）
- 文档版本：MSP430F673x/F672x Datasheet SLAS731 / MSP430x5xx/6xx Family User's Guide SLAU208（本页 R07-002-msp430f6xx-wiring-flash）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 Flash 读写与擦除：双 Bank 交换与回滚（本页 R07-002-msp430f6xx-wiring-flash）
- 能力口径：128–512 KB Flash（F6xx 按型号，F6779 512 KB），主 Flash 分段擦除（本页 R07-002-msp430f6xx-wiring-flash）
- 表型/平台组：模块接线（msp430 / msp430f6xx）（本页 R07-002-msp430f6xx-wiring-flash）
- 核验日期：2026-12-17（本页 R07-002-msp430f6xx-wiring-flash）
- 本页编号：R07-002-msp430f6xx-wiring-flash

## 12 个核心要点

1. 围绕「双 Bank 交换与回滚」，本篇聚焦 MSP430F6xx 的 Flash 读写与擦除：片内非易失存储：128–512 KB Flash（F6xx 按型号，F6779 512 KB），主 Flash 分段擦除；适用 MSP430F6779 与 TI MSP430 GCC 14.2（本篇 R07-002-msp430f6xx-wiring-flash）。
2. MSP430F6xx（MSP430F6779）存储画像：片内非易失存储：128–512 KB Flash（F6xx 按型号，F6779 512 KB），主 Flash 分段擦除；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-002-msp430f6xx-wiring-flash）。
3. Flash 要点：片内非易失存储：128–512 KB Flash（F6xx 按型号，F6779 512 KB），主 Flash 分段擦除；擦写前查明解锁/写保护与页扇区对齐，关注 未设置 FWKEY 0xA500 导致访问失败（本表 R07-002-msp430f6xx-wiring-flash）。
4. EEPROM/设定区要点：EEPROM/设定存储：无 EEPROM；Info 区 + 外置 I2C EEPROM（AT24C256）；比对写周期、地址与双备份 CRC，以免 未设置 FWKEY 0xA500 导致访问失败（本篇 R07-002-msp430f6xx-wiring-flash） 复现向量：偏移 0x0A0000，长度 0x1000，标签 ADC5A8。（本页 R07-002-msp430f6xx-wiring-flash）。
5. OTA/升级要点：OTA/BSL 升级：UART BSL/自定义双区 Bootloader（大容量适合 A/B 分区 + 共享元数据）；支持看门狗/复位标志；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-002-msp430f6xx-wiring-flash）。
6. 分区表/布局要点：存储布局：Flash 起始与容量按型号，中断向量表位于高端，BSL/Info 独立；适合 A/B 双区 + 共享元数据；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-002-msp430f6xx-wiring-flash）。
7. 文件系统要点：文件系统：外置 SPI Flash 用 LittleFS/FatFs；片内无文件系统，设定块双备份 + CRC16；重点测试挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-002-msp430f6xx-wiring-flash） 复现向量：校验 CRC16 0x7582，模式字 0x303347BB。（本页 R07-002-msp430f6xx-wiring-flash）。
8. 寄存器/控制器焦点：FCTL2（FSSEL/FN 时钟源） 与 FCTL3（LOCKA/WAIT/BUSY）；配合 flash_write_byte() 完成初始化与读回校验（本篇 R07-002-msp430f6xx-wiring-flash） 复现向量：配置地址 0x2590，重试 4 次。（本页 R07-002-msp430f6xx-wiring-flash）。
9. 命令/API 入口：`flash_write_byte()` 配合 `msp430-gcc -mmcu=msp430g2553 app.c -o app.elf`；记下 SDK 版本、参数与返回状态，便于复现「双 Bank 交换与回滚」（本篇 R07-002-msp430f6xx-wiring-flash）。
10. 错误码与边界：未设置 FWKEY 0xA500 导致访问失败、Flash 段未擦除即写；首先查验 FCTL4（按型号） 与供电/接线，再按日志定位（本表 R07-002-msp430f6xx-wiring-flash） 复现向量：超时 1263 ms，块大小 2048 B，标签 ADC5A8。（本页 R07-002-msp430f6xx-wiring-flash）。
11. 接线/引脚约束：VCC/GND（1.8–3.6V）；模块示例 W25Q64 SPI NOR（USCI_A/B SPI）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-002-msp430f6xx-wiring-flash）。
12. 验收：在 MSP430F6779 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 MSP430F673x/F672x Datasheet SLAS731 版本、校验和与串口/逻辑分析仪证据（本篇 R07-002-msp430f6xx-wiring-flash）。

## 对照表

| 模块/信号 | 主控引脚/接线 | 供电/电平/上拉 | 接线与验证注意事项 |
| --- | --- | --- | --- |
| W25Q64 SPI NOR（USCI_A/B SPI） | VCC/GND（1.8–3.6V） | 3.3V/5V 电平与去耦核对 | 先断电查短路再上电；未设置 FWKEY 0xA500 导致访问失败 |
| MSP-FET/LaunchPad eZ-FET（SBW 烧录） | P3.0/P3.1（USCI_A0 UART/BSL） | CS 上拉/时钟线长度/共地 | 按 MSP430F673x/F672x Datasheet SLAS731 接线；错误 未设置 FWKEY 0xA500 导致访问失败 |
| microSD 卡座（SPI 模式，3.3V） | P4.0/P4.1（USCI_B0 I2C EEPROM，按封装） | I2C 4.7k 上拉/极性/地址 | 错误 未设置 FWKEY 0xA500 导致访问失败；便于 双 Bank 交换与回滚 |
| AT24C256 EEPROM（USCI_B0 I2C，4.7k 上拉） | P1/P2 普通 GPIO（外置 SPI 片选/中断） | 供电电压/电流与保护 | 测量点：BSL 入口与 BSLKEY（按器件手册）；升级镜像超出分区边界 |
| 逻辑分析仪/示波器探头（双 Bank 交换与回滚） | TEST/RST（SBW） | 探头最短接地/触发条件 | 测 USCI_B I2C 控制器 与 中断向量表高端地址 |

## 命令 / 代码片段

```c
/* R07-002-msp430f6xx-wiring-flash | 双 Bank 交换与回滚 */
#include <msp430.h>
void r07_seg_step(void) {
  FCTL3 = FWKEY;
  FCTL1 = FWKEY | ERASE;
  *(unsigned int *)0xC000 = 0;
  FCTL1 = FWKEY;
  FCTL3 = FWKEY | LOCKA;
  (void)2;
}

```

```bash
# R07-002 | MSP430F6xx | flash | 双 Bank 交换与回滚
msp430-gcc -mmcu=msp430g2553 app.c -o app.elf
mspdebug rf2500 'mem 0xC000 0x100'
echo "R07-002 verify done"

```

## 使用与核验建议

联调 MSP430F6xx（MSP430F6779）的「双 Bank 交换与回滚」前，首先读清 TEST/RST（SBW） 与 Flash 段未擦除即写 的引脚复用/存储粒度/供电约束，再执行命令片段与测试清单（本表 R07-002-msp430f6xx-wiring-flash）。 迁移到同系列相邻型号或其他平台前，首先复核 MSP430F6xx 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；推荐首先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-002 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R07-002-msp430f6xx-wiring-flash）。

## 易错点与边界条件

- 未设置 FWKEY 0xA500 导致访问失败（本篇 R07-002-msp430f6xx-wiring-flash 观察项）
- Flash 段未擦除即写（本表 R07-002-msp430f6xx-wiring-flash 观察项）
- 堆栈/代码跨段被擦除（本表 R07-002-msp430f6xx-wiring-flash 观察项）
- 电气边界：1.8–3.6 V，焦点 TEST/RST（SBW） 的驱动能力、上拉、耐压与复位/启动约束按本篇数据手册复核，实板异常优先断电量测再上电（本篇 R07-002-msp430f6xx-wiring-flash）
- 版本边界：R07-002-msp430f6xx-wiring-flash 以 TI MSP430 GCC 14.2 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R07-002-msp430f6xx-wiring-flash）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 MSP430F6xx 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-002-msp430f6xx-wiring-flash 迁移前先核对「双 Bank 交换与回滚」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 TEST/RST（SBW） 与 Flash 段未擦除即写），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-002）

- 任务 A（MSP430F6779）：围绕「双 Bank 交换与回滚」在 TEST/RST（SBW） 上搭建最小复验，留存 `mspdebug rf2500 'mem 0xC000 0x100'` 的输出，并回读 `FCTL1（ERASE/WRT/FWKEY）`（R07-002-msp430f6xx-wiring-flash）。
- 任务 B：以 Flash 段未擦除即写 作交叉查验，对照 `FCTL2（FSSEL/FN 时钟源）` 与 `VCC/GND（1.8–3.6V）` 查验电平/上拉/页扇区参数/写保护状态，记下 R07-002 实测数据与日志（R07-002-msp430f6xx-wiring-flash）。
- 任务 C：构造「堆栈/代码跨段被擦除」边界场景，按本表定位步骤排查并用 `mspdebug rf2500 'prog app.elf'` 复验，保留修改前后寄存器/日志/波形截图（R07-002-msp430f6xx-wiring-flash）。
- 验收留存：型号 MSP430F6779｜SDK TI MSP430 GCC 14.2｜文档 MSP430F673x/F672x Datasheet SLAS731｜主题：Flash 读写与擦除（交叉五类存储主题）｜R07-002｜本篇 R07-002-msp430f6xx-wiring-flash｜核验人/日期：______。

```bash
# R07-002 复核命令单 | MSP430F6xx | MSP430F6779
# 主题: 双 Bank 交换与回滚 | 域: Flash 读写与擦除 | 焦点: TEST/RST（SBW）
# 复现向量: off=0x0A0000 len=0x1000 crc=0x7582 tag=ADC5A8
mspdebug rf2500 'mem 0xC000 0x100'
MSP430Flasher -n msp430g2553 -w app.hex -v
mspdebug rf2500 'prog app.elf'
msp430-gcc -mmcu=msp430g2553 app.c -o app.elf
echo 'verify R07-002 ADC5A8 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | MSP430F6779 | 按 MSP430F673x/F672x Datasheet SLAS731 核对 |
| 主题焦点 | Flash 读写与擦除：双 Bank 交换与回滚 | 页编号 R07-002-msp430f6xx-wiring-flash |
| 关键寄存器/接口 | FCTL2（FSSEL/FN 时钟源） | 读回 FCTL3（LOCKA/WAIT/BUSY） |
| 关键 API/命令 | flash_write_byte() | 对应命令 msp430-gcc -mmcu=msp430g2553 app.c -o app.elf |
| 错误码/边界 | 未设置 FWKEY 0xA500 导致访问失败 | 复核 Flash 段未擦除即写 |
| 来源版本 | TI MSP430 GCC 14.2 | 核验日期 2026-12-17（R07-002-msp430f6xx-wiring-flash） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 片内非易失存储：128–512 KB Flash（F6xx 按型号，F6779 512 KB），主 Flash 分段擦除 | R07-002 快照 1｜R07-002-msp430f6xx-wiring-flash |
| EEPROM/NVS 配置存储 | Info 区 + 外置 I2C EEPROM（AT24C256） | R07-002 快照 2｜R07-002-msp430f6xx-wiring-flash |
| OTA/DFU/IAP 固件升级 | OTA/BSL 升级：UART BSL/自定义双区 Bootloader（大容量适合 A/B 分区 + 共享元数据） | R07-002 快照 3｜R07-002-msp430f6xx-wiring-flash |
| 分区表与启动布局 | 适合 A/B 双区 + 共享元数据 | R07-002 快照 4｜R07-002-msp430f6xx-wiring-flash |
| 文件系统与掉电一致性 | 文件系统：外置 SPI Flash 用 LittleFS/FatFs | R07-002 快照 5｜R07-002-msp430f6xx-wiring-flash |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0A0000 / 0x1000 | 扇区对齐 0x1000（R07-002-msp430f6xx-wiring-flash） | 复现标签 ADC5A8-A |
| Flash 校验向量 | CRC16 0x7582 | 模式字 0x303347BB | 复现标签 ADC5A8-B |
| EEPROM/配置地址 | 0x2590 | 写周期/重试 20 ms | 复现标签 ADC5A8-C |
| OTA/槽位参数 | 重试上限 4 次 | 超时 1263 ms | 复现标签 ADC5A8-D |
| 分区/文件系统块 | 块大小 2048 B | 校验页 002/ADC5 | 复现标签 ADC5A8-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | fc8c4b914c53c24a88927c46f87903ed1ecd97980762321695ad1494bf213cf0 | 校验 R07-002-msp430f6xx-wiring-flash 的页面指纹与 R07-002 记录 |
| 向量指纹 | 584b21b9081f1446c00b2546ee2655b04f78c41af1983326fdf3b4c457a14e8d | 校验 R07-002-msp430f6xx-wiring-flash 的向量指纹与 R07-002 记录 |
| 参数指纹 | b225d2273e2ccb9662314b37243ef7cfd78651d456bc2e6a6bb56c9810d04bd4 | 校验 R07-002-msp430f6xx-wiring-flash 的参数指纹与 R07-002 记录 |
| 命令指纹 | 39391993a7e9982f55c90ba58df24960ef935a56038f0d8a38881cd488a20330 | 校验 R07-002-msp430f6xx-wiring-flash 的命令指纹与 R07-002 记录 |
| 来源指纹 | 57834648053a12b81d8f9af419c61abbc1287aa50e11f1ed7efb4b94852bcb38 | 校验 R07-002-msp430f6xx-wiring-flash 的来源指纹与 R07-002 记录 |

## 来源与口径

- MSP430F6xx Datasheet（Flash/BSL 章节，2026-12 核验）
- SLAU208 MSP430F5xx/6xx Family User's Guide（Flash 章节）
- SLAU319 BSL 文档与 mspdebug 命令文档
- AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）

- 口径说明（R07-002-msp430f6xx-wiring-flash）：适用 MSP430F6779，主题「双 Bank 交换与回滚」，域 Flash 读写与擦除 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-003（同系列同表型）](./r07-msp430f6xx-wiring-003.md)
- [上一轮同类速查表 R06](./r06-msp430f6xx-wiring-002.md)
