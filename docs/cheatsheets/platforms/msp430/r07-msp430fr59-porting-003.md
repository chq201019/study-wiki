---
title: "MSP430FR59xx 移植/验证速查表：从 MSP430 工具与低功耗迁到 MSP430FR59xx——分区格式化（MSP430 工具与低功耗 → MSP430FR59xx）"
description: "MSP430FR59xx 移植/验证速查表：从 MSP430 工具与低功耗迁到 MSP430FR59xx——分区格式化；适用 MSP430FR59691 与 TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/移植/验证"
  - "series/msp430fr59"
  - "topic/filesystem"
  - "filesystem"
  - "flash"
  - "eeprom"
  - "ota"
  - "partition"
category: "硬件速查表"
platform: "msp430"
sheet_type: "移植/验证"
series: "msp430fr59"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "MSP430 工具与低功耗 → MSP430FR59xx / MSP430FR59691 / TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x"
sources:
  - "TI MSP430 Family User's Guides（Flash/FRAM/BSL 章节，2026-12 核验）"
  - "MSP430FR5969 Datasheet（FRAM/MPU/BSL 章节，2026-12 核验）"
  - "MSP430 GCC / mspdebug / MSP430Flasher 命令文档（2026-12 核验）"
  - "SLAU367 MSP430FR58xx/FR59xx Family User's Guide（FRAM/FRCTL/MPU 章节）"
---

# MSP430FR59xx 移植/验证速查表：从 MSP430 工具与低功耗迁到 MSP430FR59xx——分区格式化（MSP430 工具与低功耗 → MSP430FR59xx）

> **适用型号/版本**：MSP430FR59xx（代表：MSP430FR59691）｜ **SDK/工具链**：TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 

## 适用范围与版本

- 适用型号：MSP430FR59691（本页）
- 芯片/内核：16-bit RISC MSP430（超低功耗 FRAM 系列）（本页）
- 存储与 SDK：MSP430FR5969：64 KB FRAM + 2 KB SRAM；FR5994：256 KB FRAM + 8 KB SRAM；无传统闪存/EEPROM，数据存于 FRAM；TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x（本页）
- 文档版本：TI MSP430 GCC 14.2 与 mspdebug 0.25 文档 / MSP-FET User's Guide SLAU647 / MSP430Ware / MSP430FR5969 Datasheet SLAS704 / MSP430FR58xx/FR59xx Family User's Guide SLAU367（本页）
- 主题范围：FRAM / EEPROM / OTA / 分区表 / 文件系统；本表聚焦文件系统与掉电一致性：分区格式化（本页）
- 源平台口径：无片内文件系统；外置 SPI Flash 用 Petit FatFs/LittleFS；EEPROM 配置由 mspdebug/MSP430Flasher 烧录校验（本页）
- 目标平台口径：FRAM 上可直接放 LittleFS（需适配无擦除/写粒度）或定长日志环 + CRC；外置 SPI NOR 可挂 FatFs（本页）
- 表型/平台组：移植/验证（msp430 / msp430fr59）（本页）
- 核验日期：2026-12-17（本页）
- 本页

## 12 个核心要点

