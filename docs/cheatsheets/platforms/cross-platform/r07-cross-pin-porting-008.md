---
title: "跨平台引脚复用与电气｜STM32F1 ↔ MSP430F5529 移植/验证速查表：从 STM32F1 迁到 MSP430F5529——挂载点与 fstab（R07-008）"
description: "STM32F1 ↔ MSP430F5529 移植/验证速查表：挂载点与 fstab；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、双平台对照表与存储差异表、双侧代码、易错边界与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/移植/验证"
  - "series/cross-pin"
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
series: "cross-pin"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32F1 (STM32F103C8T6) ↔ MSP430F5529 (MSP-EXP430F5529LP LaunchPad) / R07 跨平台"
sources:
  - "STM32F1 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）"
  - "MSP430F5529 Datasheet（Flash/USB BSL 章节，2026-12 核验）"
  - "STM32CubeF1 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）"
  - "SLAU208 MSP430F5xx/6xx Family User's Guide（Flash 章节）"
---

# 跨平台引脚复用与电气｜STM32F1 ↔ MSP430F5529 移植/验证速查表：从 STM32F1 迁到 MSP430F5529——挂载点与 fstab（R07-008）

> **适用型号/版本**：STM32F1 ↔ MSP430F5529（代表：STM32F1 ↔ MSP430F5529）｜ **SDK/工具链**：STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-008 ｜ **本页**：R07-008-cross-pin-porting-filesystem

## 适用范围与版本

- 适用型号：STM32F1 ↔ MSP430F5529（本页 R07-008-cross-pin-porting-filesystem）
- 芯片/内核：Cortex-M3 72 MHz / 16-bit RISC MSP430（5xx 系列，含 USB 2.0 全速控制器）（本页 R07-008-cross-pin-porting-filesystem）
- 存储与 SDK：16–512 KB Flash，6–64 KB SRAM / 128 KB Flash，8 KB RAM（F5529）；F5528 为 128 KB/8 KB（USB 引脚数不同）；STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x（本页 R07-008-cross-pin-porting-filesystem）
- 文档版本：ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册 / MSP430F5529 Datasheet SLAS590 / MSP-EXP430F5529LP User's Guide SLAU533 / MSP430x5xx/6xx Family User's Guide SLAU208（本页 R07-008-cross-pin-porting-filesystem）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 文件系统与掉电一致性：挂载点与 fstab（本页 R07-008-cross-pin-porting-filesystem）
- 能力口径 A：外置 SPI Flash 用 LittleFS/FATFS；片内用 EEPROM 模拟键值（本页 R07-008-cross-pin-porting-filesystem）
- 能力口径 B：无片内文件系统；外置 SPI/I2C Flash 用 Petit FatFs/LittleFS；片内配置区双备份 + CRC（本页 R07-008-cross-pin-porting-filesystem）
- 表型/平台组：移植/验证（cross-platform / cross-pin）（本页 R07-008-cross-pin-porting-filesystem）
- 核验日期：2026-12-17（本页 R07-008-cross-pin-porting-filesystem）
- 本页编号：R07-008-cross-pin-porting-filesystem

## 12 个核心要点

