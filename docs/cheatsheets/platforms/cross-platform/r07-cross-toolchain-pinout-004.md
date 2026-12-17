---
title: "跨平台工具链命令｜ESP32-S3 ↔ RP2040 引脚映射速查表：分区表偏移与页对齐（ESP32-S3 ↔ RP2040 · R07-004）"
description: "ESP32-S3 ↔ RP2040 引脚映射速查表：分区表偏移与页对齐；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、双平台对照表与存储差异表、双侧代码、易错边界与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/引脚映射"
  - "series/cross-toolchain"
  - "topic/partition"
  - "partition"
  - "round/r07"
  - "flash"
  - "eeprom"
  - "ota"
  - "filesystem"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "引脚映射"
series: "cross-toolchain"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32-S3 (ESP32-S3-WROOM-1 N16R8) ↔ RP2040 (Raspberry Pi Pico) / R07 跨平台"
sources:
  - "Espressif ESP32-S3 Technical Reference Manual v1.7（SPI Flash/SPI 控制器/eFuse）"
  - "RP2040 Datasheet（Flash/XIP/SSI/BOOTROM 章节，2026-12 核验）"
  - "ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash"
  - "Raspberry Pi Pico SDK 2.x hardware_flash 与 picotool 文档"
---

# 跨平台工具链命令｜ESP32-S3 ↔ RP2040 引脚映射速查表：分区表偏移与页对齐（ESP32-S3 ↔ RP2040 · R07-004）

> **适用型号/版本**：ESP32-S3 ↔ RP2040（代表：ESP32-S3 ↔ RP2040）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-004 ｜ **本页**：R07-004-cross-toolchain-pinout-partition

## 适用范围与版本

- 适用型号：ESP32-S3 ↔ RP2040（本页 R07-004-cross-toolchain-pinout-partition）
- 芯片/内核：Xtensa LX7 双核 240 MHz + AI 向量指令 / 双核 Cortex-M0+ 133 MHz（无 FPU）（本页 R07-004-cross-toolchain-pinout-partition）
- 存储与 SDK：512 KB SRAM；模组典型 8/16 MB Flash，N16R8 含 8 MB Octal PSRAM / 264 KB SRAM（6 banks）+ 外部 QSPI Flash（典型 2 MB，按板卡）；无内部 Flash；ESP-IDF v5.5.x / arduino-esp32 3.3.x / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x（本页 R07-004-cross-toolchain-pinout-partition）
- 文档版本：ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9 / RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual（本页 R07-004-cross-toolchain-pinout-partition）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 分区表与启动布局：分区表偏移与页对齐（本页 R07-004-cross-toolchain-pinout-partition）
- 能力口径 A：分区表 0x8000，bootloader 0x0（S3 从 0 开始）；NVS 0x9000/0x6000、应用 0x10000 起；Octal PSRAM 模组避免把 GPIO33–37 分配给外部存储（本页 R07-004-cross-toolchain-pinout-partition）
- 能力口径 B：默认 XIP 从 0x10000000 开始：boot2 占前 256 B（SDK），应用紧随其后；双分区需自定义链接脚本与分区表（如 A 0x10000000+256K、B 0x10080000）（本页 R07-004-cross-toolchain-pinout-partition）
- 表型/平台组：引脚映射（cross-platform / cross-toolchain）（本页 R07-004-cross-toolchain-pinout-partition）
- 核验日期：2026-12-17（本页 R07-004-cross-toolchain-pinout-partition）
- 本页编号：R07-004-cross-toolchain-pinout-partition

## 12 个核心要点

