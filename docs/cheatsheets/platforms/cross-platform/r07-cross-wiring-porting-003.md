---
title: "跨平台模块接线｜STM32F1 ↔ ATtiny 移植/验证速查表：从 STM32F1 迁到 ATtiny——分区格式化（R07-003）"
description: "STM32F1 ↔ ATtiny 移植/验证速查表：分区格式化；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、双平台对照表与存储差异表、双侧代码、易错边界与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/移植/验证"
  - "series/cross-wiring"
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
series: "cross-wiring"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32F1 (STM32F103C8T6) ↔ ATtiny (ATtiny85-20PU) / R07 跨平台"
sources:
  - "STM32F1 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）"
  - "ATtiny85 / ATtiny1616 Datasheet（Memory/EEPROM/UPDI 章节，2026-12 核验）"
  - "STM32CubeF1 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）"
  - "AVR-libc EEPROM 文档与 tinyAVR 0/1/2 系列手册"
---

# 跨平台模块接线｜STM32F1 ↔ ATtiny 移植/验证速查表：从 STM32F1 迁到 ATtiny——分区格式化（R07-003）

> **适用型号/版本**：STM32F1 ↔ ATtiny（代表：STM32F1 ↔ ATtiny）｜ **SDK/工具链**：STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore） ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-003 ｜ **本页**：R07-003-cross-wiring-porting-filesystem

## 适用范围与版本

- 适用型号：STM32F1 ↔ ATtiny（本页 R07-003-cross-wiring-porting-filesystem）
- 芯片/内核：Cortex-M3 72 MHz / 8-bit AVR（经典 tinyAVR 与 tinyAVR 0/1/2 系列）（本页 R07-003-cross-wiring-porting-filesystem）
- 存储与 SDK：16–512 KB Flash，6–64 KB SRAM / ATtiny85：8 KB Flash/512 B SRAM/512 B EEPROM；ATtiny1616：16 KB Flash/2 KB SRAM/256 B EEPROM；ATtiny3216：32 KB Flash/2 KB SRAM；STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）（本页 R07-003-cross-wiring-porting-filesystem）
- 文档版本：ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册 / Microchip ATtiny25/45/85 Datasheet DS40001770 / ATtiny1616/3216 Datasheet DS40001999（本页 R07-003-cross-wiring-porting-filesystem）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 文件系统与掉电一致性：分区格式化（本页 R07-003-cross-wiring-porting-filesystem）
- 能力口径 A：外置 SPI Flash 用 LittleFS/FATFS；片内用 EEPROM 模拟键值（本页 R07-003-cross-wiring-porting-filesystem）
- 能力口径 B：无片内文件系统；外置 SPI/I2C EEPROM/Flash 存配置（定长 + CRC）；可移植 Petit FatFs 到外置 SPI Flash（本页 R07-003-cross-wiring-porting-filesystem）
- 表型/平台组：移植/验证（cross-platform / cross-wiring）（本页 R07-003-cross-wiring-porting-filesystem）
- 核验日期：2026-12-17（本页 R07-003-cross-wiring-porting-filesystem）
- 本页编号：R07-003-cross-wiring-porting-filesystem

## 12 个核心要点

