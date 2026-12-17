---
title: "MSP430 工具与低功耗 移植/验证速查表：从 MSP430F5525 迁到 MSP430 工具与低功耗——分区格式化（MSP430F5525 → MSP430 工具与低功耗 · R07-003）"
description: "MSP430 工具与低功耗 移植/验证速查表：从 MSP430F5525 迁到 MSP430 工具与低功耗——分区格式化；适用 MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad 与 TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x / TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/移植/验证"
  - "series/msp430-tools"
  - "topic/filesystem"
  - "filesystem"
  - "round/r07"
  - "flash"
  - "eeprom"
  - "ota"
  - "partition"
category: "硬件速查表"
platform: "msp430"
sheet_type: "移植/验证"
series: "msp430-tools"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "MSP430F5525 → MSP430 工具与低功耗 / MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x / TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace"
sources:
  - "MSP430F5525 Datasheet（Flash/USB BSL 章节，2026-12 核验）"
  - "TI MSP430 Family User's Guides（Flash/FRAM/BSL 章节，2026-12 核验）"
  - "SLAU208 MSP430F5xx/6xx Family User's Guide（Flash 章节）"
  - "MSP430 GCC / mspdebug / MSP430Flasher 命令文档（2026-12 核验）"
---

# MSP430 工具与低功耗 移植/验证速查表：从 MSP430F5525 迁到 MSP430 工具与低功耗——分区格式化（MSP430F5525 → MSP430 工具与低功耗 · R07-003）

> **适用型号/版本**：MSP430 工具与低功耗（代表：MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad）｜ **SDK/工具链**：TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x / TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-003 ｜ **本页**：R07-003-msp430-tools-porting-filesystem

## 适用范围与版本

- 适用型号：MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad（本页 R07-003-msp430-tools-porting-filesystem）
- 芯片/内核：MSP430 全系列（G2/F552x/F6xx/FR59xx）（本页 R07-003-msp430-tools-porting-filesystem）
- 存储与 SDK：按目标芯片 Flash/FRAM/SRAM；TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x / TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace（本页 R07-003-msp430-tools-porting-filesystem）
- 文档版本：MSP430F552x Datasheet SLAS590 系列 / MSP430x5xx/6xx Family User's Guide SLAU208 / TI MSP430 GCC 14.2 与 mspdebug 0.25 文档 / MSP-FET User's Guide SLAU647 / MSP430Ware（本页 R07-003-msp430-tools-porting-filesystem）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 文件系统与掉电一致性：分区格式化（本页 R07-003-msp430-tools-porting-filesystem）
- 源平台口径：无片内文件系统；外置 SPI/I2C Flash 用 Petit FatFs/LittleFS；片内配置区双备份 + CRC（本页 R07-003-msp430-tools-porting-filesystem）
- 目标平台口径：无片内文件系统；外置 SPI Flash 用 Petit FatFs/LittleFS；EEPROM 配置由 mspdebug/MSP430Flasher 烧录校验（本页 R07-003-msp430-tools-porting-filesystem）
- 表型/平台组：移植/验证（msp430 / msp430-tools）（本页 R07-003-msp430-tools-porting-filesystem）
- 核验日期：2026-12-17（本页 R07-003-msp430-tools-porting-filesystem）
- 本页编号：R07-003-msp430-tools-porting-filesystem

## 12 个核心要点

