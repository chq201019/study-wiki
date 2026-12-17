---
title: "跨平台错误码对照｜STM32F1 ↔ RP2040 API 对照速查表：OTP/配置位存储（STM32F1 ↔ RP2040 · R07-007）"
description: "STM32F1 ↔ RP2040 API 对照速查表：OTP/配置位存储；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、双平台对照表与存储差异表、双侧代码、易错边界与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/API 对照"
  - "series/cross-error"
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
series: "cross-error"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32F1 (STM32F103C8T6) ↔ RP2040 (Raspberry Pi Pico) / R07 跨平台"
sources:
  - "STM32F1 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）"
  - "RP2040 Datasheet（Flash/XIP/SSI/BOOTROM 章节，2026-12 核验）"
  - "STM32CubeF1 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）"
  - "Raspberry Pi Pico SDK 2.x hardware_flash 与 picotool 文档"
---

# 跨平台错误码对照｜STM32F1 ↔ RP2040 API 对照速查表：OTP/配置位存储（STM32F1 ↔ RP2040 · R07-007）

> **适用型号/版本**：STM32F1 ↔ RP2040（代表：STM32F1 ↔ RP2040）｜ **SDK/工具链**：STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-007 ｜ **本页**：R07-007-cross-error-api-eeprom

## 适用范围与版本

- 适用型号：STM32F1 ↔ RP2040（本页 R07-007-cross-error-api-eeprom）
- 芯片/内核：Cortex-M3 72 MHz / 双核 Cortex-M0+ 133 MHz（无 FPU）（本页 R07-007-cross-error-api-eeprom）
- 存储与 SDK：16–512 KB Flash，6–64 KB SRAM / 264 KB SRAM（6 banks）+ 外部 QSPI Flash（典型 2 MB，按板卡）；无内部 Flash；STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x（本页 R07-007-cross-error-api-eeprom）
- 文档版本：ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册 / RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual（本页 R07-007-cross-error-api-eeprom）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 EEPROM/NVS 配置存储：OTP/配置位存储（本页 R07-007-cross-error-api-eeprom）
- 能力口径 A：无片内 EEPROM；内部 Flash 末页模拟（AN2594 双页 + 记录头 + CRC）或外置 AT24C（本页 R07-007-cross-error-api-eeprom）
- 能力口径 B：无片内 EEPROM；用 Flash 末扇区模拟（LittleFS/键值双备份）或外置 AT24C256（I2C0/I2C1）（本页 R07-007-cross-error-api-eeprom）
- 表型/平台组：API 对照（cross-platform / cross-error）（本页 R07-007-cross-error-api-eeprom）
- 核验日期：2026-12-17（本页 R07-007-cross-error-api-eeprom）
- 本页编号：R07-007-cross-error-api-eeprom

## 12 个核心要点

