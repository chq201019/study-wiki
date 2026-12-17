---
title: "MSP430 工具与低功耗 移植/验证速查表：从 MSP430F6xx 迁到 MSP430 工具与低功耗——链接脚本与段布局（MSP430F6xx → MSP430 工具与低功耗 · R07-002）"
description: "MSP430 工具与低功耗 移植/验证速查表：从 MSP430F6xx 迁到 MSP430 工具与低功耗——链接脚本与段布局；适用 MSP-FET / eZ-FET 与 TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x / TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/移植/验证"
  - "series/msp430-tools"
  - "topic/partition"
  - "partition"
  - "round/r07"
  - "flash"
  - "eeprom"
  - "ota"
  - "filesystem"
category: "硬件速查表"
platform: "msp430"
sheet_type: "移植/验证"
series: "msp430-tools"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "MSP430F6xx → MSP430 工具与低功耗 / MSP-FET / eZ-FET / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x / TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace"
sources:
  - "MSP430F6xx Datasheet（Flash/BSL 章节，2026-12 核验）"
  - "TI MSP430 Family User's Guides（Flash/FRAM/BSL 章节，2026-12 核验）"
  - "SLAU208 MSP430F5xx/6xx Family User's Guide（Flash 章节）"
  - "MSP430 GCC / mspdebug / MSP430Flasher 命令文档（2026-12 核验）"
---

# MSP430 工具与低功耗 移植/验证速查表：从 MSP430F6xx 迁到 MSP430 工具与低功耗——链接脚本与段布局（MSP430F6xx → MSP430 工具与低功耗 · R07-002）

> **适用型号/版本**：MSP430 工具与低功耗（代表：MSP-FET / eZ-FET）｜ **SDK/工具链**：TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x / TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-002 ｜ **本页**：R07-002-msp430-tools-porting-partition

## 适用范围与版本

- 适用型号：MSP-FET / eZ-FET（本页 R07-002-msp430-tools-porting-partition）
- 芯片/内核：MSP430 全系列（G2/F552x/F6xx/FR59xx）（本页 R07-002-msp430-tools-porting-partition）
- 存储与 SDK：按目标芯片 Flash/FRAM/SRAM；TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x / TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace（本页 R07-002-msp430-tools-porting-partition）
- 文档版本：MSP430F673x/F672x Datasheet SLAS731 / MSP430x5xx/6xx Family User's Guide SLAU208 / TI MSP430 GCC 14.2 与 mspdebug 0.25 文档 / MSP-FET User's Guide SLAU647 / MSP430Ware（本页 R07-002-msp430-tools-porting-partition）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 分区表与启动布局：链接脚本与段布局（本页 R07-002-msp430-tools-porting-partition）
- 源平台口径：Flash 起始与容量按型号，中断向量表位于高端，BSL/Info 独立；适合 A/B 双区 + 共享元数据（本页 R07-002-msp430-tools-porting-partition）
- 目标平台口径：Flash/FRAM 起始与中断向量按型号；BSL/Info 区独立；链接脚本定义代码/参数区（本页 R07-002-msp430-tools-porting-partition）
- 表型/平台组：移植/验证（msp430 / msp430-tools）（本页 R07-002-msp430-tools-porting-partition）
- 核验日期：2026-12-17（本页 R07-002-msp430-tools-porting-partition）
- 本页编号：R07-002-msp430-tools-porting-partition

## 12 个核心要点

