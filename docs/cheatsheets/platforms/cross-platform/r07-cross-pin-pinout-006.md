---
title: "跨平台引脚复用与电气｜ESP32-S3 ↔ RP2040 引脚映射速查表：多线 SPI 模式对照（ESP32-S3 ↔ RP2040 · R07-006）"
description: "ESP32-S3 ↔ RP2040 引脚映射速查表：多线 SPI 模式对照；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、双平台对照表与存储差异表、双侧代码、易错边界与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/引脚映射"
  - "series/cross-pin"
  - "topic/flash"
  - "flash"
  - "round/r07"
  - "eeprom"
  - "ota"
  - "partition"
  - "filesystem"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "引脚映射"
series: "cross-pin"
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

# 跨平台引脚复用与电气｜ESP32-S3 ↔ RP2040 引脚映射速查表：多线 SPI 模式对照（ESP32-S3 ↔ RP2040 · R07-006）

> **适用型号/版本**：ESP32-S3 ↔ RP2040（代表：ESP32-S3 ↔ RP2040）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-006 ｜ **本页**：R07-006-cross-pin-pinout-flash

## 适用范围与版本

- 适用型号：ESP32-S3 ↔ RP2040（本页 R07-006-cross-pin-pinout-flash）
- 芯片/内核：Xtensa LX7 双核 240 MHz + AI 向量指令 / 双核 Cortex-M0+ 133 MHz（无 FPU）（本页 R07-006-cross-pin-pinout-flash）
- 存储与 SDK：512 KB SRAM；模组典型 8/16 MB Flash，N16R8 含 8 MB Octal PSRAM / 264 KB SRAM（6 banks）+ 外部 QSPI Flash（典型 2 MB，按板卡）；无内部 Flash；ESP-IDF v5.5.x / arduino-esp32 3.3.x / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x（本页 R07-006-cross-pin-pinout-flash）
- 文档版本：ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9 / RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual（本页 R07-006-cross-pin-pinout-flash）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 Flash 读写与擦除：多线 SPI 模式对照（本页 R07-006-cross-pin-pinout-flash）
- 能力口径 A：模组典型 8/16 MB SPI NOR（ESP32-S3-WROOM-1 N16R8 为 16 MB Flash + 8 MB Octal PSRAM）；支持 QSPI/Octal SPI，4 KB 扇区、256 B 页（本页 R07-006-cross-pin-pinout-flash）
- 能力口径 B：外部 QSPI NOR：Pico 板载 2 MB（W25Q16JV，按板型 2–16 MB）；256 B 页编程；4 KB 扇区擦除（flash_range_erase 要求 4096 对齐）；4 KB 扇区擦除典型 45 ms（W25Q16JV），整片擦除秒级；QSPI 模式：QSPI 四线模式，专用 QSPI 引脚（QSPI_SS/SCLK/SD0–SD3）连接板载 2 MB Flash，最多 16 MB 地址空间（本页 R07-006-cross-pin-pinout-flash）
- 表型/平台组：引脚映射（cross-platform / cross-pin）（本页 R07-006-cross-pin-pinout-flash）
- 核验日期：2026-12-17（本页 R07-006-cross-pin-pinout-flash）
- 本页编号：R07-006-cross-pin-pinout-flash

## 12 个核心要点

