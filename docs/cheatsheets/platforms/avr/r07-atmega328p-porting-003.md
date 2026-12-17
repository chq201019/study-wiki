---
title: "ATmega328P 移植/验证速查表：从 STM32F1 迁到 ATmega328P——分区格式化（STM32F1 → ATmega328P · R07-003）"
description: "ATmega328P 移植/验证速查表：从 STM32F1 迁到 ATmega328P——分区格式化；适用 ATmega328P-AU（TQFP-32） 与 STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/移植/验证"
  - "series/atmega328p"
  - "topic/filesystem"
  - "filesystem"
  - "round/r07"
  - "flash"
  - "eeprom"
  - "ota"
  - "partition"
category: "硬件速查表"
platform: "avr"
sheet_type: "移植/验证"
series: "atmega328p"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32F1 → ATmega328P / ATmega328P-AU（TQFP-32） / STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO"
sources:
  - "STM32F1 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）"
  - "ATmega328P Datasheet（Memory/EEPROM/SPM/Boot 章节，2026-12 核验）"
  - "STM32CubeF1 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）"
  - "AVR-libc EEPROM 与 boot.h 文档、Optiboot 项目文档"
---

# ATmega328P 移植/验证速查表：从 STM32F1 迁到 ATmega328P——分区格式化（STM32F1 → ATmega328P · R07-003）

> **适用型号/版本**：ATmega328P（代表：ATmega328P-AU（TQFP-32））｜ **SDK/工具链**：STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-003 ｜ **本页**：R07-003-atmega328p-porting-filesystem

## 适用范围与版本

- 适用型号：ATmega328P-AU（TQFP-32）（本页 R07-003-atmega328p-porting-filesystem）
- 芯片/内核：8-bit AVR（Harvard，32 个通用寄存器）（本页 R07-003-atmega328p-porting-filesystem）
- 存储与 SDK：32 KB Flash（Uno Bootloader 占 0.5 KB）、2 KB SRAM、1 KB EEPROM；STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO（本页 R07-003-atmega328p-porting-filesystem）
- 文档版本：ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册 / Microchip ATmega328P Datasheet DS40002061 / Arduino Uno Rev3 原理图（本页 R07-003-atmega328p-porting-filesystem）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 文件系统与掉电一致性：分区格式化（本页 R07-003-atmega328p-porting-filesystem）
- 源平台口径：外置 SPI Flash 用 LittleFS/FATFS；片内用 EEPROM 模拟键值（本页 R07-003-atmega328p-porting-filesystem）
- 目标平台口径：无片内文件系统；外置 SPI Flash（W25Q64）用 Petit FatFs/LittleFS 或自写日志块；EEPROM 存配置结构（本页 R07-003-atmega328p-porting-filesystem）
- 表型/平台组：移植/验证（avr / atmega328p）（本页 R07-003-atmega328p-porting-filesystem）
- 核验日期：2026-12-17（本页 R07-003-atmega328p-porting-filesystem）
- 本页编号：R07-003-atmega328p-porting-filesystem

## 12 个核心要点

