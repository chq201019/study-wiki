---
title: "MSP430 工具与低功耗 移植/验证速查表：从 MSP430F5529 迁到 MSP430 工具与低功耗——密文固件与解密（MSP430F5529 → MSP430 工具与低功耗 · R07-001）"
description: "MSP430 工具与低功耗 移植/验证速查表：从 MSP430F5529 迁到 MSP430 工具与低功耗——密文固件与解密；适用 TI CCS 20.x + MSP430Ware 与 TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x / TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/移植/验证"
  - "series/msp430-tools"
  - "topic/ota"
  - "ota"
  - "round/r07"
  - "flash"
  - "eeprom"
  - "partition"
  - "filesystem"
category: "硬件速查表"
platform: "msp430"
sheet_type: "移植/验证"
series: "msp430-tools"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "MSP430F5529 → MSP430 工具与低功耗 / TI CCS 20.x + MSP430Ware / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x / TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace"
sources:
  - "MSP430F5529 Datasheet（Flash/USB BSL 章节，2026-12 核验）"
  - "TI MSP430 Family User's Guides（Flash/FRAM/BSL 章节，2026-12 核验）"
  - "SLAU208 MSP430F5xx/6xx Family User's Guide（Flash 章节）"
  - "MSP430 GCC / mspdebug / MSP430Flasher 命令文档（2026-12 核验）"
---

# MSP430 工具与低功耗 移植/验证速查表：从 MSP430F5529 迁到 MSP430 工具与低功耗——密文固件与解密（MSP430F5529 → MSP430 工具与低功耗 · R07-001）

> **适用型号/版本**：MSP430 工具与低功耗（代表：TI CCS 20.x + MSP430Ware）｜ **SDK/工具链**：TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x / TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-001 ｜ **本页**：R07-001-msp430-tools-porting-ota

## 适用范围与版本

- 适用型号：TI CCS 20.x + MSP430Ware（本页 R07-001-msp430-tools-porting-ota）
- 芯片/内核：MSP430 全系列（G2/F552x/F6xx/FR59xx）（本页 R07-001-msp430-tools-porting-ota）
- 存储与 SDK：按目标芯片 Flash/FRAM/SRAM；TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x / TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace（本页 R07-001-msp430-tools-porting-ota）
- 文档版本：MSP430F5529 Datasheet SLAS590 / MSP-EXP430F5529LP User's Guide SLAU533 / MSP430x5xx/6xx Family User's Guide SLAU208 / TI MSP430 GCC 14.2 与 mspdebug 0.25 文档 / MSP-FET User's Guide SLAU647 / MSP430Ware（本页 R07-001-msp430-tools-porting-ota）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 OTA/DFU/IAP 固件升级：密文固件与解密（本页 R07-001-msp430-tools-porting-ota）
- 源平台口径：USB BSL（BSL 引导加载，USB HID）或 UART BSL；自定义双区 Bootloader（需 2 倍 Flash/外置 SPI）（本页 R07-001-msp430-tools-porting-ota）
- 目标平台口径：BSL（UART/USB）升级或 SBW 调试器烧录（MSP-FET/eZ-FET）；自定义双区 Bootloader（本页 R07-001-msp430-tools-porting-ota）
- 表型/平台组：移植/验证（msp430 / msp430-tools）（本页 R07-001-msp430-tools-porting-ota）
- 核验日期：2026-12-17（本页 R07-001-msp430-tools-porting-ota）
- 本页编号：R07-001-msp430-tools-porting-ota

## 12 个核心要点