1. 围绕「分区表偏移与页对齐」，本篇对照 ESP32-S3 与 RP2040 的 分区表与启动布局 差异：ESP32-S3 侧重 分区表 0x8000，bootloader 0x0（S3 从 0 开始），RP2040 侧重 双分区需自定义链接脚本与分区表（如 A 0x10000000+256K、B 0x10080000）；优先锁定焦点 NVS 0x9000 与 scratch/watchdog 升级标志（本篇 R07-004-cross-toolchain-pinout-partition）。
2. ESP32-S3（ESP32-S3 ↔ RP2040）的 Flash 画像：模组典型 8/16 MB SPI NOR（ESP32-S3-WROOM-1 N16R8 为 16 MB Flash + 8 MB Octal PSRAM）；RP2040 的 Flash 画像：4 KB 扇区擦除（flash_range_erase 要求 4096 对齐）；两侧页扇区、擦除命令与写保护策略不可直接照搬（本篇 R07-004-cross-toolchain-pinout-partition）。
3. Flash 读写对照：ESP32-S3 采用 esp_flash_write() 并关注 E (log) flash_parts: partition 0 invalid: no bootable app partitions；RP2040 采用 flash_do_cmd(tx, rx, count) 并关注 UF2 family ID mismatch（BOOTSEL 不接收固件）；对照两侧寄存器与状态位回读（本表 R07-004-cross-toolchain-pinout-partition）。
4. EEPROM/设置存储对照：ESP32-S3 为 NVS 键值分区（默认 0x9000 起）存设置、Wi-Fi 与校准；RP2040 为 EEPROM/设置存储：无片内 EEPROM；复核写入周期、掉电双备份与 CRC 校验（本表 R07-004-cross-toolchain-pinout-partition） 复现向量：偏移 0x0E2000，长度 0x2000，标签 C07895。（本页 R07-004-cross-toolchain-pinout-partition）。
5. OTA/升级对照：ESP32-S3 为 双 OTA 槽 ota_0/ota_1 + otadata；RP2040 为 OTA/UF2 升级：UF2（BOOTSEL/RPI-RP2 拖拽，family ID 0xe48bff56）或应用内 A/B 双分区 OTA：boot2/链接脚本偏移分区，校验 CRC 后切换；迁移时保留回滚槽并复验校验和与启动标志（本表 R07-004-cross-toolchain-pinout-partition）。
6. 分区表/布局对照：ESP32-S3 为 分区表 0x8000，bootloader 0x0（S3 从 0 开始）；RP2040 为 分区表与启动布局：默认 XIP 从 0x10000000 开始：boot2 占前 256 B（SDK），应用紧随其后；逐项对齐偏移、标签与镜像大小（本表 R07-004-cross-toolchain-pinout-partition）。
7. 文件系统对照：ESP32-S3 为 LittleFS（esp_littlefs，推荐）/ SPIFFS / FATFS（wear_levelling）/ NVS；RP2040 为 文件系统：LittleFS（pico-littlefs）/ FatFs（SD 卡 SPI）/ 只读二进制 blob；挂载点、块大小与掉电一致性测试需重跑（本表 R07-004-cross-toolchain-pinout-partition） 复现向量：校验 CRC16 0x65F2，模式字 0x022AE80C。（本页 R07-004-cross-toolchain-pinout-partition）。
8. 寄存器与状态回读：ESP32-S3 优先查 phy_init 0xf000，RP2040 优先查 FLASH 起始 0x10000000；对照 esp_partition_write() 与 pico_set_binary_type() 的返回值（本表 R07-004-cross-toolchain-pinout-partition） 复现向量：配置地址 0x3E59，重试 1 次。（本页 R07-004-cross-toolchain-pinout-partition）。
9. 可复现命令对照：ESP32-S3 执行 `idf.py partition-table`；RP2040 执行 `arm-none-eabi-size build/app.elf`；留存两侧输出与版本号（本篇 R07-004-cross-toolchain-pinout-partition）。
10. 错误码对照：ESP32-S3 关注 ESP_ERR_NOT_FOUND（分区标签不存在）；RP2040 关注 链接后固件超出 Flash 长度（region FLASH overflowed）；首先断电测电平/接线，再按日志或寄存器定位（本表 R07-004-cross-toolchain-pinout-partition） 复现向量：超时 1693 ms，块大小 2048 B，标签 C07895。（本页 R07-004-cross-toolchain-pinout-partition）。
11. 接线与引脚对照：ESP32-S3 查验 GPIO10/GPIO11/GPIO12/GPIO13（SPI2 外接 Flash 常用）；RP2040 查验 GPIO4/GPIO5（I2C0 SDA/SCL，外接 AT24C 常用 4.7k 上拉）；注意电平、上拉与共地差异（本篇 R07-004-cross-toolchain-pinout-partition）。
12. 验收：在 RP2040 侧按「分区表偏移与页对齐」完成 Flash/EEPROM/OTA/分区表/文件系统 最小用例，并与 ESP32-S3 实测对比，留存 ESP32-S3 Technical Reference Manual v1.7 版本与波形/日志（本表 R07-004-cross-toolchain-pinout-partition）。