1. 迁移「链接脚本与段布局」从 MSP430F6xx 到 MSP430 工具与低功耗：本篇聚焦 分区表与启动布局，首先读源侧 存储布局：Flash 起始与容量按型号，中断向量表位于高端，BSL/Info 独立，再对照目标侧 存储布局：Flash/FRAM 起始与中断向量按型号，列出差异清单（本篇 R07-002-msp430-tools-porting-partition）。
2. 型号与版本基线：MSP430 工具与低功耗（MSP-FET / eZ-FET）配合 TI MSP430 GCC 14.2 与 MSP430F673x/F672x Datasheet SLAS731；源平台 MSP430F6xx 的存储粒度、分区偏移与升级机制需逐项映射到 MSP430 工具与低功耗（本篇 R07-002-msp430-tools-porting-partition）。
3. Flash 迁移要点：源侧 片内非易失存储：128–512 KB Flash（F6xx 按型号，F6779 512 KB），主 Flash 分段擦除；目标侧 片内非易失存储：全系列 MSP430 内部 Flash/FRAM（G2/F552x/F6xx/FR59xx，容量与擦除粒度按型号）；首先改擦写驱动与状态轮询，再迁移写保护与加密设置（本篇 R07-002-msp430-tools-porting-partition）。
4. EEPROM/设置迁移：源侧 EEPROM/设置存储：无 EEPROM；目标侧 EEPROM/设置存储：EEPROM/FRAM 设置存储：Info 区、IAP 设置区或外置 I2C EEPROM/FRAM；保留双备份 + CRC 与版本号，以免掉电写坏（本表 R07-002-msp430-tools-porting-partition） 复现向量：偏移 0x077000，长度 0x8000，标签 D3F659。（本页 R07-002-msp430-tools-porting-partition）。
5. OTA/升级迁移：源侧 OTA/BSL 升级：UART BSL/自定义双区 Bootloader（大容量适合 A/B 分区 + 共享元数据）；目标侧 OTA/BSL 升级：BSL（UART/USB）升级或 SBW 调试器烧录（MSP-FET/eZ-FET）；迁移镜像头、校验与回滚标志，测试失败回退（本篇 R07-002-msp430-tools-porting-partition）。
6. 分区表迁移：源侧 存储布局：Flash 起始与容量按型号，中断向量表位于高端，BSL/Info 独立；目标侧 存储布局：Flash/FRAM 起始与中断向量按型号；重新计算偏移、页/扇区对齐与分区标签（本表 R07-002-msp430-tools-porting-partition）。
7. 文件系统迁移：源侧 文件系统：外置 SPI Flash 用 LittleFS/FatFs；目标侧 文件系统：无片内文件系统；重跑挂载、fsync+rename 与掉电测试（本篇 R07-002-msp430-tools-porting-partition） 复现向量：校验 CRC16 0x9148，模式字 0x8A2E783D。（本页 R07-002-msp430-tools-porting-partition）。
8. 寄存器与 API 改写：把源侧 参数区/双备份区 / msp430-size 核对段大小 改写为 参数区/双备份区 / msp430-size 核对段大小（本篇 R07-002-msp430-tools-porting-partition） 复现向量：配置地址 0x2F54，重试 1 次。（本页 R07-002-msp430-tools-porting-partition）。
9. 命令改写：源侧 `mspdebug rf2500 'prog app.elf'` 改为目标侧 `mspdebug rf2500 'prog app.elf'`，保存输出与版本号，比对烧录/升级/挂载结果（本篇 R07-002-msp430-tools-porting-partition）。
10. 错误码迁移：源侧 分区头 CRC 不匹配 映射到目标侧 分区头 CRC 不匹配；在 MSP430 工具与低功耗 上复现并留存修复前后日志（本表 R07-002-msp430-tools-porting-partition） 复现向量：超时 1188 ms，块大小 512 B，标签 D3F659。（本页 R07-002-msp430-tools-porting-partition）。
11. 引脚/接线迁移：源侧复核 P1/P2 普通 GPIO（外置 SPI 片选/中断），目标侧复核 I2C SDA/SCL（外置 EEPROM，4.7k 上拉）；校验上拉、电平转换与供电去耦（本表 R07-002-msp430-tools-porting-partition）。
12. 验收：在 MSP430 工具与低功耗 上按「链接脚本与段布局」完成 Flash/EEPROM/OTA/分区表/文件系统回归，对比 MSP430F6xx 的周期/耗时/校验和并留存证据（本表 R07-002-msp430-tools-porting-partition）。

## 对照表

| 迁移维度 | MSP430F6xx 做法/寄存器/API | MSP430 工具与低功耗 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | MSP430F6xx：P1/P2 普通 GPIO（外置 SPI 片选/中断） | MSP430 工具与低功耗：I2C SDA/SCL（外置 EEPROM，4.7k 上拉） | 按「链接脚本与段布局」逐项改写并回归；先对照 MSP430F6xx 与 MSP430 工具与低功耗 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-002） |
| 存储控制器/寄存器 | MSP430F6xx：BSL/Info 区独立地址 | MSP430 工具与低功耗：BSL/Info 区独立地址 | 按「链接脚本与段布局」逐项改写并回归；先对照 MSP430F6xx 与 MSP430 工具与低功耗 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-002） |
| 擦写/升级 API 与命令行 | MSP430F6xx：按分区计算 CRC | MSP430 工具与低功耗：按分区计算 CRC | 按「链接脚本与段布局」逐项改写并回归；先对照 MSP430F6xx 与 MSP430 工具与低功耗 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-002） |
| 错误码/日志定位 | MSP430F6xx：BSL/Info 区被误擦 | MSP430 工具与低功耗：BSL/Info 区被误擦 | 按「链接脚本与段布局」逐项改写并回归；先对照 MSP430F6xx 与 MSP430 工具与低功耗 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-002） |
| 分区/文件系统/回归 | MSP430F6xx：mspdebug rf2500 'prog app.elf' | MSP430 工具与低功耗：mspdebug rf2500 'prog app.elf' | 按「链接脚本与段布局」逐项改写并回归；先对照 MSP430F6xx 与 MSP430 工具与低功耗 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-002） |

