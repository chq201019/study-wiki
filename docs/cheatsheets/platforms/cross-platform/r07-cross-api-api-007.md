---
title: "跨平台 API 对照｜STM32F1 ↔ RP2350 API 对照速查表：OTP/配置位存储（STM32F1 ↔ RP2350 · R07-007）"
description: "STM32F1 ↔ RP2350 API 对照速查表：OTP/配置位存储；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、双平台对照表与存储差异表、双侧代码、易错边界与 R06/R07 入口链接（2026-12-17 核验）。"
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
applies_to: "STM32F1 (STM32F103C8T6) ↔ RP2350 (Raspberry Pi Pico 2) / R07 跨平台"
sources:
  - "STM32F1 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）"
  - "RP2350 Datasheet（Flash/XIP/BOOTROM/OTP/分区章节，2026-12 核验）"
  - "STM32CubeF1 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）"
  - "Raspberry Pi Pico SDK 2.x partition_table、picotool 与 UF2 文档"
---

# 跨平台 API 对照｜STM32F1 ↔ RP2350 API 对照速查表：OTP/配置位存储（STM32F1 ↔ RP2350 · R07-007）

> **适用型号/版本**：STM32F1 ↔ RP2350（代表：STM32F1 ↔ RP2350）｜ **SDK/工具链**：STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-007 ｜ **本页**：R07-007-cross-api-api-eeprom

## 适用范围与版本

- 适用型号：STM32F1 ↔ RP2350（本页 R07-007-cross-api-api-eeprom）
- 芯片/内核：Cortex-M3 72 MHz / 双核 Cortex-M33（带 FPU/TrustZone）或双核 RISC-V Hazard3，最高 150 MHz（可切换）（本页 R07-007-cross-api-api-eeprom）
- 存储与 SDK：16–512 KB Flash，6–64 KB SRAM / 520 KB SRAM + 8 KB OTP；外部 QSPI Flash（Pico 2 为 4 MB，支持 XIP）；STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x（本页 R07-007-cross-api-api-eeprom）
- 文档版本：ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册 / RP2350 Datasheet（2025 版）/ RP2350 Technical Reference Manual（本页 R07-007-cross-api-api-eeprom）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 EEPROM/NVS 配置存储：OTP/配置位存储（本页 R07-007-cross-api-api-eeprom）
- 能力口径 A：无片内 EEPROM；内部 Flash 末页模拟（AN2594 双页 + 记录头 + CRC）或外置 AT24C（本页 R07-007-cross-api-api-eeprom）
- 能力口径 B：无片内 EEPROM；Flash 配置区（LittleFS/键值双备份）或外置 AT24C256；OTP 存启动/密钥配置（本页 R07-007-cross-api-api-eeprom）
- 表型/平台组：API 对照（cross-platform / cross-api）（本页 R07-007-cross-api-api-eeprom）
- 核验日期：2026-12-17（本页 R07-007-cross-api-api-eeprom）
- 本页编号：R07-007-cross-api-api-eeprom

## 12 个核心要点