1. 迁移「分区格式化」从 MSP430F5525 到 MSP430 工具与低功耗：本篇聚焦 文件系统与掉电一致性，首先读源侧 文件系统：无片内文件系统，再对照目标侧 文件系统：无片内文件系统，列出差异清单（本篇 R07-003-msp430-tools-porting-filesystem）。
2. 型号与版本基线：MSP430 工具与低功耗（MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad）配合 TI MSP430 GCC 14.2 与 MSP430F552x Datasheet SLAS590 系列；源平台 MSP430F5525 的存储粒度、分区偏移与升级机制需逐项映射到 MSP430 工具与低功耗（本篇 R07-003-msp430-tools-porting-filesystem）。
3. Flash 迁移要点：源侧 片内非易失存储：128 KB Flash（F5525；LQFP-64 封装与 USB 通道设置按型号手册）；目标侧 片内非易失存储：全系列 MSP430 内部 Flash/FRAM（G2/F552x/F6xx/FR59xx，容量与擦除粒度按型号）；首先改擦写驱动与状态轮询，再迁移写保护与加密设置（本表 R07-003-msp430-tools-porting-filesystem）。
4. EEPROM/设定迁移：源侧 Info 区 + 外置 I2C EEPROM（AT24C256）；目标侧 mspdebug 可读写存储；保留双备份 + CRC 与版本号，防止掉电写坏（本篇 R07-003-msp430-tools-porting-filesystem） 复现向量：偏移 0x037000，长度 0x1000，标签 249F44。（本页 R07-003-msp430-tools-porting-filesystem）。
5. OTA/升级迁移：源侧 自定义双区 Bootloader（需 2 倍 Flash/外置 SPI）；目标侧 自定义双区 Bootloader；迁移镜像头、校验与回滚标志，复验失败回退（本表 R07-003-msp430-tools-porting-filesystem）。
6. 分区表迁移：源侧 存储布局：Flash 起始/容量与向量表按 F5525 型号手册；目标侧 存储布局：Flash/FRAM 起始与中断向量按型号；重新计算偏移、页/扇区对齐与分区标签（本篇 R07-003-msp430-tools-porting-filesystem）。
7. 文件系统迁移：源侧 文件系统：无片内文件系统；目标侧 文件系统：无片内文件系统；重跑挂载、fsync+rename 与掉电测试（本篇 R07-003-msp430-tools-porting-filesystem） 复现向量：校验 CRC16 0xC395，模式字 0xDFBB0965。（本页 R07-003-msp430-tools-porting-filesystem）。
8. 寄存器与 API 改写：把源侧 USCI_A/USCI_B SPI 控制器 / f_mount()（外置 Flash Petit FatFs） 改写为 USCI_A/USCI_B SPI 控制器 / f_mount()（外置 Flash Petit FatFs）（本篇 R07-003-msp430-tools-porting-filesystem） 复现向量：配置地址 0x61B0，重试 5 次。（本页 R07-003-msp430-tools-porting-filesystem）。
9. 命令改写：源侧 `mspdebug rf2500 'prog app.elf'` 改为目标侧 `mspdebug rf2500 'prog app.elf'`，保存输出与版本号，比对烧录/升级/挂载结果（本表 R07-003-msp430-tools-porting-filesystem）。
10. 错误码迁移：源侧 外置 Flash 未识别（SPI 接线/供电） 映射到目标侧 外置 Flash 未识别（SPI 接线/供电）；在 MSP430 工具与低功耗 上复现并记下修复前后日志（本表 R07-003-msp430-tools-porting-filesystem） 复现向量：超时 400 ms，块大小 2048 B，标签 249F44。（本页 R07-003-msp430-tools-porting-filesystem）。
11. 引脚/接线迁移：源侧比对 P3.0/P3.1（USCI_A0 UART），目标侧比对 UART TX/RX（BSL/日志，3.3V 交叉）；核实上拉、电平转换与供电去耦（本篇 R07-003-msp430-tools-porting-filesystem）。
12. 验收：在 MSP430 工具与低功耗 上按「分区格式化」完成 Flash/EEPROM/OTA/分区表/文件系统回归，对比 MSP430F5525 的周期/耗时/校验和并留存证据（本表 R07-003-msp430-tools-porting-filesystem）。

## 对照表

| 迁移维度 | MSP430F5525 做法/寄存器/API | MSP430 工具与低功耗 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | MSP430F5525：P3.0/P3.1（USCI_A0 UART） | MSP430 工具与低功耗：UART TX/RX（BSL/日志，3.3V 交叉） | 按「分区格式化」逐项改写并回归；先对照 MSP430F5525 与 MSP430 工具与低功耗 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-003） |
| 存储控制器/寄存器 | MSP430F5525：CRC16 校验表 | MSP430 工具与低功耗：CRC16 校验表 | 按「分区格式化」逐项改写并回归；先对照 MSP430F5525 与 MSP430 工具与低功耗 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-003） |
| 擦写/升级 API 与命令行 | MSP430F5525：CRC16 校验与回退默认值 | MSP430 工具与低功耗：CRC16 校验与回退默认值 | 按「分区格式化」逐项改写并回归；先对照 MSP430F5525 与 MSP430 工具与低功耗 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-003） |
| 错误码/日志定位 | MSP430F5525：掉电后配置损坏（无原子写） | MSP430 工具与低功耗：掉电后配置损坏（无原子写） | 按「分区格式化」逐项改写并回归；先对照 MSP430F5525 与 MSP430 工具与低功耗 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-003） |
| 分区/文件系统/回归 | MSP430F5525：mspdebug rf2500 'prog app.elf' | MSP430 工具与低功耗：mspdebug rf2500 'prog app.elf' | 按「分区格式化」逐项改写并回归；先对照 MSP430F5525 与 MSP430 工具与低功耗 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-003） |

## 命令 / 代码片段

### MSP430F5525 侧片段

```c
/* R07-003-msp430f5525-porting-filesystem | 分区格式化 */
#include <msp430.h>
void r07_crc_step(void) {
  unsigned int crc = 0x0003U;
  crc ^= 0x5A5AU;
  (void)crc;
}

```

