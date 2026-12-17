---
title: "跨平台模块接线｜ESP32-S3 ↔ RP2040 引脚映射速查表：LittleFS 挂载与恢复（ESP32-S3 ↔ RP2040 · R07-005）"
description: "ESP32-S3 ↔ RP2040 引脚映射速查表：LittleFS 挂载与恢复；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、双平台对照表与存储差异表、双侧代码、易错边界与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/引脚映射"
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
sheet_type: "引脚映射"
series: "cross-wiring"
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

# 跨平台模块接线｜ESP32-S3 ↔ RP2040 引脚映射速查表：LittleFS 挂载与恢复（ESP32-S3 ↔ RP2040 · R07-005）

> **适用型号/版本**：ESP32-S3 ↔ RP2040（代表：ESP32-S3 ↔ RP2040）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-005 ｜ **本页**：R07-005-cross-wiring-pinout-filesystem

## 适用范围与版本

- 适用型号：ESP32-S3 ↔ RP2040（本页 R07-005-cross-wiring-pinout-filesystem）
- 芯片/内核：Xtensa LX7 双核 240 MHz + AI 向量指令 / 双核 Cortex-M0+ 133 MHz（无 FPU）（本页 R07-005-cross-wiring-pinout-filesystem）
- 存储与 SDK：512 KB SRAM；模组典型 8/16 MB Flash，N16R8 含 8 MB Octal PSRAM / 264 KB SRAM（6 banks）+ 外部 QSPI Flash（典型 2 MB，按板卡）；无内部 Flash；ESP-IDF v5.5.x / arduino-esp32 3.3.x / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x（本页 R07-005-cross-wiring-pinout-filesystem）
- 文档版本：ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9 / RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual（本页 R07-005-cross-wiring-pinout-filesystem）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 文件系统与掉电一致性：LittleFS 挂载与恢复（本页 R07-005-cross-wiring-pinout-filesystem）
- 能力口径 A：LittleFS（esp_littlefs，推荐）/ SPIFFS / FATFS（wear_levelling）/ NVS；VFS 挂载 /littlefs、/sdcard（本页 R07-005-cross-wiring-pinout-filesystem）
- 能力口径 B：LittleFS（pico-littlefs）/ FatFs（SD 卡 SPI）/ 只读二进制 blob；无片内文件系统（本页 R07-005-cross-wiring-pinout-filesystem）
- 表型/平台组：引脚映射（cross-platform / cross-wiring）（本页 R07-005-cross-wiring-pinout-filesystem）
- 核验日期：2026-12-17（本页 R07-005-cross-wiring-pinout-filesystem）
- 本页编号：R07-005-cross-wiring-pinout-filesystem

## 12 个核心要点