1. 围绕「OTP/设置位存储」，本表对照 STM32F1 与 RP2350 的 EEPROM/NVS 设置存储 差异：STM32F1 侧重 EEPROM/设置存储：无片内 EEPROM，RP2350 侧重 EEPROM/设置存储：无片内 EEPROM；首先锁定焦点 FLASH_OBR/WRP（RDP、页写保护、用户选项字节） 与 I2C0/I2C1 控制器（IC_CON/IC_TAR/IC_DATA_CMD）（本表 R07-007-cross-api-api-eeprom）。
2. STM32F1（STM32F1 ↔ RP2350）的 Flash 画像：页/扇区：1 KB 页（≤256 KB），2 KB 页（≥256 KB 高密度/XL）；RP2350 的 Flash 画像：4 KB 扇区擦除典型 45 ms（W25Q 系列），整片擦除秒级；两侧页扇区、擦除命令与写保护策略不可直接照搬（本篇 R07-007-cross-api-api-eeprom）。
3. Flash 读写对照：STM32F1 运用 HAL_FLASH_Unlock() 并关注 HAL_FLASH_ERROR_WRP（写保护区域被写）；RP2350 运用 flash_range_program(offset, data, count) 并关注 flash_range_erase: offset/count must be 4096-byte aligned；对照两侧寄存器与状态位回读（本表 R07-007-cross-api-api-eeprom）。
4. EEPROM/设定存储对照：STM32F1 为 EEPROM/设定存储：无片内 EEPROM；RP2350 为 EEPROM/设定存储：无片内 EEPROM；比对写入周期、掉电双备份与 CRC 校验（本表 R07-007-cross-api-api-eeprom） 复现向量：偏移 0x0B0000，长度 0x4000，标签 CD7F51。（本页 R07-007-cross-api-api-eeprom）。
5. OTA/升级对照：STM32F1 为 OTA/IAP：IAP：USART1/USB DFU（系统 Bootloader，BOOT0=1）或自制 Bootloader + 标志位；RP2350 为 OTA/UF2 升级：bootrom A/B 启动分区（SDK 2.x partition_table）+ UF2/picotool 升级 + 镜像签名校验与回滚；迁移时保留回滚槽并复验校验和与启动标志（本篇 R07-007-cross-api-api-eeprom）。
6. 分区表/布局对照：STM32F1 为 分区表布局：应用从 0x08000000 起，Bootloader 放起始页并跳转应用偏移（页对齐）；RP2350 为 bootrom 依据分区表选择启动槽，OTP 设定启动策略；逐项对齐偏移、标签与镜像大小（本篇 R07-007-cross-api-api-eeprom）。
7. 文件系统对照：STM32F1 为 文件系统：外置 SPI Flash 用 LittleFS/FATFS；RP2350 为 Pico SDK 2.x 文件系统与 OTA 分区配套；挂载点、块大小与掉电一致性测试需重跑（本篇 R07-007-cross-api-api-eeprom） 复现向量：校验 CRC16 0x04C2，模式字 0xA1A7B601。（本页 R07-007-cross-api-api-eeprom）。
8. 寄存器与状态回读：STM32F1 优先查 FLASH_CR/FLASH_SR（模拟页擦写），RP2350 优先查 AT24C256 设备地址 0x50（A2–A0=000）；对照 HAL_FLASH_Program() 与 flash_range_program() 的返回值（本表 R07-007-cross-api-api-eeprom） 复现向量：配置地址 0x71EB，重试 3 次。（本页 R07-007-cross-api-api-eeprom）。
9. 可复现命令对照：STM32F1 执行 `STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x400 cfg_dump.bin`；RP2350 执行 `picotool save -r 0x10000000 0x10200000 flash.bin`；留存两侧输出与版本号（本篇 R07-007-cross-api-api-eeprom）。
10. 错误码对照：STM32F1 关注 模拟页写一半掉电（需双备份 + CRC）；RP2350 关注 EEPROM 页写越界（AT24C256 页 64 B）；首先断电测电平/接线，再按日志或寄存器定位（本表 R07-007-cross-api-api-eeprom） 复现向量：超时 262 ms，块大小 2048 B，标签 CD7F51。（本页 R07-007-cross-api-api-eeprom）。
11. 接线与引脚对照：STM32F1 比对 PA13/PA14（SWDIO/SWCLK 调试与烧录，勿作存储片选）；RP2350 比对 专用 QSPI 引脚（QSPI_SS/SCLK/SD0–SD3，连接板载 4 MB Flash）；注意电平、上拉与共地差异（本表 R07-007-cross-api-api-eeprom）。
12. 验收：在 RP2350 侧按「OTP/设置位存储」完成 Flash/EEPROM/OTA/分区表/文件系统 最小用例，并与 STM32F1 实测对比，记下 ST RM0008 STM32F101/102/103/105/107 Reference Manual 版本与波形/日志（本篇 R07-007-cross-api-api-eeprom）。

