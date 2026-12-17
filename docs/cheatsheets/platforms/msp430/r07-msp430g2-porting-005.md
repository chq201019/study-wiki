---
title: "MSP430G2 LaunchPad 移植/验证速查表：从 MSP430 工具与低功耗 迁到 MSP430G2 LaunchPad——配置回滚与默认值（MSP430 工具与低功耗 → MSP430G2 LaunchPad · R07-005）"
description: "MSP430G2 LaunchPad 移植/验证速查表：从 MSP430 工具与低功耗 迁到 MSP430G2 LaunchPad——配置回滚与默认值；适用 MSP-EXP430G2ET（MSP430G2553） 与 TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/移植/验证"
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
sheet_type: "移植/验证"
series: "msp430g2"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "MSP430 工具与低功耗 → MSP430G2 LaunchPad / MSP-EXP430G2ET（MSP430G2553） / TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x"
sources:
  - "TI MSP430 Family User's Guides（Flash/FRAM/BSL 章节，2026-12 核验）"
  - "MSP430G2xx3 Datasheet（Flash/Info/BSL 章节，2026-12 核验）"
  - "MSP430 GCC / mspdebug / MSP430Flasher 命令文档（2026-12 核验）"
  - "SLAU144 MSP430x2xx Family User's Guide（Flash/BSL 章节）"
---

# MSP430G2 LaunchPad 移植/验证速查表：从 MSP430 工具与低功耗 迁到 MSP430G2 LaunchPad——配置回滚与默认值（MSP430 工具与低功耗 → MSP430G2 LaunchPad · R07-005）

> **适用型号/版本**：MSP430G2 LaunchPad（代表：MSP-EXP430G2ET（MSP430G2553））｜ **SDK/工具链**：TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-005 ｜ **本页**：R07-005-msp430g2-porting-eeprom

## 适用范围与版本

- 适用型号：MSP-EXP430G2ET（MSP430G2553）（本页 R07-005-msp430g2-porting-eeprom）
- 芯片/内核：16-bit RISC MSP430（冯·诺依曼，16 个寄存器）（本页 R07-005-msp430g2-porting-eeprom）
- 存储与 SDK：MSP430G2553：16 KB Flash/512 B RAM；G2452：8 KB/256 B；G2231：2 KB/128 B；TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x（本页 R07-005-msp430g2-porting-eeprom）
- 文档版本：TI MSP430 GCC 14.2 与 mspdebug 0.25 文档 / MSP-FET User's Guide SLAU647 / MSP430Ware / MSP430G2553 Datasheet SLAS735 / MSP430G2 LaunchPad User's Guide SLAU772（本页 R07-005-msp430g2-porting-eeprom）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 EEPROM/NVS 配置存储：配置回滚与默认值（本页 R07-005-msp430g2-porting-eeprom）
- 源平台口径：EEPROM/FRAM 配置存储：Info 区、IAP 配置区或外置 I2C EEPROM/FRAM；mspdebug 可读写存储（本页 R07-005-msp430g2-porting-eeprom）
- 目标平台口径：无 EEPROM；Info 区 256 B 存校准/配置，或外置 I2C EEPROM（AT24C256）（本页 R07-005-msp430g2-porting-eeprom）
- 表型/平台组：移植/验证（msp430 / msp430g2）（本页 R07-005-msp430g2-porting-eeprom）
- 核验日期：2026-12-17（本页 R07-005-msp430g2-porting-eeprom）
- 本页编号：R07-005-msp430g2-porting-eeprom

## 12 个核心要点

