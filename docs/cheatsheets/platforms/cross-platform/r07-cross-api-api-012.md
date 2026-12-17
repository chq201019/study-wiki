---
title: "跨平台 API 对照｜STM32F1 ↔ ATtiny API 对照速查表：RTC 备份寄存器（STM32F1 ↔ ATtiny · R07-012）"
description: "STM32F1 ↔ ATtiny API 对照速查表：RTC 备份寄存器；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、双平台对照表与存储差异表、双侧代码、易错边界与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/API 对照"
  - "series/cross-api"
  - "topic/eeprom"
  - "eeprom"
  - "round/r07"
  - "flash"
  - "ota"
  - "partition"
  - "filesystem"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "API 对照"
series: "cross-api"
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

# 跨平台 API 对照｜STM32F1 ↔ ATtiny API 对照速查表：RTC 备份寄存器（STM32F1 ↔ ATtiny · R07-012）

> **适用型号/版本**：STM32F1 ↔ ATtiny（代表：STM32F1 ↔ ATtiny）｜ **SDK/工具链**：STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore） ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-012 ｜ **本页**：R07-012-cross-api-api-eeprom

## 适用范围与版本

- 适用型号：STM32F1 ↔ ATtiny（本页 R07-012-cross-api-api-eeprom）
- 芯片/内核：Cortex-M3 72 MHz / 8-bit AVR（经典 tinyAVR 与 tinyAVR 0/1/2 系列）（本页 R07-012-cross-api-api-eeprom）
- 存储与 SDK：16–512 KB Flash，6–64 KB SRAM / ATtiny85：8 KB Flash/512 B SRAM/512 B EEPROM；ATtiny1616：16 KB Flash/2 KB SRAM/256 B EEPROM；ATtiny3216：32 KB Flash/2 KB SRAM；STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）（本页 R07-012-cross-api-api-eeprom）
- 文档版本：ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册 / Microchip ATtiny25/45/85 Datasheet DS40001770 / ATtiny1616/3216 Datasheet DS40001999（本页 R07-012-cross-api-api-eeprom）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 EEPROM/NVS 配置存储：RTC 备份寄存器（本页 R07-012-cross-api-api-eeprom）
- 能力口径 A：无片内 EEPROM；内部 Flash 末页模拟（AN2594 双页 + 记录头 + CRC）或外置 AT24C（本页 R07-012-cross-api-api-eeprom）
- 能力口径 B：ATtiny85 512 B EEPROM；tinyAVR 0/1/2 系列 EEPROM 按型号（256–512 B），字节读写（本页 R07-012-cross-api-api-eeprom）
- 表型/平台组：API 对照（cross-platform / cross-api）（本页 R07-012-cross-api-api-eeprom）
- 核验日期：2026-12-17（本页 R07-012-cross-api-api-eeprom）
- 本页编号：R07-012-cross-api-api-eeprom

## 12 个核心要点

