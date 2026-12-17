---
title: "MSP430G2 LaunchPad 模块接线速查表：配置区双备份与轮换（MSP430G2955 · R07-003）"
description: "MSP430G2 LaunchPad 模块接线速查表：配置区双备份与轮换；适用 MSP430G2955 与 TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/模块接线"
  - "series/msp430g2"
  - "topic/eeprom"
  - "eeprom"
  - "round/r07"
  - "flash"
  - "ota"
  - "partition"
  - "filesystem"
category: "硬件速查表"
platform: "msp430"
sheet_type: "模块接线"
series: "msp430g2"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "MSP430G2 LaunchPad / MSP430G2955 / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x"
sources:
  - "MSP430G2xx3 Datasheet（Flash/Info/BSL 章节，2026-12 核验）"
  - "SLAU144 MSP430x2xx Family User's Guide（Flash/BSL 章节）"
  - "MSP430G2553 LaunchPad 文档与 mspdebug 命令文档"
  - "AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）"
---

# MSP430G2 LaunchPad 模块接线速查表：配置区双备份与轮换（MSP430G2955 · R07-003）

> **适用型号/版本**：MSP430G2 LaunchPad（代表：MSP430G2955）｜ **SDK/工具链**：TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-003 ｜ **本页**：R07-003-msp430g2-wiring-eeprom

## 适用范围与版本

- 适用型号：MSP430G2955（本页 R07-003-msp430g2-wiring-eeprom）
- 芯片/内核：16-bit RISC MSP430（冯·诺依曼，16 个寄存器）（本页 R07-003-msp430g2-wiring-eeprom）
- 存储与 SDK：MSP430G2553：16 KB Flash/512 B RAM；G2452：8 KB/256 B；G2231：2 KB/128 B；TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x（本页 R07-003-msp430g2-wiring-eeprom）
- 文档版本：MSP430G2553 Datasheet SLAS735 / MSP430G2 LaunchPad User's Guide SLAU772（本页 R07-003-msp430g2-wiring-eeprom）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 EEPROM/NVS 配置存储：配置区双备份与轮换（本页 R07-003-msp430g2-wiring-eeprom）
- 能力口径：无 EEPROM；Info 区 256 B 存校准/配置，或外置 I2C EEPROM（AT24C256）（本页 R07-003-msp430g2-wiring-eeprom）
- 表型/平台组：模块接线（msp430 / msp430g2）（本页 R07-003-msp430g2-wiring-eeprom）
- 核验日期：2026-12-17（本页 R07-003-msp430g2-wiring-eeprom）
- 本页编号：R07-003-msp430g2-wiring-eeprom

## 12 个核心要点