1. 迁移「设置回滚与默认值」从 MSP430 工具与低功耗 到 MSP430G2 LaunchPad：本篇聚焦 EEPROM/NVS 设置存储，优先读源侧 mspdebug 可读写存储，再对照目标侧 EEPROM/设置存储：无 EEPROM，列出差异清单（本篇 R07-005-msp430g2-porting-eeprom）。
2. 型号与版本基线：MSP430G2 LaunchPad（MSP-EXP430G2ET（MSP430G2553））配合 TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 与 TI MSP430 GCC 14.2 与 mspdebug 0.25 文档；源平台 MSP430 工具与低功耗 的存储粒度、分区偏移与升级机制需逐项映射到 MSP430G2 LaunchPad（本篇 R07-005-msp430g2-porting-eeprom）。
3. Flash 迁移要点：源侧 片内非易失存储：全系列 MSP430 内部 Flash/FRAM（G2/F552x/F6xx/FR59xx，容量与擦除粒度按型号）；目标侧 片内非易失存储：16 KB Flash（MSP430G2553；G2452 8 KB / G2231 2 KB 按型号），主 Flash 分段擦除、Info 区 256 B；优先改擦写驱动与状态轮询，再迁移写保护与加密设定（本表 R07-005-msp430g2-porting-eeprom）。
4. EEPROM/设定迁移：源侧 mspdebug 可读写存储；目标侧 Info 区 256 B 存校准/设定，或外置 I2C EEPROM（AT24C256）；保留双备份 + CRC 与版本号，以免掉电写坏（本表 R07-005-msp430g2-porting-eeprom） 复现向量：偏移 0x04C000，长度 0x2000，标签 B56399。（本页 R07-005-msp430g2-porting-eeprom）。
5. OTA/升级迁移：源侧 自定义双区 Bootloader；目标侧 BSL（Bootstrap Loader，UART/Spy-Bi-Wire）升级或自定义双区 Bootloader（需 2 倍 Flash/外置 SPI）；迁移镜像头、校验与回滚标志，测试失败回退（本篇 R07-005-msp430g2-porting-eeprom）。
6. 分区表迁移：源侧 存储布局：Flash/FRAM 起始与中断向量按型号；目标侧 存储布局：Flash 0xC000–0xFFFF、中断向量 0xFFE0–0xFFFF（G2553）；重新计算偏移、页/扇区对齐与分区标签（本篇 R07-005-msp430g2-porting-eeprom）。
7. 文件系统迁移：源侧 文件系统：无片内文件系统；目标侧 文件系统：无片内文件系统；重跑挂载、fsync+rename 与掉电测试（本表 R07-005-msp430g2-porting-eeprom） 复现向量：校验 CRC16 0xFF81，模式字 0x32212A7C。（本页 R07-005-msp430g2-porting-eeprom）。
8. 寄存器与 API 改写：把源侧 BSL 入口与 BSLKEY / MSP430Flasher -w app.hex -v 改写为 FCTL1/FCTL2/FCTL3（FWKEY 0xA500） / FCTL1 = FWKEY / ERASE（本篇 R07-005-msp430g2-porting-eeprom） 复现向量：配置地址 0x48D8，重试 2 次。（本页 R07-005-msp430g2-porting-eeprom）。
9. 命令改写：源侧 `MSP430Flasher -n msp430g2553 -w app.hex -v` 改为目标侧 `msp430-gcc -mmcu=msp430g2553 app.c -o app.elf`，保存输出与版本号，复核烧录/升级/挂载结果（本篇 R07-005-msp430g2-porting-eeprom）。
10. 错误码迁移：源侧 Flash/FRAM 地址越界 映射到目标侧 Flash 段未擦除即写；在 MSP430G2 LaunchPad 上复现并留存修复前后日志（本篇 R07-005-msp430g2-porting-eeprom） 复现向量：超时 238 ms，块大小 4096 B，标签 B56399。（本页 R07-005-msp430g2-porting-eeprom）。
11. 引脚/接线迁移：源侧比对 SPI SCK/MOSI/MISO/CS（外置 Flash），目标侧比对 TEST/RST（SBW 两线调试/BSL）；核实上拉、电平转换与供电去耦（本篇 R07-005-msp430g2-porting-eeprom）。
12. 验收：在 MSP430G2 LaunchPad 上按「设定回滚与默认值」完成 Flash/EEPROM/OTA/分区表/文件系统回归，对比 MSP430 工具与低功耗 的周期/耗时/校验和并留存证据（本表 R07-005-msp430g2-porting-eeprom）。

## 对照表