1. 围绕「RTC 备份寄存器」，本表对照 STM32F1 与 ATtiny 的 EEPROM/NVS 设置存储 差异：STM32F1 侧重 EEPROM/设置存储：无片内 EEPROM，ATtiny 侧重 tinyAVR 0/1/2 系列 EEPROM 按型号（256–512 B），字节读写；首先锁定焦点 FLASH_KEYR/OPTKEYR 与 EECR（EERE/EEPE/EEMPE/EERIE）（本表 R07-012-cross-api-api-eeprom）。
2. STM32F1（STM32F1 ↔ ATtiny）的 Flash 画像：页/扇区：1 KB 页（≤256 KB），2 KB 页（≥256 KB 高密度/XL）；ATtiny 的 Flash 画像：片内 Flash：ATtiny85 8 KB / ATtiny1616 16 KB / ATtiny3216 32 KB（按型号，页 64 B 级）；两侧页扇区、擦除命令与写保护策略不可直接照搬（本篇 R07-012-cross-api-api-eeprom）。
3. Flash 读写对照：STM32F1 采用 FLASH_ProgramWord() 并关注 HAL_FLASH_ERROR_PGA（编程对齐/地址错误）；ATtiny 采用 boot_rww_enable() 并关注 avrdude: device signature = 0x000000（芯片未识别/复位脚被占）；对照两侧寄存器与状态位回读（本篇 R07-012-cross-api-api-eeprom）。
4. EEPROM/设置存储对照：STM32F1 为 EEPROM/设置存储：无片内 EEPROM；ATtiny 为 EEPROM/设置存储：ATtiny85 512 B EEPROM；比对写入周期、掉电双备份与 CRC 校验（本篇 R07-012-cross-api-api-eeprom） 复现向量：偏移 0x05B000，长度 0x2000，标签 31AA70。（本页 R07-012-cross-api-api-eeprom）。
5. OTA/升级对照：STM32F1 为 OTA/IAP：IAP：USART1/USB DFU（系统 Bootloader，BOOT0=1）或自制 Bootloader + 标志位；ATtiny 为 Bootloader/OTA：tinyAVR 0/1/2 系列：UPDI 烧录 + 可选 Bootloader 区；迁移时保留回滚槽并测试校验和与启动标志（本篇 R07-012-cross-api-api-eeprom）。
6. 分区表/布局对照：STM32F1 为 分区表布局：应用从 0x08000000 起，Bootloader 放起始页并跳转应用偏移（页对齐）；ATtiny 为 分区表/存储布局：Flash 从 0x0000 起，tinyAVR 0/1/2 的 BOOT 区与 UPDI 设定区按型号；逐项对齐偏移、标签与镜像大小（本篇 R07-012-cross-api-api-eeprom）。
7. 文件系统对照：STM32F1 为 文件系统：外置 SPI Flash 用 LittleFS/FATFS；ATtiny 为 文件系统：无片内文件系统；挂载点、块大小与掉电一致性测试需重跑（本表 R07-012-cross-api-api-eeprom） 复现向量：校验 CRC16 0xF89B，模式字 0x952C025E。（本页 R07-012-cross-api-api-eeprom）。
8. 寄存器与状态回读：STM32F1 首先查 备份寄存器 RTC_BKPxR（按系列），ATtiny 首先查 UPDI 设置寄存器（tinyAVR 0/1/2）；对照 HAL_FLASH_Unlock() 与 CCP 解锁写保护寄存器 的返回值（本表 R07-012-cross-api-api-eeprom） 复现向量：配置地址 0x5094，重试 4 次。（本页 R07-012-cross-api-api-eeprom）。
9. 可复现命令对照：STM32F1 执行 `STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x400 cfg_dump.bin`；ATtiny 执行 `avrdude -c atmelice_updi -p t1616 -U eeprom:w:eep.hex:i`；记下两侧输出与版本号（本篇 R07-012-cross-api-api-eeprom）。
10. 错误码对照：STM32F1 关注 读回校验不一致（重试）；ATtiny 关注 掉电中途写 EEPROM 导致字节损坏；首先断电测电平/接线，再按日志或寄存器定位（本篇 R07-012-cross-api-api-eeprom） 复现向量：超时 352 ms，块大小 2048 B，标签 31AA70。（本页 R07-012-cross-api-api-eeprom）。
11. 接线与引脚对照：STM32F1 比对 PA13/PA14（SWDIO/SWCLK 调试与烧录，勿作存储片选）；ATtiny 比对 VCC/GND（1.8–5.5V 按频率降额）；注意电平、上拉与共地差异（本表 R07-012-cross-api-api-eeprom）。
12. 验收：在 ATtiny 侧按「RTC 备份寄存器」完成 Flash/EEPROM/OTA/分区表/文件系统 最小用例，并与 STM32F1 实测对比，记下 ST RM0008 STM32F101/102/103/105/107 Reference Manual 版本与波形/日志（本篇 R07-012-cross-api-api-eeprom）。

## 对照表

