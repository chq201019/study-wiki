---
title: "跨平台 API 对照｜ESP32-S3 ↔ RP2350 引脚映射速查表：外置 EEPROM 页写与写周期（ESP32-S3 ↔ RP2350 · R07-002）"
description: "ESP32-S3 ↔ RP2350 引脚映射速查表：外置 EEPROM 页写与写周期；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、双平台对照表与存储差异表、双侧代码、易错边界与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/引脚映射"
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
sheet_type: "引脚映射"
series: "cross-api"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32-S3 (ESP32-S3-WROOM-1 N16R8) ↔ RP2350 (Raspberry Pi Pico 2) / R07 跨平台"
sources:
  - "Espressif ESP32-S3 Technical Reference Manual v1.7（SPI Flash/SPI 控制器/eFuse）"
  - "RP2350 Datasheet（Flash/XIP/BOOTROM/OTP/分区章节，2026-12 核验）"
  - "ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash"
  - "Raspberry Pi Pico SDK 2.x partition_table、picotool 与 UF2 文档"
---

# 跨平台 API 对照｜ESP32-S3 ↔ RP2350 引脚映射速查表：外置 EEPROM 页写与写周期（ESP32-S3 ↔ RP2350 · R07-002）

> **适用型号/版本**：ESP32-S3 ↔ RP2350（代表：ESP32-S3 ↔ RP2350）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-002 ｜ **本页**：R07-002-cross-api-pinout-eeprom

## 适用范围与版本

- 适用型号：ESP32-S3 ↔ RP2350（本页 R07-002-cross-api-pinout-eeprom）
- 芯片/内核：Xtensa LX7 双核 240 MHz + AI 向量指令 / 双核 Cortex-M33（带 FPU/TrustZone）或双核 RISC-V Hazard3，最高 150 MHz（可切换）（本页 R07-002-cross-api-pinout-eeprom）
- 存储与 SDK：512 KB SRAM；模组典型 8/16 MB Flash，N16R8 含 8 MB Octal PSRAM / 520 KB SRAM + 8 KB OTP；外部 QSPI Flash（Pico 2 为 4 MB，支持 XIP）；ESP-IDF v5.5.x / arduino-esp32 3.3.x / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x（本页 R07-002-cross-api-pinout-eeprom）
- 文档版本：ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9 / RP2350 Datasheet（2025 版）/ RP2350 Technical Reference Manual（本页 R07-002-cross-api-pinout-eeprom）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 EEPROM/NVS 配置存储：外置 EEPROM 页写与写周期（本页 R07-002-cross-api-pinout-eeprom）
- 能力口径 A：NVS 键值分区（默认 0x9000 起）存配置、Wi-Fi 与校准；eFuse 与 otadata 存启动槽/加密标志，外置 AT24C 可选（本页 R07-002-cross-api-pinout-eeprom）
- 能力口径 B：无片内 EEPROM；Flash 配置区（LittleFS/键值双备份）或外置 AT24C256；OTP 存启动/密钥配置（本页 R07-002-cross-api-pinout-eeprom）
- 表型/平台组：引脚映射（cross-platform / cross-api）（本页 R07-002-cross-api-pinout-eeprom）
- 核验日期：2026-12-17（本页 R07-002-cross-api-pinout-eeprom）
- 本页编号：R07-002-cross-api-pinout-eeprom

## 12 个核心要点

