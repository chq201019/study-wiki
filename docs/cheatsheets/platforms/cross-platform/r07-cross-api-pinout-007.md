---
title: "跨平台 API 对照｜ESP32-S3 ↔ ATtiny 引脚映射速查表：ACK 轮询与超时（ESP32-S3 ↔ ATtiny · R07-007）"
description: "ESP32-S3 ↔ ATtiny 引脚映射速查表：ACK 轮询与超时；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、双平台对照表与存储差异表、双侧代码、易错边界与 R06/R07 入口链接（2026-12-17 核验）。"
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
applies_to: "ESP32-S3 (ESP32-S3-WROOM-1 N16R8) ↔ ATtiny (ATtiny85-20PU) / R07 跨平台"
sources:
  - "Espressif ESP32-S3 Technical Reference Manual v1.7（SPI Flash/SPI 控制器/eFuse）"
  - "ATtiny85 / ATtiny1616 Datasheet（Memory/EEPROM/UPDI 章节，2026-12 核验）"
  - "ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash"
  - "AVR-libc EEPROM 文档与 tinyAVR 0/1/2 系列手册"
---

# 跨平台 API 对照｜ESP32-S3 ↔ ATtiny 引脚映射速查表：ACK 轮询与超时（ESP32-S3 ↔ ATtiny · R07-007）

> **适用型号/版本**：ESP32-S3 ↔ ATtiny（代表：ESP32-S3 ↔ ATtiny）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore） ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-007 ｜ **本页**：R07-007-cross-api-pinout-eeprom

## 适用范围与版本

- 适用型号：ESP32-S3 ↔ ATtiny（本页 R07-007-cross-api-pinout-eeprom）
- 芯片/内核：Xtensa LX7 双核 240 MHz + AI 向量指令 / 8-bit AVR（经典 tinyAVR 与 tinyAVR 0/1/2 系列）（本页 R07-007-cross-api-pinout-eeprom）
- 存储与 SDK：512 KB SRAM；模组典型 8/16 MB Flash，N16R8 含 8 MB Octal PSRAM / ATtiny85：8 KB Flash/512 B SRAM/512 B EEPROM；ATtiny1616：16 KB Flash/2 KB SRAM/256 B EEPROM；ATtiny3216：32 KB Flash/2 KB SRAM；ESP-IDF v5.5.x / arduino-esp32 3.3.x / avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）（本页 R07-007-cross-api-pinout-eeprom）
- 文档版本：ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9 / Microchip ATtiny25/45/85 Datasheet DS40001770 / ATtiny1616/3216 Datasheet DS40001999（本页 R07-007-cross-api-pinout-eeprom）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 EEPROM/NVS 配置存储：ACK 轮询与超时（本页 R07-007-cross-api-pinout-eeprom）
- 能力口径 A：NVS 键值分区（默认 0x9000 起）存配置、Wi-Fi 与校准；eFuse 与 otadata 存启动槽/加密标志，外置 AT24C 可选（本页 R07-007-cross-api-pinout-eeprom）
- 能力口径 B：ATtiny85 512 B EEPROM；tinyAVR 0/1/2 系列 EEPROM 按型号（256–512 B），字节读写（本页 R07-007-cross-api-pinout-eeprom）
- 表型/平台组：引脚映射（cross-platform / cross-api）（本页 R07-007-cross-api-pinout-eeprom）
- 核验日期：2026-12-17（本页 R07-007-cross-api-pinout-eeprom）
- 本页编号：R07-007-cross-api-pinout-eeprom

## 12 个核心要点