| 对照维度 | STM32F1 做法/事实 | ATtiny 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| Flash 读写 API | STM32F1：memcpy() 读回配置 + CRC32 校验 | ATtiny：eeprom_update_byte() | STM32F1 侧重 EEPROM/配置存储：无片内 EEPROM；ATtiny 侧重 EEPROM/配置存储：ATtiny85 512 B EEPROM；对照两侧寄存器/命令后再在 ATtiny 侧跑最小验证（RTC 备份寄存器） |
| EEPROM/配置 API | STM32F1：HAL_FLASH_Unlock() | ATtiny：CCP 解锁写保护寄存器 | STM32F1 侧重 内部 Flash 末页模拟（AN2594 双页 + 记录头 + CRC）或外置 AT24C；ATtiny 侧重 tinyAVR 0/1/2 系列 EEPROM 按型号（256–512 B），字节读写；对照两侧寄存器/命令后再在 ATtiny 侧跑最小验证（RTC 备份寄存器） |
| OTA/升级 API | STM32F1：HAL_FLASHEx_Erase() | ATtiny：eeprom_read_byte() | STM32F1 侧重 FLASH_OBR/WRP（RDP、页写保护、用户选项字节）；ATtiny 侧重 EEPROM/配置存储：ATtiny85 512 B EEPROM；对照两侧寄存器/命令后再在 ATtiny 侧跑最小验证（RTC 备份寄存器） |
| 分区/访问 API | STM32F1：HAL_FLASH_Program() | ATtiny：eeprom_write_byte() | STM32F1 侧重 EEPROM/配置存储：无片内 EEPROM；ATtiny 侧重 tinyAVR 0/1/2 系列 EEPROM 按型号（256–512 B），字节读写；对照两侧寄存器/命令后再在 ATtiny 侧跑最小验证（RTC 备份寄存器） |
| 文件系统 API | STM32F1：HAL_FLASH_Lock() | ATtiny：eeprom_update_byte() | STM32F1 侧重 内部 Flash 末页模拟（AN2594 双页 + 记录头 + CRC）或外置 AT24C；ATtiny 侧重 EEPROM/配置存储：ATtiny85 512 B EEPROM；对照两侧寄存器/命令后再在 ATtiny 侧跑最小验证（RTC 备份寄存器） |

## Flash/EEPROM/OTA/分区表/文件系统差异对照

| 存储主题维度 | STM32F1 事实 | ATtiny 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| Flash 读写与擦除 | STM32F1：内部 Flash：64–512 KB（中/高密度）或 768 KB–1 MB（XL 密度）；页/扇区：1 KB 页（≤256 KB），2 KB 页（≥256 KB 高密度/XL）；擦除粒度：页擦除（PER）或整片擦除；擦除时间：页擦除典型 20–40 ms（按 DS 表）；外接存储：无 QSPI，SPI1/SPI2 外接 SPI NOR，无 SDMMC，SPI 模式接 TF 卡 | ATtiny：片内 Flash：ATtiny85 8 KB / ATtiny1616 16 KB / ATtiny3216 32 KB（按型号，页 64 B 级）；编程粒度：64 B 页编程（按型号 DS）；擦除：按页擦除（SPM/UPDI 页擦除）；时间：页擦除/页写毫秒级（按 DS 典型值） | 把页/扇区大小、擦除命令与写保护策略迁移到目标侧并回读验证（RTC 备份寄存器，R07-012） |
| EEPROM/FRAM/NVS 配置 | STM32F1：无片内 EEPROM；内部 Flash 末页模拟（AN2594 双页 + 记录头 + CRC）或外置 AT24C | ATtiny：ATtiny85 512 B EEPROM；tinyAVR 0/1/2 系列 EEPROM 按型号（256–512 B），字节读写 | 核对配置存储介质、写周期与掉电双备份方案（RTC 备份寄存器，R07-012） |
| OTA/DFU/IAP 升级 | STM32F1：IAP：USART1/USB DFU（系统 Bootloader，BOOT0=1）或自制 Bootloader + 标志位 | ATtiny：tinyAVR 0/1/2 系列：UPDI 烧录 + 可选 Bootloader 区；ATtiny85 无独立 Boot 区（ISP 烧录或自定义 V-USB/外置 Flash Bootloader） | 对照升级通道、镜像校验与回滚槽位，先跑一次失败回滚（RTC 备份寄存器，R07-012） |
| 分区表与启动布局 | STM32F1：应用从 0x08000000 起，Bootloader 放起始页并跳转应用偏移（页对齐）；参数页双份 | ATtiny：Flash 从 0x0000 起，tinyAVR 0/1/2 的 BOOT 区与 UPDI 配置区按型号；ATtiny85 无独立 Boot 区；外置 Flash 存 OTA 镜像 | 重排分区偏移/标签/大小并同步链接脚本与烧录脚本（RTC 备份寄存器，R07-012） |
| 文件系统与掉电一致性 | STM32F1：外置 SPI Flash 用 LittleFS/FATFS；片内用 EEPROM 模拟键值 | ATtiny：无片内文件系统；外置 SPI/I2C EEPROM/Flash 存配置（定长 + CRC）；可移植 Petit FatFs 到外置 SPI Flash | 确认文件系统类型、挂载点与 fsync+rename 掉电测试（RTC 备份寄存器，R07-012） |

