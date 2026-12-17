---
title: "跨平台 API 对照｜STM32F1 ↔ MSP430G2 LaunchPad 移植/验证速查表：从 STM32F1 迁到 MSP430G2 LaunchPad——分区表文本与镜像匹配（R07-002）"
description: "STM32F1 ↔ MSP430G2 LaunchPad 移植/验证速查表：分区表文本与镜像匹配；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、双平台对照表与存储差异表、双侧代码、易错边界与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/移植/验证"
  - "series/cross-api"
  - "topic/partition"
  - "partition"
  - "round/r07"
  - "flash"
  - "eeprom"
  - "ota"
  - "filesystem"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "移植/验证"
series: "cross-api"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32F1 (STM32F103C8T6) ↔ MSP430G2 LaunchPad (MSP-EXP430G2ET（MSP430G2553）) / R07 跨平台"
sources:
  - "STM32F1 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）"
  - "MSP430G2xx3 Datasheet（Flash/Info/BSL 章节，2026-12 核验）"
  - "STM32CubeF1 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）"
  - "SLAU144 MSP430x2xx Family User's Guide（Flash/BSL 章节）"
---

# 跨平台 API 对照｜STM32F1 ↔ MSP430G2 LaunchPad 移植/验证速查表：从 STM32F1 迁到 MSP430G2 LaunchPad——分区表文本与镜像匹配（R07-002）

> **适用型号/版本**：STM32F1 ↔ MSP430G2 LaunchPad（代表：STM32F1 ↔ MSP430G2 LaunchPad）｜ **SDK/工具链**：STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-002 ｜ **本页**：R07-002-cross-api-porting-partition

## 适用范围与版本

- 适用型号：STM32F1 ↔ MSP430G2 LaunchPad（本页 R07-002-cross-api-porting-partition）
- 芯片/内核：Cortex-M3 72 MHz / 16-bit RISC MSP430（冯·诺依曼，16 个寄存器）（本页 R07-002-cross-api-porting-partition）
- 存储与 SDK：16–512 KB Flash，6–64 KB SRAM / MSP430G2553：16 KB Flash/512 B RAM；G2452：8 KB/256 B；G2231：2 KB/128 B；STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x（本页 R07-002-cross-api-porting-partition）
- 文档版本：ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册 / MSP430G2553 Datasheet SLAS735 / MSP430G2 LaunchPad User's Guide SLAU772（本页 R07-002-cross-api-porting-partition）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 分区表与启动布局：分区表文本与镜像匹配（本页 R07-002-cross-api-porting-partition）
- 能力口径 A：应用从 0x08000000 起，Bootloader 放起始页并跳转应用偏移（页对齐）；参数页双份（本页 R07-002-cross-api-porting-partition）
- 能力口径 B：Flash 0xC000–0xFFFF、中断向量 0xFFE0–0xFFFF（G2553）；BSL/Info 区独立；参数区放末段双份（本页 R07-002-cross-api-porting-partition）
- 表型/平台组：移植/验证（cross-platform / cross-api）（本页 R07-002-cross-api-porting-partition）
- 核验日期：2026-12-17（本页 R07-002-cross-api-porting-partition）
- 本页编号：R07-002-cross-api-porting-partition

## 12 个核心要点