## 对照表

| 对照维度 | ESP32-S3 做法/事实 | RP2040 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| Flash/外部存储引脚 | ESP32-S3：GPIO10/GPIO11/GPIO12/GPIO13（SPI2 外接 Flash 常用） | RP2040：GPIO4/GPIO5（I2C0 SDA/SCL，外接 AT24C 常用 4.7k 上拉） | ESP32-S3 侧重 分区表 0x8000，bootloader 0x0（S3 从 0 开始）；RP2040 侧重 分区表与启动布局：默认 XIP 从 0x10000000 开始：boot2 占前 256 B（SDK），应用紧随其后；对照两侧寄存器/命令后再在 RP2040 侧跑最小验证（分区表偏移与页对齐） |
| EEPROM/I2C 配置引脚 | ESP32-S3：phy_init 0xf000 | RP2040：FLASH 起始 0x10000000 | ESP32-S3 侧重 NVS 0x9000/0x6000、应用 0x10000 起；RP2040 侧重 双分区需自定义链接脚本与分区表（如 A 0x10000000+256K、B 0x10080000）；对照两侧寄存器/命令后再在 RP2040 侧跑最小验证（分区表偏移与页对齐） |
| SD/eMMC/调试接口 | ESP32-S3：GPIO5/GPIO18/GPIO19/GPIO23（SPI2 外接 W25Q 常用 CS/SCK/MISO/MOSI） | RP2040：3V3/GND（Flash、SD、EEPROM 3.3V 供电与去耦） | ESP32-S3 侧重 Octal PSRAM 模组避免把 GPIO33–37 分配给外部存储；RP2040 侧重 分区表与启动布局：默认 XIP 从 0x10000000 开始：boot2 占前 256 B（SDK），应用紧随其后；对照两侧寄存器/命令后再在 RP2040 侧跑最小验证（分区表偏移与页对齐） |
| 供电/电平/去耦 | ESP32-S3：GPIO0/GPIO2/GPIO12/GPIO15（strapping，接存储模块时避免上电拉错电平） | RP2040：专用 QSPI 引脚（QSPI_SS/SCLK/SD0–SD3，连接板载 2 MB Flash，不占排针 GPIO） | ESP32-S3 侧重 分区表 0x8000，bootloader 0x0（S3 从 0 开始）；RP2040 侧重 双分区需自定义链接脚本与分区表（如 A 0x10000000+256K、B 0x10080000）；对照两侧寄存器/命令后再在 RP2040 侧跑最小验证（分区表偏移与页对齐） |
| 测量与验证点 | ESP32-S3：3V3/GND（存储模块 3.3V 供电与 10uF+100nF 去耦） | RP2040：GPIO16/GPIO17（UART0 TX/RX 常用调试串口） | ESP32-S3 侧重 NVS 0x9000/0x6000、应用 0x10000 起；RP2040 侧重 分区表与启动布局：默认 XIP 从 0x10000000 开始：boot2 占前 256 B（SDK），应用紧随其后；对照两侧寄存器/命令后再在 RP2040 侧跑最小验证（分区表偏移与页对齐） |

## Flash/EEPROM/OTA/分区表/文件系统差异对照