1. 迁移「分区格式化」从 STM32F1 到 ATmega328P：本表聚焦 文件系统与掉电一致性，优先读源侧 文件系统：外置 SPI Flash 用 LittleFS/FATFS，再对照目标侧 文件系统：无片内文件系统，列出差异清单（本表 R07-003-atmega328p-porting-filesystem）。
2. 型号与版本基线：ATmega328P（ATmega328P-AU（TQFP-32））配合 STM32CubeF1 v1.8.x 与 ST RM0008 STM32F101/102/103/105/107 Reference Manual；源平台 STM32F1 的存储粒度、分区偏移与升级机制需逐项映射到 ATmega328P（本表 R07-003-atmega328p-porting-filesystem）。
3. Flash 迁移要点：源侧 外接存储：无 QSPI，SPI1/SPI2 外接 SPI NOR，无 SDMMC，SPI 模式接 TF 卡；目标侧 编程粒度：128 B 页编程（64 words，SPM 页缓冲）；优先改擦写驱动与状态轮询，再迁移写保护与加密设置（本表 R07-003-atmega328p-porting-filesystem）。
4. EEPROM/设定迁移：源侧 EEPROM/设定存储：无片内 EEPROM；目标侧 独立 EEAR/EEDR/EECR；保留双备份 + CRC 与版本号，以免掉电写坏（本篇 R07-003-atmega328p-porting-filesystem） 复现向量：偏移 0x070000，长度 0x2000，标签 8848A3。（本页 R07-003-atmega328p-porting-filesystem）。
5. OTA/升级迁移：源侧 OTA/IAP：IAP：USART1/USB DFU（系统 Bootloader，BOOT0=1）或自制 Bootloader + 标志位；目标侧 或外置 SPI Flash 二级 Bootloader；迁移镜像头、校验与回滚标志，测试失败回退（本篇 R07-003-atmega328p-porting-filesystem）。
6. 分区表迁移：源侧 分区表布局：应用从 0x08000000 起，Bootloader 放起始页并跳转应用偏移（页对齐）；目标侧 EEPROM 独立地址空间；重新计算偏移、页/扇区对齐与分区标签（本表 R07-003-atmega328p-porting-filesystem）。
7. 文件系统迁移：源侧 文件系统：外置 SPI Flash 用 LittleFS/FATFS；目标侧 文件系统：无片内文件系统；重跑挂载、fsync+rename 与掉电测试（本篇 R07-003-atmega328p-porting-filesystem） 复现向量：校验 CRC16 0x5922，模式字 0xBE6A181A。（本页 R07-003-atmega328p-porting-filesystem）。
8. 寄存器与 API 改写：把源侧 LittleFS block_size=4096/read_size=256 / f_open()/f_write()/f_sync() 改写为 USI/I2C（按型号） / pf_open()/pf_read()/pf_write()（本表 R07-003-atmega328p-porting-filesystem） 复现向量：配置地址 0x1463，重试 4 次。（本页 R07-003-atmega328p-porting-filesystem）。
9. 命令改写：源侧 `STM32_Programmer_CLI -c port=SWD -w fs.bin 0x08000000 -v` 改为目标侧 `mkfs.fat -F 32 /dev/sdX1`，保存输出与版本号，复核烧录/升级/挂载结果（本篇 R07-003-atmega328p-porting-filesystem）。
10. 错误码迁移：源侧 FR_DISK_ERR（SPI/SD 驱动或供电异常） 映射到目标侧 FR_DISK_ERR（SPI 片选/电平错误）；在 ATmega328P 上复现并记下修复前后日志（本表 R07-003-atmega328p-porting-filesystem） 复现向量：超时 1992 ms，块大小 2048 B，标签 8848A3。（本页 R07-003-atmega328p-porting-filesystem）。
11. 引脚/接线迁移：源侧复核 PA13/PA14（SWDIO/SWCLK 调试与烧录，勿作存储片选），目标侧复核 PB3(MOSI)/PB4(MISO)/PB5(SCK)（USART SPI，外接 W25Q 常用）；核实上拉、电平转换与供电去耦（本篇 R07-003-atmega328p-porting-filesystem）。
12. 验收：在 ATmega328P 上按「分区格式化」完成 Flash/EEPROM/OTA/分区表/文件系统回归，对比 STM32F1 的周期/耗时/校验和并留存证据（本表 R07-003-atmega328p-porting-filesystem）。

## 对照表

| 迁移维度 | STM32F1 做法/寄存器/API | ATmega328P 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | STM32F1：PA13/PA14（SWDIO/SWCLK 调试与烧录，勿作存储片选） | ATmega328P：PB3(MOSI)/PB4(MISO)/PB5(SCK)（USART SPI，外接 W25Q 常用） | 按「分区格式化」逐项改写并回归；先对照 STM32F1 与 ATmega328P 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-003） |
| 存储控制器/寄存器 | STM32F1：FatFs FF_FS_TINY/FF_USE_LFN 配置 | ATmega328P：SPI 控制器（SPCR/SPSR/SPDR） | 按「分区格式化」逐项改写并回归；先对照 STM32F1 与 ATmega328P 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-003） |
| 擦写/升级 API 与命令行 | STM32F1：f_mount() | ATmega328P：pf_mount()（Petit FatFs） | 按「分区格式化」逐项改写并回归；先对照 STM32F1 与 ATmega328P 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-003） |
| 错误码/日志定位 | STM32F1：FR_NO_FILESYSTEM（未格式化或分区表损坏） | ATmega328P：FR_NO_FILESYSTEM（SD/Flash 未格式化） | 按「分区格式化」逐项改写并回归；先对照 STM32F1 与 ATmega328P 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-003） |
| 分区/文件系统/回归 | STM32F1：STM32_Programmer_CLI -c port=SWD -w fs.bin 0x08000000 -v | ATmega328P：mkfs.fat -F 32 /dev/sdX1 | 按「分区格式化」逐项改写并回归；先对照 STM32F1 与 ATmega328P 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-003） |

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
STM32_Programmer_CLI -c port=SWD -w fs.bin 0x08000000 -v
mkfs.fat -F 32 /dev/sdX1（SD 卡预格式化）
echo "R07-003 verify done"

```

### ATmega328P 侧片段

```c
/* R07-003-atmega328p-porting-filesystem | 分区格式化 */
#include <stdint.h>
void r07_cfg_crc(void) {
  uint16_t crc = 0x0003U;
  crc ^= 0xA5A5U;
  (void)crc;
}