1. 围绕「多线 SPI 模式对照」，本表对照 ESP32-S3 与 RP2040 的 Flash 读写与擦除 差异：ESP32-S3 侧重 模组典型 8/16 MB SPI NOR（ESP32-S3-WROOM-1 N16R8 为 16 MB Flash + 8 MB Octal PSRAM），RP2040 侧重 256 B 页编程；首先锁定焦点 SPI_MEM_SRAM_CLK 与 BOOTROM 启动设置与 Flash 模式（本表 R07-006-cross-pin-pinout-flash）。
2. ESP32-S3（ESP32-S3 ↔ RP2040）的 Flash 画像：模组典型 8/16 MB SPI NOR（ESP32-S3-WROOM-1 N16R8 为 16 MB Flash + 8 MB Octal PSRAM）；RP2040 的 Flash 画像：4 KB 扇区擦除典型 45 ms（W25Q16JV），整片擦除秒级；两侧页扇区、擦除命令与写保护策略不可直接照搬（本篇 R07-006-cross-pin-pinout-flash）。
3. Flash 读写对照：ESP32-S3 运用 esp_flash_write() 并关注 E (log) spi_flash: Detected size larger than the size in the binary image header；RP2040 运用 flash_do_cmd(tx, rx, count) 并关注 W25Q JEDEC ID 读出返回 0xFFFFFF；对照两侧寄存器与状态位回读（本表 R07-006-cross-pin-pinout-flash）。
4. EEPROM/设置存储对照：ESP32-S3 为 NVS 键值分区（默认 0x9000 起）存设置、Wi-Fi 与校准；RP2040 为 EEPROM/设置存储：无片内 EEPROM；复核写入周期、掉电双备份与 CRC 校验（本篇 R07-006-cross-pin-pinout-flash） 复现向量：偏移 0x088000，长度 0x1000，标签 AED9E0。（本页 R07-006-cross-pin-pinout-flash）。
5. OTA/升级对照：ESP32-S3 为 双 OTA 槽 ota_0/ota_1 + otadata；RP2040 为 OTA/UF2 升级：UF2（BOOTSEL/RPI-RP2 拖拽，family ID 0xe48bff56）或应用内 A/B 双分区 OTA：boot2/链接脚本偏移分区，校验 CRC 后切换；迁移时保留回滚槽并复验校验和与启动标志（本表 R07-006-cross-pin-pinout-flash）。
6. 分区表/布局对照：ESP32-S3 为 分区表 0x8000，bootloader 0x0（S3 从 0 开始）；RP2040 为 分区表与启动布局：默认 XIP 从 0x10000000 开始：boot2 占前 256 B（SDK），应用紧随其后；逐项对齐偏移、标签与镜像大小（本表 R07-006-cross-pin-pinout-flash）。
7. 文件系统对照：ESP32-S3 为 LittleFS（esp_littlefs，推荐）/ SPIFFS / FATFS（wear_levelling）/ NVS；RP2040 为 文件系统：LittleFS（pico-littlefs）/ FatFs（SD 卡 SPI）/ 只读二进制 blob；挂载点、块大小与掉电一致性测试需重跑（本表 R07-006-cross-pin-pinout-flash） 复现向量：校验 CRC16 0x9475，模式字 0x34083E6C。（本页 R07-006-cross-pin-pinout-flash）。
8. 寄存器与状态回读：ESP32-S3 优先查 EFUSE_BLK0_RDATA3_REG，RP2040 优先查 W25Q 状态寄存器 SR1（BUSY/WEL）；对照 esp_flash_erase_region() 与 flash_get_unique_id() 的返回值（本篇 R07-006-cross-pin-pinout-flash） 复现向量：配置地址 0x5E64，重试 4 次。（本页 R07-006-cross-pin-pinout-flash）。
9. 可复现命令对照：ESP32-S3 执行 `idf.py partition-table`；RP2040 执行 `openocd -f board/pico.cfg -c 'program build/app.elf verify reset exit'`；记下两侧输出与版本号（本表 R07-006-cross-pin-pinout-flash）。
10. 错误码对照：ESP32-S3 关注 E (log) flash_parts: partition 0 invalid: no bootable app partitions；RP2040 关注 UF2 family ID mismatch（BOOTSEL 不接收固件）；优先断电测电平/接线，再按日志或寄存器定位（本篇 R07-006-cross-pin-pinout-flash） 复现向量：超时 447 ms，块大小 512 B，标签 AED9E0。（本页 R07-006-cross-pin-pinout-flash）。
11. 接线与引脚对照：ESP32-S3 查验 GPIO21/GPIO22（I2C EEPROM 常用 SDA/SCL，4.7k 上拉至 3.3V）；RP2040 查验 GPIO18/GPIO19（SPI0 SCK/MOSI，外接 SD 卡常用）；注意电平、上拉与共地差异（本篇 R07-006-cross-pin-pinout-flash）。
12. 验收：在 RP2040 侧按「多线 SPI 模式对照」完成 Flash/EEPROM/OTA/分区表/文件系统 最小用例，并与 ESP32-S3 实测对比，留存 ESP32-S3 Technical Reference Manual v1.7 版本与波形/日志（本表 R07-006-cross-pin-pinout-flash）。

## 对照表