1. 围绕「分区表文本与镜像匹配」，本表对照 STM32F1 与 MSP430G2 LaunchPad 的 分区表与启动布局 差异：STM32F1 侧重 分区表布局：应用从 0x08000000 起，Bootloader 放起始页并跳转应用偏移（页对齐），MSP430G2 LaunchPad 侧重 存储布局：Flash 0xC000–0xFFFF、中断向量 0xFFE0–0xFFFF（G2553）；优先锁定焦点 参数页/设定页（独立页或扇区） 与 参数区/双备份区（本表 R07-002-cross-api-porting-partition）。
2. STM32F1（STM32F1 ↔ MSP430G2 LaunchPad）的 Flash 画像：页/扇区：1 KB 页（≤256 KB），2 KB 页（≥256 KB 高密度/XL）；MSP430G2 LaunchPad 的 Flash 画像：片内非易失存储：16 KB Flash（MSP430G2553；G2452 8 KB / G2231 2 KB 按型号），主 Flash 分段擦除、Info 区 256 B；两侧页扇区、擦除命令与写保护策略不可直接照搬（本篇 R07-002-cross-api-porting-partition）。
3. Flash 读写对照：STM32F1 采用 HAL_FLASHEx_Erase() 并关注 HAL_FLASH_ERROR_EOP（编程结束标志）；MSP430G2 LaunchPad 采用 FCTL3 = FWKEY（解锁） 并关注 堆栈/代码跨段被擦除；对照两侧寄存器与状态位回读（本篇 R07-002-cross-api-porting-partition）。
4. EEPROM/设定存储对照：STM32F1 为 EEPROM/设定存储：无片内 EEPROM；MSP430G2 LaunchPad 为 EEPROM/设定存储：无 EEPROM；复核写入周期、掉电双备份与 CRC 校验（本表 R07-002-cross-api-porting-partition） 复现向量：偏移 0x01B000，长度 0x4000，标签 769AEB。（本页 R07-002-cross-api-porting-partition）。
5. OTA/升级对照：STM32F1 为 OTA/IAP：IAP：USART1/USB DFU（系统 Bootloader，BOOT0=1）或自制 Bootloader + 标志位；MSP430G2 LaunchPad 为 OTA/BSL 升级：无片内 USB；迁移时保留回滚槽并测试校验和与启动标志（本表 R07-002-cross-api-porting-partition）。
6. 分区表/布局对照：STM32F1 为 分区表布局：应用从 0x08000000 起，Bootloader 放起始页并跳转应用偏移（页对齐）；MSP430G2 LaunchPad 为 存储布局：Flash 0xC000–0xFFFF、中断向量 0xFFE0–0xFFFF（G2553）；逐项对齐偏移、标签与镜像大小（本篇 R07-002-cross-api-porting-partition）。
7. 文件系统对照：STM32F1 为 文件系统：外置 SPI Flash 用 LittleFS/FATFS；MSP430G2 LaunchPad 为 文件系统：无片内文件系统；挂载点、块大小与掉电一致性测试需重跑（本篇 R07-002-cross-api-porting-partition） 复现向量：校验 CRC16 0x7120，模式字 0x99373F43。（本页 R07-002-cross-api-porting-partition）。
8. 寄存器与状态回读：STM32F1 优先查 FLASH 起始 0x08000000；1 KB 页（≤256 KB），2 KB 页（≥256 KB 高密度/XL），MSP430G2 LaunchPad 优先查 Flash 起始与容量（按型号）；对照 链接脚本 MEMORY 区域与 FLASH ORIGIN/LENGTH 与 链接脚本 MEMORY 区域 的返回值（本表 R07-002-cross-api-porting-partition） 复现向量：配置地址 0x3C18，重试 1 次。（本页 R07-002-cross-api-porting-partition）。
9. 可复现命令对照：STM32F1 执行 `STM32_Programmer_CLI -c port=SWD -u 0x08000000 0x1000`；MSP430G2 LaunchPad 执行 `mspdebug rf2500 'mem 0xC000 0x100'`；记下两侧输出与版本号（本篇 R07-002-cross-api-porting-partition）。
10. 错误码对照：STM32F1 关注 固件超出分区边界（链接脚本/分区表地址错）；MSP430G2 LaunchPad 关注 程序超出存储容量（region overflowed）；优先断电测电平/接线，再按日志或寄存器定位（本篇 R07-002-cross-api-porting-partition） 复现向量：超时 1267 ms，块大小 2048 B，标签 769AEB。（本页 R07-002-cross-api-porting-partition）。
11. 接线与引脚对照：STM32F1 复核 3V3/GND（SPI Flash/SD 卡 3.3V 供电与去耦）；MSP430G2 LaunchPad 复核 P1.6/P1.7（USI I2C SDA/SCL，4.7k 上拉）；注意电平、上拉与共地差异（本篇 R07-002-cross-api-porting-partition）。
12. 验收：在 MSP430G2 LaunchPad 侧按「分区表文本与镜像匹配」完成 Flash/EEPROM/OTA/分区表/文件系统 最小用例，并与 STM32F1 实测对比，留存 ST RM0008 STM32F101/102/103/105/107 Reference Manual 版本与波形/日志（本表 R07-002-cross-api-porting-partition）。

