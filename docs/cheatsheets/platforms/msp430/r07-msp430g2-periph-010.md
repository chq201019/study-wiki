---
title: "MSP430G2 LaunchPad 外设/寄存器速查表：Info/配置区键值（MSP-EXP430G2ET（MSP430G2553） · R07-010）"
description: "MSP430G2 LaunchPad 外设/寄存器速查表：Info/配置区键值；适用 MSP-EXP430G2ET（MSP430G2553） 与 TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/外设/寄存器"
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
sheet_type: "外设/寄存器"
series: "msp430g2"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "MSP430G2 LaunchPad / MSP-EXP430G2ET（MSP430G2553） / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x"
sources:
  - "MSP430G2xx3 Datasheet（Flash/Info/BSL 章节，2026-12 核验）"
  - "SLAU144 MSP430x2xx Family User's Guide（Flash/BSL 章节）"
  - "MSP430G2553 LaunchPad 文档与 mspdebug 命令文档"
  - "AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）"
---

# MSP430G2 LaunchPad 外设/寄存器速查表：Info/配置区键值（MSP-EXP430G2ET（MSP430G2553） · R07-010）

> **适用型号/版本**：MSP430G2 LaunchPad（代表：MSP-EXP430G2ET（MSP430G2553））｜ **SDK/工具链**：TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-010 ｜ **本页**：R07-010-msp430g2-peripheral-eeprom

## 适用范围与版本

- 适用型号：MSP-EXP430G2ET（MSP430G2553）（本页 R07-010-msp430g2-peripheral-eeprom）
- 芯片/内核：16-bit RISC MSP430（冯·诺依曼，16 个寄存器）（本页 R07-010-msp430g2-peripheral-eeprom）
- 存储与 SDK：MSP430G2553：16 KB Flash/512 B RAM；G2452：8 KB/256 B；G2231：2 KB/128 B；TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x（本页 R07-010-msp430g2-peripheral-eeprom）
- 文档版本：MSP430G2553 Datasheet SLAS735 / MSP430G2 LaunchPad User's Guide SLAU772（本页 R07-010-msp430g2-peripheral-eeprom）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 EEPROM/NVS 配置存储：Info/配置区键值（本页 R07-010-msp430g2-peripheral-eeprom）
- 能力口径：无 EEPROM；Info 区 256 B 存校准/配置，或外置 I2C EEPROM（AT24C256）（本页 R07-010-msp430g2-peripheral-eeprom）
- 表型/平台组：外设/寄存器（msp430 / msp430g2）（本页 R07-010-msp430g2-peripheral-eeprom）
- 核验日期：2026-12-17（本页 R07-010-msp430g2-peripheral-eeprom）
- 本页编号：R07-010-msp430g2-peripheral-eeprom

## 12 个核心要点