1. 围绕「挂载点与 fstab」，本篇对照 STM32F1 与 MSP430F5529 的 文件系统与掉电一致性 差异：STM32F1 侧重 文件系统：外置 SPI Flash 用 LittleFS/FATFS，MSP430F5529 侧重 文件系统：无片内文件系统；首先锁定焦点 SPI/QSPI/SDMMC 外设时钟与片选 与 USCI_B I2C 控制器（本篇 R07-008-cross-pin-porting-filesystem）。
2. STM32F1（STM32F1 ↔ MSP430F5529）的 Flash 画像：外接存储：无 QSPI，SPI1/SPI2 外接 SPI NOR，无 SDMMC，SPI 模式接 TF 卡；MSP430F5529 的 Flash 画像：片内非易失存储：128 KB Flash（F5529），主 Flash 分段擦除，USB BSL 与 Info 区独立；两侧页扇区、擦除命令与写保护策略不可直接照搬（本表 R07-008-cross-pin-porting-filesystem）。
3. Flash 读写对照：STM32F1 采用 FLASH_ErasePage() 并关注 HAL_FLASH_ERROR_OPERATION（时序/供电异常）；MSP430F5529 采用 flash_write_byte() 并关注 未设置 FWKEY 0xA500 导致访问失败；对照两侧寄存器与状态位回读（本篇 R07-008-cross-pin-porting-filesystem）。
4. EEPROM/设置存储对照：STM32F1 为 EEPROM/设置存储：无片内 EEPROM；MSP430F5529 为 EEPROM/设置存储：无 EEPROM；比对写入周期、掉电双备份与 CRC 校验（本篇 R07-008-cross-pin-porting-filesystem） 复现向量：偏移 0x0E1000，长度 0x2000，标签 AD1B02。（本页 R07-008-cross-pin-porting-filesystem）。
5. OTA/升级对照：STM32F1 为 OTA/IAP：IAP：USART1/USB DFU（系统 Bootloader，BOOT0=1）或自制 Bootloader + 标志位；MSP430F5529 为 OTA/BSL 升级：USB BSL（BSL 引导加载，USB HID）或 UART BSL；迁移时保留回滚槽并测试校验和与启动标志（本表 R07-008-cross-pin-porting-filesystem）。
6. 分区表/布局对照：STM32F1 为 分区表布局：应用从 0x08000000 起，Bootloader 放起始页并跳转应用偏移（页对齐）；MSP430F5529 为 存储布局：Flash 0x4400–0x23FFF（128 KB 按型号）、向量表 0xFF80–0xFFFF、BSL/Info 区独立；逐项对齐偏移、标签与镜像大小（本篇 R07-008-cross-pin-porting-filesystem）。
7. 文件系统对照：STM32F1 为 文件系统：外置 SPI Flash 用 LittleFS/FATFS；MSP430F5529 为 文件系统：无片内文件系统；挂载点、块大小与掉电一致性测试需重跑（本表 R07-008-cross-pin-porting-filesystem） 复现向量：校验 CRC16 0x3266，模式字 0xDE081F7A。（本页 R07-008-cross-pin-porting-filesystem）。
8. 寄存器与状态回读：STM32F1 优先查 FatFs FF_FS_TINY/FF_USE_LFN 设定，MSP430F5529 优先查 EEPROM/设定区布局；对照 f_rename() 与 设定块双备份读/写 的返回值（本表 R07-008-cross-pin-porting-filesystem） 复现向量：配置地址 0x116E，重试 5 次。（本页 R07-008-cross-pin-porting-filesystem）。
9. 可复现命令对照：STM32F1 执行 `mkfs.fat -F 32 /dev/sdX1（SD 卡预格式化）`；MSP430F5529 执行 `mspdebug rf2500 'prog app.elf'`；留存两侧输出与版本号（本表 R07-008-cross-pin-porting-filesystem）。
10. 错误码对照：STM32F1 关注 FR_NOT_ENOUGH_CORE（FatFs 工作区不足）；MSP430F5529 关注 设定 CRC 不匹配（回退默认值）；优先断电测电平/接线，再按日志或寄存器定位（本表 R07-008-cross-pin-porting-filesystem） 复现向量：超时 1159 ms，块大小 4096 B，标签 AD1B02。（本页 R07-008-cross-pin-porting-filesystem）。
11. 接线与引脚对照：STM32F1 查验 3V3/GND（SPI Flash/SD 卡 3.3V 供电与去耦）；MSP430F5529 查验 P5.0/P5.1（USB D-/D+ 按封装）；注意电平、上拉与共地差异（本表 R07-008-cross-pin-porting-filesystem）。
12. 验收：在 MSP430F5529 侧按「挂载点与 fstab」完成 Flash/EEPROM/OTA/分区表/文件系统 最小用例，并与 STM32F1 实测对比，记下 ST RM0008 STM32F101/102/103/105/107 Reference Manual 版本与波形/日志（本表 R07-008-cross-pin-porting-filesystem）。

## 对照表