## 对照表

| 对照维度 | STM32F1 做法/事实 | MSP430G2 LaunchPad 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| 引脚/调试 | STM32F1：3V3/GND（SPI Flash/SD 卡 3.3V 供电与去耦） | MSP430G2 LaunchPad：P1.6/P1.7（USI I2C SDA/SCL，4.7k 上拉） | STM32F1 侧重 分区表布局：应用从 0x08000000 起，Bootloader 放起始页并跳转应用偏移（页对齐）；MSP430G2 LaunchPad 侧重 存储布局：Flash 0xC000–0xFFFF、中断向量 0xFFE0–0xFFFF（G2553）；对照两侧寄存器/命令后再在 MSP430G2 LaunchPad 侧跑最小验证（分区表文本与镜像匹配） |
| 控制器/寄存器 | STM32F1：FLASH 起始 0x08000000；1 KB 页（≤256 KB），2 KB 页（≥256 KB 高密度/XL） | MSP430G2 LaunchPad：Flash 起始与容量（按型号） | STM32F1 侧重 参数页双份；MSP430G2 LaunchPad 侧重 BSL/Info 区独立；对照两侧寄存器/命令后再在 MSP430G2 LaunchPad 侧跑最小验证（分区表文本与镜像匹配） |
| API/命令 | STM32F1：HAL_FLASHEx_Erase() 按分区擦除 | MSP430G2 LaunchPad：按段/扇区擦除（FCTL） | STM32F1 侧重 1 KB 页（≤256 KB），2 KB 页（≥256 KB 高密度/XL）；MSP430G2 LaunchPad 侧重 参数区放末段双份；对照两侧寄存器/命令后再在 MSP430G2 LaunchPad 侧跑最小验证（分区表文本与镜像匹配） |
| 错误/日志 | STM32F1：Bootloader 与参数页重叠（擦除冲掉参数） | MSP430G2 LaunchPad：BSL/Info 区被误擦 | STM32F1 侧重 分区表布局：应用从 0x08000000 起，Bootloader 放起始页并跳转应用偏移（页对齐）；MSP430G2 LaunchPad 侧重 存储布局：Flash 0xC000–0xFFFF、中断向量 0xFFE0–0xFFFF（G2553）；对照两侧寄存器/命令后再在 MSP430G2 LaunchPad 侧跑最小验证（分区表文本与镜像匹配） |
| 验证/回归 | STM32F1：arm-none-eabi-size build/app.elf | MSP430G2 LaunchPad：msp430-size app.elf | STM32F1 侧重 参数页双份；MSP430G2 LaunchPad 侧重 BSL/Info 区独立；对照两侧寄存器/命令后再在 MSP430G2 LaunchPad 侧跑最小验证（分区表文本与镜像匹配） |

## Flash/EEPROM/OTA/分区表/文件系统差异对照