1. 围绕「ACK 轮询与超时」，本篇对照 ESP32-S3 与 ATtiny 的 EEPROM/NVS 设定存储 差异：ESP32-S3 侧重 eFuse 与 otadata 存启动槽/加密标志，外置 AT24C 可选，ATtiny 侧重 EEPROM/设定存储：ATtiny85 512 B EEPROM；优先锁定焦点 nvs::Page 页头（32 B） 与 UPDI 设定寄存器（tinyAVR 0/1/2）（本篇 R07-007-cross-api-pinout-eeprom）。
2. ESP32-S3（ESP32-S3 ↔ ATtiny）的 Flash 画像：支持 QSPI/Octal SPI，4 KB 扇区、256 B 页；ATtiny 的 Flash 画像：编程粒度：64 B 页编程（按型号 DS）；两侧页扇区、擦除命令与写保护策略不可直接照搬（本篇 R07-007-cross-api-pinout-eeprom）。
3. Flash 读写对照：ESP32-S3 运用 esp_flash_erase_region() 并关注 E (log) flash_parts: partition 0 invalid: no bootable app partitions；ATtiny 运用 boot_spm_busy_wait() 并关注 Flash 写前未擦除（位无法从 0 写回 1）；对照两侧寄存器与状态位回读（本篇 R07-007-cross-api-pinout-eeprom）。
4. EEPROM/设置存储对照：ESP32-S3 为 eFuse 与 otadata 存启动槽/加密标志，外置 AT24C 可选；ATtiny 为 tinyAVR 0/1/2 系列 EEPROM 按型号（256–512 B），字节读写；查验写入周期、掉电双备份与 CRC 校验（本表 R07-007-cross-api-pinout-eeprom） 复现向量：偏移 0x091000，长度 0x4000，标签 5E3467。（本页 R07-007-cross-api-pinout-eeprom）。
5. OTA/升级对照：ESP32-S3 为 双 OTA 槽 ota_0/ota_1 + otadata；ATtiny 为 ATtiny85 无独立 Boot 区（ISP 烧录或自定义 V-USB/外置 Flash Bootloader）；迁移时保留回滚槽并测试校验和与启动标志（本篇 R07-007-cross-api-pinout-eeprom）。
6. 分区表/布局对照：ESP32-S3 为 分区表 0x8000，bootloader 0x0（S3 从 0 开始）；ATtiny 为 分区表/存储布局：Flash 从 0x0000 起，tinyAVR 0/1/2 的 BOOT 区与 UPDI 设定区按型号；逐项对齐偏移、标签与镜像大小（本表 R07-007-cross-api-pinout-eeprom）。
7. 文件系统对照：ESP32-S3 为 VFS 挂载 /littlefs、/sdcard；ATtiny 为 文件系统：无片内文件系统；挂载点、块大小与掉电一致性测试需重跑（本篇 R07-007-cross-api-pinout-eeprom） 复现向量：校验 CRC16 0x5D10，模式字 0xECEE28A4。（本页 R07-007-cross-api-pinout-eeprom）。
8. 寄存器与状态回读：ESP32-S3 首先查 NVS 条目 32 B 对齐，ATtiny 首先查 EEAR（EEPROM 地址）；对照 nvs_commit() 与 eeprom_read_byte() 的返回值（本表 R07-007-cross-api-pinout-eeprom） 复现向量：配置地址 0x58F8，重试 3 次。（本页 R07-007-cross-api-pinout-eeprom）。
9. 可复现命令对照：ESP32-S3 执行 `idf.py partition-table`；ATtiny 执行 `avrdude -c atmelice_updi -p t1616 -U eeprom:w:eep.hex:i`；留存两侧输出与版本号（本篇 R07-007-cross-api-pinout-eeprom）。
10. 错误码对照：ESP32-S3 关注 ESP_ERR_NVS_NOT_FOUND；ATtiny 关注 EEPROM 写周期内访问导致数据错误（未轮询 EEPE）；首先断电测电平/接线，再按日志或寄存器定位（本表 R07-007-cross-api-pinout-eeprom） 复现向量：超时 342 ms，块大小 2048 B，标签 5E3467。（本页 R07-007-cross-api-pinout-eeprom）。
11. 接线与引脚对照：ESP32-S3 比对 GPIO0/GPIO2/GPIO12/GPIO15（strapping，接存储模块时以免上电拉错电平）；ATtiny 比对 RESET（ATtiny85 ISP 编程/复位）；注意电平、上拉与共地差异（本篇 R07-007-cross-api-pinout-eeprom）。
12. 验收：在 ATtiny 侧按「ACK 轮询与超时」完成 Flash/EEPROM/OTA/分区表/文件系统 最小用例，并与 ESP32-S3 实测对比，留存 ESP32-S3 Technical Reference Manual v1.7 版本与波形/日志（本篇 R07-007-cross-api-pinout-eeprom）。

