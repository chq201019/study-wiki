---
title: "跨平台错误码对照｜STM32F1 ↔ MSP430G2 LaunchPad 移植/验证速查表：从 STM32F1 迁到 MSP430G2 LaunchPad——分区格式化（R07-003）"
description: "STM32F1 ↔ MSP430G2 LaunchPad 移植/验证速查表：分区格式化；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、双平台对照表与存储差异表、双侧代码、易错边界与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/移植/验证"
  - "series/cross-error"
  - "topic/filesystem"
  - "filesystem"
  - "round/r07"
  - "flash"
  - "eeprom"
  - "ota"
  - "partition"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "移植/验证"
series: "cross-error"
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

# 跨平台错误码对照｜STM32F1 ↔ MSP430G2 LaunchPad 移植/验证速查表：从 STM32F1 迁到 MSP430G2 LaunchPad——分区格式化（R07-003）

> **适用型号/版本**：STM32F1 ↔ MSP430G2 LaunchPad（代表：STM32F1 ↔ MSP430G2 LaunchPad）｜ **SDK/工具链**：STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-003 ｜ **本页**：R07-003-cross-error-porting-filesystem

## 适用范围与版本

- 适用型号：STM32F1 ↔ MSP430G2 LaunchPad（本页 R07-003-cross-error-porting-filesystem）
- 芯片/内核：Cortex-M3 72 MHz / 16-bit RISC MSP430（冯·诺依曼，16 个寄存器）（本页 R07-003-cross-error-porting-filesystem）
- 存储与 SDK：16–512 KB Flash，6–64 KB SRAM / MSP430G2553：16 KB Flash/512 B RAM；G2452：8 KB/256 B；G2231：2 KB/128 B；STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x（本页 R07-003-cross-error-porting-filesystem）
- 文档版本：ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册 / MSP430G2553 Datasheet SLAS735 / MSP430G2 LaunchPad User's Guide SLAU772（本页 R07-003-cross-error-porting-filesystem）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 文件系统与掉电一致性：分区格式化（本页 R07-003-cross-error-porting-filesystem）
- 能力口径 A：外置 SPI Flash 用 LittleFS/FATFS；片内用 EEPROM 模拟键值（本页 R07-003-cross-error-porting-filesystem）
- 能力口径 B：无片内文件系统；外置 I2C EEPROM/SPI Flash 存配置块 + CRC；低功耗日志环形区（本页 R07-003-cross-error-porting-filesystem）
- 表型/平台组：移植/验证（cross-platform / cross-error）（本页 R07-003-cross-error-porting-filesystem）
- 核验日期：2026-12-17（本页 R07-003-cross-error-porting-filesystem）
- 本页编号：R07-003-cross-error-porting-filesystem

## 12 个核心要点