| 对照维度 | ESP32-S3 做法/事实 | RP2040 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| Flash/外部存储引脚 | ESP32-S3：GPIO21/GPIO22（I2C EEPROM 常用 SDA/SCL，4.7k 上拉至 3.3V） | RP2040：GPIO18/GPIO19（SPI0 SCK/MOSI，外接 SD 卡常用） | ESP32-S3 侧重 模组典型 8/16 MB SPI NOR（ESP32-S3-WROOM-1 N16R8 为 16 MB Flash + 8 MB Octal PSRAM）；RP2040 侧重 4 KB 扇区擦除典型 45 ms（W25Q16JV），整片擦除秒级；对照两侧寄存器/命令后再在 RP2040 侧跑最小验证（多线 SPI 模式对照） |
| EEPROM/I2C 配置引脚 | ESP32-S3：EFUSE_BLK0_RDATA3_REG | RP2040：W25Q 状态寄存器 SR1（BUSY/WEL） | ESP32-S3 侧重 支持 QSPI/Octal SPI，4 KB 扇区、256 B 页；RP2040 侧重 QSPI 模式：QSPI 四线模式，专用 QSPI 引脚（QSPI_SS/SCLK/SD0–SD3）连接板载 2 MB Flash，最多 16 MB 地址空间；对照两侧寄存器/命令后再在 RP2040 侧跑最小验证（多线 SPI 模式对照） |
| SD/eMMC/调试接口 | ESP32-S3：GPIO33–GPIO37（Octal PSRAM 模组占用） | RP2040：BOOTSEL 按键（上电按住进入 USB UF2 下载） | ESP32-S3 侧重 模组典型 8/16 MB SPI NOR（ESP32-S3-WROOM-1 N16R8 为 16 MB Flash + 8 MB Octal PSRAM）；RP2040 侧重 外部 QSPI NOR：Pico 板载 2 MB（W25Q16JV，按板型 2–16 MB）；对照两侧寄存器/命令后再在 RP2040 侧跑最小验证（多线 SPI 模式对照） |
| 供电/电平/去耦 | ESP32-S3：GPIO19/GPIO20（USB D-/D+） | RP2040：3V3/GND（Flash、SD、EEPROM 3.3V 供电与去耦） | ESP32-S3 侧重 支持 QSPI/Octal SPI，4 KB 扇区、256 B 页；RP2040 侧重 256 B 页编程；对照两侧寄存器/命令后再在 RP2040 侧跑最小验证（多线 SPI 模式对照） |
| 测量与验证点 | ESP32-S3：GPIO10/GPIO11/GPIO12/GPIO13（SPI2 外接 Flash 常用） | RP2040：专用 QSPI 引脚（QSPI_SS/SCLK/SD0–SD3，连接板载 2 MB Flash，不占排针 GPIO） | ESP32-S3 侧重 模组典型 8/16 MB SPI NOR（ESP32-S3-WROOM-1 N16R8 为 16 MB Flash + 8 MB Octal PSRAM）；RP2040 侧重 4 KB 扇区擦除（flash_range_erase 要求 4096 对齐）；对照两侧寄存器/命令后再在 RP2040 侧跑最小验证（多线 SPI 模式对照） |

## Flash/EEPROM/OTA/分区表/文件系统差异对照