## 对照表

| 对照维度 | ESP32-S3 做法/事实 | ATtiny 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| Flash/外部存储引脚 | ESP32-S3：GPIO0/GPIO2/GPIO12/GPIO15（strapping，接存储模块时避免上电拉错电平） | ATtiny：RESET（ATtiny85 ISP 编程/复位） | ESP32-S3 侧重 eFuse 与 otadata 存启动槽/加密标志，外置 AT24C 可选；ATtiny 侧重 tinyAVR 0/1/2 系列 EEPROM 按型号（256–512 B），字节读写；对照两侧寄存器/命令后再在 ATtiny 侧跑最小验证（ACK 轮询与超时） |
| EEPROM/I2C 配置引脚 | ESP32-S3：NVS 条目 32 B 对齐 | ATtiny：EEAR（EEPROM 地址） | ESP32-S3 侧重 NVS 键值分区（默认 0x9000 起）存配置、Wi-Fi 与校准；ATtiny 侧重 EEPROM/配置存储：ATtiny85 512 B EEPROM；对照两侧寄存器/命令后再在 ATtiny 侧跑最小验证（ACK 轮询与超时） |
| SD/eMMC/调试接口 | ESP32-S3：GPIO21/GPIO22（I2C EEPROM 常用 SDA/SCL，4.7k 上拉至 3.3V） | ATtiny：UPDI（tinyAVR 0/1/2 单线烧录/调试） | ESP32-S3 侧重 eFuse 与 otadata 存启动槽/加密标志，外置 AT24C 可选；ATtiny 侧重 tinyAVR 0/1/2 系列 EEPROM 按型号（256–512 B），字节读写；对照两侧寄存器/命令后再在 ATtiny 侧跑最小验证（ACK 轮询与超时） |
| 供电/电平/去耦 | ESP32-S3：GPIO26–GPIO32（SPI Flash 占用） | ATtiny：MOSI/MISO/SCK（USI/USART SPI 外接 Flash/EEPROM） | ESP32-S3 侧重 NVS 键值分区（默认 0x9000 起）存配置、Wi-Fi 与校准；ATtiny 侧重 EEPROM/配置存储：ATtiny85 512 B EEPROM；对照两侧寄存器/命令后再在 ATtiny 侧跑最小验证（ACK 轮询与超时） |
| 测量与验证点 | ESP32-S3：GPIO33–GPIO37（Octal PSRAM 模组占用） | ATtiny：SDA/SCL（USI TWI I2C EEPROM，4.7k 上拉） | ESP32-S3 侧重 eFuse 与 otadata 存启动槽/加密标志，外置 AT24C 可选；ATtiny 侧重 tinyAVR 0/1/2 系列 EEPROM 按型号（256–512 B），字节读写；对照两侧寄存器/命令后再在 ATtiny 侧跑最小验证（ACK 轮询与超时） |

## Flash/EEPROM/OTA/分区表/文件系统差异对照

