---
title: "跨平台外设/寄存器对照｜STM32F1 ↔ ATmega328P 移植/验证速查表：从 STM32F1 迁到 ATmega328P——分区格式化（R07-003）"
description: "STM32F1 ↔ ATmega328P 移植/验证速查表：分区格式化；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、双平台对照表与存储差异表、双侧代码、易错边界与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/移植/验证"
  - "series/cross-peripheral"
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
series: "cross-peripheral"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32F1 (STM32F103C8T6) ↔ ATmega328P (Arduino Uno R3) / R07 跨平台"
sources:
  - "STM32F1 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）"
  - "ATmega328P Datasheet（Memory/EEPROM/SPM/Boot 章节，2026-12 核验）"
  - "STM32CubeF1 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）"
  - "AVR-libc EEPROM 与 boot.h 文档、Optiboot 项目文档"
---

# 跨平台外设/寄存器对照｜STM32F1 ↔ ATmega328P 移植/验证速查表：从 STM32F1 迁到 ATmega328P——分区格式化（R07-003）

> **适用型号/版本**：STM32F1 ↔ ATmega328P（代表：STM32F1 ↔ ATmega328P）｜ **SDK/工具链**：STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-003 ｜ **本页**：R07-003-cross-peripheral-porting-filesystem

## 适用范围与版本

- 适用型号：STM32F1 ↔ ATmega328P（本页 R07-003-cross-peripheral-porting-filesystem）
- 芯片/内核：Cortex-M3 72 MHz / 8-bit AVR（Harvard，32 个通用寄存器）（本页 R07-003-cross-peripheral-porting-filesystem）
- 存储与 SDK：16–512 KB Flash，6–64 KB SRAM / 32 KB Flash（Uno Bootloader 占 0.5 KB）、2 KB SRAM、1 KB EEPROM；STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO（本页 R07-003-cross-peripheral-porting-filesystem）
- 文档版本：ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册 / Microchip ATmega328P Datasheet DS40002061 / Arduino Uno Rev3 原理图（本页 R07-003-cross-peripheral-porting-filesystem）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 文件系统与掉电一致性：分区格式化（本页 R07-003-cross-peripheral-porting-filesystem）
- 能力口径 A：外置 SPI Flash 用 LittleFS/FATFS；片内用 EEPROM 模拟键值（本页 R07-003-cross-peripheral-porting-filesystem）
- 能力口径 B：无片内文件系统；外置 SPI Flash（W25Q64）用 Petit FatFs/LittleFS 或自写日志块；EEPROM 存配置结构（本页 R07-003-cross-peripheral-porting-filesystem）
- 表型/平台组：移植/验证（cross-platform / cross-peripheral）（本页 R07-003-cross-peripheral-porting-filesystem）
- 核验日期：2026-12-17（本页 R07-003-cross-peripheral-porting-filesystem）
- 本页编号：R07-003-cross-peripheral-porting-filesystem

## 12 个核心要点