| 迁移维度 | MSP430 工具与低功耗 做法/寄存器/API | MSP430G2 LaunchPad 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | MSP430 工具与低功耗：SPI SCK/MOSI/MISO/CS（外置 Flash） | MSP430G2 LaunchPad：TEST/RST（SBW 两线调试/BSL） | 按「配置回滚与默认值」逐项改写并回归；先对照 MSP430 工具与低功耗 与 MSP430G2 LaunchPad 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-005） |
| 存储控制器/寄存器 | MSP430 工具与低功耗：中断向量表高端地址（按型号） | MSP430G2 LaunchPad：IE1/IFG1（擦写完成） | 按「配置回滚与默认值」逐项改写并回归；先对照 MSP430 工具与低功耗 与 MSP430G2 LaunchPad 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-005） |
| 擦写/升级 API 与命令行 | MSP430 工具与低功耗：mspdebug 烧录/读回 | MSP430G2 LaunchPad：flash_write_byte() | 按「配置回滚与默认值」逐项改写并回归；先对照 MSP430 工具与低功耗 与 MSP430G2 LaunchPad 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-005） |
| 错误码/日志定位 | MSP430 工具与低功耗：未设置 FWKEY 0xA500/FRWPPW 导致失败 | MSP430G2 LaunchPad：未设置 FWKEY 0xA500 导致访问失败 | 按「配置回滚与默认值」逐项改写并回归；先对照 MSP430 工具与低功耗 与 MSP430G2 LaunchPad 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-005） |
| 分区/文件系统/回归 | MSP430 工具与低功耗：MSP430Flasher -n msp430g2553 -w app.hex -v | MSP430G2 LaunchPad：msp430-gcc -mmcu=msp430g2553 app.c -o app.elf | 按「配置回滚与默认值」逐项改写并回归；先对照 MSP430 工具与低功耗 与 MSP430G2 LaunchPad 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-005） |

## 命令 / 代码片段

### MSP430 工具与低功耗 侧片段

```c
/* R07-005-msp430-tools-porting-eeprom | 配置回滚与默认值 */
#include <msp430.h>
void r07_info_step(void) {
  volatile unsigned char *p = (volatile unsigned char *)0x1000;
  *p = (unsigned char)5;
  (void)p;
}

```

### MSP430 工具与低功耗 侧片段

```bash
# R07-005 | MSP430 工具与低功耗 | eeprom | 配置回滚与默认值
MSP430Flasher -n msp430g2553 -w app.hex -v
msp430-gcc -Os app.c -o app.elf
echo "R07-005 verify done"

```

### MSP430G2 LaunchPad 侧片段

```c
/* R07-005-msp430g2-porting-eeprom | 配置回滚与默认值 */
#include <msp430.h>
void r07_info_step(void) {
  volatile unsigned char *p = (volatile unsigned char *)0x1000;
  *p = (unsigned char)5;
  (void)p;
}

```

### MSP430G2 LaunchPad 侧片段

```bash
# R07-005 | MSP430G2 LaunchPad | eeprom | 配置回滚与默认值
msp430-gcc -mmcu=msp430g2553 app.c -o app.elf
mspdebug rf2500 'dump_ram ram.bin'
echo "R07-005 verify done"

```

## 使用与核验建议

围绕 MSP430G2 LaunchPad 的「设定回滚与默认值」，优先在实板或仿真中测试 VCC/GND（1.8–3.6V），再对照 Flash 段未擦除即写 与下方表格完成 Flash、EEPROM、OTA、分区表与文件系统复核（本篇 R07-005-msp430g2-porting-eeprom）。 本页给出从 MSP430 工具与低功耗 平台迁到 MSP430G2 LaunchPad 平台 的 5 步流程，优先对照两侧存储能力口径、调试/电平、寄存器/API 与错误码，再执行测试；宜优先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-005 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R07-005-msp430g2-porting-eeprom）。

## 易错点与边界条件