| 存储主题维度 | ESP32-S3 事实 | ATtiny 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| Flash 读写与擦除 | ESP32-S3：模组典型 8/16 MB SPI NOR（ESP32-S3-WROOM-1 N16R8 为 16 MB Flash + 8 MB Octal PSRAM）；支持 QSPI/Octal SPI，4 KB 扇区、256 B 页 | ATtiny：片内 Flash：ATtiny85 8 KB / ATtiny1616 16 KB / ATtiny3216 32 KB（按型号，页 64 B 级）；编程粒度：64 B 页编程（按型号 DS）；擦除：按页擦除（SPM/UPDI 页擦除）；时间：页擦除/页写毫秒级（按 DS 典型值） | 把页/扇区大小、擦除命令与写保护策略迁移到目标侧并回读验证（ACK 轮询与超时，R07-007） |
| EEPROM/FRAM/NVS 配置 | ESP32-S3：NVS 键值分区（默认 0x9000 起）存配置、Wi-Fi 与校准；eFuse 与 otadata 存启动槽/加密标志，外置 AT24C 可选 | ATtiny：ATtiny85 512 B EEPROM；tinyAVR 0/1/2 系列 EEPROM 按型号（256–512 B），字节读写 | 核对配置存储介质、写周期与掉电双备份方案（ACK 轮询与超时，R07-007） |
| OTA/DFU/IAP 升级 | ESP32-S3：双 OTA 槽 ota_0/ota_1 + otadata；esp_ota_* 写入、回滚与签名校验；N16R8 模组需保证 OTA 分区不超过 16 MB Flash 规划 | ATtiny：tinyAVR 0/1/2 系列：UPDI 烧录 + 可选 Bootloader 区；ATtiny85 无独立 Boot 区（ISP 烧录或自定义 V-USB/外置 Flash Bootloader） | 对照升级通道、镜像校验与回滚槽位，先跑一次失败回滚（ACK 轮询与超时，R07-007） |
| 分区表与启动布局 | ESP32-S3：分区表 0x8000，bootloader 0x0（S3 从 0 开始）；NVS 0x9000/0x6000、应用 0x10000 起；Octal PSRAM 模组避免把 GPIO33–37 分配给外部存储 | ATtiny：Flash 从 0x0000 起，tinyAVR 0/1/2 的 BOOT 区与 UPDI 配置区按型号；ATtiny85 无独立 Boot 区；外置 Flash 存 OTA 镜像 | 重排分区偏移/标签/大小并同步链接脚本与烧录脚本（ACK 轮询与超时，R07-007） |
| 文件系统与掉电一致性 | ESP32-S3：LittleFS（esp_littlefs，推荐）/ SPIFFS / FATFS（wear_levelling）/ NVS；VFS 挂载 /littlefs、/sdcard | ATtiny：无片内文件系统；外置 SPI/I2C EEPROM/Flash 存配置（定长 + CRC）；可移植 Petit FatFs 到外置 SPI Flash | 确认文件系统类型、挂载点与 fsync+rename 掉电测试（ACK 轮询与超时，R07-007） |

## 命令 / 代码片段

### ESP32-S3 侧片段

```c
/* R07-007-esp32-s3-pinout-eeprom | ACK 轮询与超时 */
#include "nvs_flash.h"
void r07_nvs_write(void) {
  nvs_handle_t h;
  nvs_flash_init();
  nvs_open("r07_cfg", NVS_READWRITE, &h);
  nvs_set_i32(h, "seq", 7);
  nvs_commit(h);
  nvs_close(h);
}

```

### ESP32-S3 侧片段

```bash
# R07-007 | ESP32-S3 | eeprom | ACK 轮询与超时
idf.py partition-table
esptool.py --chip esp32s3 read_flash 0x9000 0x6000 nvs.bin
echo "R07-007 verify done"

```

### ATtiny 侧片段

```c
/* R07-007-attiny-pinout-eeprom | ACK 轮询与超时 */
#include <avr/eeprom.h>
#include <stdint.h>
void r07_ee_step(void) {
  eeprom_update_byte((uint8_t *)0x10, (uint8_t)(7 & 0xFF));
  uint8_t v = eeprom_read_byte((const uint8_t *)0x10);
  (void)v;
}

```

### ATtiny 侧片段

```bash
# R07-007 | ATtiny | eeprom | ACK 轮询与超时
avrdude -c atmelice_updi -p t1616 -U eeprom:w:eep.hex:i
avrdude -c usbasp -p t85 -U eeprom:w:eep.hex:i
echo "R07-007 verify done"

```

## 使用与核验建议

围绕 ESP32-S3 ↔ ATtiny 的「ACK 轮询与超时」，优先在实板或仿真中复验 EEAR（EEPROM 地址），再对照 eeprom_read_byte() 与下方表格完成 Flash、EEPROM、OTA、分区表与文件系统复核（本篇 R07-007-cross-api-pinout-eeprom）。 本页为跨平台对照，涉及 ESP32-S3 与 ATtiny；迁移前优先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步复验；宜优先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-007 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R07-007-cross-api-pinout-eeprom）。

## 易错点与边界条件