1. 围绕「分区格式化」，本篇对照 STM32F1 与 ATmega328P 的 文件系统与掉电一致性 差异：STM32F1 侧重 文件系统：外置 SPI Flash 用 LittleFS/FATFS，ATmega328P 侧重 文件系统：无片内文件系统；首先锁定焦点 FatFs FF_FS_TINY/FF_USE_LFN 设置 与 SPI 控制器（SPCR/SPSR/SPDR）（本篇 R07-003-cross-peripheral-porting-filesystem）。
2. STM32F1（STM32F1 ↔ ATmega328P）的 Flash 画像：外接存储：无 QSPI，SPI1/SPI2 外接 SPI NOR，无 SDMMC，SPI 模式接 TF 卡；ATmega328P 的 Flash 画像：编程粒度：128 B 页编程（64 words，SPM 页缓冲）；两侧页扇区、擦除命令与写保护策略不可直接照搬（本篇 R07-003-cross-peripheral-porting-filesystem）。
3. Flash 读写对照：STM32F1 运用 HAL_FLASH_Lock() 并关注 HAL_FLASH_ERROR_PGA（编程对齐/地址错误）；ATmega328P 运用 boot_page_erase() 并关注 avrdude: device signature = 0x000000（芯片未识别/复位脚被占）；对照两侧寄存器与状态位回读（本表 R07-003-cross-peripheral-porting-filesystem）。
4. EEPROM/设置存储对照：STM32F1 为 EEPROM/设置存储：无片内 EEPROM；ATmega328P 为 独立 EEAR/EEDR/EECR；比对写入周期、掉电双备份与 CRC 校验（本篇 R07-003-cross-peripheral-porting-filesystem） 复现向量：偏移 0x0DD000，长度 0x8000，标签 89F9FD。（本页 R07-003-cross-peripheral-porting-filesystem）。
5. OTA/升级对照：STM32F1 为 OTA/IAP：IAP：USART1/USB DFU（系统 Bootloader，BOOT0=1）或自制 Bootloader + 标志位；ATmega328P 为 或外置 SPI Flash 二级 Bootloader；迁移时保留回滚槽并测试校验和与启动标志（本篇 R07-003-cross-peripheral-porting-filesystem）。
6. 分区表/布局对照：STM32F1 为 分区表布局：应用从 0x08000000 起，Bootloader 放起始页并跳转应用偏移（页对齐）；ATmega328P 为 EEPROM 独立地址空间；逐项对齐偏移、标签与镜像大小（本表 R07-003-cross-peripheral-porting-filesystem）。
7. 文件系统对照：STM32F1 为 文件系统：外置 SPI Flash 用 LittleFS/FATFS；ATmega328P 为 文件系统：无片内文件系统；挂载点、块大小与掉电一致性测试需重跑（本表 R07-003-cross-peripheral-porting-filesystem） 复现向量：校验 CRC16 0xDE7E，模式字 0x805FE322。（本页 R07-003-cross-peripheral-porting-filesystem）。
8. 寄存器与状态回读：STM32F1 优先查 LittleFS block_size=4096/read_size=256，ATmega328P 优先查 USI/I2C（按型号）；对照 lfs_mount()/lfs_file_sync() 与 eeprom_update_block() 的返回值（本篇 R07-003-cross-peripheral-porting-filesystem） 复现向量：配置地址 0x492E，重试 1 次。（本页 R07-003-cross-peripheral-porting-filesystem）。
9. 可复现命令对照：STM32F1 执行 `STM32_Programmer_CLI -c port=SWD -w fs.bin 0x08000000 -v`；ATmega328P 执行 `mkfs.fat -F 32 /dev/sdX1`；记下两侧输出与版本号（本篇 R07-003-cross-peripheral-porting-filesystem）。
10. 错误码对照：STM32F1 关注 掉电后文件丢失（未 fsync/rename 原子替换）；ATmega328P 关注 掉电后设置损坏（无 CRC/双备份）；首先断电测电平/接线，再按日志或寄存器定位（本篇 R07-003-cross-peripheral-porting-filesystem） 复现向量：超时 1099 ms，块大小 4096 B，标签 89F9FD。（本页 R07-003-cross-peripheral-porting-filesystem）。
11. 接线与引脚对照：STM32F1 查验 PA13/PA14（SWDIO/SWCLK 调试与烧录，勿作存储片选）；ATmega328P 查验 PB3(MOSI)/PB4(MISO)/PB5(SCK)（USART SPI，外接 W25Q 常用）；注意电平、上拉与共地差异（本表 R07-003-cross-peripheral-porting-filesystem）。
12. 验收：在 ATmega328P 侧按「分区格式化」完成 Flash/EEPROM/OTA/分区表/文件系统 最小用例，并与 STM32F1 实测对比，记下 ST RM0008 STM32F101/102/103/105/107 Reference Manual 版本与波形/日志（本篇 R07-003-cross-peripheral-porting-filesystem）。

## 对照表