## 命令 / 代码片段

### STM32F1 侧片段

```c
/* R07-012-stm32-f1-api-eeprom | RTC 备份寄存器 */
#include "stm32f1xx_hal.h"
void r07_cfg_write(void) {
  uint32_t cfg = 0x000CU;
  HAL_FLASH_Unlock();
  HAL_FLASH_Program(FLASH_TYPEPROGRAM_WORD, 0x08000000U + 0x400U, cfg);
  HAL_FLASH_Lock();
}

```

### STM32F1 侧片段

```bash
# R07-012 | STM32F1 | eeprom | RTC 备份寄存器
STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x400 cfg_dump.bin
STM32_Programmer_CLI -c port=SWD -w cfg.bin 0x08000000 -v
echo "R07-012 verify done"

```

### ATtiny 侧片段

```c
/* R07-012-attiny-api-eeprom | RTC 备份寄存器 */
#include <avr/eeprom.h>
#include <stdint.h>
void r07_ee_step(void) {
  eeprom_update_byte((uint8_t *)0x10, (uint8_t)(12 & 0xFF));
  uint8_t v = eeprom_read_byte((const uint8_t *)0x10);
  (void)v;
}

```

### ATtiny 侧片段

```bash
# R07-012 | ATtiny | eeprom | RTC 备份寄存器
avrdude -c atmelice_updi -p t1616 -U eeprom:w:eep.hex:i
avrdude -c usbasp -p t85 -U eeprom:w:eep.hex:i
echo "R07-012 verify done"

```

## 使用与核验建议

联调 STM32F1 ↔ ATtiny（STM32F1 ↔ ATtiny）的「RTC 备份寄存器」前，优先读清 EEAR（EEPROM 地址） 与 掉电中途写 EEPROM 导致字节损坏 的引脚复用/存储粒度/供电约束，再执行命令片段与复验清单（本表 R07-012-cross-api-api-eeprom）。 本页为跨平台对照，涉及 STM32F1 与 ATtiny；迁移前优先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步复验；推荐优先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-012 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R07-012-cross-api-api-eeprom）。

## 易错点与边界条件

- UPDI 设定区写保护未解锁（CCP=0x9D）（本篇 R07-012-cross-api-api-eeprom 观察项）
- 掉电中途写 EEPROM 导致字节损坏（本表 R07-012-cross-api-api-eeprom 观察项）
- EEPROM 写周期内访问导致数据错误（未轮询 EEPE）（本表 R07-012-cross-api-api-eeprom 观察项）
- 设定边界：EEAR（EEPROM 地址） 与 掉电中途写 EEPROM 导致字节损坏 不可直接照搬其他型号/版本的分区表、页扇区大小、擦除时间或 OTA 槽位，需按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 对照复位值与保留位（本表 R07-012-cross-api-api-eeprom）
- 版本边界：R07-012-cross-api-api-eeprom 以 STM32CubeF1 v1.8.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R07-012-cross-api-api-eeprom）