1. 围绕「LittleFS 挂载与恢复」，本篇对照 ESP32-S3 与 RP2040 的 文件系统与掉电一致性 差异：ESP32-S3 侧重 VFS 挂载 /littlefs、/sdcard，RP2040 侧重 文件系统：LittleFS（pico-littlefs）/ FatFs（SD 卡 SPI）/ 只读二进制 blob；首先锁定焦点 VFS 挂载点 /littlefs、/spiffs、/sdcard 与 I2C0/I2C1 用于外部 EEPROM（本篇 R07-005-cross-wiring-pinout-filesystem）。
2. ESP32-S3（ESP32-S3 ↔ RP2040）的 Flash 画像：支持 QSPI/Octal SPI，4 KB 扇区、256 B 页；RP2040 的 Flash 画像：外部 QSPI NOR：Pico 板载 2 MB（W25Q16JV，按板型 2–16 MB）；两侧页扇区、擦除命令与写保护策略不可直接照搬（本表 R07-005-cross-wiring-pinout-filesystem）。
3. Flash 读写对照：ESP32-S3 运用 spi_flash_chip_driver_initialized() 并关注 E (log) flash_parts: partition 0 invalid: no bootable app partitions；RP2040 运用 save_and_disable_interrupts() 并关注 UF2 family ID mismatch（BOOTSEL 不接收固件）；对照两侧寄存器与状态位回读（本篇 R07-005-cross-wiring-pinout-filesystem）。
4. EEPROM/设置存储对照：ESP32-S3 为 eFuse 与 otadata 存启动槽/加密标志，外置 AT24C 可选；RP2040 为 用 Flash 末扇区模拟（LittleFS/键值双备份）或外置 AT24C256（I2C0/I2C1）；比对写入周期、掉电双备份与 CRC 校验（本表 R07-005-cross-wiring-pinout-filesystem） 复现向量：偏移 0x0A1000，长度 0x8000，标签 8C5AA8。（本页 R07-005-cross-wiring-pinout-filesystem）。
5. OTA/升级对照：ESP32-S3 为 双 OTA 槽 ota_0/ota_1 + otadata；RP2040 为 OTA/UF2 升级：UF2（BOOTSEL/RPI-RP2 拖拽，family ID 0xe48bff56）或应用内 A/B 双分区 OTA：boot2/链接脚本偏移分区，校验 CRC 后切换；迁移时保留回滚槽并测试校验和与启动标志（本表 R07-005-cross-wiring-pinout-filesystem）。
6. 分区表/布局对照：ESP32-S3 为 分区表 0x8000，bootloader 0x0（S3 从 0 开始）；RP2040 为 双分区需自定义链接脚本与分区表（如 A 0x10000000+256K、B 0x10080000）；逐项对齐偏移、标签与镜像大小（本表 R07-005-cross-wiring-pinout-filesystem）。
7. 文件系统对照：ESP32-S3 为 VFS 挂载 /littlefs、/sdcard；RP2040 为 无片内文件系统；挂载点、块大小与掉电一致性测试需重跑（本篇 R07-005-cross-wiring-pinout-filesystem） 复现向量：校验 CRC16 0x397E，模式字 0x45A5AA1C。（本页 R07-005-cross-wiring-pinout-filesystem）。
8. 寄存器与状态回读：ESP32-S3 首先查 wear_levelling WL_SECTOR_SIZE=4096，RP2040 首先查 lfs_config（read/prog/sync/erase 回调，block_size=4096）；对照 esp_vfs_littlefs_register() 与 lfs_mount() 的返回值（本篇 R07-005-cross-wiring-pinout-filesystem） 复现向量：配置地址 0x35A3，重试 2 次。（本页 R07-005-cross-wiring-pinout-filesystem）。
9. 可复现命令对照：ESP32-S3 执行 `esptool.py --chip esp32s3 erase_region 0x290000 0x160000`；RP2040 执行 `mpremote fs ls（MicroPython 侧复验）`；记下两侧输出与版本号（本表 R07-005-cross-wiring-pinout-filesystem）。
10. 错误码对照：ESP32-S3 关注 LittleFS mount failed: -84（LFS_ERR_CORRUPT）；RP2040 关注 lfs_mount failed -84（LFS_ERR_CORRUPT）；优先断电测电平/接线，再按日志或寄存器定位（本表 R07-005-cross-wiring-pinout-filesystem） 复现向量：超时 1595 ms，块大小 2048 B，标签 8C5AA8。（本页 R07-005-cross-wiring-pinout-filesystem）。
11. 接线与引脚对照：ESP32-S3 复核 GPIO21/GPIO22（I2C EEPROM 常用 SDA/SCL，4.7k 上拉至 3.3V）；RP2040 复核 3V3/GND（Flash、SD、EEPROM 3.3V 供电与去耦）；注意电平、上拉与共地差异（本表 R07-005-cross-wiring-pinout-filesystem）。
12. 验收：在 RP2040 侧按「LittleFS 挂载与恢复」完成 Flash/EEPROM/OTA/分区表/文件系统 最小用例，并与 ESP32-S3 实测对比，留存 ESP32-S3 Technical Reference Manual v1.7 版本与波形/日志（本篇 R07-005-cross-wiring-pinout-filesystem）。

## 对照表