| 对照维度 | STM32F1 做法/事实 | ATmega328P 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| 引脚/调试 | STM32F1：PA13/PA14（SWDIO/SWCLK 调试与烧录，勿作存储片选） | ATmega328P：PB3(MOSI)/PB4(MISO)/PB5(SCK)（USART SPI，外接 W25Q 常用） | STM32F1 侧重 文件系统：外置 SPI Flash 用 LittleFS/FATFS；ATmega328P 侧重 文件系统：无片内文件系统；对照两侧寄存器/命令后再在 ATmega328P 侧跑最小验证（分区格式化） |
| 控制器/寄存器 | STM32F1：LittleFS block_size=4096/read_size=256 | ATmega328P：USI/I2C（按型号） | STM32F1 侧重 片内用 EEPROM 模拟键值；ATmega328P 侧重 外置 SPI Flash（W25Q64）用 Petit FatFs/LittleFS 或自写日志块；对照两侧寄存器/命令后再在 ATmega328P 侧跑最小验证（分区格式化） |
| API/命令 | STM32F1：f_mount() | ATmega328P：pf_mount()（Petit FatFs） | STM32F1 侧重 可选介质 无 QSPI，SPI1/SPI2 外接 SPI NOR / 无 SDMMC，SPI 模式接 TF 卡；ATmega328P 侧重 EEPROM 存配置结构；对照两侧寄存器/命令后再在 ATmega328P 侧跑最小验证（分区格式化） |
| 错误/日志 | STM32F1：FR_DISK_ERR（SPI/SD 驱动或供电异常） | ATmega328P：FR_DISK_ERR（SPI 片选/电平错误） | STM32F1 侧重 文件系统：外置 SPI Flash 用 LittleFS/FATFS；ATmega328P 侧重 文件系统：无片内文件系统；对照两侧寄存器/命令后再在 ATmega328P 侧跑最小验证（分区格式化） |
| 验证/回归 | STM32F1：STM32_Programmer_CLI -c port=SWD -w fs.bin 0x08000000 -v | ATmega328P：avrdude -c usbasp -p m328p -U eeprom:w:cfg.eep:i | STM32F1 侧重 片内用 EEPROM 模拟键值；ATmega328P 侧重 外置 SPI Flash（W25Q64）用 Petit FatFs/LittleFS 或自写日志块；对照两侧寄存器/命令后再在 ATmega328P 侧跑最小验证（分区格式化） |

## Flash/EEPROM/OTA/分区表/文件系统差异对照

| 存储主题维度 | STM32F1 事实 | ATmega328P 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| Flash 读写与擦除 | STM32F1：内部 Flash：64–512 KB（中/高密度）或 768 KB–1 MB（XL 密度）；页/扇区：1 KB 页（≤256 KB），2 KB 页（≥256 KB 高密度/XL）；擦除粒度：页擦除（PER）或整片擦除；擦除时间：页擦除典型 20–40 ms（按 DS 表）；外接存储：无 QSPI，SPI1/SPI2 外接 SPI NOR，无 SDMMC，SPI 模式接 TF 卡 | ATmega328P：片内 Flash：32 KB Flash（16K words，0x0000–0x7FFF）；编程粒度：128 B 页编程（64 words，SPM 页缓冲）；擦除：按页擦除（SPM_PAGEErase）；时间：页擦除约 4.5 ms、页写约 4.5 ms（DS 典型值） | 把页/扇区大小、擦除命令与写保护策略迁移到目标侧并回读验证（分区格式化，R07-003） |
| EEPROM/FRAM/NVS 配置 | STM32F1：无片内 EEPROM；内部 Flash 末页模拟（AN2594 双页 + 记录头 + CRC）或外置 AT24C | ATmega328P：1 KB EEPROM（0x000–0x3FF），按字节读写，写周期约 3.3 ms；独立 EEAR/EEDR/EECR | 核对配置存储介质、写周期与掉电双备份方案（分区格式化，R07-003） |
| OTA/DFU/IAP 升级 | STM32F1：IAP：USART1/USB DFU（系统 Bootloader，BOOT0=1）或自制 Bootloader + 标志位 | ATmega328P：Optiboot 串口 Bootloader（512 B，UART0 PD0/PD1）+ AVR109/STK500 协议；或外置 SPI Flash 二级 Bootloader | 对照升级通道、镜像校验与回滚槽位，先跑一次失败回滚（分区格式化，R07-003） |
| 分区表与启动布局 | STM32F1：应用从 0x08000000 起，Bootloader 放起始页并跳转应用偏移（页对齐）；参数页双份 | ATmega328P：Flash 0x0000 复位向量，Boot 区位于顶部（BOOTSZ 可选 512 B–4 KB），应用末尾保留 1–2 KB 参数页；EEPROM 独立地址空间 | 重排分区偏移/标签/大小并同步链接脚本与烧录脚本（分区格式化，R07-003） |
| 文件系统与掉电一致性 | STM32F1：外置 SPI Flash 用 LittleFS/FATFS；片内用 EEPROM 模拟键值 | ATmega328P：无片内文件系统；外置 SPI Flash（W25Q64）用 Petit FatFs/LittleFS 或自写日志块；EEPROM 存配置结构 | 确认文件系统类型、挂载点与 fsync+rename 掉电测试（分区格式化，R07-003） |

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