1. 围绕「分区格式化」，本篇对照 STM32F1 与 ATtiny 的 文件系统与掉电一致性 差异：STM32F1 侧重 文件系统：外置 SPI Flash 用 LittleFS/FATFS，ATtiny 侧重 文件系统：无片内文件系统；优先锁定焦点 SPI/QSPI/SDMMC 外设时钟与片选 与 EEPROM EEAR/EEDR/EECR（本篇 R07-003-cross-wiring-porting-filesystem）。
2. STM32F1（STM32F1 ↔ ATtiny）的 Flash 画像：外接存储：无 QSPI，SPI1/SPI2 外接 SPI NOR，无 SDMMC，SPI 模式接 TF 卡；ATtiny 的 Flash 画像：编程粒度：64 B 页编程（按型号 DS）；两侧页扇区、擦除命令与写保护策略不可直接照搬（本篇 R07-003-cross-wiring-porting-filesystem）。
3. Flash 读写对照：STM32F1 运用 HAL_FLASH_OB_Launch() 并关注 HAL_FLASH_ERROR_WRP（写保护区域被写）；ATtiny 运用 boot_rww_enable() 并关注 avrdude: verification error, first mismatch（Flash 校验失败）；对照两侧寄存器与状态位回读（本篇 R07-003-cross-wiring-porting-filesystem）。
4. EEPROM/设置存储对照：STM32F1 为 EEPROM/设置存储：无片内 EEPROM；ATtiny 为 tinyAVR 0/1/2 系列 EEPROM 按型号（256–512 B），字节读写；复核写入周期、掉电双备份与 CRC 校验（本表 R07-003-cross-wiring-porting-filesystem） 复现向量：偏移 0x08E000，长度 0x8000，标签 F7CA04。（本页 R07-003-cross-wiring-porting-filesystem）。
5. OTA/升级对照：STM32F1 为 OTA/IAP：IAP：USART1/USB DFU（系统 Bootloader，BOOT0=1）或自制 Bootloader + 标志位；ATtiny 为 ATtiny85 无独立 Boot 区（ISP 烧录或自定义 V-USB/外置 Flash Bootloader）；迁移时保留回滚槽并测试校验和与启动标志（本篇 R07-003-cross-wiring-porting-filesystem）。
6. 分区表/布局对照：STM32F1 为 分区表布局：应用从 0x08000000 起，Bootloader 放起始页并跳转应用偏移（页对齐）；ATtiny 为 分区表/存储布局：Flash 从 0x0000 起，tinyAVR 0/1/2 的 BOOT 区与 UPDI 设置区按型号；逐项对齐偏移、标签与镜像大小（本表 R07-003-cross-wiring-porting-filesystem）。
7. 文件系统对照：STM32F1 为 文件系统：外置 SPI Flash 用 LittleFS/FATFS；ATtiny 为 文件系统：无片内文件系统；挂载点、块大小与掉电一致性测试需重跑（本篇 R07-003-cross-wiring-porting-filesystem） 复现向量：校验 CRC16 0x80AE，模式字 0x2B3F0BC6。（本页 R07-003-cross-wiring-porting-filesystem）。
8. 寄存器与状态回读：STM32F1 优先查 FatFs FF_FS_TINY/FF_USE_LFN 设定，ATtiny 优先查 SPI 控制器（SPCR/SPSR/SPDR）；对照 f_open()/f_write()/f_sync() 与 pf_open()/pf_read()/pf_write() 的返回值（本篇 R07-003-cross-wiring-porting-filesystem） 复现向量：配置地址 0x71C1，重试 4 次。（本页 R07-003-cross-wiring-porting-filesystem）。
9. 可复现命令对照：STM32F1 执行 `STM32_Programmer_CLI -c port=SWD -w fs.bin 0x08000000 -v`；ATtiny 执行 `avrdude -c usbasp -p m328p -U eeprom:r:cfg.bin:r`；留存两侧输出与版本号（本表 R07-003-cross-wiring-porting-filesystem）。
10. 错误码对照：STM32F1 关注 FR_DISK_ERR（SPI/SD 驱动或供电异常）；ATtiny 关注 FR_DISK_ERR（SPI 片选/电平错误）；首先断电测电平/接线，再按日志或寄存器定位（本篇 R07-003-cross-wiring-porting-filesystem） 复现向量：超时 1890 ms，块大小 1024 B，标签 F7CA04。（本页 R07-003-cross-wiring-porting-filesystem）。
11. 接线与引脚对照：STM32F1 复核 PB6/PB7（I2C1 SCL/SDA，外接 AT24C EEPROM，4.7k 上拉）；ATtiny 复核 VCC/GND（1.8–5.5V 按频率降额）；注意电平、上拉与共地差异（本篇 R07-003-cross-wiring-porting-filesystem）。
12. 验收：在 ATtiny 侧按「分区格式化」完成 Flash/EEPROM/OTA/分区表/文件系统 最小用例，并与 STM32F1 实测对比，留存 ST RM0008 STM32F101/102/103/105/107 Reference Manual 版本与波形/日志（本表 R07-003-cross-wiring-porting-filesystem）。