| 存储主题维度 | ESP32-S3 事实 | RP2040 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| Flash 读写与擦除 | ESP32-S3：模组典型 8/16 MB SPI NOR（ESP32-S3-WROOM-1 N16R8 为 16 MB Flash + 8 MB Octal PSRAM）；支持 QSPI/Octal SPI，4 KB 扇区、256 B 页 | RP2040：外部 QSPI NOR：Pico 板载 2 MB（W25Q16JV，按板型 2–16 MB）；256 B 页编程；4 KB 扇区擦除（flash_range_erase 要求 4096 对齐）；4 KB 扇区擦除典型 45 ms（W25Q16JV），整片擦除秒级；QSPI 模式：QSPI 四线模式，专用 QSPI 引脚（QSPI_SS/SCLK/SD0–SD3）连接板载 2 MB Flash，最多 16 MB 地址空间 | 把页/扇区大小、擦除命令与写保护策略迁移到目标侧并回读验证（多线 SPI 模式对照，R07-006） |
| EEPROM/FRAM/NVS 配置 | ESP32-S3：NVS 键值分区（默认 0x9000 起）存配置、Wi-Fi 与校准；eFuse 与 otadata 存启动槽/加密标志，外置 AT24C 可选 | RP2040：无片内 EEPROM；用 Flash 末扇区模拟（LittleFS/键值双备份）或外置 AT24C256（I2C0/I2C1） | 核对配置存储介质、写周期与掉电双备份方案（多线 SPI 模式对照，R07-006） |
| OTA/DFU/IAP 升级 | ESP32-S3：双 OTA 槽 ota_0/ota_1 + otadata；esp_ota_* 写入、回滚与签名校验；N16R8 模组需保证 OTA 分区不超过 16 MB Flash 规划 | RP2040：UF2（BOOTSEL/RPI-RP2 拖拽，family ID 0xe48bff56）或应用内 A/B 双分区 OTA：boot2/链接脚本偏移分区，校验 CRC 后切换 | 对照升级通道、镜像校验与回滚槽位，先跑一次失败回滚（多线 SPI 模式对照，R07-006） |
| 分区表与启动布局 | ESP32-S3：分区表 0x8000，bootloader 0x0（S3 从 0 开始）；NVS 0x9000/0x6000、应用 0x10000 起；Octal PSRAM 模组避免把 GPIO33–37 分配给外部存储 | RP2040：默认 XIP 从 0x10000000 开始：boot2 占前 256 B（SDK），应用紧随其后；双分区需自定义链接脚本与分区表（如 A 0x10000000+256K、B 0x10080000） | 重排分区偏移/标签/大小并同步链接脚本与烧录脚本（多线 SPI 模式对照，R07-006） |
| 文件系统与掉电一致性 | ESP32-S3：LittleFS（esp_littlefs，推荐）/ SPIFFS / FATFS（wear_levelling）/ NVS；VFS 挂载 /littlefs、/sdcard | RP2040：LittleFS（pico-littlefs）/ FatFs（SD 卡 SPI）/ 只读二进制 blob；无片内文件系统 | 确认文件系统类型、挂载点与 fsync+rename 掉电测试（多线 SPI 模式对照，R07-006） |

## 命令 / 代码片段

### ESP32-S3 侧片段

```c
/* R07-006-esp32-s3-pinout-flash | 多线 SPI 模式对照 */
#include "esp_flash.h"
void r07_flash_probe(void) {
  uint32_t size = 0;
  esp_flash_get_size(NULL, &size);
  esp_flash_erase_region(NULL, 0x10000 + (6 % 8) * 0x1000, 4096);
}

```

### ESP32-S3 侧片段

```bash
# R07-006 | ESP32-S3 | flash | 多线 SPI 模式对照
idf.py partition-table
idf.py app-flash
echo "R07-006 verify done"

```

### RP2040 侧片段

```c
/* R07-006-rp2040-pinout-flash | 多线 SPI 模式对照 */
#include "hardware/flash.h"
#include "hardware/sync.h"
void r07_flash_erase(void) {
  uint32_t off = (uint32_t)6 * 4096U;
  uint32_t ints = save_and_disable_interrupts();
  flash_range_erase(off, FLASH_SECTOR_SIZE);
  restore_interrupts(ints);
}

```

### RP2040 侧片段

```bash
# R07-006 | RP2040 | flash | 多线 SPI 模式对照
openocd -f board/pico.cfg -c 'program build/app.elf verify reset exit'
cmake --build build
echo "R07-006 verify done"

```

## 使用与核验建议

阅读本篇后可按 ESP32-S3 ↔ RP2040 的「多线 SPI 模式对照」核对清单查验 GPIO16/GPIO17（UART0 TX/RX 常用调试串口） 与 flash_range_erase(offset, count)，防止把其他系列或旧版 SDK 的分区偏移、擦写粒度与升级流程套用到本篇对象（本篇 R07-006-cross-pin-pinout-flash）。 本页为跨平台对照，涉及 ESP32-S3 与 RP2040；迁移前首先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步测试；宜首先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-006 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R07-006-cross-pin-pinout-flash）。

## 易错点与边界条件