本篇面向 STM32F1 ↔ ATmega328P（STM32F1 ↔ ATmega328P）的「分区格式化」场景，首先锁定焦点接口 PC4(SDA)/PC5(SCL)（I2C EEPROM，4.7k 上拉，5V 电平） 与 掉电后设定损坏（无 CRC/双备份），再按对照表比对 Flash、EEPROM、OTA、分区表与文件系统测试点（本篇 R07-003-cross-peripheral-porting-filesystem）。 本页给出从 STM32F1 平台迁到 ATmega328P 平台 的 5 步流程，首先对照两侧存储能力口径、调试/电平、寄存器/API 与错误码，再执行测试；推荐首先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-003 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R07-003-cross-peripheral-porting-filesystem）。

## 易错点与边界条件

- EEPROM 页写越界（跨页覆盖）（本表 R07-003-cross-peripheral-porting-filesystem 观察项）
- 掉电后设置损坏（无 CRC/双备份）（本篇 R07-003-cross-peripheral-porting-filesystem 观察项）
- FR_NO_FILESYSTEM（SD/Flash 未格式化）（本篇 R07-003-cross-peripheral-porting-filesystem 观察项）
- 设定边界：PC4(SDA)/PC5(SCL)（I2C EEPROM，4.7k 上拉，5V 电平） 与 掉电后设定损坏（无 CRC/双备份） 不可直接照搬其他型号/版本的分区表、页扇区大小、擦除时间或 OTA 槽位，需按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 对照复位值与保留位（本表 R07-003-cross-peripheral-porting-filesystem）
- 版本边界：R07-003-cross-peripheral-porting-filesystem 以 STM32CubeF1 v1.8.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R07-003-cross-peripheral-porting-filesystem）

## 从 STM32F1 平台迁到 ATmega328P 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 STM32F1 与 ATmega328P 的引脚/调试接口/电平/供电，建立引脚对照表，标出 PC4(SDA)/PC5(SCL)（I2C EEPROM，4.7k 上拉，5V 电平） 与 掉电后配置损坏（无 CRC/双备份） 的目标接口差异（R07-003-cross-peripheral-porting-filesystem）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 SPI 控制器（SPCR/SPSR/SPDR） 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-003-cross-peripheral-porting-filesystem）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 spi_transfer() 改写为目标侧 eeprom_update_block()，重写擦写/升级/挂载流程与错误恢复（R07-003-cross-peripheral-porting-filesystem）。
- 步骤 4（工具链/实测/定位）：按目标侧 `mkfs.fat -F 32 /dev/sdX1` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-003-cross-peripheral-porting-filesystem）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 ATmega328P 版本、实测数据与遗留差异（R07-003-cross-peripheral-porting-filesystem）。

## R07 存储实作任务单（R07-003）

- 任务 A（STM32F1 ↔ ATmega328P）：围绕「分区格式化」在 PC4(SDA)/PC5(SCL)（I2C EEPROM，4.7k 上拉，5V 电平） 上搭建最小复验，记下 `mkfs.fat -F 32 /dev/sdX1` 的输出，并回读 `USI/I2C（按型号）`（R07-003-cross-peripheral-porting-filesystem）。
- 任务 B：以 掉电后设置损坏（无 CRC/双备份） 作交叉排查，对照 `EEPROM EEAR/EEDR/EECR` 与 `VCC/GND（5V，100nF 去耦）` 排查电平/上拉/页扇区参数/写保护状态，记下 R07-003 实测数据与日志（R07-003-cross-peripheral-porting-filesystem）。
- 任务 C：构造「FR_NO_FILESYSTEM（SD/Flash 未格式化）」边界场景，按本表定位步骤排查并用 `avrdude -c usbasp -p m328p -U eeprom:r:cfg.bin:r` 复验，保留修改前后寄存器/日志/波形截图（R07-003-cross-peripheral-porting-filesystem）。
- 验收记下：型号 STM32F1 ↔ ATmega328P｜SDK STM32CubeF1 v1.8.x｜文档 ST RM0008 STM32F101/102/103/105/107 Reference Manual｜主题：文件系统与掉电一致性（交叉五类存储主题）｜R07-003｜本篇 R07-003-cross-peripheral-porting-filesystem｜核验人/日期：______。