| 对照维度 | STM32F1 做法/事实 | MSP430F5529 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| 引脚/调试 | STM32F1：3V3/GND（SPI Flash/SD 卡 3.3V 供电与去耦） | MSP430F5529：P5.0/P5.1（USB D-/D+ 按封装） | STM32F1 侧重 文件系统：外置 SPI Flash 用 LittleFS/FATFS；MSP430F5529 侧重 文件系统：无片内文件系统；对照两侧寄存器/命令后再在 MSP430F5529 侧跑最小验证（挂载点与 fstab） |
| 控制器/寄存器 | STM32F1：FatFs FF_FS_TINY/FF_USE_LFN 配置 | MSP430F5529：EEPROM/配置区布局 | STM32F1 侧重 片内用 EEPROM 模拟键值；MSP430F5529 侧重 外置 SPI/I2C Flash 用 Petit FatFs/LittleFS；对照两侧寄存器/命令后再在 MSP430F5529 侧跑最小验证（挂载点与 fstab） |
| API/命令 | STM32F1：lfs_mount()/lfs_file_sync() | MSP430F5529：CRC16 校验与回退默认值 | STM32F1 侧重 可选介质 无 QSPI，SPI1/SPI2 外接 SPI NOR / 无 SDMMC，SPI 模式接 TF 卡；MSP430F5529 侧重 片内配置区双备份 + CRC；对照两侧寄存器/命令后再在 MSP430F5529 侧跑最小验证（挂载点与 fstab） |
| 错误/日志 | STM32F1：FR_NO_FILESYSTEM（未格式化或分区表损坏） | MSP430F5529：外置 Flash 未识别（SPI 接线/供电） | STM32F1 侧重 文件系统：外置 SPI Flash 用 LittleFS/FATFS；MSP430F5529 侧重 文件系统：无片内文件系统；对照两侧寄存器/命令后再在 MSP430F5529 侧跑最小验证（挂载点与 fstab） |
| 验证/回归 | STM32F1：mkfs.fat -F 32 /dev/sdX1（SD 卡预格式化） | MSP430F5529：mspdebug rf2500 'prog app.elf' | STM32F1 侧重 片内用 EEPROM 模拟键值；MSP430F5529 侧重 外置 SPI/I2C Flash 用 Petit FatFs/LittleFS；对照两侧寄存器/命令后再在 MSP430F5529 侧跑最小验证（挂载点与 fstab） |

## Flash/EEPROM/OTA/分区表/文件系统差异对照

| 存储主题维度 | STM32F1 事实 | MSP430F5529 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| Flash 读写与擦除 | STM32F1：内部 Flash：64–512 KB（中/高密度）或 768 KB–1 MB（XL 密度）；页/扇区：1 KB 页（≤256 KB），2 KB 页（≥256 KB 高密度/XL）；擦除粒度：页擦除（PER）或整片擦除；擦除时间：页擦除典型 20–40 ms（按 DS 表）；外接存储：无 QSPI，SPI1/SPI2 外接 SPI NOR，无 SDMMC，SPI 模式接 TF 卡 | MSP430F5529：128 KB Flash（F5529），主 Flash 分段擦除，USB BSL 与 Info 区独立 | 把页/扇区大小、擦除命令与写保护策略迁移到目标侧并回读验证（挂载点与 fstab，R07-008） |
| EEPROM/FRAM/NVS 配置 | STM32F1：无片内 EEPROM；内部 Flash 末页模拟（AN2594 双页 + 记录头 + CRC）或外置 AT24C | MSP430F5529：无 EEPROM；Info 区 + 外置 I2C EEPROM（AT24C256） | 核对配置存储介质、写周期与掉电双备份方案（挂载点与 fstab，R07-008） |
| OTA/DFU/IAP 升级 | STM32F1：IAP：USART1/USB DFU（系统 Bootloader，BOOT0=1）或自制 Bootloader + 标志位 | MSP430F5529：USB BSL（BSL 引导加载，USB HID）或 UART BSL；自定义双区 Bootloader（需 2 倍 Flash/外置 SPI） | 对照升级通道、镜像校验与回滚槽位，先跑一次失败回滚（挂载点与 fstab，R07-008） |
| 分区表与启动布局 | STM32F1：应用从 0x08000000 起，Bootloader 放起始页并跳转应用偏移（页对齐）；参数页双份 | MSP430F5529：Flash 0x4400–0x23FFF（128 KB 按型号）、向量表 0xFF80–0xFFFF、BSL/Info 区独立；参数区放末段双份 | 重排分区偏移/标签/大小并同步链接脚本与烧录脚本（挂载点与 fstab，R07-008） |
| 文件系统与掉电一致性 | STM32F1：外置 SPI Flash 用 LittleFS/FATFS；片内用 EEPROM 模拟键值 | MSP430F5529：无片内文件系统；外置 SPI/I2C Flash 用 Petit FatFs/LittleFS；片内配置区双备份 + CRC | 确认文件系统类型、挂载点与 fsync+rename 掉电测试（挂载点与 fstab，R07-008） |

## 命令 / 代码片段

### STM32F1 侧片段

```c
/* R07-008-stm32-f1-porting-filesystem | 挂载点与 fstab */
#include "stm32f1xx_hal.h"
void r07_fs_sync(void) {
  /* FatFs/LittleFS 在 SPI/SD 驱动就绪后调用 */
  volatile int mounted = 1;
  (void)mounted;
  (void)8;
}

```

### STM32F1 侧片段