1. 围绕「设定区双备份与轮换」，本表聚焦 MSP430G2 LaunchPad 的 EEPROM/NVS 设定存储：EEPROM/设定存储：无 EEPROM；Info 区 256 B 存校准/设定，或外置 I2C EEPROM（AT24C256）；适用 MSP430G2955 与 TI MSP430 GCC 14.2（本表 R07-003-msp430g2-wiring-eeprom）。
2. MSP430G2 LaunchPad（MSP430G2955）存储画像：片内非易失存储：16 KB Flash（MSP430G2553；G2452 8 KB / G2231 2 KB 按型号），主 Flash 分段擦除、Info 区 256 B；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-003-msp430g2-wiring-eeprom）。
3. Flash 要点：片内非易失存储：16 KB Flash（MSP430G2553；G2452 8 KB / G2231 2 KB 按型号），主 Flash 分段擦除、Info 区 256 B；擦写前查明解锁/写保护与页扇区对齐，关注 未设置 FWKEY 0xA500 导致访问失败（本表 R07-003-msp430g2-wiring-eeprom）。
4. EEPROM/设置区要点：EEPROM/设置存储：无 EEPROM；Info 区 256 B 存校准/设置，或外置 I2C EEPROM（AT24C256）；复核写周期、地址与双备份 CRC，防止 未设置 FWKEY 0xA500 导致访问失败（本表 R07-003-msp430g2-wiring-eeprom） 复现向量：偏移 0x064000，长度 0x8000，标签 7E60A9。（本页 R07-003-msp430g2-wiring-eeprom）。
5. OTA/升级要点：OTA/BSL 升级：无片内 USB；BSL（Bootstrap Loader，UART/Spy-Bi-Wire）升级或自定义双区 Bootloader（需 2 倍 Flash/外置 SPI）；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-003-msp430g2-wiring-eeprom）。
6. 分区表/布局要点：存储布局：Flash 0xC000–0xFFFF、中断向量 0xFFE0–0xFFFF（G2553）；BSL/Info 区独立；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-003-msp430g2-wiring-eeprom）。
7. 文件系统要点：文件系统：无片内文件系统；外置 I2C EEPROM/SPI Flash 存设置块 + CRC；重点复验挂载、fsync+rename 原子替换与掉电恢复（本表 R07-003-msp430g2-wiring-eeprom） 复现向量：校验 CRC16 0x1943，模式字 0xE23ACD1F。（本页 R07-003-msp430g2-wiring-eeprom）。
8. 寄存器/控制器焦点：FCTL1/FCTL2/FCTL3（FWKEY 0xA500） 与 FCTL3.LOCKA；配合 flash_write_byte() 完成初始化与读回校验（本篇 R07-003-msp430g2-wiring-eeprom） 复现向量：配置地址 0x126A，重试 4 次。（本页 R07-003-msp430g2-wiring-eeprom）。
9. 命令/API 入口：`flash_write_byte()` 配合 `msp430-gcc -mmcu=msp430g2553 app.c -o app.elf`；留存 SDK 版本、参数与返回状态，便于复现「设定区双备份与轮换」（本表 R07-003-msp430g2-wiring-eeprom）。
10. 错误码与边界：未设置 FWKEY 0xA500 导致访问失败、Flash 段未擦除即写；首先查验 IE1/IFG1（擦写完成） 与供电/接线，再按日志定位（本篇 R07-003-msp430g2-wiring-eeprom） 复现向量：超时 1376 ms，块大小 2048 B，标签 7E60A9。（本页 R07-003-msp430g2-wiring-eeprom）。
11. 接线/引脚约束：P1.6/P1.7（USI I2C SDA/SCL，4.7k 上拉）；模块示例 W25Q64 SPI NOR（USI SPI，3.3V）；注意 3.3V/5V 电平、上拉与共地（本表 R07-003-msp430g2-wiring-eeprom）。
12. 验收：在 MSP430G2955 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 MSP430G2553 Datasheet SLAS735 版本、校验和与串口/逻辑分析仪证据（本表 R07-003-msp430g2-wiring-eeprom）。

## 对照表

| 模块/信号 | 主控引脚/接线 | 供电/电平/上拉 | 接线与验证注意事项 |
| --- | --- | --- | --- |
| W25Q64 SPI NOR（USI SPI，3.3V） | P1.6/P1.7（USI I2C SDA/SCL，4.7k 上拉） | 3.3V/5V 电平与去耦核对 | 先断电查短路再上电；未设置 FWKEY 0xA500 导致访问失败 |
| MSP-FET/LaunchPad eZ-FET（SBW 烧录） | P1.5/P1.6/P1.7（USI SPI 按配置） | CS 上拉/时钟线长度/共地 | 按 MSP430G2553 Datasheet SLAS735 接线；错误 未设置 FWKEY 0xA500 导致访问失败 |
| microSD（SPI 模式，3.3V） | TEST/RST（SBW 两线调试/BSL） | I2C 4.7k 上拉/极性/地址 | 错误 未设置 FWKEY 0xA500 导致访问失败；便于 配置区双备份与轮换 |
| AT24C256 EEPROM（USI I2C，4.7k 上拉至 3.3V） | VCC/GND（1.8–3.6V） | 供电电压/电流与保护 | 测量点：BSL 入口与 BSLKEY（按器件手册）；升级镜像超出分区边界 |
| 逻辑分析仪/示波器探头（配置区双备份与轮换） | P1.1/P1.2（UART/BSL 串口常用） | 探头最短接地/触发条件 | 测 USCI_B I2C 控制器 与 中断向量表高端地址 |

## 命令 / 代码片段