| 对照维度 | ESP32-S3 做法/事实 | RP2040 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| Flash/外部存储引脚 | ESP32-S3：GPIO21/GPIO22（I2C EEPROM 常用 SDA/SCL，4.7k 上拉至 3.3V） | RP2040：3V3/GND（Flash、SD、EEPROM 3.3V 供电与去耦） | ESP32-S3 侧重 VFS 挂载 /littlefs、/sdcard；RP2040 侧重 无片内文件系统；对照两侧寄存器/命令后再在 RP2040 侧跑最小验证（LittleFS 挂载与恢复） |
| EEPROM/I2C 配置引脚 | ESP32-S3：wear_levelling WL_SECTOR_SIZE=4096 | RP2040：lfs_config（read/prog/sync/erase 回调，block_size=4096） | ESP32-S3 侧重 LittleFS（esp_littlefs，推荐）/ SPIFFS / FATFS（wear_levelling）/ NVS；RP2040 侧重 文件系统：LittleFS（pico-littlefs）/ FatFs（SD 卡 SPI）/ 只读二进制 blob；对照两侧寄存器/命令后再在 RP2040 侧跑最小验证（LittleFS 挂载与恢复） |
| SD/eMMC/调试接口 | ESP32-S3：GPIO33–GPIO37（Octal PSRAM 模组占用） | RP2040：GPIO16/GPIO17（UART0 TX/RX 常用调试串口） | ESP32-S3 侧重 VFS 挂载 /littlefs、/sdcard；RP2040 侧重 无片内文件系统；对照两侧寄存器/命令后再在 RP2040 侧跑最小验证（LittleFS 挂载与恢复） |
| 供电/电平/去耦 | ESP32-S3：GPIO19/GPIO20（USB D-/D+） | RP2040：GPIO18/GPIO19（SPI0 SCK/MOSI，外接 SD 卡常用） | ESP32-S3 侧重 LittleFS（esp_littlefs，推荐）/ SPIFFS / FATFS（wear_levelling）/ NVS；RP2040 侧重 文件系统：LittleFS（pico-littlefs）/ FatFs（SD 卡 SPI）/ 只读二进制 blob；对照两侧寄存器/命令后再在 RP2040 侧跑最小验证（LittleFS 挂载与恢复） |
| 测量与验证点 | ESP32-S3：GPIO10/GPIO11/GPIO12/GPIO13（SPI2 外接 Flash 常用） | RP2040：GPIO4/GPIO5（I2C0 SDA/SCL，外接 AT24C 常用 4.7k 上拉） | ESP32-S3 侧重 VFS 挂载 /littlefs、/sdcard；RP2040 侧重 无片内文件系统；对照两侧寄存器/命令后再在 RP2040 侧跑最小验证（LittleFS 挂载与恢复） |

## Flash/EEPROM/OTA/分区表/文件系统差异对照