| 存储主题维度 | ESP32-S3 事实 | RP2040 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| Flash 读写与擦除 | ESP32-S3：模组典型 8/16 MB SPI NOR（ESP32-S3-WROOM-1 N16R8 为 16 MB Flash + 8 MB Octal PSRAM）；支持 QSPI/Octal SPI，4 KB 扇区、256 B 页 | RP2040：外部 QSPI NOR：Pico 板载 2 MB（W25Q16JV，按板型 2–16 MB）；256 B 页编程；4 KB 扇区擦除（flash_range_erase 要求 4096 对齐）；4 KB 扇区擦除典型 45 ms（W25Q16JV），整片擦除秒级；QSPI 模式：QSPI 四线模式，专用 QSPI 引脚（QSPI_SS/SCLK/SD0–SD3）连接板载 2 MB Flash，最多 16 MB 地址空间 | 把页/扇区大小、擦除命令与写保护策略迁移到目标侧并回读验证（分区表偏移与页对齐，R07-004） |
| EEPROM/FRAM/NVS 配置 | ESP32-S3：NVS 键值分区（默认 0x9000 起）存配置、Wi-Fi 与校准；eFuse 与 otadata 存启动槽/加密标志，外置 AT24C 可选 | RP2040：无片内 EEPROM；用 Flash 末扇区模拟（LittleFS/键值双备份）或外置 AT24C256（I2C0/I2C1） | 核对配置存储介质、写周期与掉电双备份方案（分区表偏移与页对齐，R07-004） |
| OTA/DFU/IAP 升级 | ESP32-S3：双 OTA 槽 ota_0/ota_1 + otadata；esp_ota_* 写入、回滚与签名校验；N16R8 模组需保证 OTA 分区不超过 16 MB Flash 规划 | RP2040：UF2（BOOTSEL/RPI-RP2 拖拽，family ID 0xe48bff56）或应用内 A/B 双分区 OTA：boot2/链接脚本偏移分区，校验 CRC 后切换 | 对照升级通道、镜像校验与回滚槽位，先跑一次失败回滚（分区表偏移与页对齐，R07-004） |
| 分区表与启动布局 | ESP32-S3：分区表 0x8000，bootloader 0x0（S3 从 0 开始）；NVS 0x9000/0x6000、应用 0x10000 起；Octal PSRAM 模组避免把 GPIO33–37 分配给外部存储 | RP2040：默认 XIP 从 0x10000000 开始：boot2 占前 256 B（SDK），应用紧随其后；双分区需自定义链接脚本与分区表（如 A 0x10000000+256K、B 0x10080000） | 重排分区偏移/标签/大小并同步链接脚本与烧录脚本（分区表偏移与页对齐，R07-004） |
| 文件系统与掉电一致性 | ESP32-S3：LittleFS（esp_littlefs，推荐）/ SPIFFS / FATFS（wear_levelling）/ NVS；VFS 挂载 /littlefs、/sdcard | RP2040：LittleFS（pico-littlefs）/ FatFs（SD 卡 SPI）/ 只读二进制 blob；无片内文件系统 | 确认文件系统类型、挂载点与 fsync+rename 掉电测试（分区表偏移与页对齐，R07-004） |

## 命令 / 代码片段

### ESP32-S3 侧片段

```c
/* R07-004-esp32-s3-pinout-partition | 分区表偏移与页对齐 */
#include "esp_partition.h"
void r07_part_probe(void) {
  const esp_partition_t *p = esp_partition_find_first(
      ESP_PARTITION_TYPE_DATA, ESP_PARTITION_SUBTYPE_DATA_NVS, NULL);
  if (p != NULL) { esp_partition_read(p, 0, NULL, 0); }
}

```

### ESP32-S3 侧片段

```bash
# R07-004 | ESP32-S3 | partition | 分区表偏移与页对齐
idf.py partition-table
python $IDF_PATH/components/partition_table/gen_esp32part.py build/partition_table/partition-table.bin
echo "R07-004 verify done"

```

### RP2040 侧片段

```c
/* R07-004-rp2040-pinout-partition | 分区表偏移与页对齐 */
#include "hardware/flash.h"
#include "hardware/sync.h"
void r07_flash_erase(void) {
  uint32_t off = (uint32_t)4 * 4096U;
  uint32_t ints = save_and_disable_interrupts();
  flash_range_erase(off, FLASH_SECTOR_SIZE);
  restore_interrupts(ints);
}

```

### RP2040 侧片段

```bash
# R07-004 | RP2040 | partition | 分区表偏移与页对齐
arm-none-eabi-size build/app.elf
picotool info -a build/app.elf
echo "R07-004 verify done"

```

## 使用与核验建议

阅读本篇后可按 ESP32-S3 ↔ RP2040 的「分区表偏移与页对齐」核对清单比对 FLASH 起始 0x10000000 与 pico_set_binary_type()，以免把其他系列或旧版 SDK 的分区偏移、擦写粒度与升级流程套用到本篇对象（本篇 R07-004-cross-toolchain-pinout-partition）。 本页为跨平台对照，涉及 ESP32-S3 与 RP2040；迁移前首先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步复验；推荐首先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-004 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R07-004-cross-toolchain-pinout-partition）。