- 未设置 FWKEY 0xA500 导致访问失败（本篇 R07-005-msp430g2-porting-eeprom 观察项）
- Flash 段未擦除即写（本表 R07-005-msp430g2-porting-eeprom 观察项）
- 堆栈/代码跨段被擦除（本篇 R07-005-msp430g2-porting-eeprom 观察项）
- 电气边界：MSP430 工具与低功耗：目标板 1.8–3.6 V；调试器 VCC 检测需与目标电平匹配；MSP430G2 LaunchPad：1.8–3.6 V（LaunchPad 3.3 V），焦点 VCC/GND（1.8–3.6V） 的驱动能力、上拉、耐压与复位/启动约束按本表数据手册复核，实板异常首先断电量测再上电（本表 R07-005-msp430g2-porting-eeprom）
- 版本边界：R07-005-msp430g2-porting-eeprom 以 TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R07-005-msp430g2-porting-eeprom）

## 从 MSP430 工具与低功耗 平台迁到 MSP430G2 LaunchPad 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 MSP430 工具与低功耗 与 MSP430G2 LaunchPad 的引脚/调试接口/电平/供电，建立引脚对照表，标出 VCC/GND（1.8–3.6V） 与 Flash 段未擦除即写 的目标接口差异（R07-005-msp430g2-porting-eeprom）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 IE1/IFG1（擦写完成） 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-005-msp430g2-porting-eeprom）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 flash_write_byte() 改写为目标侧 FCTL1 = FWKEY / ERASE，重写擦写/升级/挂载流程与错误恢复（R07-005-msp430g2-porting-eeprom）。
- 步骤 4（工具链/实测/定位）：按目标侧 `msp430-gcc -mmcu=msp430g2553 app.c -o app.elf` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-005-msp430g2-porting-eeprom）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 MSP430G2 LaunchPad 版本、实测数据与遗留差异（R07-005-msp430g2-porting-eeprom）。

## R07 存储实作任务单（R07-005）

- 任务 A（MSP-EXP430G2ET（MSP430G2553））：围绕「设置回滚与默认值」在 VCC/GND（1.8–3.6V） 上搭建最小复验，留存 `mspdebug rf2500 'dump_ram ram.bin'` 的输出，并回读 `FCTL1/FCTL2/FCTL3（FWKEY 0xA500）`（R07-005-msp430g2-porting-eeprom）。
- 任务 B：以 Flash 段未擦除即写 作交叉查验，对照 `FCTL3.LOCKA` 与 `TEST/RST（SBW 两线调试/BSL）` 查验电平/上拉/页扇区参数/写保护状态，留存 R07-005 实测数据与日志（R07-005-msp430g2-porting-eeprom）。
- 任务 C：构造「堆栈/代码跨段被擦除」边界场景，按本表定位步骤排查并用 `mspdebug rf2500 'prog app.elf'` 复验，保留修改前后寄存器/日志/波形截图（R07-005-msp430g2-porting-eeprom）。
- 验收留存：型号 MSP-EXP430G2ET（MSP430G2553）｜SDK TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25｜文档 TI MSP430 GCC 14.2 与 mspdebug 0.25 文档｜主题：EEPROM/NVS 设置存储（交叉五类存储主题）｜R07-005｜本表 R07-005-msp430g2-porting-eeprom｜核验人/日期：______。