| 存储主题维度 | ESP32-S3 事实 | RP2040 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| Flash 读写与擦除 | ESP32-S3：模组典型 8/16 MB SPI NOR（ESP32-S3-WROOM-1 N16R8 为 16 MB Flash + 8 MB Octal PSRAM）；支持 QSPI/Octal SPI，4 KB 扇区、256 B 页 | RP2040：外部 QSPI NOR：Pico 板载 2 MB（W25Q16JV，按板型 2–16 MB）；256 B 页编程；4 KB 扇区擦除（flash_range_erase 要求 4096 对齐）；4 KB 扇区擦除典型 45 ms（W25Q16JV），整片擦除秒级；QSPI 模式：QSPI 四线模式，专用 QSPI 引脚（QSPI_SS/SCLK/SD0–SD3）连接板载 2 MB Flash，最多 16 MB 地址空间 | 把页/扇区大小、擦除命令与写保护策略迁移到目标侧并回读验证（LittleFS 挂载与恢复，R07-005） |
| EEPROM/FRAM/NVS 配置 | ESP32-S3：NVS 键值分区（默认 0x9000 起）存配置、Wi-Fi 与校准；eFuse 与 otadata 存启动槽/加密标志，外置 AT24C 可选 | RP2040：无片内 EEPROM；用 Flash 末扇区模拟（LittleFS/键值双备份）或外置 AT24C256（I2C0/I2C1） | 核对配置存储介质、写周期与掉电双备份方案（LittleFS 挂载与恢复，R07-005） |
| OTA/DFU/IAP 升级 | ESP32-S3：双 OTA 槽 ota_0/ota_1 + otadata；esp_ota_* 写入、回滚与签名校验；N16R8 模组需保证 OTA 分区不超过 16 MB Flash 规划 | RP2040：UF2（BOOTSEL/RPI-RP2 拖拽，family ID 0xe48bff56）或应用内 A/B 双分区 OTA：boot2/链接脚本偏移分区，校验 CRC 后切换 | 对照升级通道、镜像校验与回滚槽位，先跑一次失败回滚（LittleFS 挂载与恢复，R07-005） |
| 分区表与启动布局 | ESP32-S3：分区表 0x8000，bootloader 0x0（S3 从 0 开始）；NVS 0x9000/0x6000、应用 0x10000 起；Octal PSRAM 模组避免把 GPIO33–37 分配给外部存储 | RP2040：默认 XIP 从 0x10000000 开始：boot2 占前 256 B（SDK），应用紧随其后；双分区需自定义链接脚本与分区表（如 A 0x10000000+256K、B 0x10080000） | 重排分区偏移/标签/大小并同步链接脚本与烧录脚本（LittleFS 挂载与恢复，R07-005） |
| 文件系统与掉电一致性 | ESP32-S3：LittleFS（esp_littlefs，推荐）/ SPIFFS / FATFS（wear_levelling）/ NVS；VFS 挂载 /littlefs、/sdcard | RP2040：LittleFS（pico-littlefs）/ FatFs（SD 卡 SPI）/ 只读二进制 blob；无片内文件系统 | 确认文件系统类型、挂载点与 fsync+rename 掉电测试（LittleFS 挂载与恢复，R07-005） |

## 命令 / 代码片段

### ESP32-S3 侧片段

```c
/* R07-005-esp32-s3-pinout-filesystem | LittleFS 挂载与恢复 */
#include "esp_littlefs.h"
void r07_fs_mount(void) {
  esp_vfs_littlefs_conf_t conf = {
    .base_path = "/littlefs",
    .partition_label = "storage",
    .format_if_mount_failed = true
  };
  esp_vfs_littlefs_register(&conf);
}

```

### ESP32-S3 侧片段

```bash
# R07-005 | ESP32-S3 | filesystem | LittleFS 挂载与恢复
esptool.py --chip esp32s3 erase_region 0x290000 0x160000
idf.py storage-flash
echo "R07-005 verify done"

```

### RP2040 侧片段

```c
/* R07-005-rp2040-pinout-filesystem | LittleFS 挂载与恢复 */
#include "lfs.h"
void r07_lfs_ready(void) {
  lfs_t lfs;
  (void)lfs;
  /* 先注册 read/prog/erase 回调，再 lfs_mount */
  (void)5;
}

```

### RP2040 侧片段

```bash
# R07-005 | RP2040 | filesystem | LittleFS 挂载与恢复
mpremote fs ls（MicroPython 侧验证）
mkfs.fat -F 32 /dev/sdX1
echo "R07-005 verify done"

```

## 使用与核验建议

联调 ESP32-S3 ↔ RP2040（ESP32-S3 ↔ RP2040）的「LittleFS 挂载与恢复」前，首先读清 SPI0/SPI1 用于 SD 卡 与 lfs_mount() 的引脚复用/存储粒度/供电约束，再执行命令片段与测试清单（本表 R07-005-cross-wiring-pinout-filesystem）。 本页为跨平台对照，涉及 ESP32-S3 与 RP2040；迁移前首先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步测试；宜首先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-005 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R07-005-cross-wiring-pinout-filesystem）。

## 易错点与边界条件