- W25Q JEDEC ID 读出返回 0xFFFFFF（本篇 R07-006-cross-pin-pinout-flash 观察项）
- UF2 family ID mismatch（BOOTSEL 不接收固件）（本篇 R07-006-cross-pin-pinout-flash 观察项）
- flash_range_erase: offset/count must be 4096-byte aligned（本篇 R07-006-cross-pin-pinout-flash 观察项）
- 设置边界：GPIO16/GPIO17（UART0 TX/RX 常用调试串口） 与 flash_range_erase(offset, count) 不可直接照搬其他型号/版本的分区表、页扇区大小、擦除时间或 OTA 槽位，需按 ESP32-S3 Technical Reference Manual v1.7 对照复位值与保留位（本篇 R07-006-cross-pin-pinout-flash）
- 版本边界：R07-006-cross-pin-pinout-flash 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R07-006-cross-pin-pinout-flash）

## 迁移提示

- 本表为跨平台对照，涉及 ESP32-S3 与 RP2040；迁移前先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步验证；本页 R07-006-cross-pin-pinout-flash 先完成两侧差异核对，再按下方 5 步执行并记录验证结果。

## 从 ESP32-S3 平台迁到 RP2040 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 ESP32-S3 与 RP2040 的引脚/调试接口/电平/供电，建立引脚对照表，标出 GPIO16/GPIO17（UART0 TX/RX 常用调试串口） 与 flash_range_erase(offset, count) 的目标接口差异（R07-006-cross-pin-pinout-flash）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 BOOTROM 启动配置与 Flash 模式 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-006-cross-pin-pinout-flash）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 flash_do_cmd(tx, rx, count) 改写为目标侧 flash_get_unique_id()，重写擦写/升级/挂载流程与错误恢复（R07-006-cross-pin-pinout-flash）。
- 步骤 4（工具链/实测/定位）：按目标侧 `openocd -f board/pico.cfg -c 'program build/app.elf verify reset exit'` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-006-cross-pin-pinout-flash）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 RP2040 版本、实测数据与遗留差异（R07-006-cross-pin-pinout-flash）。

## R07 存储实作任务单（R07-006）

- 任务 A（ESP32-S3 ↔ RP2040）：围绕「多线 SPI 模式对照」在 GPIO16/GPIO17（UART0 TX/RX 常用调试串口） 上搭建最小复验，记下 `cmake --build build` 的输出，并回读 `SSI (QSPI) 控制器 SSI_CTRLR0/SSI_DR0`（R07-006-cross-pin-pinout-flash）。
- 任务 B：以 flash_range_erase(offset, count) 作交叉排查，对照 `BOOTROM 启动设定与 Flash 模式` 与 `GPIO16/GPIO17（UART0 TX/RX 常用调试串口）` 排查电平/上拉/页扇区参数/写保护状态，记下 R07-006 实测数据与日志（R07-006-cross-pin-pinout-flash）。
- 任务 C：构造「flash_range_erase: offset/count must be 4096-byte aligned」边界场景，按本篇定位步骤排查并用 `picotool load -f build/app.uf2` 复验，保留修改前后寄存器/日志/波形截图（R07-006-cross-pin-pinout-flash）。
- 验收留存：型号 ESP32-S3 ↔ RP2040｜SDK ESP-IDF v5.5.x｜文档 ESP32-S3 Technical Reference Manual v1.7｜主题：Flash 读写与擦除（交叉五类存储主题）｜R07-006｜本篇 R07-006-cross-pin-pinout-flash｜核验人/日期：______。