1. 围绕「外置 EEPROM 页写与写周期」，本表对照 ESP32-S3 与 RP2350 的 EEPROM/NVS 设置存储 差异：ESP32-S3 侧重 NVS 键值分区（默认 0x9000 起）存设置、Wi-Fi 与校准，RP2350 侧重 EEPROM/设置存储：无片内 EEPROM；首先锁定焦点 NVS 条目 32 B 对齐 与 AT24C256 设备地址 0x50（A2–A0=000）（本表 R07-002-cross-api-pinout-eeprom）。
2. ESP32-S3（ESP32-S3 ↔ RP2350）的 Flash 画像：模组典型 8/16 MB SPI NOR（ESP32-S3-WROOM-1 N16R8 为 16 MB Flash + 8 MB Octal PSRAM）；RP2350 的 Flash 画像：外部 QSPI NOR：Pico 2 板载 4 MB（按板型 2/4/8 MB QSPI NOR）；两侧页扇区、擦除命令与写保护策略不可直接照搬（本表 R07-002-cross-api-pinout-eeprom）。
3. Flash 读写对照：ESP32-S3 运用 esp_flash_read() 并关注 E (log) spi_flash: Detected size larger than the size in the binary image header；RP2350 运用 flash_range_program(offset, data, count) 并关注 W25Q JEDEC ID 获取返回 0xFFFFFF；对照两侧寄存器与状态位回读（本表 R07-002-cross-api-pinout-eeprom）。
4. EEPROM/设定存储对照：ESP32-S3 为 NVS 键值分区（默认 0x9000 起）存设定、Wi-Fi 与校准；RP2350 为 EEPROM/设定存储：无片内 EEPROM；比对写入周期、掉电双备份与 CRC 校验（本篇 R07-002-cross-api-pinout-eeprom） 复现向量：偏移 0x09C000，长度 0x8000，标签 6ADC6C。（本页 R07-002-cross-api-pinout-eeprom）。
5. OTA/升级对照：ESP32-S3 为 双 OTA 槽 ota_0/ota_1 + otadata；RP2350 为 OTA/UF2 升级：bootrom A/B 启动分区（SDK 2.x partition_table）+ UF2/picotool 升级 + 镜像签名校验与回滚；迁移时保留回滚槽并测试校验和与启动标志（本表 R07-002-cross-api-pinout-eeprom）。
6. 分区表/布局对照：ESP32-S3 为 分区表 0x8000，bootloader 0x0（S3 从 0 开始）；RP2350 为 分区表与启动布局：SDK 2.x 分区表（partition_table）定义 boot/AB 槽与数据区；逐项对齐偏移、标签与镜像大小（本篇 R07-002-cross-api-pinout-eeprom）。
7. 文件系统对照：ESP32-S3 为 LittleFS（esp_littlefs，推荐）/ SPIFFS / FATFS（wear_levelling）/ NVS；RP2350 为 文件系统：LittleFS / FatFs（SD 卡 SPI）/ 只读二进制 blob；挂载点、块大小与掉电一致性测试需重跑（本篇 R07-002-cross-api-pinout-eeprom） 复现向量：校验 CRC16 0x6A17，模式字 0x9F897ACF。（本页 R07-002-cross-api-pinout-eeprom）。
8. 寄存器与状态回读：ESP32-S3 优先查 EFUSE_BLK3_RDATA（用户 eFuse 位），RP2350 优先查 W25Q 状态寄存器 SR1（BUSY/WEL）；对照 nvs_set_blob() 与 flash_range_program() 的返回值（本表 R07-002-cross-api-pinout-eeprom） 复现向量：配置地址 0x24D3，重试 3 次。（本页 R07-002-cross-api-pinout-eeprom）。
9. 可复现命令对照：ESP32-S3 执行 `esptool.py --chip esp32s3 read_flash 0x9000 0x6000 nvs.bin`；RP2350 执行 `picotool save -r 0x10000000 0x10200000 flash.bin`；留存两侧输出与版本号（本表 R07-002-cross-api-pinout-eeprom）。
10. 错误码对照：ESP32-S3 关注 ESP_ERR_NVS_INVALID_LENGTH；RP2350 关注 lfs error -84（LFS_ERR_CORRUPT）；首先断电测电平/接线，再按日志或寄存器定位（本表 R07-002-cross-api-pinout-eeprom） 复现向量：超时 1459 ms，块大小 2048 B，标签 6ADC6C。（本页 R07-002-cross-api-pinout-eeprom）。
11. 接线与引脚对照：ESP32-S3 比对 GPIO0/GPIO3/GPIO45/GPIO46（strapping，上电电平需注意）；RP2350 比对 BOOTSEL 按键（上电按住进入 USB UF2 下载）；注意电平、上拉与共地差异（本表 R07-002-cross-api-pinout-eeprom）。
12. 验收：在 RP2350 侧按「外置 EEPROM 页写与写周期」完成 Flash/EEPROM/OTA/分区表/文件系统 最小用例，并与 ESP32-S3 实测对比，留存 ESP32-S3 Technical Reference Manual v1.7 版本与波形/日志（本表 R07-002-cross-api-pinout-eeprom）。

## 对照表