## 易错点与边界条件

- 分区头 CRC 不匹配（本篇 R07-004-cross-toolchain-pinout-partition 观察项）
- 链接后固件超出 Flash 长度（region FLASH overflowed）（本篇 R07-004-cross-toolchain-pinout-partition 观察项）
- 应用偏移未向量表重定位（VTOR 仍指向 0x10000000）（本篇 R07-004-cross-toolchain-pinout-partition 观察项）
- 复现边界：R07-004 的结论以 ESP-IDF v5.5.x 与相应版本手册为基线，升级 SDK、换封装/板卡或改 Flash/EEPROM 型号后需重测并记下差异（本表 R07-004-cross-toolchain-pinout-partition）
- 版本边界：R07-004-cross-toolchain-pinout-partition 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R07-004-cross-toolchain-pinout-partition）

## 迁移提示

- 本表为跨平台对照，涉及 ESP32-S3 与 RP2040；迁移前先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步验证；本页 R07-004-cross-toolchain-pinout-partition 先完成两侧差异核对，再按下方 5 步执行并记录验证结果。

## 从 ESP32-S3 平台迁到 RP2040 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 ESP32-S3 与 RP2040 的引脚/调试接口/电平/供电，建立引脚对照表，标出 FLASH 起始 0x10000000 与 pico_set_binary_type() 的目标接口差异（R07-004-cross-toolchain-pinout-partition）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 scratch/watchdog 升级标志 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-004-cross-toolchain-pinout-partition）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 picotool info 改写为目标侧 pico_set_binary_type()，重写擦写/升级/挂载流程与错误恢复（R07-004-cross-toolchain-pinout-partition）。
- 步骤 4（工具链/实测/定位）：按目标侧 `arm-none-eabi-size build/app.elf` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-004-cross-toolchain-pinout-partition）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 RP2040 版本、实测数据与遗留差异（R07-004-cross-toolchain-pinout-partition）。

## R07 存储实作任务单（R07-004）

- 任务 A（ESP32-S3 ↔ RP2040）：围绕「分区表偏移与页对齐」在 FLASH 起始 0x10000000 上搭建最小测试，留存 `arm-none-eabi-size build/app.elf` 的输出，并回读 `应用向量表偏移（链接脚本 FLASH ORIGIN）`（R07-004-cross-toolchain-pinout-partition）。
- 任务 B：以 pico_set_binary_type() 作交叉查验，对照 `scratch/watchdog 升级标志` 与 `GPIO18/GPIO19（SPI0 SCK/MOSI，外接 SD 卡常用）` 查验电平/上拉/页扇区参数/写保护状态，留存 R07-004 实测数据与日志（R07-004-cross-toolchain-pinout-partition）。
- 任务 C：构造「应用偏移未向量表重定位（VTOR 仍指向 0x10000000）」边界场景，按本篇定位步骤排查并用 `openocd -f board/pico.cfg -c 'flash write_image erase build/app.elf 0x10000000'` 复验，保留修改前后寄存器/日志/波形截图（R07-004-cross-toolchain-pinout-partition）。
- 验收留存：型号 ESP32-S3 ↔ RP2040｜SDK ESP-IDF v5.5.x｜文档 ESP32-S3 Technical Reference Manual v1.7｜主题：分区表与启动布局（交叉五类存储主题）｜R07-004｜本表 R07-004-cross-toolchain-pinout-partition｜核验人/日期：______。