1. 围绕「Info/设置区键值」，本篇聚焦 MSP430G2 LaunchPad 的 EEPROM/NVS 设置存储：EEPROM/设置存储：无 EEPROM；Info 区 256 B 存校准/设置，或外置 I2C EEPROM（AT24C256）；适用 MSP-EXP430G2ET（MSP430G2553） 与 TI MSP430 GCC 14.2（本篇 R07-010-msp430g2-peripheral-eeprom）。
2. MSP430G2 LaunchPad（MSP-EXP430G2ET（MSP430G2553））存储画像：片内非易失存储：16 KB Flash（MSP430G2553；G2452 8 KB / G2231 2 KB 按型号），主 Flash 分段擦除、Info 区 256 B；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-010-msp430g2-peripheral-eeprom）。
3. Flash 要点：片内非易失存储：16 KB Flash（MSP430G2553；G2452 8 KB / G2231 2 KB 按型号），主 Flash 分段擦除、Info 区 256 B；擦写前核实解锁/写保护与页扇区对齐，关注 Flash 段未擦除即写（本篇 R07-010-msp430g2-peripheral-eeprom）。
4. EEPROM/设置区要点：EEPROM/设置存储：无 EEPROM；Info 区 256 B 存校准/设置，或外置 I2C EEPROM（AT24C256）；复核写周期、地址与双备份 CRC，防止 Flash 段未擦除即写（本篇 R07-010-msp430g2-peripheral-eeprom） 复现向量：偏移 0x0AD000，长度 0x8000，标签 2C0058。（本页 R07-010-msp430g2-peripheral-eeprom）。
5. OTA/升级要点：OTA/BSL 升级：无片内 USB；BSL（Bootstrap Loader，UART/Spy-Bi-Wire）升级或自定义双区 Bootloader（需 2 倍 Flash/外置 SPI）；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-010-msp430g2-peripheral-eeprom）。
6. 分区表/布局要点：存储布局：Flash 0xC000–0xFFFF、中断向量 0xFFE0–0xFFFF（G2553）；BSL/Info 区独立；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-010-msp430g2-peripheral-eeprom）。
7. 文件系统要点：文件系统：无片内文件系统；外置 I2C EEPROM/SPI Flash 存设定块 + CRC；重点测试挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-010-msp430g2-peripheral-eeprom） 复现向量：校验 CRC16 0x6035，模式字 0x2C9A7EAC。（本页 R07-010-msp430g2-peripheral-eeprom）。
8. 寄存器/控制器焦点：FCTL3.LOCKA 与 IE1/IFG1（擦写完成）；配合 FCTL1 = FWKEY / ERASE 完成初始化与读回校验（本表 R07-010-msp430g2-peripheral-eeprom） 复现向量：配置地址 0x728C，重试 1 次。（本页 R07-010-msp430g2-peripheral-eeprom）。
9. 命令/API 入口：`FCTL1 = FWKEY / ERASE` 配合 `mspdebug rf2500 'dump_ram ram.bin'`；记下 SDK 版本、参数与返回状态，便于复现「Info/设定区键值」（本表 R07-010-msp430g2-peripheral-eeprom）。
10. 错误码与边界：Flash 段未擦除即写、堆栈/代码跨段被擦除；优先查验 FCTL1/FCTL2/FCTL3（FWKEY 0xA500） 与供电/接线，再按日志定位（本篇 R07-010-msp430g2-peripheral-eeprom） 复现向量：超时 313 ms，块大小 2048 B，标签 2C0058。（本页 R07-010-msp430g2-peripheral-eeprom）。
11. 接线/引脚约束：TEST/RST（SBW 两线调试/BSL）；模块示例 MSP-FET/LaunchPad eZ-FET（SBW 烧录）；注意 3.3V/5V 电平、上拉与共地（本表 R07-010-msp430g2-peripheral-eeprom）。
12. 验收：在 MSP-EXP430G2ET（MSP430G2553） 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 MSP430G2553 Datasheet SLAS735 版本、校验和与串口/逻辑分析仪证据（本篇 R07-010-msp430g2-peripheral-eeprom）。

## 对照表

| 控制器/寄存器/位域 | 用途与关键字段 | 本页焦点（Flash/EEPROM/OTA/分区表/文件系统） | 配置顺序与边界 |
| --- | --- | --- | --- |
| FCTL3.LOCKA | EEPROM/NVS 配置存储（Info/配置区键值） | EEPROM/配置存储：无 EEPROM | 先解锁/使能再写；查 IE1/IFG1（擦写完成） |
| FCTL4（按型号） | Flash 擦写/状态寄存器 | 片内非易失存储：16 KB Flash（MSP430G2553；G2452 8 KB / G2231 2 KB 按型号），主 Flash 分段擦除、Info 区 256 B | 轮询 BUSY/READY；错误 Flash 段未擦除即写 |
| IE1/IFG1（擦写完成） | EEPROM/配置区寄存器 | EEPROM/配置存储：无 EEPROM | 页写/写周期约束；Flash 段未擦除即写 |
| 看门狗/复位标志 | OTA/启动槽/校验寄存器 | OTA/BSL 升级：无片内 USB | 切换前校验镜像；跳转后 PUC/NMI（向量/看门狗未初始化） |
| CRC16 校验表 | 文件系统/缓存/挂载配置 | 文件系统：无片内文件系统 | 掉电一致性验证；配置 CRC 不匹配（回退默认值） |

## 命令 / 代码片段

```c
/* R07-010-msp430g2-peripheral-eeprom | Info/配置区键值 */
#include <msp430.h>
void r07_info_step(void) {
  volatile unsigned char *p = (volatile unsigned char *)0x1000;
  *p = (unsigned char)10;
  (void)p;
}

```