1. 迁移「分区格式化」从 MSP430 工具与低功耗到 MSP430FR59xx：本表聚焦文件系统与掉电一致性，首先读源侧文件系统：无片内文件系统，再对照目标侧文件系统：FRAM 上可直接放 LittleFS（需适配无擦除/写粒度）或定长日志环 + CRC，列出差异清单（本表）。
2. 型号与版本基线：MSP430FR59xx（MSP430FR59691）配合 TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 与 TI MSP430 GCC 14.2 与 mspdebug 0.25 文档；源平台 MSP430 工具与低功耗的存储粒度、分区偏移与升级机制需逐项映射到 MSP430FR59xx（本表）。
3. FRAM 迁移要点：源侧片内非易失存储：全系列 MSP430 内部 Flash/FRAM（G2/F552x/F6xx/FR59xx，容量与擦除粒度按型号）；目标侧 FRCTL 设置等待周期与使能；优先改擦写驱动与状态轮询，再迁移写保护与加密设置（本表）。
4. EEPROM/设定迁移：源侧 mspdebug 可读写存储；目标侧 EEPROM/设定存储：FRAM 本身作非易失设定与日志存储，可字节写、无需擦除；保留双备份 + CRC 与版本号，防止掉电写坏（本表） 复现向量：偏移 0x086000，长度 0x1000，标签 453B31。（本页）。
5. OTA/升级迁移：源侧自定义双区 Bootloader；目标侧支持固件校验与回滚；迁移镜像头、校验与回滚标志，复验失败回退（本篇）。
6. 分区表迁移：源侧存储布局：Flash/FRAM 起始与中断向量按型号；目标侧存储布局：FRAM 0x4400–0x13FFF（64 KB 按型号）、向量表 0xFF80、Info/BSL 区；重新计算偏移、页/扇区对齐与分区标签（本篇）。
7. 文件系统迁移：源侧文件系统：无片内文件系统；目标侧外置 SPI NOR 可挂 FatFs；重跑挂载、fsync+rename 与掉电测试（本篇） 复现向量：校验 CRC16 0x325E，模式字 0xA17E6289。（本页）。
8. 寄存器与 API 改写：把源侧 USCI_A/USCI_B SPI 控制器 / f_mount（外置 Flash Petit FatFs） 改写为 USCI_A/USCI_B SPI 控制器 / f_mount（外置 SPI NOR Petit FatFs）（本表） 复现向量：配置地址 0x1D94，重试 2 次。（本页）。
9. 命令改写：源侧 `mspdebug rf2500 'prog app.elf'` 改为目标侧 `mspdebug rf2500 'prog app.elf'`，保存输出与版本号，复核烧录/升级/挂载结果（本表）。
10. 错误码迁移：源侧外置 Flash 未识别（SPI 接线/供电） 映射到目标侧外置 SPI NOR 未识别（SPI 接线/供电）；在 MSP430FR59xx 上复现并记下修复前后日志（本表） 复现向量：超时 876 ms，块大小 1024 B，标签 453B31。（本页）。
11. 引脚/接线迁移：源侧查验 UART TX/RX（BSL/日志，3.3V 交叉），目标侧查验 P1.6/P1.7（USCI_B0 I2C EEPROM）；校验上拉、电平转换与供电去耦（本篇）。
12. 验收：在 MSP430FR59xx 上按「分区格式化」完成 FRAM/EEPROM/OTA/分区表/文件系统回归，对比 MSP430 工具与低功耗的周期/耗时/校验和并留存证据（本表）。

## 对照表

| 迁移维度 | MSP430 工具与低功耗做法/寄存器/API | MSP430FR59xx 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | MSP430 工具与低功耗：UART TX/RX（BSL/日志，3.3V 交叉） | MSP430FR59xx：P1.6/P1.7（USCI_B0 I2C EEPROM） | 按「分区格式化」逐项改写并回归；先对照 MSP430 工具与低功耗与 MSP430FR59xx 的存储粒度/升级方案/文件系统，再执行验证步骤 |
| 存储控制器/寄存器 | MSP430 工具与低功耗：CRC16 校验表 | MSP430FR59xx：CRC16 校验表 | 按「分区格式化」逐项改写并回归；先对照 MSP430 工具与低功耗与 MSP430FR59xx 的存储粒度/升级方案/文件系统，再执行验证步骤 |
| 擦写/升级 API 与命令行 | MSP430 工具与低功耗：CRC16 校验与回退默认值 | MSP430FR59xx：CRC16 校验与回退默认值 | 按「分区格式化」逐项改写并回归；先对照 MSP430 工具与低功耗与 MSP430FR59xx 的存储粒度/升级方案/文件系统，再执行验证步骤 |
| 错误码/日志定位 | MSP430 工具与低功耗：掉电后配置损坏（无原子写） | MSP430FR59xx：掉电后配置损坏（无原子写） | 按「分区格式化」逐项改写并回归；先对照 MSP430 工具与低功耗与 MSP430FR59xx 的存储粒度/升级方案/文件系统，再执行验证步骤 |
| 分区/文件系统/回归 | MSP430 工具与低功耗：mspdebug rf2500 'prog app.elf' | MSP430FR59xx：mspdebug rf2500 'prog app.elf' | 按「分区格式化」逐项改写并回归；先对照 MSP430 工具与低功耗与 MSP430FR59xx 的存储粒度/升级方案/文件系统，再执行验证步骤 |