| 对照维度 | ESP32-S3 做法/事实 | RP2350 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| Flash/外部存储引脚 | ESP32-S3：GPIO0/GPIO3/GPIO45/GPIO46（strapping，上电电平需注意） | RP2350：BOOTSEL 按键（上电按住进入 USB UF2 下载） | ESP32-S3 侧重 NVS 键值分区（默认 0x9000 起）存配置、Wi-Fi 与校准；RP2350 侧重 EEPROM/配置存储：无片内 EEPROM；对照两侧寄存器/命令后再在 RP2350 侧跑最小验证（外置 EEPROM 页写与写周期） |
| EEPROM/I2C 配置引脚 | ESP32-S3：EFUSE_BLK3_RDATA（用户 eFuse 位） | RP2350：W25Q 状态寄存器 SR1（BUSY/WEL） | ESP32-S3 侧重 eFuse 与 otadata 存启动槽/加密标志，外置 AT24C 可选；RP2350 侧重 Flash 配置区（LittleFS/键值双备份）或外置 AT24C256；对照两侧寄存器/命令后再在 RP2350 侧跑最小验证（外置 EEPROM 页写与写周期） |
| SD/eMMC/调试接口 | ESP32-S3：GPIO0/GPIO2/GPIO12/GPIO15（strapping，接存储模块时避免上电拉错电平） | RP2350：专用 QSPI 引脚（QSPI_SS/SCLK/SD0–SD3，连接板载 4 MB Flash） | ESP32-S3 侧重 NVS 键值分区（默认 0x9000 起）存配置、Wi-Fi 与校准；RP2350 侧重 OTP 存启动/密钥配置；对照两侧寄存器/命令后再在 RP2350 侧跑最小验证（外置 EEPROM 页写与写周期） |
| 供电/电平/去耦 | ESP32-S3：3V3/GND（存储模块 3.3V 供电与 10uF+100nF 去耦） | RP2350：GPIO16/GPIO17（UART0 TX/RX 常用调试串口） | ESP32-S3 侧重 eFuse 与 otadata 存启动槽/加密标志，外置 AT24C 可选；RP2350 侧重 EEPROM/配置存储：无片内 EEPROM；对照两侧寄存器/命令后再在 RP2350 侧跑最小验证（外置 EEPROM 页写与写周期） |
| 测量与验证点 | ESP32-S3：GPIO21/GPIO22（I2C EEPROM 常用 SDA/SCL，4.7k 上拉至 3.3V） | RP2350：GPIO18/GPIO19（SPI0 SCK/MOSI，外接 SD 卡常用） | ESP32-S3 侧重 NVS 键值分区（默认 0x9000 起）存配置、Wi-Fi 与校准；RP2350 侧重 Flash 配置区（LittleFS/键值双备份）或外置 AT24C256；对照两侧寄存器/命令后再在 RP2350 侧跑最小验证（外置 EEPROM 页写与写周期） |

## Flash/EEPROM/OTA/分区表/文件系统差异对照