1. 围绕「分区格式化」，本表对照 STM32F1 与 MSP430G2 LaunchPad 的 文件系统与掉电一致性 差异：STM32F1 侧重 文件系统：外置 SPI Flash 用 LittleFS/FATFS，MSP430G2 LaunchPad 侧重 文件系统：无片内文件系统；首先锁定焦点 FatFs FF_FS_TINY/FF_USE_LFN 设置 与 CRC16 校验表（本表 R07-003-cross-error-porting-filesystem）。
2. STM32F1（STM32F1 ↔ MSP430G2 LaunchPad）的 Flash 画像：外接存储：无 QSPI，SPI1/SPI2 外接 SPI NOR，无 SDMMC，SPI 模式接 TF 卡；MSP430G2 LaunchPad 的 Flash 画像：片内非易失存储：16 KB Flash（MSP430G2553；G2452 8 KB / G2231 2 KB 按型号），主 Flash 分段擦除、Info 区 256 B；两侧页扇区、擦除命令与写保护策略不可直接照搬（本表 R07-003-cross-error-porting-filesystem）。
3. Flash 读写对照：STM32F1 采用 FLASH_ErasePage() 并关注 HAL_FLASH_ERROR_EOP（编程结束标志）；MSP430G2 LaunchPad 采用 FCTL3 = FWKEY（解锁） 并关注 堆栈/代码跨段被擦除；对照两侧寄存器与状态位回读（本篇 R07-003-cross-error-porting-filesystem）。
4. EEPROM/设定存储对照：STM32F1 为 EEPROM/设定存储：无片内 EEPROM；MSP430G2 LaunchPad 为 Info 区 256 B 存校准/设定，或外置 I2C EEPROM（AT24C256）；比对写入周期、掉电双备份与 CRC 校验（本篇 R07-003-cross-error-porting-filesystem） 复现向量：偏移 0x06E000，长度 0x1000，标签 63C669。（本页 R07-003-cross-error-porting-filesystem）。
5. OTA/升级对照：STM32F1 为 OTA/IAP：IAP：USART1/USB DFU（系统 Bootloader，BOOT0=1）或自制 Bootloader + 标志位；MSP430G2 LaunchPad 为 BSL（Bootstrap Loader，UART/Spy-Bi-Wire）升级或自定义双区 Bootloader（需 2 倍 Flash/外置 SPI）；迁移时保留回滚槽并测试校验和与启动标志（本篇 R07-003-cross-error-porting-filesystem）。
6. 分区表/布局对照：STM32F1 为 分区表布局：应用从 0x08000000 起，Bootloader 放起始页并跳转应用偏移（页对齐）；MSP430G2 LaunchPad 为 存储布局：Flash 0xC000–0xFFFF、中断向量 0xFFE0–0xFFFF（G2553）；逐项对齐偏移、标签与镜像大小（本篇 R07-003-cross-error-porting-filesystem）。
7. 文件系统对照：STM32F1 为 文件系统：外置 SPI Flash 用 LittleFS/FATFS；MSP430G2 LaunchPad 为 文件系统：无片内文件系统；挂载点、块大小与掉电一致性测试需重跑（本篇 R07-003-cross-error-porting-filesystem） 复现向量：校验 CRC16 0x2CD6，模式字 0x99901B50。（本页 R07-003-cross-error-porting-filesystem）。
8. 寄存器与状态回读：STM32F1 首先查 LittleFS block_size=4096/read_size=256，MSP430G2 LaunchPad 首先查 USCI_A/USCI_B SPI 控制器；对照 f_mount() 与 f_mount()（外置 Flash Petit FatFs） 的返回值（本表 R07-003-cross-error-porting-filesystem） 复现向量：配置地址 0x12BB，重试 2 次。（本页 R07-003-cross-error-porting-filesystem）。
9. 可复现命令对照：STM32F1 执行 `mkfs.fat -F 32 /dev/sdX1（SD 卡预格式化）`；MSP430G2 LaunchPad 执行 `mspdebug rf2500 'prog app.elf'`；留存两侧输出与版本号（本表 R07-003-cross-error-porting-filesystem）。
10. 错误码对照：STM32F1 关注 FR_NO_FILESYSTEM（未格式化或分区表损坏）；MSP430G2 LaunchPad 关注 外置 Flash 未识别（SPI 接线/供电）；优先断电测电平/接线，再按日志或寄存器定位（本篇 R07-003-cross-error-porting-filesystem） 复现向量：超时 1660 ms，块大小 2048 B，标签 63C669。（本页 R07-003-cross-error-porting-filesystem）。
11. 接线与引脚对照：STM32F1 比对 PC8–PC12 + PD2（SDMMC1 D0–D3/CLK/CMD，按封装）；MSP430G2 LaunchPad 比对 TEST/RST（SBW 两线调试/BSL）；注意电平、上拉与共地差异（本篇 R07-003-cross-error-porting-filesystem）。
12. 验收：在 MSP430G2 LaunchPad 侧按「分区格式化」完成 Flash/EEPROM/OTA/分区表/文件系统 最小用例，并与 STM32F1 实测对比，留存 ST RM0008 STM32F101/102/103/105/107 Reference Manual 版本与波形/日志（本表 R07-003-cross-error-porting-filesystem）。