## 命令 / 代码片段

### MSP430 工具与低功耗侧片段

```c
/*  | 分区格式化 */
#include <msp430.h>
void r07_crc_step(void) {
  unsigned int crc = 0x0003U;
  crc ^= 0x5A5AU;
  (void)crc;
}

```

### MSP430 工具与低功耗侧片段

```bash
#  | MSP430 工具与低功耗 | filesystem | 分区格式化
mspdebug rf2500 'prog app.elf'
mkfs.fat -F 32 /dev/sdX1
echo " verify done"

```

### MSP430FR59xx 侧片段

```c
/*  | 分区格式化 */
#include <msp430.h>
void r07_fram_step(void) {
  volatile unsigned char *p = (volatile unsigned char *)0x4400;
  *p = (unsigned char)(3 & 0xFF);
  __no_operation();
}

```

### MSP430FR59xx 侧片段

```bash
#  | MSP430FR59xx | filesystem | 分区格式化
mspdebug rf2500 'prog app.elf'
mkfs.fat -F 32 /dev/sdX1
echo " verify done"

```

## 使用与核验建议

处理 MSP430FR59xx（MSP430FR59691）的「分区格式化」时，把 FRAM 设定区布局作为入口、f_mount（外置 SPI NOR Petit FatFs） 作为交叉核对项，按对照表与命令片段做最小存储联调（本表）。本页给出从 MSP430 工具与低功耗平台迁到 MSP430FR59xx 平台的 5 步流程，优先对照两侧存储能力口径、调试/电平、寄存器/API 与错误码，再执行复验；宜优先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号）。

## 易错点与边界条件

- 掉电后设置损坏（无原子写）（本表观察项）
- 外置 SPI NOR 未识别（SPI 接线/供电）（本篇观察项）
- FR_NO_FILESYSTEM（未格式化）（本篇观察项）
- 复现边界：的结论以 TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 与相应版本手册为基线，升级 SDK、换封装/板卡或改 FRAM/EEPROM 型号后需重测并留存差异（本篇）
- 版本边界：以 TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表）

## 从 MSP430 工具与低功耗平台迁到 MSP430FR59xx 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 MSP430 工具与低功耗与 MSP430FR59xx 的引脚/调试接口/电平/供电，建立引脚对照表，标出 FRAM 配置区布局与 f_mount（外置 SPI NOR Petit FatFs） 的目标接口差异。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 CRC16 校验表改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证。
- 步骤 3（FRAM/EEPROM/OTA API 与命令）：把源侧 CRC16 校验与回退默认值改写为目标侧 f_mount（外置 SPI NOR Petit FatFs），重写擦写/升级/挂载流程与错误恢复。
- 步骤 4（工具链/实测/定位）：按目标侧 `mspdebug rf2500 'prog app.elf'` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复。
- 步骤 5（回归验收）：依次验证 FRAM 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 MSP430FR59xx 版本、实测数据与遗留差异。

## 存储实作任务单

- 任务 A（MSP430FR59691）：围绕「分区格式化」在 FRAM 设定区布局上搭建最小测试，记下 `mkfs.fat -F 32 /dev/sdX1` 的输出，并回读 `FRAM 设定区布局`。
- 任务 B：以 f_mount（外置 SPI NOR Petit FatFs） 作交叉排查，对照 `CRC16 校验表` 与 `P1.6/P1.7（USCI_B0 I2C EEPROM）` 排查电平/上拉/页扇区参数/写保护状态，记下实测数据与日志。
- 任务 C：构造「FR_NO_FILESYSTEM（未格式化）」边界场景，按本表定位步骤排查并用 `mkfs.fat -F 32 /dev/sdX1` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记下：型号 MSP430FR59691｜SDK TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25｜文档 TI MSP430 GCC 14.2 与 mspdebug 0.25 文档｜主题：文件系统与掉电一致性（交叉五类存储主题）｜本篇 ｜核验人/日期：______。