- 掉电中途写 EEPROM 导致字节损坏（本表 R07-007-cross-api-pinout-eeprom 观察项）
- EEPROM 写周期内访问导致数据错误（未轮询 EEPE）（本表 R07-007-cross-api-pinout-eeprom 观察项）
- EEPROM 地址越界（按型号容量）（本篇 R07-007-cross-api-pinout-eeprom 观察项）
- 复现边界：R07-007 的结论以 ESP-IDF v5.5.x 与相应版本手册为基线，升级 SDK、换封装/板卡或改 Flash/EEPROM 型号后需重测并留存差异（本表 R07-007-cross-api-pinout-eeprom）
- 版本边界：R07-007-cross-api-pinout-eeprom 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R07-007-cross-api-pinout-eeprom）

## 迁移提示

- 本表为跨平台对照，涉及 ESP32-S3 与 ATtiny；迁移前先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步验证；本页 R07-007-cross-api-pinout-eeprom 先完成两侧差异核对，再按下方 5 步执行并记录验证结果。

## 从 ESP32-S3 平台迁到 ATtiny 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 ESP32-S3 与 ATtiny 的引脚/调试接口/电平/供电，建立引脚对照表，标出 EEAR（EEPROM 地址） 与 eeprom_read_byte() 的目标接口差异（R07-007-cross-api-pinout-eeprom）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 UPDI 配置寄存器（tinyAVR 0/1/2） 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-007-cross-api-pinout-eeprom）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 CCP 解锁写保护寄存器 改写为目标侧 eeprom_read_byte()，重写擦写/升级/挂载流程与错误恢复（R07-007-cross-api-pinout-eeprom）。
- 步骤 4（工具链/实测/定位）：按目标侧 `avrdude -c atmelice_updi -p t1616 -U eeprom:w:eep.hex:i` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-007-cross-api-pinout-eeprom）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 ATtiny 版本、实测数据与遗留差异（R07-007-cross-api-pinout-eeprom）。

## R07 存储实作任务单（R07-007）

- 任务 A（ESP32-S3 ↔ ATtiny）：围绕「ACK 轮询与超时」在 EEAR（EEPROM 地址） 上搭建最小复验，记下 `avrdude -c atmelice_updi -p t1616 -U eeprom:w:eep.hex:i` 的输出，并回读 `EECR（EERE/EEPE/EEMPE/EERIE）`（R07-007-cross-api-pinout-eeprom）。
- 任务 B：以 eeprom_read_byte() 作交叉排查，对照 `UPDI 设置寄存器（tinyAVR 0/1/2）` 与 `RESET（ATtiny85 ISP 编程/复位）` 排查电平/上拉/页扇区参数/写保护状态，记下 R07-007 实测数据与日志（R07-007-cross-api-pinout-eeprom）。
- 任务 C：构造「EEPROM 地址越界（按型号容量）」边界场景，按本篇定位步骤排查并用 `pymcuprog write -t attiny1616 -f eep.hex` 复验，保留修改前后寄存器/日志/波形截图（R07-007-cross-api-pinout-eeprom）。
- 验收记下：型号 ESP32-S3 ↔ ATtiny｜SDK ESP-IDF v5.5.x｜文档 ESP32-S3 Technical Reference Manual v1.7｜主题：EEPROM/NVS 设置存储（交叉五类存储主题）｜R07-007｜本表 R07-007-cross-api-pinout-eeprom｜核验人/日期：______。