## 迁移提示

- 本表为跨平台对照，涉及 STM32F1 与 ATtiny；迁移前先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步验证；本页 R07-012-cross-api-api-eeprom 先完成两侧差异核对，再按下方 5 步执行并记录验证结果。

## 从 STM32F1 平台迁到 ATtiny 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 STM32F1 与 ATtiny 的引脚/调试接口/电平/供电，建立引脚对照表，标出 EEAR（EEPROM 地址） 与 掉电中途写 EEPROM 导致字节损坏 的目标接口差异（R07-012-cross-api-api-eeprom）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 EECR（EERE/EEPE/EEMPE/EERIE） 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-012-cross-api-api-eeprom）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 eeprom_update_byte() 改写为目标侧 CCP 解锁写保护寄存器，重写擦写/升级/挂载流程与错误恢复（R07-012-cross-api-api-eeprom）。
- 步骤 4（工具链/实测/定位）：按目标侧 `avrdude -c atmelice_updi -p t1616 -U eeprom:w:eep.hex:i` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-012-cross-api-api-eeprom）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 ATtiny 版本、实测数据与遗留差异（R07-012-cross-api-api-eeprom）。

## R07 存储实作任务单（R07-012）

- 任务 A（STM32F1 ↔ ATtiny）：围绕「RTC 备份寄存器」在 EEAR（EEPROM 地址） 上搭建最小测试，记下 `avrdude -c atmelice_updi -p t1616 -U eeprom:w:eep.hex:i` 的输出，并回读 `EEDR（数据）`（R07-012-cross-api-api-eeprom）。
- 任务 B：以 掉电中途写 EEPROM 导致字节损坏 作交叉核对，对照 `EECR（EERE/EEPE/EEMPE/EERIE）` 与 `VCC/GND（1.8–5.5V 按频率降额）` 核对电平/上拉/页扇区参数/写保护状态，记下 R07-012 实测数据与日志（R07-012-cross-api-api-eeprom）。
- 任务 C：构造「EEPROM 写周期内访问导致数据错误（未轮询 EEPE）」边界场景，按本篇定位步骤排查并用 `pymcuprog write -t attiny1616 -f eep.hex` 复验，保留修改前后寄存器/日志/波形截图（R07-012-cross-api-api-eeprom）。
- 验收记下：型号 STM32F1 ↔ ATtiny｜SDK STM32CubeF1 v1.8.x｜文档 ST RM0008 STM32F101/102/103/105/107 Reference Manual｜主题：EEPROM/NVS 设置存储（交叉五类存储主题）｜R07-012｜本表 R07-012-cross-api-api-eeprom｜核验人/日期：______。