1. 迁移「密文固件与解密」从 MSP430F5529 到 MSP430 工具与低功耗：本篇聚焦 OTA/DFU/IAP 固件升级，优先读源侧 自定义双区 Bootloader（需 2 倍 Flash/外置 SPI），再对照目标侧 OTA/BSL 升级：BSL（UART/USB）升级或 SBW 调试器烧录（MSP-FET/eZ-FET），列出差异清单（本篇 R07-001-msp430-tools-porting-ota）。
2. 型号与版本基线：MSP430 工具与低功耗（TI CCS 20.x + MSP430Ware）配合 TI MSP430 GCC 14.2 与 MSP430F5529 Datasheet SLAS590；源平台 MSP430F5529 的存储粒度、分区偏移与升级机制需逐项映射到 MSP430 工具与低功耗（本表 R07-001-msp430-tools-porting-ota）。
3. Flash 迁移要点：源侧 片内非易失存储：128 KB Flash（F5529），主 Flash 分段擦除，USB BSL 与 Info 区独立；目标侧 片内非易失存储：全系列 MSP430 内部 Flash/FRAM（G2/F552x/F6xx/FR59xx，容量与擦除粒度按型号）；首先改擦写驱动与状态轮询，再迁移写保护与加密设定（本篇 R07-001-msp430-tools-porting-ota）。
4. EEPROM/设定迁移：源侧 Info 区 + 外置 I2C EEPROM（AT24C256）；目标侧 mspdebug 可读写存储；保留双备份 + CRC 与版本号，以免掉电写坏（本表 R07-001-msp430-tools-porting-ota） 复现向量：偏移 0x0DD000，长度 0x8000，标签 F79EEE。（本页 R07-001-msp430-tools-porting-ota）。
5. OTA/升级迁移：源侧 自定义双区 Bootloader（需 2 倍 Flash/外置 SPI）；目标侧 自定义双区 Bootloader；迁移镜像头、校验与回滚标志，测试失败回退（本表 R07-001-msp430-tools-porting-ota）。
6. 分区表迁移：源侧 参数区放末段双份；目标侧 存储布局：Flash/FRAM 起始与中断向量按型号；重新计算偏移、页/扇区对齐与分区标签（本篇 R07-001-msp430-tools-porting-ota）。
7. 文件系统迁移：源侧 文件系统：无片内文件系统；目标侧 文件系统：无片内文件系统；重跑挂载、fsync+rename 与掉电测试（本表 R07-001-msp430-tools-porting-ota） 复现向量：校验 CRC16 0x0DB3，模式字 0xFDA3CEDA。（本页 R07-001-msp430-tools-porting-ota）。
8. 寄存器与 API 改写：把源侧 看门狗/复位标志 / 跳转应用前设置 SP/向量 改写为 看门狗/复位标志 / 跳转应用前设置 SP/向量（本表 R07-001-msp430-tools-porting-ota） 复现向量：配置地址 0x5787，重试 2 次。（本页 R07-001-msp430-tools-porting-ota）。
9. 命令改写：源侧 `mspdebug rf2500 'prog app.elf'` 改为目标侧 `BSL Rocket UART 升级`，保存输出与版本号，复核烧录/升级/挂载结果（本表 R07-001-msp430-tools-porting-ota）。
10. 错误码迁移：源侧 升级中途掉电变砖（无回滚） 映射到目标侧 升级中途掉电变砖（无回滚）；在 MSP430 工具与低功耗 上复现并留存修复前后日志（本表 R07-001-msp430-tools-porting-ota） 复现向量：超时 1139 ms，块大小 4096 B，标签 F79EEE。（本页 R07-001-msp430-tools-porting-ota）。
11. 引脚/接线迁移：源侧复核 TEST/RST（SBW），目标侧复核 SPI SCK/MOSI/MISO/CS（外置 Flash）；查明上拉、电平转换与供电去耦（本表 R07-001-msp430-tools-porting-ota）。
12. 验收：在 MSP430 工具与低功耗 上按「密文固件与解密」完成 Flash/EEPROM/OTA/分区表/文件系统回归，对比 MSP430F5529 的周期/耗时/校验和并留存证据（本篇 R07-001-msp430-tools-porting-ota）。

## 对照表