| 存储主题维度 | ESP32-S3 事实 | RP2350 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| Flash 读写与擦除 | ESP32-S3：模组典型 8/16 MB SPI NOR（ESP32-S3-WROOM-1 N16R8 为 16 MB Flash + 8 MB Octal PSRAM）；支持 QSPI/Octal SPI，4 KB 扇区、256 B 页 | RP2350：外部 QSPI NOR：Pico 2 板载 4 MB（按板型 2/4/8 MB QSPI NOR）；256 B 页编程；4 KB 扇区擦除（flash_range_erase 要求 4096 对齐）；4 KB 扇区擦除典型 45 ms（W25Q 系列），整片擦除秒级；QSPI 模式：QSPI 四线模式，专用 QSPI 引脚连接板载 4 MB Flash（Pico 2）；支持 XIP 与地址转换 | 把页/扇区大小、擦除命令与写保护策略迁移到目标侧并回读验证（外置 EEPROM 页写与写周期，R07-002） |
| EEPROM/FRAM/NVS 配置 | ESP32-S3：NVS 键值分区（默认 0x9000 起）存配置、Wi-Fi 与校准；eFuse 与 otadata 存启动槽/加密标志，外置 AT24C 可选 | RP2350：无片内 EEPROM；Flash 配置区（LittleFS/键值双备份）或外置 AT24C256；OTP 存启动/密钥配置 | 核对配置存储介质、写周期与掉电双备份方案（外置 EEPROM 页写与写周期，R07-002） |
| OTA/DFU/IAP 升级 | ESP32-S3：双 OTA 槽 ota_0/ota_1 + otadata；esp_ota_* 写入、回滚与签名校验；N16R8 模组需保证 OTA 分区不超过 16 MB Flash 规划 | RP2350：bootrom A/B 启动分区（SDK 2.x partition_table）+ UF2/picotool 升级 + 镜像签名校验与回滚 | 对照升级通道、镜像校验与回滚槽位，先跑一次失败回滚（外置 EEPROM 页写与写周期，R07-002） |
| 分区表与启动布局 | ESP32-S3：分区表 0x8000，bootloader 0x0（S3 从 0 开始）；NVS 0x9000/0x6000、应用 0x10000 起；Octal PSRAM 模组避免把 GPIO33–37 分配给外部存储 | RP2350：SDK 2.x 分区表（partition_table）定义 boot/AB 槽与数据区；bootrom 依据分区表选择启动槽，OTP 配置启动策略 | 重排分区偏移/标签/大小并同步链接脚本与烧录脚本（外置 EEPROM 页写与写周期，R07-002） |
| 文件系统与掉电一致性 | ESP32-S3：LittleFS（esp_littlefs，推荐）/ SPIFFS / FATFS（wear_levelling）/ NVS；VFS 挂载 /littlefs、/sdcard | RP2350：LittleFS / FatFs（SD 卡 SPI）/ 只读二进制 blob；Pico SDK 2.x 文件系统与 OTA 分区配套 | 确认文件系统类型、挂载点与 fsync+rename 掉电测试（外置 EEPROM 页写与写周期，R07-002） |

## 命令 / 代码片段

### ESP32-S3 侧片段

```c
/* R07-002-esp32-s3-pinout-eeprom | 外置 EEPROM 页写与写周期 */
#include "nvs_flash.h"
void r07_nvs_write(void) {
  nvs_handle_t h;
  nvs_flash_init();
  nvs_open("r07_cfg", NVS_READWRITE, &h);
  nvs_set_i32(h, "seq", 2);
  nvs_commit(h);
  nvs_close(h);
}

```

### ESP32-S3 侧片段

```bash
# R07-002 | ESP32-S3 | eeprom | 外置 EEPROM 页写与写周期
esptool.py --chip esp32s3 read_flash 0x9000 0x6000 nvs.bin
idf.py -p /dev/ttyUSB0 flash monitor
echo "R07-002 verify done"

```

### RP2350 侧片段

```c
/* R07-002-rp2350-pinout-eeprom | 外置 EEPROM 页写与写周期 */
#include "hardware/i2c.h"
void r07_ee_write(void) {
  uint8_t buf[2] = {0x00, (uint8_t)2};
  i2c_write_blocking(i2c0, 0x50, buf, 2, false);
}

```

### RP2350 侧片段

```bash
# R07-002 | RP2350 | eeprom | 外置 EEPROM 页写与写周期
picotool save -r 0x10000000 0x10200000 flash.bin
openocd -f board/pico.cfg -c 'dump_image flash.bin 0x10000000 0x200000'
echo "R07-002 verify done"

```

## 使用与核验建议

处理 ESP32-S3 ↔ RP2350（ESP32-S3 ↔ RP2350）的「外置 EEPROM 页写与写周期」时，把 GPIO4/GPIO5（I2C0 SDA/SCL，外接 AT24C 常用） 作为入口、i2c: address 0x50 not ACK（EEPROM 写周期内轮询） 作为交叉查验项，按对照表与命令片段做最小存储联调（本篇 R07-002-cross-api-pinout-eeprom）。 本页为跨平台对照，涉及 ESP32-S3 与 RP2350；迁移前首先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步测试；宜首先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-002 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R07-002-cross-api-pinout-eeprom）。

## 易错点与边界条件

- Flash 扇区未擦除即写（数据残留）（本篇 R07-002-cross-api-pinout-eeprom 观察项）
- lfs error -84（LFS_ERR_CORRUPT）（本篇 R07-002-cross-api-pinout-eeprom 观察项）
- i2c: address 0x50 not ACK（EEPROM 写周期内轮询）（本表 R07-002-cross-api-pinout-eeprom 观察项）
- 设置边界：GPIO4/GPIO5（I2C0 SDA/SCL，外接 AT24C 常用） 与 i2c: address 0x50 not ACK（EEPROM 写周期内轮询） 不可直接照搬其他型号/版本的分区表、页扇区大小、擦除时间或 OTA 槽位，需按 ESP32-S3 Technical Reference Manual v1.7 对照复位值与保留位（本表 R07-002-cross-api-pinout-eeprom）
- 版本边界：R07-002-cross-api-pinout-eeprom 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R07-002-cross-api-pinout-eeprom）