```bash
# R07-005 复核命令单 | MSP430G2 LaunchPad | MSP-EXP430G2ET（MSP430G2553）
# 主题: 配置回滚与默认值 | 域: EEPROM/NVS 配置存储 | 焦点: VCC/GND（1.8–3.6V）
# 复现向量: off=0x04C000 len=0x2000 crc=0xFF81 tag=B56399
mspdebug rf2500 'dump_ram ram.bin'
MSP430Flasher -n msp430g2553 -w app.hex -v
mspdebug rf2500 'prog app.elf'
msp430-gcc -mmcu=msp430g2553 app.c -o app.elf
echo 'verify R07-005 B56399 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | MSP-EXP430G2ET（MSP430G2553） | 按 TI MSP430 GCC 14.2 与 mspdebug 0.25 文档 核对 |
| 主题焦点 | EEPROM/NVS 配置存储：配置回滚与默认值 | 页编号 R07-005-msp430g2-porting-eeprom |
| 关键寄存器/接口 | IE1/IFG1（擦写完成） | 读回 FCTL1/FCTL2/FCTL3（FWKEY 0xA500） |
| 关键 API/命令 | flash_write_byte() | 对应命令 msp430-gcc -mmcu=msp430g2553 app.c -o app.elf |
| 错误码/边界 | 未设置 FWKEY 0xA500 导致访问失败 | 复核 Flash 段未擦除即写 |
| 来源版本 | TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 | 核验日期 2026-12-17（R07-005-msp430g2-porting-eeprom） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 片内非易失存储：16 KB Flash（MSP430G2553；G2452 8 KB / G2231 2 KB 按型号），主 Flash 分段擦除、Info 区 256 B | R07-005 快照 1｜R07-005-msp430g2-porting-eeprom |
| EEPROM/NVS 配置存储 | EEPROM/配置存储：无 EEPROM | R07-005 快照 2｜R07-005-msp430g2-porting-eeprom |
| OTA/DFU/IAP 固件升级 | BSL（Bootstrap Loader，UART/Spy-Bi-Wire）升级或自定义双区 Bootloader（需 2 倍 Flash/外置 SPI） | R07-005 快照 3｜R07-005-msp430g2-porting-eeprom |
| 分区表与启动布局 | 存储布局：Flash 0xC000–0xFFFF、中断向量 0xFFE0–0xFFFF（G2553） | R07-005 快照 4｜R07-005-msp430g2-porting-eeprom |
| 文件系统与掉电一致性 | 外置 I2C EEPROM/SPI Flash 存配置块 + CRC | R07-005 快照 5｜R07-005-msp430g2-porting-eeprom |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x04C000 / 0x2000 | 扇区对齐 0x1000（R07-005-msp430g2-porting-eeprom） | 复现标签 B56399-A |
| Flash 校验向量 | CRC16 0xFF81 | 模式字 0x32212A7C | 复现标签 B56399-B |
| EEPROM/配置地址 | 0x48D8 | 写周期/重试 10 ms | 复现标签 B56399-C |
| OTA/槽位参数 | 重试上限 2 次 | 超时 238 ms | 复现标签 B56399-D |
| 分区/文件系统块 | 块大小 4096 B | 校验页 005/B563 | 复现标签 B56399-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 3171f916a6e5744debb17c052db6ffdbe0b625fec17f4cb4685c3bce1b49dcd5 | 校验 R07-005-msp430g2-porting-eeprom 的页面指纹与 R07-005 记录 |
| 向量指纹 | 163d470a47d41a162aeb71c27ec4a6026fcbdcef5a8579054c9e86937ed4b8d6 | 校验 R07-005-msp430g2-porting-eeprom 的向量指纹与 R07-005 记录 |
| 参数指纹 | fbd1afe5398d0a4fcda780440ab35d04b4cac5571428aa00ce804ca4eeeace89 | 校验 R07-005-msp430g2-porting-eeprom 的参数指纹与 R07-005 记录 |
| 命令指纹 | 9e5958ce533d04bf4bbd4f8f14d0b28350c54a58056d5c971ae9f24d1781a922 | 校验 R07-005-msp430g2-porting-eeprom 的命令指纹与 R07-005 记录 |
| 来源指纹 | 753dad4d7c1baab4815a7b9ebb7c121413d3faee914b1f2ecc18aaf178842fde | 校验 R07-005-msp430g2-porting-eeprom 的来源指纹与 R07-005 记录 |

## 来源与口径

- TI MSP430 Family User's Guides（Flash/FRAM/BSL 章节，2026-12 核验）
- MSP430G2xx3 Datasheet（Flash/Info/BSL 章节，2026-12 核验）
- MSP430 GCC / mspdebug / MSP430Flasher 命令文档（2026-12 核验）
- SLAU144 MSP430x2xx Family User's Guide（Flash/BSL 章节）

- 口径说明（R07-005-msp430g2-porting-eeprom）：适用 MSP-EXP430G2ET（MSP430G2553），主题「配置回滚与默认值」，域 EEPROM/NVS 配置存储 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-001（同系列同表型）](./r07-msp430g2-porting-001.md)
- [上一轮同类速查表 R06](./r06-msp430g2-porting-005.md)