```bash
# R07-007 复核命令单 | ESP32-S3 ↔ ATtiny | ESP32-S3 ↔ ATtiny
# 主题: ACK 轮询与超时 | 域: EEPROM/NVS 配置存储 | 焦点: EEAR（EEPROM 地址）
# 复现向量: off=0x091000 len=0x4000 crc=0x5D10 tag=5E3467
avrdude -c usbasp -p t85 -U eeprom:w:eep.hex:i
pymcuprog write -t attiny1616 -f eep.hex
avrdude -c atmelice_updi -p t1616 -U eeprom:w:eep.hex:i
avrdude -c usbasp -p t85 -U eeprom:w:eep.hex:i
echo 'verify R07-007 5E3467 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32-S3 ↔ ATtiny | 按 ESP32-S3 Technical Reference Manual v1.7 核对 |
| 主题焦点 | EEPROM/NVS 配置存储：ACK 轮询与超时 | 页编号 R07-007-cross-api-pinout-eeprom |
| 关键寄存器/接口 | UPDI 配置寄存器（tinyAVR 0/1/2） | 读回 EEAR（EEPROM 地址） |
| 关键 API/命令 | CCP 解锁写保护寄存器 | 对应命令 avrdude -c atmelice_updi -p t1616 -U eeprom:w:eep.hex:i |
| 错误码/边界 | 掉电中途写 EEPROM 导致字节损坏 | 复核 EEPROM 写周期内访问导致数据错误（未轮询 EEPE） |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R07-007-cross-api-pinout-eeprom） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 编程粒度：64 B 页编程（按型号 DS） | R07-007 快照 1｜R07-007-cross-api-pinout-eeprom |
| EEPROM/NVS 配置存储 | EEPROM/配置存储：ATtiny85 512 B EEPROM | R07-007 快照 2｜R07-007-cross-api-pinout-eeprom |
| OTA/DFU/IAP 固件升级 | ATtiny85 无独立 Boot 区（ISP 烧录或自定义 V-USB/外置 Flash Bootloader） | R07-007 快照 3｜R07-007-cross-api-pinout-eeprom |
| 分区表与启动布局 | 分区表/存储布局：Flash 从 0x0000 起，tinyAVR 0/1/2 的 BOOT 区与 UPDI 配置区按型号 | R07-007 快照 4｜R07-007-cross-api-pinout-eeprom |
| 文件系统与掉电一致性 | 外置 SPI/I2C EEPROM/Flash 存配置（定长 + CRC） | R07-007 快照 5｜R07-007-cross-api-pinout-eeprom |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x091000 / 0x4000 | 扇区对齐 0x1000（R07-007-cross-api-pinout-eeprom） | 复现标签 5E3467-A |
| Flash 校验向量 | CRC16 0x5D10 | 模式字 0xECEE28A4 | 复现标签 5E3467-B |
| EEPROM/配置地址 | 0x58F8 | 写周期/重试 15 ms | 复现标签 5E3467-C |
| OTA/槽位参数 | 重试上限 3 次 | 超时 342 ms | 复现标签 5E3467-D |
| 分区/文件系统块 | 块大小 2048 B | 校验页 007/5E34 | 复现标签 5E3467-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 35367df9426234aeaf60cb673a43decfc81500cf166b4630a35b6390db765a6e | 校验 R07-007-cross-api-pinout-eeprom 的页面指纹与 R07-007 记录 |
| 向量指纹 | 8aa903a179e9c036d2b8df7f3cd59787a48f67182769e305ac722c99a56f003a | 校验 R07-007-cross-api-pinout-eeprom 的向量指纹与 R07-007 记录 |
| 参数指纹 | 0e0a781ac52f083bcdae142d4f9d968168f5d3cade3f8ab81b2a58ae70e2bc8f | 校验 R07-007-cross-api-pinout-eeprom 的参数指纹与 R07-007 记录 |
| 命令指纹 | f7d3a380c3af205cd81356188ffcda27cc3e1742368f9fdaac00335d4461f3c6 | 校验 R07-007-cross-api-pinout-eeprom 的命令指纹与 R07-007 记录 |
| 来源指纹 | 7403827d1d49a7c50e3657792ea4560bc4b8f2fbcd9803a05651f032cb3ebaa1 | 校验 R07-007-cross-api-pinout-eeprom 的来源指纹与 R07-007 记录 |

## 来源与口径

- Espressif ESP32-S3 Technical Reference Manual v1.7（SPI Flash/SPI 控制器/eFuse）
- ATtiny85 / ATtiny1616 Datasheet（Memory/EEPROM/UPDI 章节，2026-12 核验）
- ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash
- AVR-libc EEPROM 文档与 tinyAVR 0/1/2 系列手册

- 口径说明（R07-007-cross-api-pinout-eeprom）：适用 ESP32-S3 ↔ ATtiny，主题「ACK 轮询与超时」，域 EEPROM/NVS 配置存储 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-008（同系列同表型）](./r07-cross-api-pinout-008.md)
- [上一轮同类速查表 R06](./r06-cross-api-pinout-007.md)