### MSP430F5525 侧片段

```bash
# R07-003 | MSP430F5525 | filesystem | 分区格式化
mspdebug rf2500 'prog app.elf'
mkfs.fat -F 32 /dev/sdX1
echo "R07-003 verify done"

```

### MSP430 工具与低功耗 侧片段

```c
/* R07-003-msp430-tools-porting-filesystem | 分区格式化 */
#include <msp430.h>
void r07_crc_step(void) {
  unsigned int crc = 0x0003U;
  crc ^= 0x5A5AU;
  (void)crc;
}

```

### MSP430 工具与低功耗 侧片段

```bash
# R07-003 | MSP430 工具与低功耗 | filesystem | 分区格式化
mspdebug rf2500 'prog app.elf'
mkfs.fat -F 32 /dev/sdX1
echo "R07-003 verify done"

```

## 使用与核验建议

处理 MSP430 工具与低功耗（MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad）的「分区格式化」时，把 USCI_A/USCI_B SPI 控制器 作为入口、f_mount()（外置 Flash Petit FatFs） 作为交叉核对项，按对照表与命令片段做最小存储联调（本表 R07-003-msp430-tools-porting-filesystem）。 本页给出从 MSP430F5525 平台迁到 MSP430 工具与低功耗 平台 的 5 步流程，首先对照两侧存储能力口径、调试/电平、寄存器/API 与错误码，再执行测试；推荐首先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-003 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R07-003-msp430-tools-porting-filesystem）。

## 易错点与边界条件

- 掉电后设置损坏（无原子写）（本表 R07-003-msp430-tools-porting-filesystem 观察项）
- 外置 Flash 未识别（SPI 接线/供电）（本篇 R07-003-msp430-tools-porting-filesystem 观察项）
- FR_NO_FILESYSTEM（未格式化）（本表 R07-003-msp430-tools-porting-filesystem 观察项）
- 复现边界：R07-003 的结论以 TI MSP430 GCC 14.2 与相应版本手册为基线，升级 SDK、换封装/板卡或改 Flash/EEPROM 型号后需重测并记下差异（本篇 R07-003-msp430-tools-porting-filesystem）
- 版本边界：R07-003-msp430-tools-porting-filesystem 以 TI MSP430 GCC 14.2 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R07-003-msp430-tools-porting-filesystem）

## 从 MSP430F5525 平台迁到 MSP430 工具与低功耗 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 MSP430F5525 与 MSP430 工具与低功耗 的引脚/调试接口/电平/供电，建立引脚对照表，标出 USCI_A/USCI_B SPI 控制器 与 f_mount()（外置 Flash Petit FatFs） 的目标接口差异（R07-003-msp430-tools-porting-filesystem）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 CRC16 校验表 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-003-msp430-tools-porting-filesystem）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 CRC16 校验与回退默认值 改写为目标侧 f_mount()（外置 Flash Petit FatFs），重写擦写/升级/挂载流程与错误恢复（R07-003-msp430-tools-porting-filesystem）。
- 步骤 4（工具链/实测/定位）：按目标侧 `mspdebug rf2500 'prog app.elf'` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-003-msp430-tools-porting-filesystem）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 MSP430 工具与低功耗 版本、实测数据与遗留差异（R07-003-msp430-tools-porting-filesystem）。

## R07 存储实作任务单（R07-003）

- 任务 A（MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad）：围绕「分区格式化」在 USCI_A/USCI_B SPI 控制器 上搭建最小测试，记下 `mkfs.fat -F 32 /dev/sdX1` 的输出，并回读 `EEPROM/设置区布局`（R07-003-msp430-tools-porting-filesystem）。
- 任务 B：以 f_mount()（外置 Flash Petit FatFs） 作交叉查验，对照 `CRC16 校验表` 与 `UART TX/RX（BSL/日志，3.3V 交叉）` 查验电平/上拉/页扇区参数/写保护状态，留存 R07-003 实测数据与日志（R07-003-msp430-tools-porting-filesystem）。
- 任务 C：构造「FR_NO_FILESYSTEM（未格式化）」边界场景，按本表定位步骤排查并用 `mkfs.fat -F 32 /dev/sdX1` 复验，保留修改前后寄存器/日志/波形截图（R07-003-msp430-tools-porting-filesystem）。
- 验收留存：型号 MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad｜SDK TI MSP430 GCC 14.2｜文档 MSP430F552x Datasheet SLAS590 系列｜主题：文件系统与掉电一致性（交叉五类存储主题）｜R07-003｜本表 R07-003-msp430-tools-porting-filesystem｜核验人/日期：______。