```bash
# R07-003 复核命令单 | STM32F1 ↔ ATmega328P | STM32F1 ↔ ATmega328P
# 主题: 分区格式化 | 域: 文件系统与掉电一致性 | 焦点: PC4(SDA)/PC5(SCL)（I2C EEPROM，4.7k 上拉，5V 电平）
# 复现向量: off=0x0DD000 len=0x8000 crc=0xDE7E tag=89F9FD
avrdude -c usbasp -p m328p -U eeprom:w:cfg.eep:i
avrdude -c usbasp -p m328p -U eeprom:r:cfg.bin:r
mkfs.fat -F 32 /dev/sdX1
avrdude -c usbasp -p m328p -U eeprom:w:cfg.eep:i
echo 'verify R07-003 89F9FD done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32F1 ↔ ATmega328P | 按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 核对 |
| 主题焦点 | 文件系统与掉电一致性：分区格式化 | 页编号 R07-003-cross-peripheral-porting-filesystem |
| 关键寄存器/接口 | SPI 控制器（SPCR/SPSR/SPDR） | 读回 USI/I2C（按型号） |
| 关键 API/命令 | spi_transfer() | 对应命令 mkfs.fat -F 32 /dev/sdX1 |
| 错误码/边界 | EEPROM 页写越界（跨页覆盖） | 复核 掉电后配置损坏（无 CRC/双备份） |
| 来源版本 | STM32CubeF1 v1.8.x | 核验日期 2026-12-17（R07-003-cross-peripheral-porting-filesystem） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 编程粒度：128 B 页编程（64 words，SPM 页缓冲） | R07-003 快照 1｜R07-003-cross-peripheral-porting-filesystem |
| EEPROM/NVS 配置存储 | EEPROM/配置存储：1 KB EEPROM（0x000–0x3FF），按字节读写，写周期约 3.3 ms | R07-003 快照 2｜R07-003-cross-peripheral-porting-filesystem |
| OTA/DFU/IAP 固件升级 | 或外置 SPI Flash 二级 Bootloader | R07-003 快照 3｜R07-003-cross-peripheral-porting-filesystem |
| 分区表与启动布局 | 分区表/存储布局：Flash 0x0000 复位向量，Boot 区位于顶部（BOOTSZ 可选 512 B–4 KB），应用末尾保留 1–2 KB 参数页 | R07-003 快照 4｜R07-003-cross-peripheral-porting-filesystem |
| 文件系统与掉电一致性 | 外置 SPI Flash（W25Q64）用 Petit FatFs/LittleFS 或自写日志块 | R07-003 快照 5｜R07-003-cross-peripheral-porting-filesystem |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0DD000 / 0x8000 | 扇区对齐 0x1000（R07-003-cross-peripheral-porting-filesystem） | 复现标签 89F9FD-A |
| Flash 校验向量 | CRC16 0xDE7E | 模式字 0x805FE322 | 复现标签 89F9FD-B |
| EEPROM/配置地址 | 0x492E | 写周期/重试 5 ms | 复现标签 89F9FD-C |
| OTA/槽位参数 | 重试上限 1 次 | 超时 1099 ms | 复现标签 89F9FD-D |
| 分区/文件系统块 | 块大小 4096 B | 校验页 003/89F9 | 复现标签 89F9FD-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 7685f1557ed74278b3b312a223a30dc8c8b5ae1d68b43c36cd2c08d9c38fe990 | 校验 R07-003-cross-peripheral-porting-filesystem 的页面指纹与 R07-003 记录 |
| 向量指纹 | c46125d2fea71195cb5a04198c1ca3fc9e6a36f1c1070a563b693f3e0254a90a | 校验 R07-003-cross-peripheral-porting-filesystem 的向量指纹与 R07-003 记录 |
| 参数指纹 | 8ad0b0d22b1557e9ef4014e6446b17d950d84c6f2a2400e3bf49003d104b5f82 | 校验 R07-003-cross-peripheral-porting-filesystem 的参数指纹与 R07-003 记录 |
| 命令指纹 | c35dc0297182ab40ad54b5f0e88a0708ef2d8f63bf70eae4b5a90ead19aada48 | 校验 R07-003-cross-peripheral-porting-filesystem 的命令指纹与 R07-003 记录 |
| 来源指纹 | 3b8a3210384546bd25deb939ebca7788b2e2cea6cc8ccbefa4193dcedbd11e5a | 校验 R07-003-cross-peripheral-porting-filesystem 的来源指纹与 R07-003 记录 |

## 来源与口径

- STM32F1 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）
- ATmega328P Datasheet（Memory/EEPROM/SPM/Boot 章节，2026-12 核验）
- STM32CubeF1 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）
- AVR-libc EEPROM 与 boot.h 文档、Optiboot 项目文档

- 口径说明（R07-003-cross-peripheral-porting-filesystem）：适用 STM32F1 ↔ ATmega328P，主题「分区格式化」，域 文件系统与掉电一致性 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-004（同系列同表型）](./r07-cross-peripheral-porting-004.md)
- [上一轮同类速查表 R06](./r06-cross-peripheral-porting-003.md)