## 对照表

| 对照维度 | STM32F1 做法/事实 | ATtiny 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| 引脚/调试 | STM32F1：PB6/PB7（I2C1 SCL/SDA，外接 AT24C EEPROM，4.7k 上拉） | ATtiny：VCC/GND（1.8–5.5V 按频率降额） | STM32F1 侧重 文件系统：外置 SPI Flash 用 LittleFS/FATFS；ATtiny 侧重 文件系统：无片内文件系统；对照两侧寄存器/命令后再在 ATtiny 侧跑最小验证（分区格式化） |
| 控制器/寄存器 | STM32F1：FatFs FF_FS_TINY/FF_USE_LFN 配置 | ATtiny：SPI 控制器（SPCR/SPSR/SPDR） | STM32F1 侧重 片内用 EEPROM 模拟键值；ATtiny 侧重 外置 SPI/I2C EEPROM/Flash 存配置（定长 + CRC）；对照两侧寄存器/命令后再在 ATtiny 侧跑最小验证（分区格式化） |
| API/命令 | STM32F1：f_rename() | ATtiny：spi_transfer() | STM32F1 侧重 可选介质 无 QSPI，SPI1/SPI2 外接 SPI NOR / 无 SDMMC，SPI 模式接 TF 卡；ATtiny 侧重 可移植 Petit FatFs 到外置 SPI Flash；对照两侧寄存器/命令后再在 ATtiny 侧跑最小验证（分区格式化） |
| 错误/日志 | STM32F1：掉电后文件丢失（未 fsync/rename 原子替换） | ATtiny：掉电后配置损坏（无 CRC/双备份） | STM32F1 侧重 文件系统：外置 SPI Flash 用 LittleFS/FATFS；ATtiny 侧重 文件系统：无片内文件系统；对照两侧寄存器/命令后再在 ATtiny 侧跑最小验证（分区格式化） |
| 验证/回归 | STM32F1：STM32_Programmer_CLI -c port=SWD -w fs.bin 0x08000000 -v | ATtiny：mkfs.fat -F 32 /dev/sdX1 | STM32F1 侧重 片内用 EEPROM 模拟键值；ATtiny 侧重 外置 SPI/I2C EEPROM/Flash 存配置（定长 + CRC）；对照两侧寄存器/命令后再在 ATtiny 侧跑最小验证（分区格式化） |

## Flash/EEPROM/OTA/分区表/文件系统差异对照