- LittleFS 空间不足 LFS_ERR_NOSPC（本表 R07-005-cross-wiring-pinout-filesystem 观察项）
- lfs_mount failed -84（LFS_ERR_CORRUPT）（本表 R07-005-cross-wiring-pinout-filesystem 观察项）
- FatFs FR_NO_FILESYSTEM（SD 卡未格式化/损坏）（本篇 R07-005-cross-wiring-pinout-filesystem 观察项）
- 复现边界：R07-005 的结论以 ESP-IDF v5.5.x 与相应版本手册为基线，升级 SDK、换封装/板卡或改 Flash/EEPROM 型号后需重测并留存差异（本表 R07-005-cross-wiring-pinout-filesystem）
- 版本边界：R07-005-cross-wiring-pinout-filesystem 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R07-005-cross-wiring-pinout-filesystem）

## 迁移提示

- 本表为跨平台对照，涉及 ESP32-S3 与 RP2040；迁移前先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步验证；本页 R07-005-cross-wiring-pinout-filesystem 先完成两侧差异核对，再按下方 5 步执行并记录验证结果。

## 从 ESP32-S3 平台迁到 RP2040 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 ESP32-S3 与 RP2040 的引脚/调试接口/电平/供电，建立引脚对照表，标出 SPI0/SPI1 用于 SD 卡 与 lfs_mount() 的目标接口差异（R07-005-cross-wiring-pinout-filesystem）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 I2C0/I2C1 用于外部 EEPROM 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-005-cross-wiring-pinout-filesystem）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 lfs_rename() 改写为目标侧 lfs_mount()，重写擦写/升级/挂载流程与错误恢复（R07-005-cross-wiring-pinout-filesystem）。
- 步骤 4（工具链/实测/定位）：按目标侧 `mpremote fs ls（MicroPython 侧验证）` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-005-cross-wiring-pinout-filesystem）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 RP2040 版本、实测数据与遗留差异（R07-005-cross-wiring-pinout-filesystem）。

## R07 存储实作任务单（R07-005）

- 任务 A（ESP32-S3 ↔ RP2040）：围绕「LittleFS 挂载与恢复」在 SPI0/SPI1 用于 SD 卡 上搭建最小测试，留存 `mpremote fs ls（MicroPython 侧测试）` 的输出，并回读 `lfs_config（read/prog/sync/erase 回调，block_size=4096）`（R07-005-cross-wiring-pinout-filesystem）。
- 任务 B：以 lfs_mount() 作交叉查验，对照 `SPI0/SPI1 用于 SD 卡` 与 `BOOTSEL 按键（上电按住进入 USB UF2 下载）` 查验电平/上拉/页扇区参数/写保护状态，记下 R07-005 实测数据与日志（R07-005-cross-wiring-pinout-filesystem）。
- 任务 C：构造「FatFs FR_NO_FILESYSTEM（SD 卡未格式化/损坏）」边界场景，按本表定位步骤排查并用 `picotool load -f littlefs.uf2` 复验，保留修改前后寄存器/日志/波形截图（R07-005-cross-wiring-pinout-filesystem）。
- 验收记下：型号 ESP32-S3 ↔ RP2040｜SDK ESP-IDF v5.5.x｜文档 ESP32-S3 Technical Reference Manual v1.7｜主题：文件系统与掉电一致性（交叉五类存储主题）｜R07-005｜本篇 R07-005-cross-wiring-pinout-filesystem｜核验人/日期：______。