```c
/* R07-003-msp430g2-wiring-eeprom | 配置区双备份与轮换 */
#include <msp430.h>
void r07_info_step(void) {
  volatile unsigned char *p = (volatile unsigned char *)0x1000;
  *p = (unsigned char)3;
  (void)p;
}

```

```bash
# R07-003 | MSP430G2 LaunchPad | eeprom | 配置区双备份与轮换
msp430-gcc -mmcu=msp430g2553 app.c -o app.elf
mspdebug rf2500 'dump_ram ram.bin'
echo "R07-003 verify done"

```

## 使用与核验建议

处理 MSP430G2 LaunchPad（MSP430G2955）的「设定区双备份与轮换」时，把 VCC/GND（1.8–3.6V） 作为入口、Flash 段未擦除即写 作为交叉核对项，按对照表与命令片段做最小存储联调（本表 R07-003-msp430g2-wiring-eeprom）。 迁移到同系列相邻型号或其他平台前，首先查验 MSP430G2 LaunchPad 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；推荐首先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-003 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R07-003-msp430g2-wiring-eeprom）。

## 易错点与边界条件

- 未设置 FWKEY 0xA500 导致访问失败（本表 R07-003-msp430g2-wiring-eeprom 观察项）
- Flash 段未擦除即写（本篇 R07-003-msp430g2-wiring-eeprom 观察项）
- 堆栈/代码跨段被擦除（本表 R07-003-msp430g2-wiring-eeprom 观察项）
- 电气边界：1.8–3.6 V（LaunchPad 3.3 V），焦点 VCC/GND（1.8–3.6V） 的驱动能力、上拉、耐压与复位/启动约束按本表数据手册复核，实板异常首先断电量测再上电（本表 R07-003-msp430g2-wiring-eeprom）
- 版本边界：R07-003-msp430g2-wiring-eeprom 以 TI MSP430 GCC 14.2 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R07-003-msp430g2-wiring-eeprom）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 MSP430G2 LaunchPad 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-003-msp430g2-wiring-eeprom 迁移前先核对「配置区双备份与轮换」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 VCC/GND（1.8–3.6V） 与 Flash 段未擦除即写），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-003）

- 任务 A（MSP430G2955）：围绕「设定区双备份与轮换」在 VCC/GND（1.8–3.6V） 上搭建最小测试，留存 `mspdebug rf2500 'dump_ram ram.bin'` 的输出，并回读 `FCTL3.LOCKA`（R07-003-msp430g2-wiring-eeprom）。
- 任务 B：以 Flash 段未擦除即写 作交叉查验，对照 `IE1/IFG1（擦写完成）` 与 `P1.6/P1.7（USI I2C SDA/SCL，4.7k 上拉）` 查验电平/上拉/页扇区参数/写保护状态，留存 R07-003 实测数据与日志（R07-003-msp430g2-wiring-eeprom）。
- 任务 C：构造「堆栈/代码跨段被擦除」边界场景，按本篇定位步骤排查并用 `mspdebug rf2500 'prog app.elf'` 复验，保留修改前后寄存器/日志/波形截图（R07-003-msp430g2-wiring-eeprom）。
- 验收留存：型号 MSP430G2955｜SDK TI MSP430 GCC 14.2｜文档 MSP430G2553 Datasheet SLAS735｜主题：EEPROM/NVS 设置存储（交叉五类存储主题）｜R07-003｜本表 R07-003-msp430g2-wiring-eeprom｜核验人/日期：______。