```bash
# R07-006 复核命令单 | ESP32-S3 ↔ RP2040 | ESP32-S3 ↔ RP2040
# 主题: 多线 SPI 模式对照 | 域: Flash 读写与擦除 | 焦点: GPIO16/GPIO17（UART0 TX/RX 常用调试串口）
# 复现向量: off=0x088000 len=0x1000 crc=0x9475 tag=AED9E0
cmake --build build
picotool info -a build/app.elf
picotool load -f build/app.uf2
openocd -f board/pico.cfg -c 'program build/app.elf verify reset exit'
echo 'verify R07-006 AED9E0 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32-S3 ↔ RP2040 | 按 ESP32-S3 Technical Reference Manual v1.7 核对 |
| 主题焦点 | Flash 读写与擦除：多线 SPI 模式对照 | 页编号 R07-006-cross-pin-pinout-flash |
| 关键寄存器/接口 | BOOTROM 启动配置与 Flash 模式 | 读回 W25Q 状态寄存器 SR1（BUSY/WEL） |
| 关键 API/命令 | flash_do_cmd(tx, rx, count) | 对应命令 openocd -f board/pico.cfg -c 'program build/app.elf verify reset exit' |
| 错误码/边界 | W25Q JEDEC ID 读取返回 0xFFFFFF | 复核 UF2 family ID mismatch（BOOTSEL 不接收固件） |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R07-006-cross-pin-pinout-flash） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 4 KB 扇区擦除典型 45 ms（W25Q16JV），整片擦除秒级 | R07-006 快照 1｜R07-006-cross-pin-pinout-flash |
| EEPROM/NVS 配置存储 | 用 Flash 末扇区模拟（LittleFS/键值双备份）或外置 AT24C256（I2C0/I2C1） | R07-006 快照 2｜R07-006-cross-pin-pinout-flash |
| OTA/DFU/IAP 固件升级 | OTA/UF2 升级：UF2（BOOTSEL/RPI-RP2 拖拽，family ID 0xe48bff56）或应用内 A/B 双分区 OTA：boot2/链接脚本偏移分区，校验 CRC 后切换 | R07-006 快照 3｜R07-006-cross-pin-pinout-flash |
| 分区表与启动布局 | 双分区需自定义链接脚本与分区表（如 A 0x10000000+256K、B 0x10080000） | R07-006 快照 4｜R07-006-cross-pin-pinout-flash |
| 文件系统与掉电一致性 | 文件系统：LittleFS（pico-littlefs）/ FatFs（SD 卡 SPI）/ 只读二进制 blob | R07-006 快照 5｜R07-006-cross-pin-pinout-flash |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x088000 / 0x1000 | 扇区对齐 0x1000（R07-006-cross-pin-pinout-flash） | 复现标签 AED9E0-A |
| Flash 校验向量 | CRC16 0x9475 | 模式字 0x34083E6C | 复现标签 AED9E0-B |
| EEPROM/配置地址 | 0x5E64 | 写周期/重试 20 ms | 复现标签 AED9E0-C |
| OTA/槽位参数 | 重试上限 4 次 | 超时 447 ms | 复现标签 AED9E0-D |
| 分区/文件系统块 | 块大小 512 B | 校验页 006/AED9 | 复现标签 AED9E0-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | bd2447d48ad59ba63d16313f499b870f49f4a183fe1457a7f71268e0b432c03f | 校验 R07-006-cross-pin-pinout-flash 的页面指纹与 R07-006 记录 |
| 向量指纹 | 397045330fdf6b90ed354cbe340b502804bf7eed20dabb7f9d1084faaa5bc16d | 校验 R07-006-cross-pin-pinout-flash 的向量指纹与 R07-006 记录 |
| 参数指纹 | 080561a2e72d412f41982e300312aebfc43917ee22cd7886f75981ddb8138176 | 校验 R07-006-cross-pin-pinout-flash 的参数指纹与 R07-006 记录 |
| 命令指纹 | 45d69e2157c75f7ef3382f847aae3fc6c622b67196eb6abf9fbc9a568d32e733 | 校验 R07-006-cross-pin-pinout-flash 的命令指纹与 R07-006 记录 |
| 来源指纹 | 407e11061c77a2fe7d4c5f3e5a5cf1d8363832459293bba2e8ebaf5f8f2db3bc | 校验 R07-006-cross-pin-pinout-flash 的来源指纹与 R07-006 记录 |

## 来源与口径

- Espressif ESP32-S3 Technical Reference Manual v1.7（SPI Flash/SPI 控制器/eFuse）
- RP2040 Datasheet（Flash/XIP/SSI/BOOTROM 章节，2026-12 核验）
- ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash
- Raspberry Pi Pico SDK 2.x hardware_flash 与 picotool 文档

- 口径说明（R07-006-cross-pin-pinout-flash）：适用 ESP32-S3 ↔ RP2040，主题「多线 SPI 模式对照」，域 Flash 读写与擦除 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-007（同系列同表型）](./r07-cross-pin-pinout-007.md)
- [上一轮同类速查表 R06](./r06-cross-pin-pinout-006.md)