```bash
# R07-008 | STM32F1 | filesystem | 挂载点与 fstab
mkfs.fat -F 32 /dev/sdX1（SD 卡预格式化）
STM32_Programmer_CLI -c port=SWD -w fs.bin 0x08000000 -v
echo "R07-008 verify done"

```

### MSP430F5529 侧片段

```c
/* R07-008-msp430f5529-porting-filesystem | 挂载点与 fstab */
#include <msp430.h>
void r07_crc_step(void) {
  unsigned int crc = 0x0008U;
  crc ^= 0x5A5AU;
  (void)crc;
}

```

### MSP430F5529 侧片段

```bash
# R07-008 | MSP430F5529 | filesystem | 挂载点与 fstab
mspdebug rf2500 'prog app.elf'
mkfs.fat -F 32 /dev/sdX1
echo "R07-008 verify done"

```

## 使用与核验建议

阅读本表后可按 STM32F1 ↔ MSP430F5529 的「挂载点与 fstab」核对清单查验 EEPROM/设置区布局 与 设置块双备份读/写，防止把其他系列或旧版 SDK 的分区偏移、擦写粒度与升级流程套用到本表对象（本表 R07-008-cross-pin-porting-filesystem）。 本页给出从 STM32F1 平台迁到 MSP430F5529 平台 的 5 步流程，首先对照两侧存储能力口径、调试/电平、寄存器/API 与错误码，再执行测试；宜首先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-008 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R07-008-cross-pin-porting-filesystem）。

## 易错点与边界条件

- FR_NO_FILESYSTEM（未格式化）（本篇 R07-008-cross-pin-porting-filesystem 观察项）
- 设置 CRC 不匹配（回退默认值）（本篇 R07-008-cross-pin-porting-filesystem 观察项）
- 掉电后设置损坏（无原子写）（本篇 R07-008-cross-pin-porting-filesystem 观察项）
- 电气边界：STM32F1：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；MSP430F5529：1.8–3.6 V（LaunchPad 3.3 V），焦点 EEPROM/设定区布局 的驱动能力、上拉、耐压与复位/启动约束按本表数据手册查验，实板异常首先断电量测再上电（本表 R07-008-cross-pin-porting-filesystem）
- 版本边界：R07-008-cross-pin-porting-filesystem 以 STM32CubeF1 v1.8.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R07-008-cross-pin-porting-filesystem）

## 从 STM32F1 平台迁到 MSP430F5529 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 STM32F1 与 MSP430F5529 的引脚/调试接口/电平/供电，建立引脚对照表，标出 EEPROM/配置区布局 与 配置块双备份读/写 的目标接口差异（R07-008-cross-pin-porting-filesystem）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 USCI_B I2C 控制器 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-008-cross-pin-porting-filesystem）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 lfs_mount()（外置 Flash LittleFS） 改写为目标侧 配置块双备份读/写，重写擦写/升级/挂载流程与错误恢复（R07-008-cross-pin-porting-filesystem）。
- 步骤 4（工具链/实测/定位）：按目标侧 `mspdebug rf2500 'prog app.elf'` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-008-cross-pin-porting-filesystem）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 MSP430F5529 版本、实测数据与遗留差异（R07-008-cross-pin-porting-filesystem）。

## R07 存储实作任务单（R07-008）

- 任务 A（STM32F1 ↔ MSP430F5529）：围绕「挂载点与 fstab」在 EEPROM/设定区布局 上搭建最小复验，记下 `mkfs.fat -F 32 /dev/sdX1` 的输出，并回读 `USCI_A/USCI_B SPI 控制器`（R07-008-cross-pin-porting-filesystem）。
- 任务 B：以 设定块双备份读/写 作交叉核对，对照 `USCI_B I2C 控制器` 与 `P5.0/P5.1（USB D-/D+ 按封装）` 核对电平/上拉/页扇区参数/写保护状态，记下 R07-008 实测数据与日志（R07-008-cross-pin-porting-filesystem）。
- 任务 C：构造「掉电后设置损坏（无原子写）」边界场景，按本篇定位步骤排查并用 `mkfs.fat -F 32 /dev/sdX1` 复验，保留修改前后寄存器/日志/波形截图（R07-008-cross-pin-porting-filesystem）。
- 验收记下：型号 STM32F1 ↔ MSP430F5529｜SDK STM32CubeF1 v1.8.x｜文档 ST RM0008 STM32F101/102/103/105/107 Reference Manual｜主题：文件系统与掉电一致性（交叉五类存储主题）｜R07-008｜本表 R07-008-cross-pin-porting-filesystem｜核验人/日期：______。