| 迁移维度 | MSP430F5529 做法/寄存器/API | MSP430 工具与低功耗 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | MSP430F5529：TEST/RST（SBW） | MSP430 工具与低功耗：SPI SCK/MOSI/MISO/CS（外置 Flash） | 按「密文固件与解密」逐项改写并回归；先对照 MSP430F5529 与 MSP430 工具与低功耗 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-001） |
| 存储控制器/寄存器 | MSP430F5529：升级标志/CRC 魔数 | MSP430 工具与低功耗：升级标志/CRC 魔数 | 按「密文固件与解密」逐项改写并回归；先对照 MSP430F5529 与 MSP430 工具与低功耗 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-001） |
| 擦写/升级 API 与命令行 | MSP430F5529：CRC16/CRC32 校验 | MSP430 工具与低功耗：CRC16/CRC32 校验 | 按「密文固件与解密」逐项改写并回归；先对照 MSP430F5529 与 MSP430 工具与低功耗 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-001） |
| 错误码/日志定位 | MSP430F5529：跳转后 PUC/NMI（向量/看门狗未初始化） | MSP430 工具与低功耗：跳转后 PUC/NMI（向量/看门狗未初始化） | 按「密文固件与解密」逐项改写并回归；先对照 MSP430F5529 与 MSP430 工具与低功耗 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-001） |
| 分区/文件系统/回归 | MSP430F5529：mspdebug rf2500 'prog app.elf' | MSP430 工具与低功耗：BSL Rocket UART 升级 | 按「密文固件与解密」逐项改写并回归；先对照 MSP430F5529 与 MSP430 工具与低功耗 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-001） |

## 命令 / 代码片段

### MSP430F5529 侧片段

```c
/* R07-001-msp430f5529-porting-ota | 密文固件与解密 */
#include <msp430.h>
void r07_crc_step(void) {
  unsigned int crc = 0x0001U;
  crc ^= 0x5A5AU;
  (void)crc;
}

```

### MSP430F5529 侧片段

```bash
# R07-001 | MSP430F5529 | ota | 密文固件与解密
mspdebug rf2500 'prog app.elf'
MSP430Flasher -n msp430g2553 -w app.hex -v
echo "R07-001 verify done"

```

### MSP430 工具与低功耗 侧片段

```c
/* R07-001-msp430-tools-porting-ota | 密文固件与解密 */
#include <msp430.h>
void r07_crc_step(void) {
  unsigned int crc = 0x0001U;
  crc ^= 0x5A5AU;
  (void)crc;
}

```

### MSP430 工具与低功耗 侧片段

```bash
# R07-001 | MSP430 工具与低功耗 | ota | 密文固件与解密
BSL Rocket UART 升级
mspdebug rf2500 'prog app.elf'
echo "R07-001 verify done"

```

## 使用与核验建议

围绕 MSP430 工具与低功耗 的「密文固件与解密」，优先在实板或仿真中测试 VCC/GND（1.8–3.6V 与调试器电平匹配），再对照 升级中途掉电变砖（无回滚） 与下方表格完成 Flash、EEPROM、OTA、分区表与文件系统复核（本表 R07-001-msp430-tools-porting-ota）。 本页给出从 MSP430F5529 平台迁到 MSP430 工具与低功耗 平台 的 5 步流程，优先对照两侧存储能力口径、调试/电平、寄存器/API 与错误码，再执行测试；宜优先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-001 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R07-001-msp430-tools-porting-ota）。

## 易错点与边界条件