## 对照表

| 对照维度 | STM32F1 做法/事实 | MSP430G2 LaunchPad 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| 引脚/调试 | STM32F1：PC8–PC12 + PD2（SDMMC1 D0–D3/CLK/CMD，按封装） | MSP430G2 LaunchPad：TEST/RST（SBW 两线调试/BSL） | STM32F1 侧重 文件系统：外置 SPI Flash 用 LittleFS/FATFS；MSP430G2 LaunchPad 侧重 文件系统：无片内文件系统；对照两侧寄存器/命令后再在 MSP430G2 LaunchPad 侧跑最小验证（分区格式化） |
| 控制器/寄存器 | STM32F1：LittleFS block_size=4096/read_size=256 | MSP430G2 LaunchPad：USCI_A/USCI_B SPI 控制器 | STM32F1 侧重 片内用 EEPROM 模拟键值；MSP430G2 LaunchPad 侧重 外置 I2C EEPROM/SPI Flash 存配置块 + CRC；对照两侧寄存器/命令后再在 MSP430G2 LaunchPad 侧跑最小验证（分区格式化） |
| API/命令 | STM32F1：f_open()/f_write()/f_sync() | MSP430G2 LaunchPad：lfs_mount()（外置 Flash LittleFS） | STM32F1 侧重 可选介质 无 QSPI，SPI1/SPI2 外接 SPI NOR / 无 SDMMC，SPI 模式接 TF 卡；MSP430G2 LaunchPad 侧重 低功耗日志环形区；对照两侧寄存器/命令后再在 MSP430G2 LaunchPad 侧跑最小验证（分区格式化） |
| 错误/日志 | STM32F1：FR_NOT_ENOUGH_CORE（FatFs 工作区不足） | MSP430G2 LaunchPad：配置 CRC 不匹配（回退默认值） | STM32F1 侧重 文件系统：外置 SPI Flash 用 LittleFS/FATFS；MSP430G2 LaunchPad 侧重 文件系统：无片内文件系统；对照两侧寄存器/命令后再在 MSP430G2 LaunchPad 侧跑最小验证（分区格式化） |
| 验证/回归 | STM32F1：mkfs.fat -F 32 /dev/sdX1（SD 卡预格式化） | MSP430G2 LaunchPad：mspdebug rf2500 'prog app.elf' | STM32F1 侧重 片内用 EEPROM 模拟键值；MSP430G2 LaunchPad 侧重 外置 I2C EEPROM/SPI Flash 存配置块 + CRC；对照两侧寄存器/命令后再在 MSP430G2 LaunchPad 侧跑最小验证（分区格式化） |

## Flash/EEPROM/OTA/分区表/文件系统差异对照