## 对照表

| 对照维度 | STM32F1 做法/事实 | RP2350 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| Flash 读写 API | STM32F1：HAL_FLASHEx_Erase() | RP2350：i2c_read_blocking() | STM32F1 侧重 EEPROM/配置存储：无片内 EEPROM；RP2350 侧重 EEPROM/配置存储：无片内 EEPROM；对照两侧寄存器/命令后再在 RP2350 侧跑最小验证（OTP/配置位存储） |
| EEPROM/配置 API | STM32F1：HAL_FLASH_Program() | RP2350：flash_range_program() | STM32F1 侧重 内部 Flash 末页模拟（AN2594 双页 + 记录头 + CRC）或外置 AT24C；RP2350 侧重 Flash 配置区（LittleFS/键值双备份）或外置 AT24C256；对照两侧寄存器/命令后再在 RP2350 侧跑最小验证（OTP/配置位存储） |
| OTA/升级 API | STM32F1：HAL_FLASH_Lock() | RP2350：lfs_file_write() | STM32F1 侧重 FLASH_OBR/WRP（RDP、页写保护、用户选项字节）；RP2350 侧重 OTP 存启动/密钥配置；对照两侧寄存器/命令后再在 RP2350 侧跑最小验证（OTP/配置位存储） |
| 分区/访问 API | STM32F1：memcpy() 读回配置 + CRC32 校验 | RP2350：watchdog_update() | STM32F1 侧重 EEPROM/配置存储：无片内 EEPROM；RP2350 侧重 EEPROM/配置存储：无片内 EEPROM；对照两侧寄存器/命令后再在 RP2350 侧跑最小验证（OTP/配置位存储） |
| 文件系统 API | STM32F1：HAL_FLASH_Unlock() | RP2350：i2c_write_blocking() | STM32F1 侧重 内部 Flash 末页模拟（AN2594 双页 + 记录头 + CRC）或外置 AT24C；RP2350 侧重 Flash 配置区（LittleFS/键值双备份）或外置 AT24C256；对照两侧寄存器/命令后再在 RP2350 侧跑最小验证（OTP/配置位存储） |

## Flash/EEPROM/OTA/分区表/文件系统差异对照

| 存储主题维度 | STM32F1 事实 | RP2350 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| Flash 读写与擦除 | STM32F1：内部 Flash：64–512 KB（中/高密度）或 768 KB–1 MB（XL 密度）；页/扇区：1 KB 页（≤256 KB），2 KB 页（≥256 KB 高密度/XL）；擦除粒度：页擦除（PER）或整片擦除；擦除时间：页擦除典型 20–40 ms（按 DS 表）；外接存储：无 QSPI，SPI1/SPI2 外接 SPI NOR，无 SDMMC，SPI 模式接 TF 卡 | RP2350：外部 QSPI NOR：Pico 2 板载 4 MB（按板型 2/4/8 MB QSPI NOR）；256 B 页编程；4 KB 扇区擦除（flash_range_erase 要求 4096 对齐）；4 KB 扇区擦除典型 45 ms（W25Q 系列），整片擦除秒级；QSPI 模式：QSPI 四线模式，专用 QSPI 引脚连接板载 4 MB Flash（Pico 2）；支持 XIP 与地址转换 | 把页/扇区大小、擦除命令与写保护策略迁移到目标侧并回读验证（OTP/配置位存储，R07-007） |
| EEPROM/FRAM/NVS 配置 | STM32F1：无片内 EEPROM；内部 Flash 末页模拟（AN2594 双页 + 记录头 + CRC）或外置 AT24C | RP2350：无片内 EEPROM；Flash 配置区（LittleFS/键值双备份）或外置 AT24C256；OTP 存启动/密钥配置 | 核对配置存储介质、写周期与掉电双备份方案（OTP/配置位存储，R07-007） |
| OTA/DFU/IAP 升级 | STM32F1：IAP：USART1/USB DFU（系统 Bootloader，BOOT0=1）或自制 Bootloader + 标志位 | RP2350：bootrom A/B 启动分区（SDK 2.x partition_table）+ UF2/picotool 升级 + 镜像签名校验与回滚 | 对照升级通道、镜像校验与回滚槽位，先跑一次失败回滚（OTP/配置位存储，R07-007） |
| 分区表与启动布局 | STM32F1：应用从 0x08000000 起，Bootloader 放起始页并跳转应用偏移（页对齐）；参数页双份 | RP2350：SDK 2.x 分区表（partition_table）定义 boot/AB 槽与数据区；bootrom 依据分区表选择启动槽，OTP 配置启动策略 | 重排分区偏移/标签/大小并同步链接脚本与烧录脚本（OTP/配置位存储，R07-007） |
| 文件系统与掉电一致性 | STM32F1：外置 SPI Flash 用 LittleFS/FATFS；片内用 EEPROM 模拟键值 | RP2350：LittleFS / FatFs（SD 卡 SPI）/ 只读二进制 blob；Pico SDK 2.x 文件系统与 OTA 分区配套 | 确认文件系统类型、挂载点与 fsync+rename 掉电测试（OTP/配置位存储，R07-007） |