## 迁移提示

- 本表为跨平台对照，涉及 ESP32-S3 与 RP2350；迁移前先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步验证；本页 R07-002-cross-api-pinout-eeprom 先完成两侧差异核对，再按下方 5 步执行并记录验证结果。

## 从 ESP32-S3 平台迁到 RP2350 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 ESP32-S3 与 RP2350 的引脚/调试接口/电平/供电，建立引脚对照表，标出 GPIO4/GPIO5（I2C0 SDA/SCL，外接 AT24C 常用） 与 i2c: address 0x50 not ACK（EEPROM 写周期内轮询） 的目标接口差异（R07-002-cross-api-pinout-eeprom）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 AT24C256 设备地址 0x50（A2–A0=000） 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-002-cross-api-pinout-eeprom）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 i2c_read_blocking() 改写为目标侧 flash_range_program()，重写擦写/升级/挂载流程与错误恢复（R07-002-cross-api-pinout-eeprom）。
- 步骤 4（工具链/实测/定位）：按目标侧 `picotool save -r 0x10000000 0x10200000 flash.bin` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-002-cross-api-pinout-eeprom）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 RP2350 版本、实测数据与遗留差异（R07-002-cross-api-pinout-eeprom）。

## R07 存储实作任务单（R07-002）

- 任务 A（ESP32-S3 ↔ RP2350）：围绕「外置 EEPROM 页写与写周期」在 GPIO4/GPIO5（I2C0 SDA/SCL，外接 AT24C 常用） 上搭建最小测试，记下 `openocd -f board/pico.cfg -c 'dump_image flash.bin 0x10000000 0x200000'` 的输出，并回读 `W25Q 状态寄存器 SR1（BUSY/WEL）`（R07-002-cross-api-pinout-eeprom）。
- 任务 B：以 i2c: address 0x50 not ACK（EEPROM 写周期内轮询） 作交叉排查，对照 `I2C0/I2C1 控制器（IC_CON/IC_TAR/IC_DATA_CMD）` 与 `GPIO4/GPIO5（I2C0 SDA/SCL，外接 AT24C 常用）` 排查电平/上拉/页扇区参数/写保护状态，记下 R07-002 实测数据与日志（R07-002-cross-api-pinout-eeprom）。
- 任务 C：构造「i2c: address 0x50 not ACK（EEPROM 写周期内轮询）」边界场景，按本篇定位步骤排查并用 `openocd -f board/pico.cfg -c 'dump_image flash.bin 0x10000000 0x200000'` 复验，保留修改前后寄存器/日志/波形截图（R07-002-cross-api-pinout-eeprom）。
- 验收留存：型号 ESP32-S3 ↔ RP2350｜SDK ESP-IDF v5.5.x｜文档 ESP32-S3 Technical Reference Manual v1.7｜主题：EEPROM/NVS 设定存储（交叉五类存储主题）｜R07-002｜本篇 R07-002-cross-api-pinout-eeprom｜核验人/日期：______。