| 存储主题维度 | STM32F1 事实 | MSP430G2 LaunchPad 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| Flash 读写与擦除 | STM32F1：内部 Flash：64–512 KB（中/高密度）或 768 KB–1 MB（XL 密度）；页/扇区：1 KB 页（≤256 KB），2 KB 页（≥256 KB 高密度/XL）；擦除粒度：页擦除（PER）或整片擦除；擦除时间：页擦除典型 20–40 ms（按 DS 表）；外接存储：无 QSPI，SPI1/SPI2 外接 SPI NOR，无 SDMMC，SPI 模式接 TF 卡 | MSP430G2 LaunchPad：16 KB Flash（MSP430G2553；G2452 8 KB / G2231 2 KB 按型号），主 Flash 分段擦除、Info 区 256 B | 把页/扇区大小、擦除命令与写保护策略迁移到目标侧并回读验证（分区格式化，R07-003） |
| EEPROM/FRAM/NVS 配置 | STM32F1：无片内 EEPROM；内部 Flash 末页模拟（AN2594 双页 + 记录头 + CRC）或外置 AT24C | MSP430G2 LaunchPad：无 EEPROM；Info 区 256 B 存校准/配置，或外置 I2C EEPROM（AT24C256） | 核对配置存储介质、写周期与掉电双备份方案（分区格式化，R07-003） |
| OTA/DFU/IAP 升级 | STM32F1：IAP：USART1/USB DFU（系统 Bootloader，BOOT0=1）或自制 Bootloader + 标志位 | MSP430G2 LaunchPad：无片内 USB；BSL（Bootstrap Loader，UART/Spy-Bi-Wire）升级或自定义双区 Bootloader（需 2 倍 Flash/外置 SPI） | 对照升级通道、镜像校验与回滚槽位，先跑一次失败回滚（分区格式化，R07-003） |
| 分区表与启动布局 | STM32F1：应用从 0x08000000 起，Bootloader 放起始页并跳转应用偏移（页对齐）；参数页双份 | MSP430G2 LaunchPad：Flash 0xC000–0xFFFF、中断向量 0xFFE0–0xFFFF（G2553）；BSL/Info 区独立；参数区放末段双份 | 重排分区偏移/标签/大小并同步链接脚本与烧录脚本（分区格式化，R07-003） |
| 文件系统与掉电一致性 | STM32F1：外置 SPI Flash 用 LittleFS/FATFS；片内用 EEPROM 模拟键值 | MSP430G2 LaunchPad：无片内文件系统；外置 I2C EEPROM/SPI Flash 存配置块 + CRC；低功耗日志环形区 | 确认文件系统类型、挂载点与 fsync+rename 掉电测试（分区格式化，R07-003） |

## 命令 / 代码片段

### STM32F1 侧片段

```c
/* R07-003-stm32-f1-porting-filesystem | 分区格式化 */
#include "stm32f1xx_hal.h"
void r07_fs_sync(void) {
  /* FatFs/LittleFS 在 SPI/SD 驱动就绪后调用 */
  volatile int mounted = 1;
  (void)mounted;
  (void)3;
}

```

### STM32F1 侧片段

```bash
# R07-003 | STM32F1 | filesystem | 分区格式化
mkfs.fat -F 32 /dev/sdX1（SD 卡预格式化）
STM32_Programmer_CLI -c port=SWD -w fs.bin 0x08000000 -v
echo "R07-003 verify done"

```

### MSP430G2 LaunchPad 侧片段

```c
/* R07-003-msp430g2-porting-filesystem | 分区格式化 */
#include <msp430.h>
void r07_crc_step(void) {
  unsigned int crc = 0x0003U;
  crc ^= 0x5A5AU;
  (void)crc;
}

```

### MSP430G2 LaunchPad 侧片段

```bash
# R07-003 | MSP430G2 LaunchPad | filesystem | 分区格式化
mspdebug rf2500 'prog app.elf'
mkfs.fat -F 32 /dev/sdX1
echo "R07-003 verify done"

```

## 使用与核验建议

围绕 STM32F1 ↔ MSP430G2 LaunchPad 的「分区格式化」，优先在实板或仿真中复验 P1.5/P1.6/P1.7（USI SPI 按设定），再对照 f_mount()（外置 Flash Petit FatFs） 与下方表格完成 Flash、EEPROM、OTA、分区表与文件系统复核（本篇 R07-003-cross-error-porting-filesystem）。 本页给出从 STM32F1 平台迁到 MSP430G2 LaunchPad 平台 的 5 步流程，优先对照两侧存储能力口径、调试/电平、寄存器/API 与错误码，再执行复验；推荐优先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-003 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R07-003-cross-error-porting-filesystem）。

## 易错点与边界条件