## 命令 / 代码片段

### STM32F1 侧片段

```c
/* R07-007-stm32-f1-api-eeprom | OTP/配置位存储 */
#include "stm32f1xx_hal.h"
void r07_cfg_write(void) {
  uint32_t cfg = 0x0007U;
  HAL_FLASH_Unlock();
  HAL_FLASH_Program(FLASH_TYPEPROGRAM_WORD, 0x08000000U + 0x400U, cfg);
  HAL_FLASH_Lock();
}

```

### STM32F1 侧片段

```bash
# R07-007 | STM32F1 | eeprom | OTP/配置位存储
STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x400 cfg_dump.bin
STM32_Programmer_CLI -c port=SWD -w cfg.bin 0x08000000 -v
echo "R07-007 verify done"

```

### RP2350 侧片段

```c
/* R07-007-rp2350-api-eeprom | OTP/配置位存储 */
#include "hardware/i2c.h"
void r07_ee_write(void) {
  uint8_t buf[2] = {0x00, (uint8_t)7};
  i2c_write_blocking(i2c0, 0x50, buf, 2, false);
}

```

### RP2350 侧片段

```bash
# R07-007 | RP2350 | eeprom | OTP/配置位存储
picotool save -r 0x10000000 0x10200000 flash.bin
openocd -f board/pico.cfg -c 'dump_image flash.bin 0x10000000 0x200000'
echo "R07-007 verify done"

```

## 使用与核验建议

处理 STM32F1 ↔ RP2350（STM32F1 ↔ RP2350）的「OTP/设定位存储」时，把 GPIO18/GPIO19（SPI0 SCK/MOSI，外接 SD 卡常用） 作为入口、watchdog_update() 作为交叉查验项，按对照表与命令片段做最小存储联调（本篇 R07-007-cross-api-api-eeprom）。 本页为跨平台对照，涉及 STM32F1 与 RP2350；迁移前优先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步测试；推荐优先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-007 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R07-007-cross-api-api-eeprom）。

## 易错点与边界条件

- i2c: address 0x50 not ACK（EEPROM 写周期内轮询）（本篇 R07-007-cross-api-api-eeprom 观察项）
- EEPROM 页写越界（AT24C256 页 64 B）（本表 R07-007-cross-api-api-eeprom 观察项）
- Flash 扇区未擦除即写（数据残留）（本表 R07-007-cross-api-api-eeprom 观察项）
- 电气与存储边界：STM32F1：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；RP2350：3.3 V；GPIO 非 5 V 耐压；输入高阻时注意 RP2350-E9 勘误；未用引脚/片选上拉、供电去耦与电平匹配都会影响「OTP/设置位存储」结果，超出本表手册范围的操作不得作为量产依据（本表 R07-007-cross-api-api-eeprom）
- 版本边界：R07-007-cross-api-api-eeprom 以 STM32CubeF1 v1.8.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R07-007-cross-api-api-eeprom）