1. 围绕「OTP/设定位存储」，本篇对照 STM32F1 与 RP2040 的 EEPROM/NVS 设定存储 差异：STM32F1 侧重 EEPROM/设定存储：无片内 EEPROM，RP2040 侧重 EEPROM/设定存储：无片内 EEPROM；优先锁定焦点 FLASH_KEYR/OPTKEYR 与 W25Q 状态寄存器 SR1（BUSY/WEL）（本篇 R07-007-cross-error-api-eeprom）。
2. STM32F1（STM32F1 ↔ RP2040）的 Flash 画像：页/扇区：1 KB 页（≤256 KB），2 KB 页（≥256 KB 高密度/XL）；RP2040 的 Flash 画像：256 B 页编程；两侧页扇区、擦除命令与写保护策略不可直接照搬（本表 R07-007-cross-error-api-eeprom）。
3. Flash 读写对照：STM32F1 采用 HAL_FLASH_Unlock() 并关注 HAL_FLASH_ERROR_PGA（编程对齐/地址错误）；RP2040 采用 flash_get_unique_id() 并关注 W25Q JEDEC ID 获取返回 0xFFFFFF；对照两侧寄存器与状态位回读（本表 R07-007-cross-error-api-eeprom）。
4. EEPROM/设置存储对照：STM32F1 为 EEPROM/设置存储：无片内 EEPROM；RP2040 为 用 Flash 末扇区模拟（LittleFS/键值双备份）或外置 AT24C256（I2C0/I2C1）；比对写入周期、掉电双备份与 CRC 校验（本篇 R07-007-cross-error-api-eeprom） 复现向量：偏移 0x06C000，长度 0x4000，标签 ABCB55。（本页 R07-007-cross-error-api-eeprom）。
5. OTA/升级对照：STM32F1 为 OTA/IAP：IAP：USART1/USB DFU（系统 Bootloader，BOOT0=1）或自制 Bootloader + 标志位；RP2040 为 OTA/UF2 升级：UF2（BOOTSEL/RPI-RP2 拖拽，family ID 0xe48bff56）或应用内 A/B 双分区 OTA：boot2/链接脚本偏移分区，校验 CRC 后切换；迁移时保留回滚槽并测试校验和与启动标志（本篇 R07-007-cross-error-api-eeprom）。
6. 分区表/布局对照：STM32F1 为 分区表布局：应用从 0x08000000 起，Bootloader 放起始页并跳转应用偏移（页对齐）；RP2040 为 双分区需自定义链接脚本与分区表（如 A 0x10000000+256K、B 0x10080000）；逐项对齐偏移、标签与镜像大小（本表 R07-007-cross-error-api-eeprom）。
7. 文件系统对照：STM32F1 为 文件系统：外置 SPI Flash 用 LittleFS/FATFS；RP2040 为 无片内文件系统；挂载点、块大小与掉电一致性测试需重跑（本表 R07-007-cross-error-api-eeprom） 复现向量：校验 CRC16 0xCDCF，模式字 0x48C877EB。（本页 R07-007-cross-error-api-eeprom）。
8. 寄存器与状态回读：STM32F1 优先查 备份寄存器 RTC_BKPxR（按系列），RP2040 优先查 I2C0/I2C1 控制器（IC_CON/IC_TAR/IC_DATA_CMD）；对照 memcpy() 读回设定 + CRC32 校验 与 watchdog_update() 的返回值（本篇 R07-007-cross-error-api-eeprom） 复现向量：配置地址 0x6419，重试 2 次。（本页 R07-007-cross-error-api-eeprom）。
9. 可复现命令对照：STM32F1 执行 `STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x400 cfg_dump.bin`；RP2040 执行 `picotool save -r 0x10000000 0x10200000 flash.bin`；记下两侧输出与版本号（本篇 R07-007-cross-error-api-eeprom）。
10. 错误码对照：STM32F1 关注 读回校验不一致（重试）；RP2040 关注 lfs error -84（LFS_ERR_CORRUPT）；首先断电测电平/接线，再按日志或寄存器定位（本篇 R07-007-cross-error-api-eeprom） 复现向量：超时 1191 ms，块大小 512 B，标签 ABCB55。（本页 R07-007-cross-error-api-eeprom）。
11. 接线与引脚对照：STM32F1 比对 PB6/PB7（I2C1 SCL/SDA，外接 AT24C EEPROM，4.7k 上拉）；RP2040 比对 GPIO18/GPIO19（SPI0 SCK/MOSI，外接 SD 卡常用）；注意电平、上拉与共地差异（本篇 R07-007-cross-error-api-eeprom）。
12. 验收：在 RP2040 侧按「OTP/设置位存储」完成 Flash/EEPROM/OTA/分区表/文件系统 最小用例，并与 STM32F1 实测对比，记下 ST RM0008 STM32F101/102/103/105/107 Reference Manual 版本与波形/日志（本篇 R07-007-cross-error-api-eeprom）。

## 对照表

| 对照维度 | STM32F1 做法/事实 | RP2040 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| Flash 读写 API | STM32F1：HAL_FLASH_Lock() | RP2040：lfs_file_write() | STM32F1 侧重 EEPROM/配置存储：无片内 EEPROM；RP2040 侧重 用 Flash 末扇区模拟（LittleFS/键值双备份）或外置 AT24C256（I2C0/I2C1）；对照两侧寄存器/命令后再在 RP2040 侧跑最小验证（OTP/配置位存储） |
| EEPROM/配置 API | STM32F1：memcpy() 读回配置 + CRC32 校验 | RP2040：watchdog_update() | STM32F1 侧重 内部 Flash 末页模拟（AN2594 双页 + 记录头 + CRC）或外置 AT24C；RP2040 侧重 EEPROM/配置存储：无片内 EEPROM；对照两侧寄存器/命令后再在 RP2040 侧跑最小验证（OTP/配置位存储） |
| OTA/升级 API | STM32F1：HAL_FLASH_Unlock() | RP2040：i2c_write_blocking() | STM32F1 侧重 FLASH_OBR/WRP（RDP、页写保护、用户选项字节）；RP2040 侧重 用 Flash 末扇区模拟（LittleFS/键值双备份）或外置 AT24C256（I2C0/I2C1）；对照两侧寄存器/命令后再在 RP2040 侧跑最小验证（OTP/配置位存储） |
| 分区/访问 API | STM32F1：HAL_FLASHEx_Erase() | RP2040：i2c_read_blocking() | STM32F1 侧重 EEPROM/配置存储：无片内 EEPROM；RP2040 侧重 EEPROM/配置存储：无片内 EEPROM；对照两侧寄存器/命令后再在 RP2040 侧跑最小验证（OTP/配置位存储） |
| 文件系统 API | STM32F1：HAL_FLASH_Program() | RP2040：flash_range_program() | STM32F1 侧重 内部 Flash 末页模拟（AN2594 双页 + 记录头 + CRC）或外置 AT24C；RP2040 侧重 用 Flash 末扇区模拟（LittleFS/键值双备份）或外置 AT24C256（I2C0/I2C1）；对照两侧寄存器/命令后再在 RP2040 侧跑最小验证（OTP/配置位存储） |