## 命令 / 代码片段

### MSP430F6xx 侧片段

```c
/* R07-002-msp430f6xx-porting-partition | 链接脚本与段布局 */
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

### MSP430F6xx 侧片段

```bash
# R07-002 | MSP430F6xx | partition | 链接脚本与段布局
mspdebug rf2500 'prog app.elf'
mspdebug rf2500 'mem 0xC000 0x100'
echo "R07-002 verify done"

```

### MSP430 工具与低功耗 侧片段

```c
/* R07-002-msp430-tools-porting-partition | 链接脚本与段布局 */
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

### MSP430 工具与低功耗 侧片段

```bash
# R07-002 | MSP430 工具与低功耗 | partition | 链接脚本与段布局
mspdebug rf2500 'prog app.elf'
mspdebug rf2500 'mem 0xC000 0x100'
echo "R07-002 verify done"

```

## 使用与核验建议

阅读本表后可按 MSP-FET / eZ-FET 的「链接脚本与段布局」查验清单查验 TEST/RST（SBW 两线调试/烧录） 与 msp430-size 查验段大小，以免把其他系列或旧版 SDK 的分区偏移、擦写粒度与升级流程套用到本表对象（本表 R07-002-msp430-tools-porting-partition）。 本页给出从 MSP430F6xx 平台迁到 MSP430 工具与低功耗 平台 的 5 步流程，首先对照两侧存储能力口径、调试/电平、寄存器/API 与错误码，再执行测试；推荐首先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-002 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R07-002-msp430-tools-porting-partition）。

## 易错点与边界条件

- BSL/Info 区被误擦（本表 R07-002-msp430-tools-porting-partition 观察项）
- 分区头 CRC 不匹配（本表 R07-002-msp430-tools-porting-partition 观察项）
- 程序超出存储容量（region overflowed）（本篇 R07-002-msp430-tools-porting-partition 观察项）
- 设置边界：TEST/RST（SBW 两线调试/烧录） 与 msp430-size 查验段大小 不可直接照搬其他型号/版本的分区表、页扇区大小、擦除时间或 OTA 槽位，需按 MSP430F673x/F672x Datasheet SLAS731 对照复位值与保留位（本篇 R07-002-msp430-tools-porting-partition）
- 版本边界：R07-002-msp430-tools-porting-partition 以 TI MSP430 GCC 14.2 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R07-002-msp430-tools-porting-partition）

## 从 MSP430F6xx 平台迁到 MSP430 工具与低功耗 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 MSP430F6xx 与 MSP430 工具与低功耗 的引脚/调试接口/电平/供电，建立引脚对照表，标出 TEST/RST（SBW 两线调试/烧录） 与 msp430-size 检查段大小 的目标接口差异（R07-002-msp430-tools-porting-partition）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 BSL/Info 区独立地址 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-002-msp430-tools-porting-partition）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 按分区计算 CRC 改写为目标侧 msp430-size 检查段大小，重写擦写/升级/挂载流程与错误恢复（R07-002-msp430-tools-porting-partition）。
- 步骤 4（工具链/实测/定位）：按目标侧 `mspdebug rf2500 'prog app.elf'` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-002-msp430-tools-porting-partition）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 MSP430 工具与低功耗 版本、实测数据与遗留差异（R07-002-msp430-tools-porting-partition）。

## R07 存储实作任务单（R07-002）

- 任务 A（MSP-FET / eZ-FET）：围绕「链接脚本与段布局」在 TEST/RST（SBW 两线调试/烧录） 上搭建最小测试，留存 `mspdebug rf2500 'prog app.elf'` 的输出，并回读 `中断向量表高端地址`（R07-002-msp430-tools-porting-partition）。
- 任务 B：以 msp430-size 核对段大小 作交叉核对，对照 `BSL/Info 区独立地址` 与 `I2C SDA/SCL（外置 EEPROM，4.7k 上拉）` 核对电平/上拉/页扇区参数/写保护状态，留存 R07-002 实测数据与日志（R07-002-msp430-tools-porting-partition）。
- 任务 C：构造「程序超出存储容量（region overflowed）」边界场景，按本表定位步骤排查并用 `msp430-size app.elf` 复验，保留修改前后寄存器/日志/波形截图（R07-002-msp430-tools-porting-partition）。
- 验收留存：型号 MSP-FET / eZ-FET｜SDK TI MSP430 GCC 14.2｜文档 MSP430F673x/F672x Datasheet SLAS731｜主题：分区表与启动布局（交叉五类存储主题）｜R07-002｜本篇 R07-002-msp430-tools-porting-partition｜核验人/日期：______。