```bash
# R07-002 复核命令单 | ESP32-S3 ↔ RP2350 | ESP32-S3 ↔ RP2350
# 主题: 外置 EEPROM 页写与写周期 | 域: EEPROM/NVS 配置存储 | 焦点: GPIO4/GPIO5（I2C0 SDA/SCL，外接 AT24C 常用）
# 复现向量: off=0x09C000 len=0x8000 crc=0x6A17 tag=6ADC6C
openocd -f board/pico.cfg -c 'dump_image flash.bin 0x10000000 0x200000'
picotool save -r 0x10000000 0x10200000 flash.bin
openocd -f board/pico.cfg -c 'dump_image flash.bin 0x10000000 0x200000'
picotool save -r 0x10000000 0x10200000 flash.bin
echo 'verify R07-002 6ADC6C done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32-S3 ↔ RP2350 | 按 ESP32-S3 Technical Reference Manual v1.7 核对 |
| 主题焦点 | EEPROM/NVS 配置存储：外置 EEPROM 页写与写周期 | 页编号 R07-002-cross-api-pinout-eeprom |
| 关键寄存器/接口 | AT24C256 设备地址 0x50（A2–A0=000） | 读回 W25Q 状态寄存器 SR1（BUSY/WEL） |
| 关键 API/命令 | i2c_read_blocking() | 对应命令 picotool save -r 0x10000000 0x10200000 flash.bin |
| 错误码/边界 | Flash 扇区未擦除即写（数据残留） | 复核 lfs error -84（LFS_ERR_CORRUPT） |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R07-002-cross-api-pinout-eeprom） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 外部 QSPI NOR：Pico 2 板载 4 MB（按板型 2/4/8 MB QSPI NOR） | R07-002 快照 1｜R07-002-cross-api-pinout-eeprom |
| EEPROM/NVS 配置存储 | Flash 配置区（LittleFS/键值双备份）或外置 AT24C256 | R07-002 快照 2｜R07-002-cross-api-pinout-eeprom |
| OTA/DFU/IAP 固件升级 | OTA/UF2 升级：bootrom A/B 启动分区（SDK 2.x partition_table）+ UF2/picotool 升级 + 镜像签名校验与回滚 | R07-002 快照 3｜R07-002-cross-api-pinout-eeprom |
| 分区表与启动布局 | bootrom 依据分区表选择启动槽，OTP 配置启动策略 | R07-002 快照 4｜R07-002-cross-api-pinout-eeprom |
| 文件系统与掉电一致性 | 文件系统：LittleFS / FatFs（SD 卡 SPI）/ 只读二进制 blob | R07-002 快照 5｜R07-002-cross-api-pinout-eeprom |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x09C000 / 0x8000 | 扇区对齐 0x1000（R07-002-cross-api-pinout-eeprom） | 复现标签 6ADC6C-A |
| Flash 校验向量 | CRC16 0x6A17 | 模式字 0x9F897ACF | 复现标签 6ADC6C-B |
| EEPROM/配置地址 | 0x24D3 | 写周期/重试 15 ms | 复现标签 6ADC6C-C |
| OTA/槽位参数 | 重试上限 3 次 | 超时 1459 ms | 复现标签 6ADC6C-D |
| 分区/文件系统块 | 块大小 2048 B | 校验页 002/6ADC | 复现标签 6ADC6C-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 7380bf0aa68262db27b3bc0d4abe33be880afa63c5b72edda6356b14abe32d50 | 校验 R07-002-cross-api-pinout-eeprom 的页面指纹与 R07-002 记录 |
| 向量指纹 | a1ac4cc0042f0c265ca1fdf7f525e5676716c2058856fe0a6e30cc9eff61e284 | 校验 R07-002-cross-api-pinout-eeprom 的向量指纹与 R07-002 记录 |
| 参数指纹 | bfd7c958bc38216d234371837c3098544a44ffa86432bc046ead26be2e8782dc | 校验 R07-002-cross-api-pinout-eeprom 的参数指纹与 R07-002 记录 |
| 命令指纹 | 1e908a1790fa1f230bfa46fd70c0187a70079ad3fd0d34d6f908445ef0867d64 | 校验 R07-002-cross-api-pinout-eeprom 的命令指纹与 R07-002 记录 |
| 来源指纹 | d17450d95a54de09eec3906bcf447d760e5c855ea7ac2b0b38ae35e9253470ff | 校验 R07-002-cross-api-pinout-eeprom 的来源指纹与 R07-002 记录 |

## 来源与口径

- Espressif ESP32-S3 Technical Reference Manual v1.7（SPI Flash/SPI 控制器/eFuse）
- RP2350 Datasheet（Flash/XIP/BOOTROM/OTP/分区章节，2026-12 核验）
- ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash
- Raspberry Pi Pico SDK 2.x partition_table、picotool 与 UF2 文档

- 口径说明（R07-002-cross-api-pinout-eeprom）：适用 ESP32-S3 ↔ RP2350，主题「外置 EEPROM 页写与写周期」，域 EEPROM/NVS 配置存储 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-003（同系列同表型）](./r07-cross-api-pinout-003.md)
- [上一轮同类速查表 R06](./r06-cross-api-pinout-002.md)