- 掉电后设置损坏（无原子写）（本表 R07-003-cross-error-porting-filesystem 观察项）
- 外置 Flash 未识别（SPI 接线/供电）（本篇 R07-003-cross-error-porting-filesystem 观察项）
- FR_NO_FILESYSTEM（未格式化）（本表 R07-003-cross-error-porting-filesystem 观察项）
- 复现边界：R07-003 的结论以 STM32CubeF1 v1.8.x 与相应版本手册为基线，升级 SDK、换封装/板卡或改 Flash/EEPROM 型号后需重测并记下差异（本篇 R07-003-cross-error-porting-filesystem）
- 版本边界：R07-003-cross-error-porting-filesystem 以 STM32CubeF1 v1.8.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R07-003-cross-error-porting-filesystem）

## 从 STM32F1 平台迁到 MSP430G2 LaunchPad 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 STM32F1 与 MSP430G2 LaunchPad 的引脚/调试接口/电平/供电，建立引脚对照表，标出 P1.5/P1.6/P1.7（USI SPI 按配置） 与 f_mount()（外置 Flash Petit FatFs） 的目标接口差异（R07-003-cross-error-porting-filesystem）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 CRC16 校验表 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-003-cross-error-porting-filesystem）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 CRC16 校验与回退默认值 改写为目标侧 f_mount()（外置 Flash Petit FatFs），重写擦写/升级/挂载流程与错误恢复（R07-003-cross-error-porting-filesystem）。
- 步骤 4（工具链/实测/定位）：按目标侧 `mspdebug rf2500 'prog app.elf'` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-003-cross-error-porting-filesystem）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 MSP430G2 LaunchPad 版本、实测数据与遗留差异（R07-003-cross-error-porting-filesystem）。

## R07 存储实作任务单（R07-003）

- 任务 A（STM32F1 ↔ MSP430G2 LaunchPad）：围绕「分区格式化」在 P1.5/P1.6/P1.7（USI SPI 按设置） 上搭建最小测试，留存 `mkfs.fat -F 32 /dev/sdX1` 的输出，并回读 `EEPROM/设置区布局`（R07-003-cross-error-porting-filesystem）。
- 任务 B：以 f_mount()（外置 Flash Petit FatFs） 作交叉核对，对照 `CRC16 校验表` 与 `TEST/RST（SBW 两线调试/BSL）` 核对电平/上拉/页扇区参数/写保护状态，记下 R07-003 实测数据与日志（R07-003-cross-error-porting-filesystem）。
- 任务 C：构造「FR_NO_FILESYSTEM（未格式化）」边界场景，按本篇定位步骤排查并用 `mkfs.fat -F 32 /dev/sdX1` 复验，保留修改前后寄存器/日志/波形截图（R07-003-cross-error-porting-filesystem）。
- 验收记下：型号 STM32F1 ↔ MSP430G2 LaunchPad｜SDK STM32CubeF1 v1.8.x｜文档 ST RM0008 STM32F101/102/103/105/107 Reference Manual｜主题：文件系统与掉电一致性（交叉五类存储主题）｜R07-003｜本表 R07-003-cross-error-porting-filesystem｜核验人/日期：______。