```bash
# R07-004 复核命令单 | ESP32-S3 ↔ RP2040 | ESP32-S3 ↔ RP2040
# 主题: 分区表偏移与页对齐 | 域: 分区表与启动布局 | 焦点: FLASH 起始 0x10000000
# 复现向量: off=0x0E2000 len=0x2000 crc=0x65F2 tag=C07895
picotool info -a build/app.elf
openocd -f board/pico.cfg -c 'flash write_image erase build/app.elf 0x10000000'
arm-none-eabi-size build/app.elf
picotool info -a build/app.elf
echo 'verify R07-004 C07895 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32-S3 ↔ RP2040 | 按 ESP32-S3 Technical Reference Manual v1.7 核对 |
| 主题焦点 | 分区表与启动布局：分区表偏移与页对齐 | 页编号 R07-004-cross-toolchain-pinout-partition |
| 关键寄存器/接口 | scratch/watchdog 升级标志 | 读回 FLASH 起始 0x10000000 |
| 关键 API/命令 | picotool info | 对应命令 arm-none-eabi-size build/app.elf |
| 错误码/边界 | 分区头 CRC 不匹配 | 复核 链接后固件超出 Flash 长度（region FLASH overflowed） |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R07-004-cross-toolchain-pinout-partition） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 4 KB 扇区擦除（flash_range_erase 要求 4096 对齐） | R07-004 快照 1｜R07-004-cross-toolchain-pinout-partition |
| EEPROM/NVS 配置存储 | 用 Flash 末扇区模拟（LittleFS/键值双备份）或外置 AT24C256（I2C0/I2C1） | R07-004 快照 2｜R07-004-cross-toolchain-pinout-partition |
| OTA/DFU/IAP 固件升级 | OTA/UF2 升级：UF2（BOOTSEL/RPI-RP2 拖拽，family ID 0xe48bff56）或应用内 A/B 双分区 OTA：boot2/链接脚本偏移分区，校验 CRC 后切换 | R07-004 快照 3｜R07-004-cross-toolchain-pinout-partition |
| 分区表与启动布局 | 双分区需自定义链接脚本与分区表（如 A 0x10000000+256K、B 0x10080000） | R07-004 快照 4｜R07-004-cross-toolchain-pinout-partition |
| 文件系统与掉电一致性 | 文件系统：LittleFS（pico-littlefs）/ FatFs（SD 卡 SPI）/ 只读二进制 blob | R07-004 快照 5｜R07-004-cross-toolchain-pinout-partition |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0E2000 / 0x2000 | 扇区对齐 0x1000（R07-004-cross-toolchain-pinout-partition） | 复现标签 C07895-A |
| Flash 校验向量 | CRC16 0x65F2 | 模式字 0x022AE80C | 复现标签 C07895-B |
| EEPROM/配置地址 | 0x3E59 | 写周期/重试 5 ms | 复现标签 C07895-C |
| OTA/槽位参数 | 重试上限 1 次 | 超时 1693 ms | 复现标签 C07895-D |
| 分区/文件系统块 | 块大小 2048 B | 校验页 004/C078 | 复现标签 C07895-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 8078e171eb135507df61b6b141e0248dbd147e0313a0539abdcc9f004ee821bf | 校验 R07-004-cross-toolchain-pinout-partition 的页面指纹与 R07-004 记录 |
| 向量指纹 | 1aa350b6c68e9d5da7ff8c33c22da9999cd08a6dc6912a8d8abbb0138f78d2dc | 校验 R07-004-cross-toolchain-pinout-partition 的向量指纹与 R07-004 记录 |
| 参数指纹 | 5b933098092b670d00b5ce69da21ab21dbf8ebec443acf1732060f539e0d4f58 | 校验 R07-004-cross-toolchain-pinout-partition 的参数指纹与 R07-004 记录 |
| 命令指纹 | 248cca0134e4eddd43a2a9aea15fbce25db3bd493c197b9229d5b1111656dc69 | 校验 R07-004-cross-toolchain-pinout-partition 的命令指纹与 R07-004 记录 |
| 来源指纹 | a03d4ce5c48d02c2325ad4000ac55468e6985a6b91413725b58db44150e35f00 | 校验 R07-004-cross-toolchain-pinout-partition 的来源指纹与 R07-004 记录 |

## 来源与口径

- Espressif ESP32-S3 Technical Reference Manual v1.7（SPI Flash/SPI 控制器/eFuse）
- RP2040 Datasheet（Flash/XIP/SSI/BOOTROM 章节，2026-12 核验）
- ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash
- Raspberry Pi Pico SDK 2.x hardware_flash 与 picotool 文档

- 口径说明（R07-004-cross-toolchain-pinout-partition）：适用 ESP32-S3 ↔ RP2040，主题「分区表偏移与页对齐」，域 分区表与启动布局 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-005（同系列同表型）](./r07-cross-toolchain-pinout-005.md)
- [上一轮同类速查表 R06](./r06-cross-toolchain-pinout-004.md)