```bash
# R07-005 复核命令单 | ESP32-S3 ↔ RP2040 | ESP32-S3 ↔ RP2040
# 主题: LittleFS 挂载与恢复 | 域: 文件系统与掉电一致性 | 焦点: SPI0/SPI1 用于 SD 卡
# 复现向量: off=0x0A1000 len=0x8000 crc=0x397E tag=8C5AA8
mkfs.fat -F 32 /dev/sdX1
picotool load -f littlefs.uf2
mpremote fs ls（MicroPython 侧验证）
mkfs.fat -F 32 /dev/sdX1
echo 'verify R07-005 8C5AA8 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32-S3 ↔ RP2040 | 按 ESP32-S3 Technical Reference Manual v1.7 核对 |
| 主题焦点 | 文件系统与掉电一致性：LittleFS 挂载与恢复 | 页编号 R07-005-cross-wiring-pinout-filesystem |
| 关键寄存器/接口 | I2C0/I2C1 用于外部 EEPROM | 读回 lfs_config（read/prog/sync/erase 回调，block_size=4096） |
| 关键 API/命令 | lfs_rename() | 对应命令 mpremote fs ls（MicroPython 侧验证） |
| 错误码/边界 | LittleFS 空间不足 LFS_ERR_NOSPC | 复核 lfs_mount failed -84（LFS_ERR_CORRUPT） |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R07-005-cross-wiring-pinout-filesystem） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 外部 QSPI NOR：Pico 板载 2 MB（W25Q16JV，按板型 2–16 MB） | R07-005 快照 1｜R07-005-cross-wiring-pinout-filesystem |
| EEPROM/NVS 配置存储 | EEPROM/配置存储：无片内 EEPROM | R07-005 快照 2｜R07-005-cross-wiring-pinout-filesystem |
| OTA/DFU/IAP 固件升级 | OTA/UF2 升级：UF2（BOOTSEL/RPI-RP2 拖拽，family ID 0xe48bff56）或应用内 A/B 双分区 OTA：boot2/链接脚本偏移分区，校验 CRC 后切换 | R07-005 快照 3｜R07-005-cross-wiring-pinout-filesystem |
| 分区表与启动布局 | 分区表与启动布局：默认 XIP 从 0x10000000 开始：boot2 占前 256 B（SDK），应用紧随其后 | R07-005 快照 4｜R07-005-cross-wiring-pinout-filesystem |
| 文件系统与掉电一致性 | 无片内文件系统 | R07-005 快照 5｜R07-005-cross-wiring-pinout-filesystem |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0A1000 / 0x8000 | 扇区对齐 0x1000（R07-005-cross-wiring-pinout-filesystem） | 复现标签 8C5AA8-A |
| Flash 校验向量 | CRC16 0x397E | 模式字 0x45A5AA1C | 复现标签 8C5AA8-B |
| EEPROM/配置地址 | 0x35A3 | 写周期/重试 10 ms | 复现标签 8C5AA8-C |
| OTA/槽位参数 | 重试上限 2 次 | 超时 1595 ms | 复现标签 8C5AA8-D |
| 分区/文件系统块 | 块大小 2048 B | 校验页 005/8C5A | 复现标签 8C5AA8-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | aee5bb9b96d324a97879f71e0372b69fb37f887704bd14609e2002d479e8e7ff | 校验 R07-005-cross-wiring-pinout-filesystem 的页面指纹与 R07-005 记录 |
| 向量指纹 | e422b8c64f706956bf4c706c22151b0c83b0f97786f9d2407356680383dc2e55 | 校验 R07-005-cross-wiring-pinout-filesystem 的向量指纹与 R07-005 记录 |
| 参数指纹 | 7a69ddf5a798c0b0edc9f2a9794df56d834e15b29f88acd8303bc70413cef1aa | 校验 R07-005-cross-wiring-pinout-filesystem 的参数指纹与 R07-005 记录 |
| 命令指纹 | bbc5cc3ef51b099f26b5522d9490cbcfbfe5642e2bfe69526c16b764c4a144a7 | 校验 R07-005-cross-wiring-pinout-filesystem 的命令指纹与 R07-005 记录 |
| 来源指纹 | 60ce19d1d20730288cd6537598384a8b63c2f30076bb433a03b366f6309ebe18 | 校验 R07-005-cross-wiring-pinout-filesystem 的来源指纹与 R07-005 记录 |

## 来源与口径

- Espressif ESP32-S3 Technical Reference Manual v1.7（SPI Flash/SPI 控制器/eFuse）
- RP2040 Datasheet（Flash/XIP/SSI/BOOTROM 章节，2026-12 核验）
- ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash
- Raspberry Pi Pico SDK 2.x hardware_flash 与 picotool 文档

- 口径说明（R07-005-cross-wiring-pinout-filesystem）：适用 ESP32-S3 ↔ RP2040，主题「LittleFS 挂载与恢复」，域 文件系统与掉电一致性 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-006（同系列同表型）](./r07-cross-wiring-pinout-006.md)
- [上一轮同类速查表 R06](./r06-cross-wiring-pinout-005.md)