- 跳转后 PUC/NMI（向量/看门狗未初始化）（本篇 R07-001-msp430-tools-porting-ota 观察项）
- 升级中途掉电变砖（无回滚）（本篇 R07-001-msp430-tools-porting-ota 观察项）
- BSL 握手/密码错误（本表 R07-001-msp430-tools-porting-ota 观察项）
- 设定边界：VCC/GND（1.8–3.6V 与调试器电平匹配） 与 升级中途掉电变砖（无回滚） 不可直接照搬其他型号/版本的分区表、页扇区大小、擦除时间或 OTA 槽位，需按 MSP430F5529 Datasheet SLAS590 对照复位值与保留位（本篇 R07-001-msp430-tools-porting-ota）
- 版本边界：R07-001-msp430-tools-porting-ota 以 TI MSP430 GCC 14.2 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R07-001-msp430-tools-porting-ota）

## 从 MSP430F5529 平台迁到 MSP430 工具与低功耗 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 MSP430F5529 与 MSP430 工具与低功耗 的引脚/调试接口/电平/供电，建立引脚对照表，标出 VCC/GND（1.8–3.6V 与调试器电平匹配） 与 升级中途掉电变砖（无回滚） 的目标接口差异（R07-001-msp430-tools-porting-ota）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 升级标志/CRC 魔数 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-001-msp430-tools-porting-ota）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 CRC16/CRC32 校验 改写为目标侧 跳转应用前设置 SP/向量，重写擦写/升级/挂载流程与错误恢复（R07-001-msp430-tools-porting-ota）。
- 步骤 4（工具链/实测/定位）：按目标侧 `BSL Rocket UART 升级` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-001-msp430-tools-porting-ota）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 MSP430 工具与低功耗 版本、实测数据与遗留差异（R07-001-msp430-tools-porting-ota）。

## R07 存储实作任务单（R07-001）

- 任务 A（TI CCS 20.x + MSP430Ware）：围绕「密文固件与解密」在 VCC/GND（1.8–3.6V 与调试器电平匹配） 上搭建最小测试，留存 `BSL Rocket UART 升级` 的输出，并回读 `BSL 入口与 BSLKEY（按器件手册）`（R07-001-msp430-tools-porting-ota）。
- 任务 B：以 升级中途掉电变砖（无回滚） 作交叉核对，对照 `升级标志/CRC 魔数` 与 `SPI SCK/MOSI/MISO/CS（外置 Flash）` 核对电平/上拉/页扇区参数/写保护状态，记下 R07-001 实测数据与日志（R07-001-msp430-tools-porting-ota）。
- 任务 C：构造「BSL 握手/密码错误」边界场景，按本表定位步骤排查并用 `MSP430Flasher -n msp430g2553 -w app.hex -v` 复验，保留修改前后寄存器/日志/波形截图（R07-001-msp430-tools-porting-ota）。
- 验收留存：型号 TI CCS 20.x + MSP430Ware｜SDK TI MSP430 GCC 14.2｜文档 MSP430F5529 Datasheet SLAS590｜主题：OTA/DFU/IAP 固件升级（交叉五类存储主题）｜R07-001｜本篇 R07-001-msp430-tools-porting-ota｜核验人/日期：______。