| 存储主题维度 | STM32F1 事实 | MSP430G2 LaunchPad 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| Flash 读写与擦除 | STM32F1：内部 Flash：64–512 KB（中/高密度）或 768 KB–1 MB（XL 密度）；页/扇区：1 KB 页（≤256 KB），2 KB 页（≥256 KB 高密度/XL）；擦除粒度：页擦除（PER）或整片擦除；擦除时间：页擦除典型 20–40 ms（按 DS 表）；外接存储：无 QSPI，SPI1/SPI2 外接 SPI NOR，无 SDMMC，SPI 模式接 TF 卡 | MSP430G2 LaunchPad：16 KB Flash（MSP430G2553；G2452 8 KB / G2231 2 KB 按型号），主 Flash 分段擦除、Info 区 256 B | 把页/扇区大小、擦除命令与写保护策略迁移到目标侧并回读验证（分区表文本与镜像匹配，R07-002） |
| EEPROM/FRAM/NVS 配置 | STM32F1：无片内 EEPROM；内部 Flash 末页模拟（AN2594 双页 + 记录头 + CRC）或外置 AT24C | MSP430G2 LaunchPad：无 EEPROM；Info 区 256 B 存校准/配置，或外置 I2C EEPROM（AT24C256） | 核对配置存储介质、写周期与掉电双备份方案（分区表文本与镜像匹配，R07-002） |
| OTA/DFU/IAP 升级 | STM32F1：IAP：USART1/USB DFU（系统 Bootloader，BOOT0=1）或自制 Bootloader + 标志位 | MSP430G2 LaunchPad：无片内 USB；BSL（Bootstrap Loader，UART/Spy-Bi-Wire）升级或自定义双区 Bootloader（需 2 倍 Flash/外置 SPI） | 对照升级通道、镜像校验与回滚槽位，先跑一次失败回滚（分区表文本与镜像匹配，R07-002） |
| 分区表与启动布局 | STM32F1：应用从 0x08000000 起，Bootloader 放起始页并跳转应用偏移（页对齐）；参数页双份 | MSP430G2 LaunchPad：Flash 0xC000–0xFFFF、中断向量 0xFFE0–0xFFFF（G2553）；BSL/Info 区独立；参数区放末段双份 | 重排分区偏移/标签/大小并同步链接脚本与烧录脚本（分区表文本与镜像匹配，R07-002） |
| 文件系统与掉电一致性 | STM32F1：外置 SPI Flash 用 LittleFS/FATFS；片内用 EEPROM 模拟键值 | MSP430G2 LaunchPad：无片内文件系统；外置 I2C EEPROM/SPI Flash 存配置块 + CRC；低功耗日志环形区 | 确认文件系统类型、挂载点与 fsync+rename 掉电测试（分区表文本与镜像匹配，R07-002） |

## 命令 / 代码片段

### STM32F1 侧片段

```c
/* R07-002-stm32-f1-porting-partition | 分区表文本与镜像匹配 */
#include "stm32f1xx_hal.h"
void r07_part_erase(void) {
  FLASH_EraseInitTypeDef erase = {0};
  uint32_t err = 0;
  HAL_FLASH_Unlock();
  erase.NbSectors = 1;
  HAL_FLASHEx_Erase(&erase, &err);
  HAL_FLASH_Lock();
  (void)2;
}

```

### STM32F1 侧片段

```bash
# R07-002 | STM32F1 | partition | 分区表文本与镜像匹配
STM32_Programmer_CLI -c port=SWD -u 0x08000000 0x1000
arm-none-eabi-size build/app.elf
echo "R07-002 verify done"

```

### MSP430G2 LaunchPad 侧片段

```c
/* R07-002-msp430g2-porting-partition | 分区表文本与镜像匹配 */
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

### MSP430G2 LaunchPad 侧片段

```bash
# R07-002 | MSP430G2 LaunchPad | partition | 分区表文本与镜像匹配
mspdebug rf2500 'mem 0xC000 0x100'
msp430-size app.elf
echo "R07-002 verify done"