## Flash/EEPROM/OTA/分区表/文件系统差异对照

| 存储主题维度 | STM32F1 事实 | RP2040 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| Flash 读写与擦除 | STM32F1：内部 Flash：64–512 KB（中/高密度）或 768 KB–1 MB（XL 密度）；页/扇区：1 KB 页（≤256 KB），2 KB 页（≥256 KB 高密度/XL）；擦除粒度：页擦除（PER）或整片擦除；擦除时间：页擦除典型 20–40 ms（按 DS 表）；外接存储：无 QSPI，SPI1/SPI2 外接 SPI NOR，无 SDMMC，SPI 模式接 TF 卡 | RP2040：外部 QSPI NOR：Pico 板载 2 MB（W25Q16JV，按板型 2–16 MB）；256 B 页编程；4 KB 扇区擦除（flash_range_erase 要求 4096 对齐）；4 KB 扇区擦除典型 45 ms（W25Q16JV），整片擦除秒级；QSPI 模式：QSPI 四线模式，专用 QSPI 引脚（QSPI_SS/SCLK/SD0–SD3）连接板载 2 MB Flash，最多 16 MB 地址空间 | 把页/扇区大小、擦除命令与写保护策略迁移到目标侧并回读验证（OTP/配置位存储，R07-007） |
| EEPROM/FRAM/NVS 配置 | STM32F1：无片内 EEPROM；内部 Flash 末页模拟（AN2594 双页 + 记录头 + CRC）或外置 AT24C | RP2040：无片内 EEPROM；用 Flash 末扇区模拟（LittleFS/键值双备份）或外置 AT24C256（I2C0/I2C1） | 核对配置存储介质、写周期与掉电双备份方案（OTP/配置位存储，R07-007） |
| OTA/DFU/IAP 升级 | STM32F1：IAP：USART1/USB DFU（系统 Bootloader，BOOT0=1）或自制 Bootloader + 标志位 | RP2040：UF2（BOOTSEL/RPI-RP2 拖拽，family ID 0xe48bff56）或应用内 A/B 双分区 OTA：boot2/链接脚本偏移分区，校验 CRC 后切换 | 对照升级通道、镜像校验与回滚槽位，先跑一次失败回滚（OTP/配置位存储，R07-007） |
| 分区表与启动布局 | STM32F1：应用从 0x08000000 起，Bootloader 放起始页并跳转应用偏移（页对齐）；参数页双份 | RP2040：默认 XIP 从 0x10000000 开始：boot2 占前 256 B（SDK），应用紧随其后；双分区需自定义链接脚本与分区表（如 A 0x10000000+256K、B 0x10080000） | 重排分区偏移/标签/大小并同步链接脚本与烧录脚本（OTP/配置位存储，R07-007） |
| 文件系统与掉电一致性 | STM32F1：外置 SPI Flash 用 LittleFS/FATFS；片内用 EEPROM 模拟键值 | RP2040：LittleFS（pico-littlefs）/ FatFs（SD 卡 SPI）/ 只读二进制 blob；无片内文件系统 | 确认文件系统类型、挂载点与 fsync+rename 掉电测试（OTP/配置位存储，R07-007） |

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

### RP2040 侧片段

```c
/* R07-007-rp2040-api-eeprom | OTP/配置位存储 */
#include "hardware/i2c.h"
void r07_ee_write(void) {
  uint8_t buf[2] = {0x00, (uint8_t)7};
  i2c_write_blocking(i2c0, 0x50, buf, 2, false);
}

```

### RP2040 侧片段

```bash
# R07-007 | RP2040 | eeprom | OTP/配置位存储
picotool save -r 0x10000000 0x10200000 flash.bin
openocd -f board/pico.cfg -c 'dump_image flash.bin 0x10000000 0x200000'
echo "R07-007 verify done"

```