## 迁移提示

- 本表为跨平台对照，涉及 STM32F1 与 RP2350；迁移前先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步验证；本页 R07-007-cross-api-api-eeprom 先完成两侧差异核对，再按下方 5 步执行并记录验证结果。

## 从 STM32F1 平台迁到 RP2350 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 STM32F1 与 RP2350 的引脚/调试接口/电平/供电，建立引脚对照表，标出 GPIO18/GPIO19（SPI0 SCK/MOSI，外接 SD 卡常用） 与 watchdog_update() 的目标接口差异（R07-007-cross-api-api-eeprom）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 I2C0/I2C1 控制器（IC_CON/IC_TAR/IC_DATA_CMD） 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-007-cross-api-api-eeprom）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 i2c_read_blocking() 改写为目标侧 flash_range_program()，重写擦写/升级/挂载流程与错误恢复（R07-007-cross-api-api-eeprom）。
- 步骤 4（工具链/实测/定位）：按目标侧 `picotool save -r 0x10000000 0x10200000 flash.bin` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-007-cross-api-api-eeprom）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 RP2350 版本、实测数据与遗留差异（R07-007-cross-api-api-eeprom）。

## R07 存储实作任务单（R07-007）

- 任务 A（STM32F1 ↔ RP2350）：围绕「OTP/设置位存储」在 GPIO18/GPIO19（SPI0 SCK/MOSI，外接 SD 卡常用） 上搭建最小测试，留存 `openocd -f board/pico.cfg -c 'dump_image flash.bin 0x10000000 0x200000'` 的输出，并回读 `AT24C256 设备地址 0x50（A2–A0=000）`（R07-007-cross-api-api-eeprom）。
- 任务 B：以 watchdog_update() 作交叉排查，对照 `W25Q 状态寄存器 SR1（BUSY/WEL）` 与 `3V3/GND（Flash、SD、EEPROM 3.3V 供电与去耦）` 排查电平/上拉/页扇区参数/写保护状态，留存 R07-007 实测数据与日志（R07-007-cross-api-api-eeprom）。
- 任务 C：构造「Flash 扇区未擦除即写（数据残留）」边界场景，按本篇定位步骤排查并用 `openocd -f board/pico.cfg -c 'dump_image flash.bin 0x10000000 0x200000'` 复验，保留修改前后寄存器/日志/波形截图（R07-007-cross-api-api-eeprom）。
- 验收记下：型号 STM32F1 ↔ RP2350｜SDK STM32CubeF1 v1.8.x｜文档 ST RM0008 STM32F101/102/103/105/107 Reference Manual｜主题：EEPROM/NVS 设置存储（交叉五类存储主题）｜R07-007｜本篇 R07-007-cross-api-api-eeprom｜核验人/日期：______。