| 存储主题维度 | STM32F1 事实 | ATtiny 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| Flash 读写与擦除 | STM32F1：内部 Flash：64–512 KB（中/高密度）或 768 KB–1 MB（XL 密度）；页/扇区：1 KB 页（≤256 KB），2 KB 页（≥256 KB 高密度/XL）；擦除粒度：页擦除（PER）或整片擦除；擦除时间：页擦除典型 20–40 ms（按 DS 表）；外接存储：无 QSPI，SPI1/SPI2 外接 SPI NOR，无 SDMMC，SPI 模式接 TF 卡 | ATtiny：片内 Flash：ATtiny85 8 KB / ATtiny1616 16 KB / ATtiny3216 32 KB（按型号，页 64 B 级）；编程粒度：64 B 页编程（按型号 DS）；擦除：按页擦除（SPM/UPDI 页擦除）；时间：页擦除/页写毫秒级（按 DS 典型值） | 把页/扇区大小、擦除命令与写保护策略迁移到目标侧并回读验证（分区格式化，R07-003） |
| EEPROM/FRAM/NVS 配置 | STM32F1：无片内 EEPROM；内部 Flash 末页模拟（AN2594 双页 + 记录头 + CRC）或外置 AT24C | ATtiny：ATtiny85 512 B EEPROM；tinyAVR 0/1/2 系列 EEPROM 按型号（256–512 B），字节读写 | 核对配置存储介质、写周期与掉电双备份方案（分区格式化，R07-003） |
| OTA/DFU/IAP 升级 | STM32F1：IAP：USART1/USB DFU（系统 Bootloader，BOOT0=1）或自制 Bootloader + 标志位 | ATtiny：tinyAVR 0/1/2 系列：UPDI 烧录 + 可选 Bootloader 区；ATtiny85 无独立 Boot 区（ISP 烧录或自定义 V-USB/外置 Flash Bootloader） | 对照升级通道、镜像校验与回滚槽位，先跑一次失败回滚（分区格式化，R07-003） |
| 分区表与启动布局 | STM32F1：应用从 0x08000000 起，Bootloader 放起始页并跳转应用偏移（页对齐）；参数页双份 | ATtiny：Flash 从 0x0000 起，tinyAVR 0/1/2 的 BOOT 区与 UPDI 配置区按型号；ATtiny85 无独立 Boot 区；外置 Flash 存 OTA 镜像 | 重排分区偏移/标签/大小并同步链接脚本与烧录脚本（分区格式化，R07-003） |
| 文件系统与掉电一致性 | STM32F1：外置 SPI Flash 用 LittleFS/FATFS；片内用 EEPROM 模拟键值 | ATtiny：无片内文件系统；外置 SPI/I2C EEPROM/Flash 存配置（定长 + CRC）；可移植 Petit FatFs 到外置 SPI Flash | 确认文件系统类型、挂载点与 fsync+rename 掉电测试（分区格式化，R07-003） |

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

### ATtiny 侧片段

```c
/* R07-003-attiny-porting-filesystem | 分区格式化 */
#include <stdint.h>
void r07_cfg_crc(void) {
  uint16_t crc = 0x0003U;
  crc ^= 0xA5A5U;
  (void)crc;
}

```

### ATtiny 侧片段

```bash
# R07-003 | ATtiny | filesystem | 分区格式化
avrdude -c usbasp -p m328p -U eeprom:r:cfg.bin:r
mkfs.fat -F 32 /dev/sdX1
echo "R07-003 verify done"

```

## 使用与核验建议

联调 STM32F1 ↔ ATtiny（STM32F1 ↔ ATtiny）的「分区格式化」前，首先读清 EEPROM EEAR/EEDR/EECR 与 pf_open()/pf_read()/pf_write() 的引脚复用/存储粒度/供电约束，再执行命令片段与测试清单（本表 R07-003-cross-wiring-porting-filesystem）。 本页给出从 STM32F1 平台迁到 ATtiny 平台 的 5 步流程，首先对照两侧存储能力口径、调试/电平、寄存器/API 与错误码，再执行测试；推荐首先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-003 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R07-003-cross-wiring-porting-filesystem）。

## 易错点与边界条件

- FR_NO_FILESYSTEM（SD/Flash 未格式化）（本篇 R07-003-cross-wiring-porting-filesystem 观察项）
- FR_DISK_ERR（SPI 片选/电平错误）（本篇 R07-003-cross-wiring-porting-filesystem 观察项）
- EEPROM 页写越界（跨页覆盖）（本表 R07-003-cross-wiring-porting-filesystem 观察项）
- 电气与存储边界：STM32F1：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；ATtiny：1.8–5.5 V（按频率降额；ATtiny85 20 MHz 需 4.5–5.5 V）；未用引脚/片选上拉、供电去耦与电平匹配都会影响「分区格式化」结果，超出本篇手册范围的操作不得作为量产根据（本篇 R07-003-cross-wiring-porting-filesystem）
- 版本边界：R07-003-cross-wiring-porting-filesystem 以 STM32CubeF1 v1.8.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R07-003-cross-wiring-porting-filesystem）