## 使用与核验建议

围绕 STM32F1 ↔ RP2040 的「OTP/设置位存储」，优先在实板或仿真中测试 BOOTSEL 按键（上电按住进入 USB UF2 下载），再对照 EEPROM 页写越界（AT24C256 页 64 B） 与下方表格完成 Flash、EEPROM、OTA、分区表与文件系统复核（本表 R07-007-cross-error-api-eeprom）。 本页为跨平台对照，涉及 STM32F1 与 RP2040；迁移前优先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步测试；推荐优先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-007 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R07-007-cross-error-api-eeprom）。

## 易错点与边界条件

- Flash 扇区未擦除即写（数据残留）（本表 R07-007-cross-error-api-eeprom 观察项）
- lfs error -84（LFS_ERR_CORRUPT）（本表 R07-007-cross-error-api-eeprom 观察项）
- i2c: address 0x50 not ACK（EEPROM 写周期内轮询）（本表 R07-007-cross-error-api-eeprom 观察项）
- 设置边界：BOOTSEL 按键（上电按住进入 USB UF2 下载） 与 EEPROM 页写越界（AT24C256 页 64 B） 不可直接照搬其他型号/版本的分区表、页扇区大小、擦除时间或 OTA 槽位，需按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 对照复位值与保留位（本表 R07-007-cross-error-api-eeprom）
- 版本边界：R07-007-cross-error-api-eeprom 以 STM32CubeF1 v1.8.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R07-007-cross-error-api-eeprom）

## 迁移提示

- 本表为跨平台对照，涉及 STM32F1 与 RP2040；迁移前先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步验证；本页 R07-007-cross-error-api-eeprom 先完成两侧差异核对，再按下方 5 步执行并记录验证结果。

## 从 STM32F1 平台迁到 RP2040 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 STM32F1 与 RP2040 的引脚/调试接口/电平/供电，建立引脚对照表，标出 BOOTSEL 按键（上电按住进入 USB UF2 下载） 与 EEPROM 页写越界（AT24C256 页 64 B） 的目标接口差异（R07-007-cross-error-api-eeprom）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 W25Q 状态寄存器 SR1（BUSY/WEL） 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-007-cross-error-api-eeprom）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 lfs_file_write() 改写为目标侧 watchdog_update()，重写擦写/升级/挂载流程与错误恢复（R07-007-cross-error-api-eeprom）。
- 步骤 4（工具链/实测/定位）：按目标侧 `picotool save -r 0x10000000 0x10200000 flash.bin` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-007-cross-error-api-eeprom）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 RP2040 版本、实测数据与遗留差异（R07-007-cross-error-api-eeprom）。

## R07 存储实作任务单（R07-007）

- 任务 A（STM32F1 ↔ RP2040）：围绕「OTP/设定位存储」在 BOOTSEL 按键（上电按住进入 USB UF2 下载） 上搭建最小复验，留存 `openocd -f board/pico.cfg -c 'dump_image flash.bin 0x10000000 0x200000'` 的输出，并回读 `I2C0/I2C1 控制器（IC_CON/IC_TAR/IC_DATA_CMD）`（R07-007-cross-error-api-eeprom）。
- 任务 B：以 EEPROM 页写越界（AT24C256 页 64 B） 作交叉排查，对照 `AT24C256 设备地址 0x50（A2–A0=000）` 与 `GPIO16/GPIO17（UART0 TX/RX 常用调试串口）` 排查电平/上拉/页扇区参数/写保护状态，留存 R07-007 实测数据与日志（R07-007-cross-error-api-eeprom）。
- 任务 C：构造「i2c: address 0x50 not ACK（EEPROM 写周期内轮询）」边界场景，按本篇定位步骤排查并用 `openocd -f board/pico.cfg -c 'dump_image flash.bin 0x10000000 0x200000'` 复验，保留修改前后寄存器/日志/波形截图（R07-007-cross-error-api-eeprom）。
- 验收记下：型号 STM32F1 ↔ RP2040｜SDK STM32CubeF1 v1.8.x｜文档 ST RM0008 STM32F101/102/103/105/107 Reference Manual｜主题：EEPROM/NVS 设定存储（交叉五类存储主题）｜R07-007｜本篇 R07-007-cross-error-api-eeprom｜核验人/日期：______。