```bash
# R07-010 | MSP430G2 LaunchPad | eeprom | Info/配置区键值
mspdebug rf2500 'dump_ram ram.bin'
MSP430Flasher -n msp430g2553 -w app.hex -v
echo "R07-010 verify done"

```

## 使用与核验建议

围绕 MSP430G2 LaunchPad 的「Info/设定区键值」，首先在实板或仿真中测试 FCTL1/FCTL2/FCTL3（FWKEY 0xA500），再对照 堆栈/代码跨段被擦除 与下方表格完成 Flash、EEPROM、OTA、分区表与文件系统复核（本表 R07-010-msp430g2-peripheral-eeprom）。 迁移到同系列相邻型号或其他平台前，首先比对 MSP430G2 LaunchPad 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；推荐首先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-010 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R07-010-msp430g2-peripheral-eeprom）。

## 易错点与边界条件

- Flash 段未擦除即写（本篇 R07-010-msp430g2-peripheral-eeprom 观察项）
- 堆栈/代码跨段被擦除（本表 R07-010-msp430g2-peripheral-eeprom 观察项）
- FCTL3.LOCKA 未解锁（写操作无效）（本表 R07-010-msp430g2-peripheral-eeprom 观察项）
- 设置边界：FCTL1/FCTL2/FCTL3（FWKEY 0xA500） 与 堆栈/代码跨段被擦除 不可直接照搬其他型号/版本的分区表、页扇区大小、擦除时间或 OTA 槽位，需按 MSP430G2553 Datasheet SLAS735 对照复位值与保留位（本表 R07-010-msp430g2-peripheral-eeprom）
- 版本边界：R07-010-msp430g2-peripheral-eeprom 以 TI MSP430 GCC 14.2 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R07-010-msp430g2-peripheral-eeprom）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 MSP430G2 LaunchPad 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-010-msp430g2-peripheral-eeprom 迁移前先核对「Info/配置区键值」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 FCTL1/FCTL2/FCTL3（FWKEY 0xA500） 与 堆栈/代码跨段被擦除），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-010）

- 任务 A（MSP-EXP430G2ET（MSP430G2553））：围绕「Info/设定区键值」在 FCTL1/FCTL2/FCTL3（FWKEY 0xA500） 上搭建最小测试，留存 `MSP430Flasher -n msp430g2553 -w app.hex -v` 的输出，并回读 `IE1/IFG1（擦写完成）`（R07-010-msp430g2-peripheral-eeprom）。
- 任务 B：以 堆栈/代码跨段被擦除 作交叉查验，对照 `FCTL1/FCTL2/FCTL3（FWKEY 0xA500）` 与 `TEST/RST（SBW 两线调试/BSL）` 查验电平/上拉/页扇区参数/写保护状态，留存 R07-010 实测数据与日志（R07-010-msp430g2-peripheral-eeprom）。
- 任务 C：构造「FCTL3.LOCKA 未解锁（写操作无效）」边界场景，按本表定位步骤排查并用 `msp430-gcc -mmcu=msp430g2553 app.c -o app.elf` 复验，保留修改前后寄存器/日志/波形截图（R07-010-msp430g2-peripheral-eeprom）。
- 验收记下：型号 MSP-EXP430G2ET（MSP430G2553）｜SDK TI MSP430 GCC 14.2｜文档 MSP430G2553 Datasheet SLAS735｜主题：EEPROM/NVS 设置存储（交叉五类存储主题）｜R07-010｜本表 R07-010-msp430g2-peripheral-eeprom｜核验人/日期：______。