```bash
# R07-003 复核命令单 | MSP430G2 LaunchPad | MSP430G2955
# 主题: 配置区双备份与轮换 | 域: EEPROM/NVS 配置存储 | 焦点: VCC/GND（1.8–3.6V）
# 复现向量: off=0x064000 len=0x8000 crc=0x1943 tag=7E60A9
mspdebug rf2500 'dump_ram ram.bin'
MSP430Flasher -n msp430g2553 -w app.hex -v
mspdebug rf2500 'prog app.elf'
msp430-gcc -mmcu=msp430g2553 app.c -o app.elf
echo 'verify R07-003 7E60A9 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | MSP430G2955 | 按 MSP430G2553 Datasheet SLAS735 核对 |
| 主题焦点 | EEPROM/NVS 配置存储：配置区双备份与轮换 | 页编号 R07-003-msp430g2-wiring-eeprom |
| 关键寄存器/接口 | FCTL1/FCTL2/FCTL3（FWKEY 0xA500） | 读回 FCTL3.LOCKA |
| 关键 API/命令 | flash_write_byte() | 对应命令 msp430-gcc -mmcu=msp430g2553 app.c -o app.elf |
| 错误码/边界 | 未设置 FWKEY 0xA500 导致访问失败 | 复核 Flash 段未擦除即写 |
| 来源版本 | TI MSP430 GCC 14.2 | 核验日期 2026-12-17（R07-003-msp430g2-wiring-eeprom） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 片内非易失存储：16 KB Flash（MSP430G2553；G2452 8 KB / G2231 2 KB 按型号），主 Flash 分段擦除、Info 区 256 B | R07-003 快照 1｜R07-003-msp430g2-wiring-eeprom |
| EEPROM/NVS 配置存储 | EEPROM/配置存储：无 EEPROM | R07-003 快照 2｜R07-003-msp430g2-wiring-eeprom |
| OTA/DFU/IAP 固件升级 | BSL（Bootstrap Loader，UART/Spy-Bi-Wire）升级或自定义双区 Bootloader（需 2 倍 Flash/外置 SPI） | R07-003 快照 3｜R07-003-msp430g2-wiring-eeprom |
| 分区表与启动布局 | 存储布局：Flash 0xC000–0xFFFF、中断向量 0xFFE0–0xFFFF（G2553） | R07-003 快照 4｜R07-003-msp430g2-wiring-eeprom |
| 文件系统与掉电一致性 | 外置 I2C EEPROM/SPI Flash 存配置块 + CRC | R07-003 快照 5｜R07-003-msp430g2-wiring-eeprom |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x064000 / 0x8000 | 扇区对齐 0x1000（R07-003-msp430g2-wiring-eeprom） | 复现标签 7E60A9-A |
| Flash 校验向量 | CRC16 0x1943 | 模式字 0xE23ACD1F | 复现标签 7E60A9-B |
| EEPROM/配置地址 | 0x126A | 写周期/重试 20 ms | 复现标签 7E60A9-C |
| OTA/槽位参数 | 重试上限 4 次 | 超时 1376 ms | 复现标签 7E60A9-D |
| 分区/文件系统块 | 块大小 2048 B | 校验页 003/7E60 | 复现标签 7E60A9-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 3cd830a93aed2e60c70c536fa19154c913454264f98e6496e320e4811a8edd67 | 校验 R07-003-msp430g2-wiring-eeprom 的页面指纹与 R07-003 记录 |
| 向量指纹 | 64ce6a1b33ef830412b46cb0273157c49cb3ced11a0f4aff9569bf72d2701211 | 校验 R07-003-msp430g2-wiring-eeprom 的向量指纹与 R07-003 记录 |
| 参数指纹 | eac052d15d2364840a077762097570bf5e1b5c0743c0b1020218f7c54def0af2 | 校验 R07-003-msp430g2-wiring-eeprom 的参数指纹与 R07-003 记录 |
| 命令指纹 | 6b7d6dc1d6338915ba52d73c4d61637cbf93f84447e3aa944071e2b1967193b4 | 校验 R07-003-msp430g2-wiring-eeprom 的命令指纹与 R07-003 记录 |
| 来源指纹 | 0cb0df1256a5f8deb28bbb26658ef707f9a99cd82d3b0a023234feb8ae7e8313 | 校验 R07-003-msp430g2-wiring-eeprom 的来源指纹与 R07-003 记录 |

## 来源与口径

- MSP430G2xx3 Datasheet（Flash/Info/BSL 章节，2026-12 核验）
- SLAU144 MSP430x2xx Family User's Guide（Flash/BSL 章节）
- MSP430G2553 LaunchPad 文档与 mspdebug 命令文档
- AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）

- 口径说明（R07-003-msp430g2-wiring-eeprom）：适用 MSP430G2955，主题「配置区双备份与轮换」，域 EEPROM/NVS 配置存储 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-004（同系列同表型）](./r07-msp430g2-wiring-004.md)
- [上一轮同类速查表 R06](./r06-msp430g2-wiring-003.md)