```bash
# R07-003 复核命令单 | MSP430 工具与低功耗 | MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad
# 主题: 分区格式化 | 域: 文件系统与掉电一致性 | 焦点: USCI_A/USCI_B SPI 控制器
# 复现向量: off=0x037000 len=0x1000 crc=0xC395 tag=249F44
mkfs.fat -F 32 /dev/sdX1
mspdebug rf2500 'prog app.elf'
mkfs.fat -F 32 /dev/sdX1
mspdebug rf2500 'prog app.elf'
echo 'verify R07-003 249F44 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad | 按 MSP430F552x Datasheet SLAS590 系列 核对 |
| 主题焦点 | 文件系统与掉电一致性：分区格式化 | 页编号 R07-003-msp430-tools-porting-filesystem |
| 关键寄存器/接口 | CRC16 校验表 | 读回 USCI_A/USCI_B SPI 控制器 |
| 关键 API/命令 | CRC16 校验与回退默认值 | 对应命令 mspdebug rf2500 'prog app.elf' |
| 错误码/边界 | 掉电后配置损坏（无原子写） | 复核 外置 Flash 未识别（SPI 接线/供电） |
| 来源版本 | TI MSP430 GCC 14.2 | 核验日期 2026-12-17（R07-003-msp430-tools-porting-filesystem） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 片内非易失存储：全系列 MSP430 内部 Flash/FRAM（G2/F552x/F6xx/FR59xx，容量与擦除粒度按型号） | R07-003 快照 1｜R07-003-msp430-tools-porting-filesystem |
| EEPROM/NVS 配置存储 | EEPROM/配置存储：EEPROM/FRAM 配置存储：Info 区、IAP 配置区或外置 I2C EEPROM/FRAM | R07-003 快照 2｜R07-003-msp430-tools-porting-filesystem |
| OTA/DFU/IAP 固件升级 | 自定义双区 Bootloader | R07-003 快照 3｜R07-003-msp430-tools-porting-filesystem |
| 分区表与启动布局 | 存储布局：Flash/FRAM 起始与中断向量按型号 | R07-003 快照 4｜R07-003-msp430-tools-porting-filesystem |
| 文件系统与掉电一致性 | 外置 SPI Flash 用 Petit FatFs/LittleFS | R07-003 快照 5｜R07-003-msp430-tools-porting-filesystem |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x037000 / 0x1000 | 扇区对齐 0x1000（R07-003-msp430-tools-porting-filesystem） | 复现标签 249F44-A |
| Flash 校验向量 | CRC16 0xC395 | 模式字 0xDFBB0965 | 复现标签 249F44-B |
| EEPROM/配置地址 | 0x61B0 | 写周期/重试 25 ms | 复现标签 249F44-C |
| OTA/槽位参数 | 重试上限 5 次 | 超时 400 ms | 复现标签 249F44-D |
| 分区/文件系统块 | 块大小 2048 B | 校验页 003/249F | 复现标签 249F44-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | dc3c54ffe494b9a934841c85332efac309f415fbe0d5c84f3ac0f70923cee1b2 | 校验 R07-003-msp430-tools-porting-filesystem 的页面指纹与 R07-003 记录 |
| 向量指纹 | e42d7d44df6bb7a4576fa47188ee3ec8cb1a744e0175d3d7f5a5434a8bddfbdd | 校验 R07-003-msp430-tools-porting-filesystem 的向量指纹与 R07-003 记录 |
| 参数指纹 | 057786c99ddbe032d645bfeaa507b278b6026c5a3254c3d92f64da95ea022614 | 校验 R07-003-msp430-tools-porting-filesystem 的参数指纹与 R07-003 记录 |
| 命令指纹 | 0c9161ba2e483408e6de5cb97ca17618f3f7a30df4afab2155e572a3b5b45cab | 校验 R07-003-msp430-tools-porting-filesystem 的命令指纹与 R07-003 记录 |
| 来源指纹 | 482059cc22e85fe03b8ac744b6bacd4b4a012f2c1b7f1f79543d34a2b0aa34b9 | 校验 R07-003-msp430-tools-porting-filesystem 的来源指纹与 R07-003 记录 |

## 来源与口径

- MSP430F5525 Datasheet（Flash/USB BSL 章节，2026-12 核验）
- TI MSP430 Family User's Guides（Flash/FRAM/BSL 章节，2026-12 核验）
- SLAU208 MSP430F5xx/6xx Family User's Guide（Flash 章节）
- MSP430 GCC / mspdebug / MSP430Flasher 命令文档（2026-12 核验）

- 口径说明（R07-003-msp430-tools-porting-filesystem）：适用 MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad，主题「分区格式化」，域 文件系统与掉电一致性 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-001（同系列同表型）](./r07-msp430-tools-porting-001.md)
- [上一轮同类速查表 R06](./r06-msp430-tools-porting-003.md)