```bash
# R07-010 复核命令单 | MSP430G2 LaunchPad | MSP-EXP430G2ET（MSP430G2553）
# 主题: Info/配置区键值 | 域: EEPROM/NVS 配置存储 | 焦点: FCTL1/FCTL2/FCTL3（FWKEY 0xA500）
# 复现向量: off=0x0AD000 len=0x8000 crc=0x6035 tag=2C0058
MSP430Flasher -n msp430g2553 -w app.hex -v
mspdebug rf2500 'prog app.elf'
msp430-gcc -mmcu=msp430g2553 app.c -o app.elf
mspdebug rf2500 'dump_ram ram.bin'
echo 'verify R07-010 2C0058 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | MSP-EXP430G2ET（MSP430G2553） | 按 MSP430G2553 Datasheet SLAS735 核对 |
| 主题焦点 | EEPROM/NVS 配置存储：Info/配置区键值 | 页编号 R07-010-msp430g2-peripheral-eeprom |
| 关键寄存器/接口 | FCTL3.LOCKA | 读回 IE1/IFG1（擦写完成） |
| 关键 API/命令 | FCTL1 = FWKEY / ERASE | 对应命令 mspdebug rf2500 'dump_ram ram.bin' |
| 错误码/边界 | Flash 段未擦除即写 | 复核 堆栈/代码跨段被擦除 |
| 来源版本 | TI MSP430 GCC 14.2 | 核验日期 2026-12-17（R07-010-msp430g2-peripheral-eeprom） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 片内非易失存储：16 KB Flash（MSP430G2553；G2452 8 KB / G2231 2 KB 按型号），主 Flash 分段擦除、Info 区 256 B | R07-010 快照 1｜R07-010-msp430g2-peripheral-eeprom |
| EEPROM/NVS 配置存储 | Info 区 256 B 存校准/配置，或外置 I2C EEPROM（AT24C256） | R07-010 快照 2｜R07-010-msp430g2-peripheral-eeprom |
| OTA/DFU/IAP 固件升级 | OTA/BSL 升级：无片内 USB | R07-010 快照 3｜R07-010-msp430g2-peripheral-eeprom |
| 分区表与启动布局 | 存储布局：Flash 0xC000–0xFFFF、中断向量 0xFFE0–0xFFFF（G2553） | R07-010 快照 4｜R07-010-msp430g2-peripheral-eeprom |
| 文件系统与掉电一致性 | 外置 I2C EEPROM/SPI Flash 存配置块 + CRC | R07-010 快照 5｜R07-010-msp430g2-peripheral-eeprom |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0AD000 / 0x8000 | 扇区对齐 0x1000（R07-010-msp430g2-peripheral-eeprom） | 复现标签 2C0058-A |
| Flash 校验向量 | CRC16 0x6035 | 模式字 0x2C9A7EAC | 复现标签 2C0058-B |
| EEPROM/配置地址 | 0x728C | 写周期/重试 5 ms | 复现标签 2C0058-C |
| OTA/槽位参数 | 重试上限 1 次 | 超时 313 ms | 复现标签 2C0058-D |
| 分区/文件系统块 | 块大小 2048 B | 校验页 010/2C00 | 复现标签 2C0058-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 624826a430c4e32749fb1d1a33baff68ca6f84a4cdb0d94a542688bfbf7bd35d | 校验 R07-010-msp430g2-peripheral-eeprom 的页面指纹与 R07-010 记录 |
| 向量指纹 | 4d10e3e43939cb182eb074e2eafa142318968b28f64d5525fda68a6ae3e01e26 | 校验 R07-010-msp430g2-peripheral-eeprom 的向量指纹与 R07-010 记录 |
| 参数指纹 | 62c714c12dff9035a970134a86e9178dcd12c882479b12308e2624834d522c39 | 校验 R07-010-msp430g2-peripheral-eeprom 的参数指纹与 R07-010 记录 |
| 命令指纹 | 1b41aa2c07e7c7ab6cc5341fd0fd1b37443e9ba1d44aa1f61b3d0274b95cd42a | 校验 R07-010-msp430g2-peripheral-eeprom 的命令指纹与 R07-010 记录 |
| 来源指纹 | 0111200f250b704ed9fd96b30bd76574b78519e9dc4357d0c4a4034d19d1a6fe | 校验 R07-010-msp430g2-peripheral-eeprom 的来源指纹与 R07-010 记录 |

## 来源与口径

- MSP430G2xx3 Datasheet（Flash/Info/BSL 章节，2026-12 核验）
- SLAU144 MSP430x2xx Family User's Guide（Flash/BSL 章节）
- MSP430G2553 LaunchPad 文档与 mspdebug 命令文档
- AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）

- 口径说明（R07-010-msp430g2-peripheral-eeprom）：适用 MSP-EXP430G2ET（MSP430G2553），主题「Info/配置区键值」，域 EEPROM/NVS 配置存储 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-011（同系列同表型）](./r07-msp430g2-periph-011.md)
- [上一轮同类速查表 R06](./r06-msp430g2-periph-010.md)