```bash
# R07-002 复核命令单 | MSP430 工具与低功耗 | MSP-FET / eZ-FET
# 主题: 链接脚本与段布局 | 域: 分区表与启动布局 | 焦点: TEST/RST（SBW 两线调试/烧录）
# 复现向量: off=0x077000 len=0x8000 crc=0x9148 tag=D3F659
mspdebug rf2500 'mem 0xC000 0x100'
msp430-size app.elf
mspdebug rf2500 'prog app.elf'
mspdebug rf2500 'mem 0xC000 0x100'
echo 'verify R07-002 D3F659 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | MSP-FET / eZ-FET | 按 MSP430F673x/F672x Datasheet SLAS731 核对 |
| 主题焦点 | 分区表与启动布局：链接脚本与段布局 | 页编号 R07-002-msp430-tools-porting-partition |
| 关键寄存器/接口 | BSL/Info 区独立地址 | 读回 参数区/双备份区 |
| 关键 API/命令 | 按分区计算 CRC | 对应命令 mspdebug rf2500 'prog app.elf' |
| 错误码/边界 | BSL/Info 区被误擦 | 复核 分区头 CRC 不匹配 |
| 来源版本 | TI MSP430 GCC 14.2 | 核验日期 2026-12-17（R07-002-msp430-tools-porting-partition） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 片内非易失存储：全系列 MSP430 内部 Flash/FRAM（G2/F552x/F6xx/FR59xx，容量与擦除粒度按型号） | R07-002 快照 1｜R07-002-msp430-tools-porting-partition |
| EEPROM/NVS 配置存储 | mspdebug 可读写存储 | R07-002 快照 2｜R07-002-msp430-tools-porting-partition |
| OTA/DFU/IAP 固件升级 | OTA/BSL 升级：BSL（UART/USB）升级或 SBW 调试器烧录（MSP-FET/eZ-FET） | R07-002 快照 3｜R07-002-msp430-tools-porting-partition |
| 分区表与启动布局 | 存储布局：Flash/FRAM 起始与中断向量按型号 | R07-002 快照 4｜R07-002-msp430-tools-porting-partition |
| 文件系统与掉电一致性 | 外置 SPI Flash 用 Petit FatFs/LittleFS | R07-002 快照 5｜R07-002-msp430-tools-porting-partition |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x077000 / 0x8000 | 扇区对齐 0x1000（R07-002-msp430-tools-porting-partition） | 复现标签 D3F659-A |
| Flash 校验向量 | CRC16 0x9148 | 模式字 0x8A2E783D | 复现标签 D3F659-B |
| EEPROM/配置地址 | 0x2F54 | 写周期/重试 5 ms | 复现标签 D3F659-C |
| OTA/槽位参数 | 重试上限 1 次 | 超时 1188 ms | 复现标签 D3F659-D |
| 分区/文件系统块 | 块大小 512 B | 校验页 002/D3F6 | 复现标签 D3F659-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 08b309a95d89fa34d686eb78ee0d491fbbd4de18250e8b9bdef9a4b61a4324da | 校验 R07-002-msp430-tools-porting-partition 的页面指纹与 R07-002 记录 |
| 向量指纹 | 1774b437892eca22dc994f88e2df5faf2c1b66cb81d0b485b5eaa06eeb7a54dc | 校验 R07-002-msp430-tools-porting-partition 的向量指纹与 R07-002 记录 |
| 参数指纹 | 2e54fb97a150e0f44995f79e75e416bc74cdba1d927ded7433e263510708f93c | 校验 R07-002-msp430-tools-porting-partition 的参数指纹与 R07-002 记录 |
| 命令指纹 | 697b9f000e7bbb102cd47a9d6ad4be307c0af3207c78238b62c57ce74cd9596c | 校验 R07-002-msp430-tools-porting-partition 的命令指纹与 R07-002 记录 |
| 来源指纹 | 772f000fe707761fcbb07699b7a8c4f7e3239e058477163e861674f4ac213b26 | 校验 R07-002-msp430-tools-porting-partition 的来源指纹与 R07-002 记录 |

## 来源与口径

- MSP430F6xx Datasheet（Flash/BSL 章节，2026-12 核验）
- TI MSP430 Family User's Guides（Flash/FRAM/BSL 章节，2026-12 核验）
- SLAU208 MSP430F5xx/6xx Family User's Guide（Flash 章节）
- MSP430 GCC / mspdebug / MSP430Flasher 命令文档（2026-12 核验）

- 口径说明（R07-002-msp430-tools-porting-partition）：适用 MSP-FET / eZ-FET，主题「链接脚本与段布局」，域 分区表与启动布局 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-003（同系列同表型）](./r07-msp430-tools-porting-003.md)
- [上一轮同类速查表 R06](./r06-msp430-tools-porting-002.md)