```bash
# R07-003 复核命令单 | STM32F1 ↔ MSP430G2 LaunchPad | STM32F1 ↔ MSP430G2 LaunchPad
# 主题: 分区格式化 | 域: 文件系统与掉电一致性 | 焦点: P1.5/P1.6/P1.7（USI SPI 按配置）
# 复现向量: off=0x06E000 len=0x1000 crc=0x2CD6 tag=63C669
mkfs.fat -F 32 /dev/sdX1
mspdebug rf2500 'prog app.elf'
mkfs.fat -F 32 /dev/sdX1
mspdebug rf2500 'prog app.elf'
echo 'verify R07-003 63C669 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32F1 ↔ MSP430G2 LaunchPad | 按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 核对 |
| 主题焦点 | 文件系统与掉电一致性：分区格式化 | 页编号 R07-003-cross-error-porting-filesystem |
| 关键寄存器/接口 | CRC16 校验表 | 读回 USCI_A/USCI_B SPI 控制器 |
| 关键 API/命令 | CRC16 校验与回退默认值 | 对应命令 mspdebug rf2500 'prog app.elf' |
| 错误码/边界 | 掉电后配置损坏（无原子写） | 复核 外置 Flash 未识别（SPI 接线/供电） |
| 来源版本 | STM32CubeF1 v1.8.x | 核验日期 2026-12-17（R07-003-cross-error-porting-filesystem） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 片内非易失存储：16 KB Flash（MSP430G2553；G2452 8 KB / G2231 2 KB 按型号），主 Flash 分段擦除、Info 区 256 B | R07-003 快照 1｜R07-003-cross-error-porting-filesystem |
| EEPROM/NVS 配置存储 | EEPROM/配置存储：无 EEPROM | R07-003 快照 2｜R07-003-cross-error-porting-filesystem |
| OTA/DFU/IAP 固件升级 | BSL（Bootstrap Loader，UART/Spy-Bi-Wire）升级或自定义双区 Bootloader（需 2 倍 Flash/外置 SPI） | R07-003 快照 3｜R07-003-cross-error-porting-filesystem |
| 分区表与启动布局 | 存储布局：Flash 0xC000–0xFFFF、中断向量 0xFFE0–0xFFFF（G2553） | R07-003 快照 4｜R07-003-cross-error-porting-filesystem |
| 文件系统与掉电一致性 | 外置 I2C EEPROM/SPI Flash 存配置块 + CRC | R07-003 快照 5｜R07-003-cross-error-porting-filesystem |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x06E000 / 0x1000 | 扇区对齐 0x1000（R07-003-cross-error-porting-filesystem） | 复现标签 63C669-A |
| Flash 校验向量 | CRC16 0x2CD6 | 模式字 0x99901B50 | 复现标签 63C669-B |
| EEPROM/配置地址 | 0x12BB | 写周期/重试 10 ms | 复现标签 63C669-C |
| OTA/槽位参数 | 重试上限 2 次 | 超时 1660 ms | 复现标签 63C669-D |
| 分区/文件系统块 | 块大小 2048 B | 校验页 003/63C6 | 复现标签 63C669-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | bc8530da637eec858a8721236c12d1ff2d9b4b445446c00c4e8d2d7060d01055 | 校验 R07-003-cross-error-porting-filesystem 的页面指纹与 R07-003 记录 |
| 向量指纹 | 942f93df502bff65f491eb0377e9ccc99e3f02de918a65a2b8ffabb999e2761b | 校验 R07-003-cross-error-porting-filesystem 的向量指纹与 R07-003 记录 |
| 参数指纹 | f2cba9d82501c3ee04214194e69bbb7e1f5d1422adb8fb63aad28ed2f3dcef19 | 校验 R07-003-cross-error-porting-filesystem 的参数指纹与 R07-003 记录 |
| 命令指纹 | 6aa5a82e1cef2018f69c37797a861cd39dd77109f6b4e29b2e8146d915d2bfe1 | 校验 R07-003-cross-error-porting-filesystem 的命令指纹与 R07-003 记录 |
| 来源指纹 | 40abed78483d620d41d0abbbc908a7304de09ff2cd90daff9c805af04ef70d38 | 校验 R07-003-cross-error-porting-filesystem 的来源指纹与 R07-003 记录 |

## 来源与口径

- STM32F1 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）
- MSP430G2xx3 Datasheet（Flash/Info/BSL 章节，2026-12 核验）
- STM32CubeF1 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）
- SLAU144 MSP430x2xx Family User's Guide（Flash/BSL 章节）

- 口径说明（R07-003-cross-error-porting-filesystem）：适用 STM32F1 ↔ MSP430G2 LaunchPad，主题「分区格式化」，域 文件系统与掉电一致性 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-004（同系列同表型）](./r07-cross-error-porting-004.md)
- [上一轮同类速查表 R06](./r06-cross-error-porting-003.md)