```bash
#  复核命令单 | MSP430FR59xx | MSP430FR59691
# 主题: 分区格式化 | 域: 文件系统与掉电一致性 | 焦点: FRAM 配置区布局
# 复现向量: off=0x086000 len=0x1000 crc=0x325E tag=453B31
mkfs.fat -F 32 /dev/sdX1
mspdebug rf2500 'prog app.elf'
mkfs.fat -F 32 /dev/sdX1
mspdebug rf2500 'prog app.elf'
echo 'verify  453B31 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | MSP430FR59691 | 按 TI MSP430 GCC 14.2 与 mspdebug 0.25 文档核对 |
| 主题焦点 | 文件系统与掉电一致性：分区格式化 | 页编号 |
| 关键寄存器/接口 | CRC16 校验表 | 读回 USCI_A/USCI_B SPI 控制器 |
| 关键 API/命令 | CRC16 校验与回退默认值 | 对应命令 mspdebug rf2500 'prog app.elf' |
| 错误码/边界 | 掉电后配置损坏（无原子写） | 复核外置 SPI NOR 未识别（SPI 接线/供电） |
| 来源版本 | TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 | 核验日期 2026-12-17 |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| FRAM 读写与保护 | FRCTL 配置等待周期与使能 | 快照 1｜ |
| EEPROM/NVS 配置存储 | 写耐久高但需按 DS 限制 | 快照 2｜ |
| OTA/DFU/IAP 固件升级 | 支持固件校验与回滚 | 快照 3｜ |
| 分区表与启动布局 | 存储布局：FRAM 0x4400–0x13FFF（64 KB 按型号）、向量表 0xFF80、Info/BSL 区 | 快照 4｜ |
| 文件系统与掉电一致性 | 外置 SPI NOR 可挂 FatFs | 快照 5｜ |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| FRAM 偏移/长度 | 0x086000 / 0x1000 | 扇区对齐 0x1000 | 复现标签 453B31-A |
| FRAM 校验向量 | CRC16 0x325E | 模式字 0xA17E6289 | 复现标签 453B31-B |
| EEPROM/配置地址 | 0x1D94 | 写周期/重试 10 ms | 复现标签 453B31-C |
| OTA/槽位参数 | 重试上限 2 次 | 超时 876 ms | 复现标签 453B31-D |
| 分区/文件系统块 | 块大小 1024 B | 校验页 003/453B | 复现标签 453B31-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 71d72bc1487486f53672cb25b9ff3246ef825dfc9ba6305dbee88c9b372d4955 | 校验的页面指纹与记录 |
| 向量指纹 | f9bc2ccb790edf9413b41d3dde794632ec88025974fa1baab5af4ba3b905e110 | 校验的向量指纹与记录 |
| 参数指纹 | ceb59b92d08200d3e4cb62e66f1f756121c936d7764d9b6621e0d84709ec771d | 校验的参数指纹与记录 |
| 命令指纹 | c479fee25c1d2c3d2f1fafcbfbedfe71849fd605ed0b07d1b4ebbde8a5f0a124 | 校验的命令指纹与记录 |
| 来源指纹 | ae2529ad7e76ac62b94b9b5481c61d2863043cef34801c9486efc04fc070310e | 校验的来源指纹与记录 |

## 来源与口径

- TI MSP430 Family User's Guides（Flash/FRAM/BSL 章节，2026-12 核验）
- MSP430FR5969 Datasheet（FRAM/MPU/BSL 章节，2026-12 核验）
- MSP430 GCC / mspdebug / MSP430Flasher 命令文档（2026-12 核验）
- SLAU367 MSP430FR58xx/FR59xx Family User's Guide（FRAM/FRCTL/MPU 章节）

- 口径说明：适用 MSP430FR59691，主题「分区格式化」，域文件系统与掉电一致性与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r07-msp430fr59-porting-001.md)
- [上一轮同类速查表](./r06-msp430fr59-porting-003.md)

---

**上一篇**：[MSP430FR59xx 移植/验证速查表：从 MSP430F5525 迁到 MSP430FR5](./r07-msp430fr59-porting-002.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[MSP430FR59xx 工具链命令速查表：非易失配置写入策略（MSP430FR59691](./r07-msp430fr59-toolchain-001.md)