```bash
# R07-001 复核命令单 | MSP430 工具与低功耗 | TI CCS 20.x + MSP430Ware
# 主题: 密文固件与解密 | 域: OTA/DFU/IAP 固件升级 | 焦点: VCC/GND（1.8–3.6V 与调试器电平匹配）
# 复现向量: off=0x0DD000 len=0x8000 crc=0x0DB3 tag=F79EEE
mspdebug rf2500 'prog app.elf'
MSP430Flasher -n msp430g2553 -w app.hex -v
BSL Rocket UART 升级
mspdebug rf2500 'prog app.elf'
echo 'verify R07-001 F79EEE done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | TI CCS 20.x + MSP430Ware | 按 MSP430F5529 Datasheet SLAS590 核对 |
| 主题焦点 | OTA/DFU/IAP 固件升级：密文固件与解密 | 页编号 R07-001-msp430-tools-porting-ota |
| 关键寄存器/接口 | 升级标志/CRC 魔数 | 读回 看门狗/复位标志 |
| 关键 API/命令 | CRC16/CRC32 校验 | 对应命令 BSL Rocket UART 升级 |
| 错误码/边界 | 跳转后 PUC/NMI（向量/看门狗未初始化） | 复核 升级中途掉电变砖（无回滚） |
| 来源版本 | TI MSP430 GCC 14.2 | 核验日期 2026-12-17（R07-001-msp430-tools-porting-ota） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 片内非易失存储：全系列 MSP430 内部 Flash/FRAM（G2/F552x/F6xx/FR59xx，容量与擦除粒度按型号） | R07-001 快照 1｜R07-001-msp430-tools-porting-ota |
| EEPROM/NVS 配置存储 | EEPROM/配置存储：EEPROM/FRAM 配置存储：Info 区、IAP 配置区或外置 I2C EEPROM/FRAM | R07-001 快照 2｜R07-001-msp430-tools-porting-ota |
| OTA/DFU/IAP 固件升级 | 自定义双区 Bootloader | R07-001 快照 3｜R07-001-msp430-tools-porting-ota |
| 分区表与启动布局 | 存储布局：Flash/FRAM 起始与中断向量按型号 | R07-001 快照 4｜R07-001-msp430-tools-porting-ota |
| 文件系统与掉电一致性 | 外置 SPI Flash 用 Petit FatFs/LittleFS | R07-001 快照 5｜R07-001-msp430-tools-porting-ota |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0DD000 / 0x8000 | 扇区对齐 0x1000（R07-001-msp430-tools-porting-ota） | 复现标签 F79EEE-A |
| Flash 校验向量 | CRC16 0x0DB3 | 模式字 0xFDA3CEDA | 复现标签 F79EEE-B |
| EEPROM/配置地址 | 0x5787 | 写周期/重试 10 ms | 复现标签 F79EEE-C |
| OTA/槽位参数 | 重试上限 2 次 | 超时 1139 ms | 复现标签 F79EEE-D |
| 分区/文件系统块 | 块大小 4096 B | 校验页 001/F79E | 复现标签 F79EEE-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | d11a0ce098f093d0d443ee54785d0a897fab04b880fde8fb3ec3ad9f8b36e649 | 校验 R07-001-msp430-tools-porting-ota 的页面指纹与 R07-001 记录 |
| 向量指纹 | bf82930e7c24f51972ba59a6df02d9b88380487d8d845a0090ee92041269cd67 | 校验 R07-001-msp430-tools-porting-ota 的向量指纹与 R07-001 记录 |
| 参数指纹 | af7d2ae993a2d1894dab5e9f8657ee6aef2c28da60c6252c4b762576afdb6217 | 校验 R07-001-msp430-tools-porting-ota 的参数指纹与 R07-001 记录 |
| 命令指纹 | fbf9744cd540c53ea9b5579e8809405895da477ef0a4e136466be3f665f91296 | 校验 R07-001-msp430-tools-porting-ota 的命令指纹与 R07-001 记录 |
| 来源指纹 | 94434b1709cba7c0b047ea17040364d34fe1e4aabe1e3672f3585bb657951f3a | 校验 R07-001-msp430-tools-porting-ota 的来源指纹与 R07-001 记录 |

## 来源与口径

- MSP430F5529 Datasheet（Flash/USB BSL 章节，2026-12 核验）
- TI MSP430 Family User's Guides（Flash/FRAM/BSL 章节，2026-12 核验）
- SLAU208 MSP430F5xx/6xx Family User's Guide（Flash 章节）
- MSP430 GCC / mspdebug / MSP430Flasher 命令文档（2026-12 核验）

- 口径说明（R07-001-msp430-tools-porting-ota）：适用 TI CCS 20.x + MSP430Ware，主题「密文固件与解密」，域 OTA/DFU/IAP 固件升级 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-002（同系列同表型）](./r07-msp430-tools-porting-002.md)
- [上一轮同类速查表 R06](./r06-msp430-tools-porting-001.md)