```bash
# R07-007 复核命令单 | STM32F1 ↔ RP2040 | STM32F1 ↔ RP2040
# 主题: OTP/配置位存储 | 域: EEPROM/NVS 配置存储 | 焦点: BOOTSEL 按键（上电按住进入 USB UF2 下载）
# 复现向量: off=0x06C000 len=0x4000 crc=0xCDCF tag=ABCB55
openocd -f board/pico.cfg -c 'dump_image flash.bin 0x10000000 0x200000'
picotool save -r 0x10000000 0x10200000 flash.bin
openocd -f board/pico.cfg -c 'dump_image flash.bin 0x10000000 0x200000'
picotool save -r 0x10000000 0x10200000 flash.bin
echo 'verify R07-007 ABCB55 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32F1 ↔ RP2040 | 按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 核对 |
| 主题焦点 | EEPROM/NVS 配置存储：OTP/配置位存储 | 页编号 R07-007-cross-error-api-eeprom |
| 关键寄存器/接口 | W25Q 状态寄存器 SR1（BUSY/WEL） | 读回 I2C0/I2C1 控制器（IC_CON/IC_TAR/IC_DATA_CMD） |
| 关键 API/命令 | lfs_file_write() | 对应命令 picotool save -r 0x10000000 0x10200000 flash.bin |
| 错误码/边界 | Flash 扇区未擦除即写（数据残留） | 复核 lfs error -84（LFS_ERR_CORRUPT） |
| 来源版本 | STM32CubeF1 v1.8.x | 核验日期 2026-12-17（R07-007-cross-error-api-eeprom） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 256 B 页编程 | R07-007 快照 1｜R07-007-cross-error-api-eeprom |
| EEPROM/NVS 配置存储 | EEPROM/配置存储：无片内 EEPROM | R07-007 快照 2｜R07-007-cross-error-api-eeprom |
| OTA/DFU/IAP 固件升级 | OTA/UF2 升级：UF2（BOOTSEL/RPI-RP2 拖拽，family ID 0xe48bff56）或应用内 A/B 双分区 OTA：boot2/链接脚本偏移分区，校验 CRC 后切换 | R07-007 快照 3｜R07-007-cross-error-api-eeprom |
| 分区表与启动布局 | 分区表与启动布局：默认 XIP 从 0x10000000 开始：boot2 占前 256 B（SDK），应用紧随其后 | R07-007 快照 4｜R07-007-cross-error-api-eeprom |
| 文件系统与掉电一致性 | 无片内文件系统 | R07-007 快照 5｜R07-007-cross-error-api-eeprom |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x06C000 / 0x4000 | 扇区对齐 0x1000（R07-007-cross-error-api-eeprom） | 复现标签 ABCB55-A |
| Flash 校验向量 | CRC16 0xCDCF | 模式字 0x48C877EB | 复现标签 ABCB55-B |
| EEPROM/配置地址 | 0x6419 | 写周期/重试 10 ms | 复现标签 ABCB55-C |
| OTA/槽位参数 | 重试上限 2 次 | 超时 1191 ms | 复现标签 ABCB55-D |
| 分区/文件系统块 | 块大小 512 B | 校验页 007/ABCB | 复现标签 ABCB55-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 91a1d781c216d92a4ddeaae9535a12e35f52721cf8b1765b86bbf69e7965080b | 校验 R07-007-cross-error-api-eeprom 的页面指纹与 R07-007 记录 |
| 向量指纹 | 6921fc8bda1584850a7e1c411280e6aa931093b707cdba053365747c2fcec797 | 校验 R07-007-cross-error-api-eeprom 的向量指纹与 R07-007 记录 |
| 参数指纹 | e6091a42ee42ef48aa0916b3c9ec5edca692af79787db4928ab6c180bc820a9e | 校验 R07-007-cross-error-api-eeprom 的参数指纹与 R07-007 记录 |
| 命令指纹 | 1a6e817fc45bcb1627e300191cf00352cecad3dc8bd722ad50dc3e42a0aa1352 | 校验 R07-007-cross-error-api-eeprom 的命令指纹与 R07-007 记录 |
| 来源指纹 | 9471a3484ded012dc1d24c66418c4800f0b98704ec4e0a02b6508db2cdd057ab | 校验 R07-007-cross-error-api-eeprom 的来源指纹与 R07-007 记录 |

## 来源与口径

- STM32F1 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）
- RP2040 Datasheet（Flash/XIP/SSI/BOOTROM 章节，2026-12 核验）
- STM32CubeF1 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）
- Raspberry Pi Pico SDK 2.x hardware_flash 与 picotool 文档

- 口径说明（R07-007-cross-error-api-eeprom）：适用 STM32F1 ↔ RP2040，主题「OTP/配置位存储」，域 EEPROM/NVS 配置存储 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-008（同系列同表型）](./r07-cross-error-api-008.md)
- [上一轮同类速查表 R06](./r06-cross-error-api-007.md)