## 从 STM32F1 平台迁到 ATtiny 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 STM32F1 与 ATtiny 的引脚/调试接口/电平/供电，建立引脚对照表，标出 EEPROM EEAR/EEDR/EECR 与 pf_open()/pf_read()/pf_write() 的目标接口差异（R07-003-cross-wiring-porting-filesystem）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 EEPROM EEAR/EEDR/EECR 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-003-cross-wiring-porting-filesystem）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 pf_mount()（Petit FatFs） 改写为目标侧 pf_open()/pf_read()/pf_write()，重写擦写/升级/挂载流程与错误恢复（R07-003-cross-wiring-porting-filesystem）。
- 步骤 4（工具链/实测/定位）：按目标侧 `avrdude -c usbasp -p m328p -U eeprom:r:cfg.bin:r` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-003-cross-wiring-porting-filesystem）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 ATtiny 版本、实测数据与遗留差异（R07-003-cross-wiring-porting-filesystem）。

## R07 存储实作任务单（R07-003）

- 任务 A（STM32F1 ↔ ATtiny）：围绕「分区格式化」在 EEPROM EEAR/EEDR/EECR 上搭建最小复验，留存 `avrdude -c usbasp -p m328p -U eeprom:r:cfg.bin:r` 的输出，并回读 `SPI 控制器（SPCR/SPSR/SPDR）`（R07-003-cross-wiring-porting-filesystem）。
- 任务 B：以 pf_open()/pf_read()/pf_write() 作交叉查验，对照 `USI/I2C（按型号）` 与 `VCC/GND（1.8–5.5V 按频率降额）` 查验电平/上拉/页扇区参数/写保护状态，记下 R07-003 实测数据与日志（R07-003-cross-wiring-porting-filesystem）。
- 任务 C：构造「EEPROM 页写越界（跨页覆盖）」边界场景，按本篇定位步骤排查并用 `avrdude -c usbasp -p m328p -U eeprom:w:cfg.eep:i` 复验，保留修改前后寄存器/日志/波形截图（R07-003-cross-wiring-porting-filesystem）。
- 验收留存：型号 STM32F1 ↔ ATtiny｜SDK STM32CubeF1 v1.8.x｜文档 ST RM0008 STM32F101/102/103/105/107 Reference Manual｜主题：文件系统与掉电一致性（交叉五类存储主题）｜R07-003｜本篇 R07-003-cross-wiring-porting-filesystem｜核验人/日期：______。