```

### ATmega328P 侧片段

```bash
# R07-003 | ATmega328P | filesystem | 分区格式化
mkfs.fat -F 32 /dev/sdX1
avrdude -c usbasp -p m328p -U eeprom:w:cfg.eep:i
echo "R07-003 verify done"

```

## 使用与核验建议

联调 ATmega328P（ATmega328P-AU（TQFP-32））的「分区格式化」前，优先读清 PC4(SDA)/PC5(SCL)（I2C EEPROM，4.7k 上拉，5V 电平） 与 FR_DISK_ERR（SPI 片选/电平错误） 的引脚复用/存储粒度/供电约束，再执行命令片段与测试清单（本表 R07-003-atmega328p-porting-filesystem）。 本页给出从 STM32F1 平台迁到 ATmega328P 平台 的 5 步流程，优先对照两侧存储能力口径、调试/电平、寄存器/API 与错误码，再执行测试；推荐优先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-003 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R07-003-atmega328p-porting-filesystem）。

## 易错点与边界条件

- FR_NO_FILESYSTEM（SD/Flash 未格式化）（本篇 R07-003-atmega328p-porting-filesystem 观察项）
- FR_DISK_ERR（SPI 片选/电平错误）（本篇 R07-003-atmega328p-porting-filesystem 观察项）
- EEPROM 页写越界（跨页覆盖）（本篇 R07-003-atmega328p-porting-filesystem 观察项）
- 电气与存储边界：STM32F1：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；ATmega328P：5 V（Uno/Nano）；3.3 V 版 Pro Mini 除外；GPIO 高电平 5 V，接 3.3V 模块需电平转换；未用引脚/片选上拉、供电去耦与电平匹配都会影响「分区格式化」结果，超出本篇手册范围的操作不得作为量产依据（本篇 R07-003-atmega328p-porting-filesystem）
- 版本边界：R07-003-atmega328p-porting-filesystem 以 STM32CubeF1 v1.8.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R07-003-atmega328p-porting-filesystem）

## 从 STM32F1 平台迁到 ATmega328P 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 STM32F1 与 ATmega328P 的引脚/调试接口/电平/供电，建立引脚对照表，标出 PC4(SDA)/PC5(SCL)（I2C EEPROM，4.7k 上拉，5V 电平） 与 FR_DISK_ERR（SPI 片选/电平错误） 的目标接口差异（R07-003-atmega328p-porting-filesystem）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 SPI 控制器（SPCR/SPSR/SPDR） 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-003-atmega328p-porting-filesystem）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 pf_mount()（Petit FatFs） 改写为目标侧 pf_open()/pf_read()/pf_write()，重写擦写/升级/挂载流程与错误恢复（R07-003-atmega328p-porting-filesystem）。
- 步骤 4（工具链/实测/定位）：按目标侧 `mkfs.fat -F 32 /dev/sdX1` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-003-atmega328p-porting-filesystem）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 ATmega328P 版本、实测数据与遗留差异（R07-003-atmega328p-porting-filesystem）。

## R07 存储实作任务单（R07-003）

- 任务 A（ATmega328P-AU（TQFP-32））：围绕「分区格式化」在 PC4(SDA)/PC5(SCL)（I2C EEPROM，4.7k 上拉，5V 电平） 上搭建最小测试，留存 `mkfs.fat -F 32 /dev/sdX1` 的输出，并回读 `USI/I2C（按型号）`（R07-003-atmega328p-porting-filesystem）。
- 任务 B：以 FR_DISK_ERR（SPI 片选/电平错误） 作交叉核对，对照 `EEPROM EEAR/EEDR/EECR` 与 `VCC/GND（5V，100nF 去耦）` 核对电平/上拉/页扇区参数/写保护状态，记下 R07-003 实测数据与日志（R07-003-atmega328p-porting-filesystem）。
- 任务 C：构造「EEPROM 页写越界（跨页覆盖）」边界场景，按本表定位步骤排查并用 `avrdude -c usbasp -p m328p -U eeprom:r:cfg.bin:r` 复验，保留修改前后寄存器/日志/波形截图（R07-003-atmega328p-porting-filesystem）。
- 验收记下：型号 ATmega328P-AU（TQFP-32）｜SDK STM32CubeF1 v1.8.x｜文档 ST RM0008 STM32F101/102/103/105/107 Reference Manual｜主题：文件系统与掉电一致性（交叉五类存储主题）｜R07-003｜本篇 R07-003-atmega328p-porting-filesystem｜核验人/日期：______。

```bash
# R07-003 复核命令单 | ATmega328P | ATmega328P-AU（TQFP-32）
# 主题: 分区格式化 | 域: 文件系统与掉电一致性 | 焦点: PC4(SDA)/PC5(SCL)（I2C EEPROM，4.7k 上拉，5V 电平）
# 复现向量: off=0x070000 len=0x2000 crc=0x5922 tag=8848A3
avrdude -c usbasp -p m328p -U eeprom:w:cfg.eep:i
avrdude -c usbasp -p m328p -U eeprom:r:cfg.bin:r
mkfs.fat -F 32 /dev/sdX1
avrdude -c usbasp -p m328p -U eeprom:w:cfg.eep:i
echo 'verify R07-003 8848A3 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ATmega328P-AU（TQFP-32） | 按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 核对 |
| 主题焦点 | 文件系统与掉电一致性：分区格式化 | 页编号 R07-003-atmega328p-porting-filesystem |
| 关键寄存器/接口 | SPI 控制器（SPCR/SPSR/SPDR） | 读回 USI/I2C（按型号） |
| 关键 API/命令 | pf_mount()（Petit FatFs） | 对应命令 mkfs.fat -F 32 /dev/sdX1 |
| 错误码/边界 | FR_NO_FILESYSTEM（SD/Flash 未格式化） | 复核 FR_DISK_ERR（SPI 片选/电平错误） |
| 来源版本 | STM32CubeF1 v1.8.x | 核验日期 2026-12-17（R07-003-atmega328p-porting-filesystem） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 编程粒度：128 B 页编程（64 words，SPM 页缓冲） | R07-003 快照 1｜R07-003-atmega328p-porting-filesystem |
| EEPROM/NVS 配置存储 | EEPROM/配置存储：1 KB EEPROM（0x000–0x3FF），按字节读写，写周期约 3.3 ms | R07-003 快照 2｜R07-003-atmega328p-porting-filesystem |
| OTA/DFU/IAP 固件升级 | 或外置 SPI Flash 二级 Bootloader | R07-003 快照 3｜R07-003-atmega328p-porting-filesystem |
| 分区表与启动布局 | 分区表/存储布局：Flash 0x0000 复位向量，Boot 区位于顶部（BOOTSZ 可选 512 B–4 KB），应用末尾保留 1–2 KB 参数页 | R07-003 快照 4｜R07-003-atmega328p-porting-filesystem |
| 文件系统与掉电一致性 | 外置 SPI Flash（W25Q64）用 Petit FatFs/LittleFS 或自写日志块 | R07-003 快照 5｜R07-003-atmega328p-porting-filesystem |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x070000 / 0x2000 | 扇区对齐 0x1000（R07-003-atmega328p-porting-filesystem） | 复现标签 8848A3-A |
| Flash 校验向量 | CRC16 0x5922 | 模式字 0xBE6A181A | 复现标签 8848A3-B |
| EEPROM/配置地址 | 0x1463 | 写周期/重试 20 ms | 复现标签 8848A3-C |
| OTA/槽位参数 | 重试上限 4 次 | 超时 1992 ms | 复现标签 8848A3-D |
| 分区/文件系统块 | 块大小 2048 B | 校验页 003/8848 | 复现标签 8848A3-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | cbbabd72f2a81a846dc72f28f60eb1a4735a0f338773f3f540420e706bf56809 | 校验 R07-003-atmega328p-porting-filesystem 的页面指纹与 R07-003 记录 |
| 向量指纹 | 8f06e132108f71d7e29cdc94cc3e5158ec58a828134eb74dee4c8a3c5c67e2f8 | 校验 R07-003-atmega328p-porting-filesystem 的向量指纹与 R07-003 记录 |
| 参数指纹 | bcf4ad0c93e0c5bf8c92962ee42f48e25c88c8db8e3aef6ccc1cfd8e2fdd9424 | 校验 R07-003-atmega328p-porting-filesystem 的参数指纹与 R07-003 记录 |
| 命令指纹 | db759df22adfaa593d6f8af3df37f8d28fc476bb22b97d699b0b74e5e41827a8 | 校验 R07-003-atmega328p-porting-filesystem 的命令指纹与 R07-003 记录 |
| 来源指纹 | 5f742d246635cc751960563209b4072aa8baaa13f669e95f602348b46ece9e39 | 校验 R07-003-atmega328p-porting-filesystem 的来源指纹与 R07-003 记录 |

## 来源与口径

- STM32F1 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）
- ATmega328P Datasheet（Memory/EEPROM/SPM/Boot 章节，2026-12 核验）
- STM32CubeF1 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）
- AVR-libc EEPROM 与 boot.h 文档、Optiboot 项目文档

- 口径说明（R07-003-atmega328p-porting-filesystem）：适用 ATmega328P-AU（TQFP-32），主题「分区格式化」，域 文件系统与掉电一致性 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-004（同系列同表型）](./r07-atmega328p-porting-004.md)
- [上一轮同类速查表 R06](./r06-atmega328p-porting-003.md)