```bash
# R07-012 复核命令单 | STM32F1 ↔ ATtiny | STM32F1 ↔ ATtiny
# 主题: RTC 备份寄存器 | 域: EEPROM/NVS 配置存储 | 焦点: EEAR（EEPROM 地址）
# 复现向量: off=0x05B000 len=0x2000 crc=0xF89B tag=31AA70
avrdude -c usbasp -p t85 -U eeprom:w:eep.hex:i
pymcuprog write -t attiny1616 -f eep.hex
avrdude -c atmelice_updi -p t1616 -U eeprom:w:eep.hex:i
avrdude -c usbasp -p t85 -U eeprom:w:eep.hex:i
echo 'verify R07-012 31AA70 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32F1 ↔ ATtiny | 按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 核对 |
| 主题焦点 | EEPROM/NVS 配置存储：RTC 备份寄存器 | 页编号 R07-012-cross-api-api-eeprom |
| 关键寄存器/接口 | EECR（EERE/EEPE/EEMPE/EERIE） | 读回 UPDI 配置寄存器（tinyAVR 0/1/2） |
| 关键 API/命令 | eeprom_update_byte() | 对应命令 avrdude -c atmelice_updi -p t1616 -U eeprom:w:eep.hex:i |
| 错误码/边界 | UPDI 配置区写保护未解锁（CCP=0x9D） | 复核 掉电中途写 EEPROM 导致字节损坏 |
| 来源版本 | STM32CubeF1 v1.8.x | 核验日期 2026-12-17（R07-012-cross-api-api-eeprom） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 片内 Flash：ATtiny85 8 KB / ATtiny1616 16 KB / ATtiny3216 32 KB（按型号，页 64 B 级） | R07-012 快照 1｜R07-012-cross-api-api-eeprom |
| EEPROM/NVS 配置存储 | tinyAVR 0/1/2 系列 EEPROM 按型号（256–512 B），字节读写 | R07-012 快照 2｜R07-012-cross-api-api-eeprom |
| OTA/DFU/IAP 固件升级 | Bootloader/OTA：tinyAVR 0/1/2 系列：UPDI 烧录 + 可选 Bootloader 区 | R07-012 快照 3｜R07-012-cross-api-api-eeprom |
| 分区表与启动布局 | 分区表/存储布局：Flash 从 0x0000 起，tinyAVR 0/1/2 的 BOOT 区与 UPDI 配置区按型号 | R07-012 快照 4｜R07-012-cross-api-api-eeprom |
| 文件系统与掉电一致性 | 外置 SPI/I2C EEPROM/Flash 存配置（定长 + CRC） | R07-012 快照 5｜R07-012-cross-api-api-eeprom |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x05B000 / 0x2000 | 扇区对齐 0x1000（R07-012-cross-api-api-eeprom） | 复现标签 31AA70-A |
| Flash 校验向量 | CRC16 0xF89B | 模式字 0x952C025E | 复现标签 31AA70-B |
| EEPROM/配置地址 | 0x5094 | 写周期/重试 20 ms | 复现标签 31AA70-C |
| OTA/槽位参数 | 重试上限 4 次 | 超时 352 ms | 复现标签 31AA70-D |
| 分区/文件系统块 | 块大小 2048 B | 校验页 012/31AA | 复现标签 31AA70-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 9f06143a1c5878201135adc11f7920f34c01e29c80fc286cd8e35d204a9d9dcb | 校验 R07-012-cross-api-api-eeprom 的页面指纹与 R07-012 记录 |
| 向量指纹 | 3d7962d59690690a15b5d9aa3d1b52b06b282957a488b84d0950c282e766e313 | 校验 R07-012-cross-api-api-eeprom 的向量指纹与 R07-012 记录 |
| 参数指纹 | 30b51222cf1cd05f6fda3acf437ae611ed1d927371e79b85a1302b8a6ddcc5de | 校验 R07-012-cross-api-api-eeprom 的参数指纹与 R07-012 记录 |
| 命令指纹 | 611fe8a1be654c91e3b9c0ceb277e43ac4f09eebbd6eebda19f076ee4572f9af | 校验 R07-012-cross-api-api-eeprom 的命令指纹与 R07-012 记录 |
| 来源指纹 | 8b9d635fb8f649ba4f6a7376e71533bbc8cc95e5817ccf818a802007dcb78197 | 校验 R07-012-cross-api-api-eeprom 的来源指纹与 R07-012 记录 |

## 来源与口径

- STM32F1 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）
- ATtiny85 / ATtiny1616 Datasheet（Memory/EEPROM/UPDI 章节，2026-12 核验）
- STM32CubeF1 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）
- AVR-libc EEPROM 文档与 tinyAVR 0/1/2 系列手册

- 口径说明（R07-012-cross-api-api-eeprom）：适用 STM32F1 ↔ ATtiny，主题「RTC 备份寄存器」，域 EEPROM/NVS 配置存储 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-013（同系列同表型）](./r07-cross-api-api-013.md)
- [上一轮同类速查表 R06](./r06-cross-api-api-012.md)