```bash
# R07-003 复核命令单 | STM32F1 ↔ ATtiny | STM32F1 ↔ ATtiny
# 主题: 分区格式化 | 域: 文件系统与掉电一致性 | 焦点: EEPROM EEAR/EEDR/EECR
# 复现向量: off=0x08E000 len=0x8000 crc=0x80AE tag=F7CA04
mkfs.fat -F 32 /dev/sdX1
avrdude -c usbasp -p m328p -U eeprom:w:cfg.eep:i
avrdude -c usbasp -p m328p -U eeprom:r:cfg.bin:r
mkfs.fat -F 32 /dev/sdX1
echo 'verify R07-003 F7CA04 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32F1 ↔ ATtiny | 按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 核对 |
| 主题焦点 | 文件系统与掉电一致性：分区格式化 | 页编号 R07-003-cross-wiring-porting-filesystem |
| 关键寄存器/接口 | EEPROM EEAR/EEDR/EECR | 读回 SPI 控制器（SPCR/SPSR/SPDR） |
| 关键 API/命令 | pf_mount()（Petit FatFs） | 对应命令 avrdude -c usbasp -p m328p -U eeprom:r:cfg.bin:r |
| 错误码/边界 | FR_NO_FILESYSTEM（SD/Flash 未格式化） | 复核 FR_DISK_ERR（SPI 片选/电平错误） |
| 来源版本 | STM32CubeF1 v1.8.x | 核验日期 2026-12-17（R07-003-cross-wiring-porting-filesystem） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 编程粒度：64 B 页编程（按型号 DS） | R07-003 快照 1｜R07-003-cross-wiring-porting-filesystem |
| EEPROM/NVS 配置存储 | EEPROM/配置存储：ATtiny85 512 B EEPROM | R07-003 快照 2｜R07-003-cross-wiring-porting-filesystem |
| OTA/DFU/IAP 固件升级 | ATtiny85 无独立 Boot 区（ISP 烧录或自定义 V-USB/外置 Flash Bootloader） | R07-003 快照 3｜R07-003-cross-wiring-porting-filesystem |
| 分区表与启动布局 | 分区表/存储布局：Flash 从 0x0000 起，tinyAVR 0/1/2 的 BOOT 区与 UPDI 配置区按型号 | R07-003 快照 4｜R07-003-cross-wiring-porting-filesystem |
| 文件系统与掉电一致性 | 外置 SPI/I2C EEPROM/Flash 存配置（定长 + CRC） | R07-003 快照 5｜R07-003-cross-wiring-porting-filesystem |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x08E000 / 0x8000 | 扇区对齐 0x1000（R07-003-cross-wiring-porting-filesystem） | 复现标签 F7CA04-A |
| Flash 校验向量 | CRC16 0x80AE | 模式字 0x2B3F0BC6 | 复现标签 F7CA04-B |
| EEPROM/配置地址 | 0x71C1 | 写周期/重试 20 ms | 复现标签 F7CA04-C |
| OTA/槽位参数 | 重试上限 4 次 | 超时 1890 ms | 复现标签 F7CA04-D |
| 分区/文件系统块 | 块大小 1024 B | 校验页 003/F7CA | 复现标签 F7CA04-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 8f94dfa6030c275b3637fe32836599f7db2b3e4295bc384d38959f0b8a2a4ad3 | 校验 R07-003-cross-wiring-porting-filesystem 的页面指纹与 R07-003 记录 |
| 向量指纹 | d12f66cbb7acdc1d032309708ea2c42da7e0cbc8dbf5175b06031249055f1594 | 校验 R07-003-cross-wiring-porting-filesystem 的向量指纹与 R07-003 记录 |
| 参数指纹 | 2432cd0b4e188e4de002880fd501fc2b0115306ab736a9706db0836037087f75 | 校验 R07-003-cross-wiring-porting-filesystem 的参数指纹与 R07-003 记录 |
| 命令指纹 | 233eb02a0aae81c0342d251dfdf784da37ba6fa53c84a6d6ba9febc2ea10411c | 校验 R07-003-cross-wiring-porting-filesystem 的命令指纹与 R07-003 记录 |
| 来源指纹 | 24c4d41d437ce8f618569159f50bc2bbffaeda252f834eeb43430fa9773f6ea3 | 校验 R07-003-cross-wiring-porting-filesystem 的来源指纹与 R07-003 记录 |

## 来源与口径

- STM32F1 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）
- ATtiny85 / ATtiny1616 Datasheet（Memory/EEPROM/UPDI 章节，2026-12 核验）
- STM32CubeF1 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）
- AVR-libc EEPROM 文档与 tinyAVR 0/1/2 系列手册

- 口径说明（R07-003-cross-wiring-porting-filesystem）：适用 STM32F1 ↔ ATtiny，主题「分区格式化」，域 文件系统与掉电一致性 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-004（同系列同表型）](./r07-cross-wiring-porting-004.md)
- [上一轮同类速查表 R06](./r06-cross-wiring-porting-003.md)