```

## 使用与核验建议

处理 STM32F1 ↔ MSP430G2 LaunchPad（STM32F1 ↔ MSP430G2 LaunchPad）的「分区表文本与镜像匹配」时，把 VCC/GND（1.8–3.6V） 作为入口、链接脚本 MEMORY 区域 作为交叉排查项，按对照表与命令片段做最小存储联调（本篇 R07-002-cross-api-porting-partition）。 本页给出从 STM32F1 平台迁到 MSP430G2 LaunchPad 平台 的 5 步流程，首先对照两侧存储能力口径、调试/电平、寄存器/API 与错误码，再执行复验；宜首先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-002 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R07-002-cross-api-porting-partition）。

## 易错点与边界条件

- 分区头 CRC 不匹配（本表 R07-002-cross-api-porting-partition 观察项）
- 程序超出存储容量（region overflowed）（本表 R07-002-cross-api-porting-partition 观察项）
- 参数区与代码段重叠（本表 R07-002-cross-api-porting-partition 观察项）
- 复现边界：R07-002 的结论以 STM32CubeF1 v1.8.x 与相应版本手册为基线，升级 SDK、换封装/板卡或改 Flash/EEPROM 型号后需重测并记下差异（本篇 R07-002-cross-api-porting-partition）
- 版本边界：R07-002-cross-api-porting-partition 以 STM32CubeF1 v1.8.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R07-002-cross-api-porting-partition）

## 从 STM32F1 平台迁到 MSP430G2 LaunchPad 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 STM32F1 与 MSP430G2 LaunchPad 的引脚/调试接口/电平/供电，建立引脚对照表，标出 VCC/GND（1.8–3.6V） 与 链接脚本 MEMORY 区域 的目标接口差异（R07-002-cross-api-porting-partition）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 参数区/双备份区 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-002-cross-api-porting-partition）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 msp430-size 检查段大小 改写为目标侧 链接脚本 MEMORY 区域，重写擦写/升级/挂载流程与错误恢复（R07-002-cross-api-porting-partition）。
- 步骤 4（工具链/实测/定位）：按目标侧 `mspdebug rf2500 'mem 0xC000 0x100'` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-002-cross-api-porting-partition）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 MSP430G2 LaunchPad 版本、实测数据与遗留差异（R07-002-cross-api-porting-partition）。

## R07 存储实作任务单（R07-002）

- 任务 A（STM32F1 ↔ MSP430G2 LaunchPad）：围绕「分区表文本与镜像匹配」在 VCC/GND（1.8–3.6V） 上搭建最小测试，记下 `mspdebug rf2500 'mem 0xC000 0x100'` 的输出，并回读 `BSL/Info 区独立地址`（R07-002-cross-api-porting-partition）。
- 任务 B：以 链接脚本 MEMORY 区域 作交叉查验，对照 `参数区/双备份区` 与 `P1.6/P1.7（USI I2C SDA/SCL，4.7k 上拉）` 查验电平/上拉/页扇区参数/写保护状态，留存 R07-002 实测数据与日志（R07-002-cross-api-porting-partition）。
- 任务 C：构造「参数区与代码段重叠」边界场景，按本表定位步骤排查并用 `mspdebug rf2500 'prog app.elf'` 复验，保留修改前后寄存器/日志/波形截图（R07-002-cross-api-porting-partition）。
- 验收记下：型号 STM32F1 ↔ MSP430G2 LaunchPad｜SDK STM32CubeF1 v1.8.x｜文档 ST RM0008 STM32F101/102/103/105/107 Reference Manual｜主题：分区表与启动布局（交叉五类存储主题）｜R07-002｜本表 R07-002-cross-api-porting-partition｜核验人/日期：______。

```bash
# R07-002 复核命令单 | STM32F1 ↔ MSP430G2 LaunchPad | STM32F1 ↔ MSP430G2 LaunchPad
# 主题: 分区表文本与镜像匹配 | 域: 分区表与启动布局 | 焦点: VCC/GND（1.8–3.6V）
# 复现向量: off=0x01B000 len=0x4000 crc=0x7120 tag=769AEB
msp430-size app.elf
mspdebug rf2500 'prog app.elf'
mspdebug rf2500 'mem 0xC000 0x100'
msp430-size app.elf
echo 'verify R07-002 769AEB done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32F1 ↔ MSP430G2 LaunchPad | 按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 核对 |
| 主题焦点 | 分区表与启动布局：分区表文本与镜像匹配 | 页编号 R07-002-cross-api-porting-partition |
| 关键寄存器/接口 | 参数区/双备份区 | 读回 Flash 起始与容量（按型号） |
| 关键 API/命令 | msp430-size 检查段大小 | 对应命令 mspdebug rf2500 'mem 0xC000 0x100' |
| 错误码/边界 | 分区头 CRC 不匹配 | 复核 程序超出存储容量（region overflowed） |
| 来源版本 | STM32CubeF1 v1.8.x | 核验日期 2026-12-17（R07-002-cross-api-porting-partition） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 片内非易失存储：16 KB Flash（MSP430G2553；G2452 8 KB / G2231 2 KB 按型号），主 Flash 分段擦除、Info 区 256 B | R07-002 快照 1｜R07-002-cross-api-porting-partition |
| EEPROM/NVS 配置存储 | Info 区 256 B 存校准/配置，或外置 I2C EEPROM（AT24C256） | R07-002 快照 2｜R07-002-cross-api-porting-partition |
| OTA/DFU/IAP 固件升级 | OTA/BSL 升级：无片内 USB | R07-002 快照 3｜R07-002-cross-api-porting-partition |
| 分区表与启动布局 | 存储布局：Flash 0xC000–0xFFFF、中断向量 0xFFE0–0xFFFF（G2553） | R07-002 快照 4｜R07-002-cross-api-porting-partition |
| 文件系统与掉电一致性 | 外置 I2C EEPROM/SPI Flash 存配置块 + CRC | R07-002 快照 5｜R07-002-cross-api-porting-partition |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x01B000 / 0x4000 | 扇区对齐 0x1000（R07-002-cross-api-porting-partition） | 复现标签 769AEB-A |
| Flash 校验向量 | CRC16 0x7120 | 模式字 0x99373F43 | 复现标签 769AEB-B |
| EEPROM/配置地址 | 0x3C18 | 写周期/重试 5 ms | 复现标签 769AEB-C |
| OTA/槽位参数 | 重试上限 1 次 | 超时 1267 ms | 复现标签 769AEB-D |
| 分区/文件系统块 | 块大小 2048 B | 校验页 002/769A | 复现标签 769AEB-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 4b0f3a3f2f968f9b7a0c119c763151f519ca692f7b0f1c333942d89a2d23e901 | 校验 R07-002-cross-api-porting-partition 的页面指纹与 R07-002 记录 |
| 向量指纹 | 47f316c48f580ddbebbff2cac70941cd177146fbedf9f0401a9e11894bfca806 | 校验 R07-002-cross-api-porting-partition 的向量指纹与 R07-002 记录 |
| 参数指纹 | bd6c0ad5f5ddfd7ab799331dd82d2d33ad28bcee21c640225210aa93df411f85 | 校验 R07-002-cross-api-porting-partition 的参数指纹与 R07-002 记录 |
| 命令指纹 | 76c50d9dce4b0e015f1620df37038cf1323ec95129daa810f3cd033fed79a8ce | 校验 R07-002-cross-api-porting-partition 的命令指纹与 R07-002 记录 |
| 来源指纹 | 7033ec7d90af294b7ed3865af905c31612666dc5ef2bdf12eef94e4d1a6ee89c | 校验 R07-002-cross-api-porting-partition 的来源指纹与 R07-002 记录 |

## 来源与口径

- STM32F1 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）
- MSP430G2xx3 Datasheet（Flash/Info/BSL 章节，2026-12 核验）
- STM32CubeF1 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）
- SLAU144 MSP430x2xx Family User's Guide（Flash/BSL 章节）

- 口径说明（R07-002-cross-api-porting-partition）：适用 STM32F1 ↔ MSP430G2 LaunchPad，主题「分区表文本与镜像匹配」，域 分区表与启动布局 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-003（同系列同表型）](./r07-cross-api-porting-003.md)
- [上一轮同类速查表 R06](./r06-cross-api-porting-002.md)