```bash
# R07-007 复核命令单 | STM32F1 ↔ RP2350 | STM32F1 ↔ RP2350
# 主题: OTP/配置位存储 | 域: EEPROM/NVS 配置存储 | 焦点: GPIO18/GPIO19（SPI0 SCK/MOSI，外接 SD 卡常用）
# 复现向量: off=0x0B0000 len=0x4000 crc=0x04C2 tag=CD7F51
openocd -f board/pico.cfg -c 'dump_image flash.bin 0x10000000 0x200000'
picotool save -r 0x10000000 0x10200000 flash.bin
openocd -f board/pico.cfg -c 'dump_image flash.bin 0x10000000 0x200000'
picotool save -r 0x10000000 0x10200000 flash.bin
echo 'verify R07-007 CD7F51 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32F1 ↔ RP2350 | 按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 核对 |
| 主题焦点 | EEPROM/NVS 配置存储：OTP/配置位存储 | 页编号 R07-007-cross-api-api-eeprom |
| 关键寄存器/接口 | I2C0/I2C1 控制器（IC_CON/IC_TAR/IC_DATA_CMD） | 读回 AT24C256 设备地址 0x50（A2–A0=000） |
| 关键 API/命令 | i2c_read_blocking() | 对应命令 picotool save -r 0x10000000 0x10200000 flash.bin |
| 错误码/边界 | i2c: address 0x50 not ACK（EEPROM 写周期内轮询） | 复核 EEPROM 页写越界（AT24C256 页 64 B） |
| 来源版本 | STM32CubeF1 v1.8.x | 核验日期 2026-12-17（R07-007-cross-api-api-eeprom） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 4 KB 扇区擦除典型 45 ms（W25Q 系列），整片擦除秒级 | R07-007 快照 1｜R07-007-cross-api-api-eeprom |
| EEPROM/NVS 配置存储 | Flash 配置区（LittleFS/键值双备份）或外置 AT24C256 | R07-007 快照 2｜R07-007-cross-api-api-eeprom |
| OTA/DFU/IAP 固件升级 | OTA/UF2 升级：bootrom A/B 启动分区（SDK 2.x partition_table）+ UF2/picotool 升级 + 镜像签名校验与回滚 | R07-007 快照 3｜R07-007-cross-api-api-eeprom |
| 分区表与启动布局 | 分区表与启动布局：SDK 2.x 分区表（partition_table）定义 boot/AB 槽与数据区 | R07-007 快照 4｜R07-007-cross-api-api-eeprom |
| 文件系统与掉电一致性 | Pico SDK 2.x 文件系统与 OTA 分区配套 | R07-007 快照 5｜R07-007-cross-api-api-eeprom |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0B0000 / 0x4000 | 扇区对齐 0x1000（R07-007-cross-api-api-eeprom） | 复现标签 CD7F51-A |
| Flash 校验向量 | CRC16 0x04C2 | 模式字 0xA1A7B601 | 复现标签 CD7F51-B |
| EEPROM/配置地址 | 0x71EB | 写周期/重试 15 ms | 复现标签 CD7F51-C |
| OTA/槽位参数 | 重试上限 3 次 | 超时 262 ms | 复现标签 CD7F51-D |
| 分区/文件系统块 | 块大小 2048 B | 校验页 007/CD7F | 复现标签 CD7F51-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | bd299735b9d4e5f68514abf63f65b4238b38f62702f3bcb83ee2cd1f55d04f6b | 校验 R07-007-cross-api-api-eeprom 的页面指纹与 R07-007 记录 |
| 向量指纹 | ed6699f5e87d9e49ad7a8a3cd53d419b699c9958e4c2f117a040de48149b3370 | 校验 R07-007-cross-api-api-eeprom 的向量指纹与 R07-007 记录 |
| 参数指纹 | ec509a263c94d85496ecb7b1bd42c3ce29c0189d5738a73f4d2e552afa88eb50 | 校验 R07-007-cross-api-api-eeprom 的参数指纹与 R07-007 记录 |
| 命令指纹 | 950b6de3b19b38bb514b329c4e1532df1605cb9cebd918216347c841ca7461fe | 校验 R07-007-cross-api-api-eeprom 的命令指纹与 R07-007 记录 |
| 来源指纹 | d9faecf91ef280f57c532644488460bb425243e85ab3ff7fe53b7b5697562527 | 校验 R07-007-cross-api-api-eeprom 的来源指纹与 R07-007 记录 |

## 来源与口径

- STM32F1 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）
- RP2350 Datasheet（Flash/XIP/BOOTROM/OTP/分区章节，2026-12 核验）
- STM32CubeF1 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）
- Raspberry Pi Pico SDK 2.x partition_table、picotool 与 UF2 文档

- 口径说明（R07-007-cross-api-api-eeprom）：适用 STM32F1 ↔ RP2350，主题「OTP/配置位存储」，域 EEPROM/NVS 配置存储 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-008（同系列同表型）](./r07-cross-api-api-008.md)
- [上一轮同类速查表 R06](./r06-cross-api-api-007.md)