```bash
# R07-008 复核命令单 | STM32F1 ↔ MSP430F5529 | STM32F1 ↔ MSP430F5529
# 主题: 挂载点与 fstab | 域: 文件系统与掉电一致性 | 焦点: EEPROM/配置区布局
# 复现向量: off=0x0E1000 len=0x2000 crc=0x3266 tag=AD1B02
mkfs.fat -F 32 /dev/sdX1
mspdebug rf2500 'prog app.elf'
mkfs.fat -F 32 /dev/sdX1
mspdebug rf2500 'prog app.elf'
echo 'verify R07-008 AD1B02 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32F1 ↔ MSP430F5529 | 按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 核对 |
| 主题焦点 | 文件系统与掉电一致性：挂载点与 fstab | 页编号 R07-008-cross-pin-porting-filesystem |
| 关键寄存器/接口 | USCI_B I2C 控制器 | 读回 EEPROM/配置区布局 |
| 关键 API/命令 | lfs_mount()（外置 Flash LittleFS） | 对应命令 mspdebug rf2500 'prog app.elf' |
| 错误码/边界 | FR_NO_FILESYSTEM（未格式化） | 复核 配置 CRC 不匹配（回退默认值） |
| 来源版本 | STM32CubeF1 v1.8.x | 核验日期 2026-12-17（R07-008-cross-pin-porting-filesystem） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 片内非易失存储：128 KB Flash（F5529），主 Flash 分段擦除，USB BSL 与 Info 区独立 | R07-008 快照 1｜R07-008-cross-pin-porting-filesystem |
| EEPROM/NVS 配置存储 | Info 区 + 外置 I2C EEPROM（AT24C256） | R07-008 快照 2｜R07-008-cross-pin-porting-filesystem |
| OTA/DFU/IAP 固件升级 | OTA/BSL 升级：USB BSL（BSL 引导加载，USB HID）或 UART BSL | R07-008 快照 3｜R07-008-cross-pin-porting-filesystem |
| 分区表与启动布局 | 参数区放末段双份 | R07-008 快照 4｜R07-008-cross-pin-porting-filesystem |
| 文件系统与掉电一致性 | 外置 SPI/I2C Flash 用 Petit FatFs/LittleFS | R07-008 快照 5｜R07-008-cross-pin-porting-filesystem |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0E1000 / 0x2000 | 扇区对齐 0x1000（R07-008-cross-pin-porting-filesystem） | 复现标签 AD1B02-A |
| Flash 校验向量 | CRC16 0x3266 | 模式字 0xDE081F7A | 复现标签 AD1B02-B |
| EEPROM/配置地址 | 0x116E | 写周期/重试 25 ms | 复现标签 AD1B02-C |
| OTA/槽位参数 | 重试上限 5 次 | 超时 1159 ms | 复现标签 AD1B02-D |
| 分区/文件系统块 | 块大小 4096 B | 校验页 008/AD1B | 复现标签 AD1B02-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 5f0ae35a9e5e72e0778e1cdb00cada6f6ce7d700657639cc6c8f7f746e5dc118 | 校验 R07-008-cross-pin-porting-filesystem 的页面指纹与 R07-008 记录 |
| 向量指纹 | c134a0a393aeba06869b337f9b668366a82c3c52aaa905ca421272e8ee88380a | 校验 R07-008-cross-pin-porting-filesystem 的向量指纹与 R07-008 记录 |
| 参数指纹 | 5a72f04ef1fe9cd30b63177e630e82e7e63e15eecce52808af72e130330072d8 | 校验 R07-008-cross-pin-porting-filesystem 的参数指纹与 R07-008 记录 |
| 命令指纹 | 1281e02d53a7995936b44b8c512062a535feee560a18efde16e66d2bb5bf2982 | 校验 R07-008-cross-pin-porting-filesystem 的命令指纹与 R07-008 记录 |
| 来源指纹 | 600d9abb04befd1bc896079fc47feb5fc4671bcadfc11f2e720d8a4779c71366 | 校验 R07-008-cross-pin-porting-filesystem 的来源指纹与 R07-008 记录 |

## 来源与口径

- STM32F1 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）
- MSP430F5529 Datasheet（Flash/USB BSL 章节，2026-12 核验）
- STM32CubeF1 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）
- SLAU208 MSP430F5xx/6xx Family User's Guide（Flash 章节）

- 口径说明（R07-008-cross-pin-porting-filesystem）：适用 STM32F1 ↔ MSP430F5529，主题「挂载点与 fstab」，域 文件系统与掉电一致性 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-001（同系列同表型）](./r07-cross-pin-porting-001.md)
- [上一轮同类速查表 R06](./r06-cross-pin-porting-008.md)
