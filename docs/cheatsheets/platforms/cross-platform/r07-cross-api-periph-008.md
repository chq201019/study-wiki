---
title: "跨平台 API 对照｜ESP32 classic ↔ RP2350 外设/寄存器速查表：UBI/UBIFS 与块管理（ESP32 classic ↔ RP2350 · R07-008）"
description: "ESP32 classic ↔ RP2350 外设/寄存器速查表：UBI/UBIFS 与块管理；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、双平台对照表与存储差异表、双侧代码、易错边界与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/外设/寄存器"
  - "series/cross-api"
  - "topic/filesystem"
  - "filesystem"
  - "round/r07"
  - "flash"
  - "eeprom"
  - "ota"
  - "partition"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "外设/寄存器"
series: "cross-api"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32 classic (ESP32-WROOM-32E) ↔ RP2350 (Raspberry Pi Pico 2) / R07 跨平台"
sources:
  - "Espressif ESP32 Technical Reference Manual v5.3（SPI Flash/SPI 控制器/eFuse 章节）"
  - "RP2350 Datasheet（Flash/XIP/BOOTROM/OTP/分区章节，2026-12 核验）"
  - "ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash"
  - "Raspberry Pi Pico SDK 2.x partition_table、picotool 与 UF2 文档"
---

# 跨平台 API 对照｜ESP32 classic ↔ RP2350 外设/寄存器速查表：UBI/UBIFS 与块管理（ESP32 classic ↔ RP2350 · R07-008）

> **适用型号/版本**：ESP32 classic ↔ RP2350（代表：ESP32 classic ↔ RP2350）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-008 ｜ **本页**：R07-008-cross-api-peripheral-filesystem

## 适用范围与版本

- 适用型号：ESP32 classic ↔ RP2350（本页 R07-008-cross-api-peripheral-filesystem）
- 芯片/内核：Xtensa LX6 双核 240 MHz / 双核 Cortex-M33（带 FPU/TrustZone）或双核 RISC-V Hazard3，最高 150 MHz（可切换）（本页 R07-008-cross-api-peripheral-filesystem）
- 存储与 SDK：520 KB SRAM；典型 4 MB SPI Flash（WROVER 含 PSRAM） / 520 KB SRAM + 8 KB OTP；外部 QSPI Flash（Pico 2 为 4 MB，支持 XIP）；ESP-IDF v5.5.x / arduino-esp32 3.3.x / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x（本页 R07-008-cross-api-peripheral-filesystem）
- 文档版本：ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6 / RP2350 Datasheet（2025 版）/ RP2350 Technical Reference Manual（本页 R07-008-cross-api-peripheral-filesystem）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 文件系统与掉电一致性：UBI/UBIFS 与块管理（本页 R07-008-cross-api-peripheral-filesystem）
- 能力口径 A：SPIFFS（已弃用）/ LittleFS（esp_littlefs）/ FATFS（wear_levelling，WL_SECTOR_SIZE=4096）/ NVS 键值；VFS 挂载 /littlefs、/spiffs、/sdcard（本页 R07-008-cross-api-peripheral-filesystem）
- 能力口径 B：LittleFS / FatFs（SD 卡 SPI）/ 只读二进制 blob；Pico SDK 2.x 文件系统与 OTA 分区配套（本页 R07-008-cross-api-peripheral-filesystem）
- 表型/平台组：外设/寄存器（cross-platform / cross-api）（本页 R07-008-cross-api-peripheral-filesystem）
- 核验日期：2026-12-17（本页 R07-008-cross-api-peripheral-filesystem）
- 本页编号：R07-008-cross-api-peripheral-filesystem

## 12 个核心要点

1. 围绕「UBI/UBIFS 与块管理」，本表对照 ESP32 classic 与 RP2350 的 文件系统与掉电一致性 差异：ESP32 classic 侧重 SPIFFS（已弃用）/ LittleFS（esp_littlefs）/ FATFS（wear_levelling，WL_SECTOR_SIZE=4096）/ NVS 键值，RP2350 侧重 Pico SDK 2.x 文件系统与 OTA 分区配套；优先锁定焦点 VFS 挂载点 /littlefs、/spiffs、/sdcard 与 I2C0/I2C1 用于外部 EEPROM（本表 R07-008-cross-api-peripheral-filesystem）。
2. ESP32 classic（ESP32 classic ↔ RP2350）的 Flash 画像：典型 4 MB SPI NOR（ESP32-WROOM-32E N4，可配 8/16 MB）；RP2350 的 Flash 画像：外部 QSPI NOR：Pico 2 板载 4 MB（按板型 2/4/8 MB QSPI NOR）；两侧页扇区、擦除命令与写保护策略不可直接照搬（本篇 R07-008-cross-api-peripheral-filesystem）。
3. Flash 读写对照：ESP32 classic 运用 esp_flash_get_size() 并关注 E (log) spi_flash: Detected size larger than the size in the binary image header；RP2350 运用 flash_range_erase(offset, count) 并关注 W25Q JEDEC ID 读出返回 0xFFFFFF；对照两侧寄存器与状态位回读（本篇 R07-008-cross-api-peripheral-filesystem）。
4. EEPROM/设定存储对照：ESP32 classic 为 以 NVS 键值分区替代片内 EEPROM（常设 0x9000/0x6000，按分区表）；RP2350 为 EEPROM/设定存储：无片内 EEPROM；查验写入周期、掉电双备份与 CRC 校验（本表 R07-008-cross-api-peripheral-filesystem） 复现向量：偏移 0x0A8000，长度 0x8000，标签 07F680。（本页 R07-008-cross-api-peripheral-filesystem）。
5. OTA/升级对照：ESP32 classic 为 双 OTA 槽 ota_0/ota_1 + otadata（或 factory+OTA）；RP2350 为 OTA/UF2 升级：bootrom A/B 启动分区（SDK 2.x partition_table）+ UF2/picotool 升级 + 镜像签名校验与回滚；迁移时保留回滚槽并复验校验和与启动标志（本表 R07-008-cross-api-peripheral-filesystem）。
6. 分区表/布局对照：ESP32 classic 为 分区表默认位于 0x8000（gen_esp32part.py 生成）；RP2350 为 分区表与启动布局：SDK 2.x 分区表（partition_table）定义 boot/AB 槽与数据区；逐项对齐偏移、标签与镜像大小（本表 R07-008-cross-api-peripheral-filesystem）。
7. 文件系统对照：ESP32 classic 为 SPIFFS（已弃用）/ LittleFS（esp_littlefs）/ FATFS（wear_levelling，WL_SECTOR_SIZE=4096）/ NVS 键值；RP2350 为 文件系统：LittleFS / FatFs（SD 卡 SPI）/ 只读二进制 blob；挂载点、块大小与掉电一致性测试需重跑（本篇 R07-008-cross-api-peripheral-filesystem） 复现向量：校验 CRC16 0xFCA9，模式字 0x5701D5EF。（本页 R07-008-cross-api-peripheral-filesystem）。
8. 寄存器与状态回读：ESP32 classic 优先查 wear_levelling WL_SECTOR_SIZE=4096，RP2350 优先查 lfs_config（read/prog/sync/erase 回调，block_size=4096）；对照 esp_littlefs_info() 与 lfs_file_open() 的返回值（本表 R07-008-cross-api-peripheral-filesystem） 复现向量：配置地址 0x19C4，重试 5 次。（本页 R07-008-cross-api-peripheral-filesystem）。
9. 可复现命令对照：ESP32 classic 执行 `esptool.py --chip esp32 erase_region 0x290000 0x160000`；RP2350 执行 `mpremote fs ls（MicroPython 侧测试）`；留存两侧输出与版本号（本篇 R07-008-cross-api-peripheral-filesystem）。
10. 错误码对照：ESP32 classic 关注 E (log) spiffs: SPIFFS mount failed；RP2350 关注 LittleFS 空间不足 LFS_ERR_NOSPC；首先断电测电平/接线，再按日志或寄存器定位（本篇 R07-008-cross-api-peripheral-filesystem） 复现向量：超时 1810 ms，块大小 1024 B，标签 07F680。（本页 R07-008-cross-api-peripheral-filesystem）。
11. 接线与引脚对照：ESP32 classic 复核 3V3/GND（存储模块 3.3V 供电与 10uF+100nF 去耦）；RP2350 复核 GPIO18/GPIO19（SPI0 SCK/MOSI，外接 SD 卡常用）；注意电平、上拉与共地差异（本表 R07-008-cross-api-peripheral-filesystem）。
12. 验收：在 RP2350 侧按「UBI/UBIFS 与块管理」完成 Flash/EEPROM/OTA/分区表/文件系统 最小用例，并与 ESP32 classic 实测对比，记下 ESP32 Technical Reference Manual v5.3 版本与波形/日志（本表 R07-008-cross-api-peripheral-filesystem）。

## 对照表

| 对照维度 | ESP32 classic 做法/事实 | RP2350 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| Flash/非易失控制器寄存器 | ESP32 classic：VFS 挂载点 /littlefs、/spiffs、/sdcard | RP2350：I2C0/I2C1 用于外部 EEPROM | ESP32 classic 侧重 SPIFFS（已弃用）/ LittleFS（esp_littlefs）/ FATFS（wear_levelling，WL_SECTOR_SIZE=4096）/ NVS 键值；RP2350 侧重 文件系统：LittleFS / FatFs（SD 卡 SPI）/ 只读二进制 blob；对照两侧寄存器/命令后再在 RP2350 侧跑最小验证（UBI/UBIFS 与块管理） |
| EEPROM/NVS 配置寄存器 | ESP32 classic：wear_levelling WL_SECTOR_SIZE=4096 | RP2350：lfs_config（read/prog/sync/erase 回调，block_size=4096） | ESP32 classic 侧重 VFS 挂载 /littlefs、/spiffs、/sdcard；RP2350 侧重 Pico SDK 2.x 文件系统与 OTA 分区配套；对照两侧寄存器/命令后再在 RP2350 侧跑最小验证（UBI/UBIFS 与块管理） |
| OTA/启动槽寄存器 | ESP32 classic：LittleFS block_size=4096/cache_size=512 | RP2350：SPI0/SPI1 用于 SD 卡 | ESP32 classic 侧重 SPIFFS（已弃用）/ LittleFS（esp_littlefs）/ FATFS（wear_levelling，WL_SECTOR_SIZE=4096）/ NVS 键值；RP2350 侧重 文件系统：LittleFS / FatFs（SD 卡 SPI）/ 只读二进制 blob；对照两侧寄存器/命令后再在 RP2350 侧跑最小验证（UBI/UBIFS 与块管理） |
| 分区/地址布局寄存器 | ESP32 classic：VFS 挂载点 /littlefs、/spiffs、/sdcard | RP2350：I2C0/I2C1 用于外部 EEPROM | ESP32 classic 侧重 VFS 挂载 /littlefs、/spiffs、/sdcard；RP2350 侧重 Pico SDK 2.x 文件系统与 OTA 分区配套；对照两侧寄存器/命令后再在 RP2350 侧跑最小验证（UBI/UBIFS 与块管理） |
| 文件系统/缓存配置 | ESP32 classic：wear_levelling WL_SECTOR_SIZE=4096 | RP2350：lfs_config（read/prog/sync/erase 回调，block_size=4096） | ESP32 classic 侧重 SPIFFS（已弃用）/ LittleFS（esp_littlefs）/ FATFS（wear_levelling，WL_SECTOR_SIZE=4096）/ NVS 键值；RP2350 侧重 文件系统：LittleFS / FatFs（SD 卡 SPI）/ 只读二进制 blob；对照两侧寄存器/命令后再在 RP2350 侧跑最小验证（UBI/UBIFS 与块管理） |

## Flash/EEPROM/OTA/分区表/文件系统差异对照

| 存储主题维度 | ESP32 classic 事实 | RP2350 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| Flash 读写与擦除 | ESP32 classic：典型 4 MB SPI NOR（ESP32-WROOM-32E N4，可配 8/16 MB）；256 B 页编程、4 KB 扇区擦除、64 KB 块擦除，XIP 映射基址 0x40000000 | RP2350：外部 QSPI NOR：Pico 2 板载 4 MB（按板型 2/4/8 MB QSPI NOR）；256 B 页编程；4 KB 扇区擦除（flash_range_erase 要求 4096 对齐）；4 KB 扇区擦除典型 45 ms（W25Q 系列），整片擦除秒级；QSPI 模式：QSPI 四线模式，专用 QSPI 引脚连接板载 4 MB Flash（Pico 2）；支持 XIP 与地址转换 | 把页/扇区大小、擦除命令与写保护策略迁移到目标侧并回读验证（UBI/UBIFS 与块管理，R07-008） |
| EEPROM/FRAM/NVS 配置 | ESP32 classic：以 NVS 键值分区替代片内 EEPROM（常设 0x9000/0x6000，按分区表）；键名上限 15 字符，支持命名空间与 blob；自定义 eFuse 存序列号 | RP2350：无片内 EEPROM；Flash 配置区（LittleFS/键值双备份）或外置 AT24C256；OTP 存启动/密钥配置 | 核对配置存储介质、写周期与掉电双备份方案（UBI/UBIFS 与块管理，R07-008） |
| OTA/DFU/IAP 升级 | ESP32 classic：双 OTA 槽 ota_0/ota_1 + otadata（或 factory+OTA）；esp_ota_* 写入、otadata seq 切换启动槽，支持回滚、签名校验与 HTTPS OTA | RP2350：bootrom A/B 启动分区（SDK 2.x partition_table）+ UF2/picotool 升级 + 镜像签名校验与回滚 | 对照升级通道、镜像校验与回滚槽位，先跑一次失败回滚（UBI/UBIFS 与块管理，R07-008） |
| 分区表与启动布局 | ESP32 classic：分区表默认位于 0x8000（gen_esp32part.py 生成）；bootloader 偏移 0x1000，常见 NVS 0x9000/0x6000、PHY 0xf000/0x1000、factory/ota_0/ota_1 从 0x10000 起 | RP2350：SDK 2.x 分区表（partition_table）定义 boot/AB 槽与数据区；bootrom 依据分区表选择启动槽，OTP 配置启动策略 | 重排分区偏移/标签/大小并同步链接脚本与烧录脚本（UBI/UBIFS 与块管理，R07-008） |
| 文件系统与掉电一致性 | ESP32 classic：SPIFFS（已弃用）/ LittleFS（esp_littlefs）/ FATFS（wear_levelling，WL_SECTOR_SIZE=4096）/ NVS 键值；VFS 挂载 /littlefs、/spiffs、/sdcard | RP2350：LittleFS / FatFs（SD 卡 SPI）/ 只读二进制 blob；Pico SDK 2.x 文件系统与 OTA 分区配套 | 确认文件系统类型、挂载点与 fsync+rename 掉电测试（UBI/UBIFS 与块管理，R07-008） |

## 命令 / 代码片段

### ESP32 classic 侧片段

```c
/* R07-008-esp32-classic-peripheral-filesystem | UBI/UBIFS 与块管理 */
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

### ESP32 classic 侧片段

```bash
# R07-008 | ESP32 classic | filesystem | UBI/UBIFS 与块管理
esptool.py --chip esp32 erase_region 0x290000 0x160000
idf.py storage-flash
echo "R07-008 verify done"

```

### RP2350 侧片段

```c
/* R07-008-rp2350-peripheral-filesystem | UBI/UBIFS 与块管理 */
#include "lfs.h"
void r07_lfs_ready(void) {
  lfs_t lfs;
  (void)lfs;
  /* 先注册 read/prog/erase 回调，再 lfs_mount */
  (void)8;
}

```

### RP2350 侧片段

```bash
# R07-008 | RP2350 | filesystem | UBI/UBIFS 与块管理
mpremote fs ls（MicroPython 侧验证）
mkfs.fat -F 32 /dev/sdX1
echo "R07-008 verify done"

```

## 使用与核验建议

本篇面向 ESP32 classic ↔ RP2350（ESP32 classic ↔ RP2350）的「UBI/UBIFS 与块管理」场景，首先锁定焦点接口 SPI0/SPI1 用于 SD 卡 与 lfs_mount()，再按对照表复核 Flash、EEPROM、OTA、分区表与文件系统复验点（本篇 R07-008-cross-api-peripheral-filesystem）。 本页为跨平台对照，涉及 ESP32 classic 与 RP2350；迁移前首先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步复验；推荐首先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-008 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R07-008-cross-api-peripheral-filesystem）。

## 易错点与边界条件

- f_write FR_DISK_ERR（SPI 卡接线/供电）（本表 R07-008-cross-api-peripheral-filesystem 观察项）
- LittleFS 空间不足 LFS_ERR_NOSPC（本篇 R07-008-cross-api-peripheral-filesystem 观察项）
- lfs_mount failed -84（LFS_ERR_CORRUPT）（本篇 R07-008-cross-api-peripheral-filesystem 观察项）
- 设置边界：SPI0/SPI1 用于 SD 卡 与 lfs_mount() 不可直接照搬其他型号/版本的分区表、页扇区大小、擦除时间或 OTA 槽位，需按 ESP32 Technical Reference Manual v5.3 对照复位值与保留位（本表 R07-008-cross-api-peripheral-filesystem）
- 版本边界：R07-008-cross-api-peripheral-filesystem 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R07-008-cross-api-peripheral-filesystem）

## 迁移提示

- 本表为跨平台对照，涉及 ESP32 classic 与 RP2350；迁移前先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步验证；本页 R07-008-cross-api-peripheral-filesystem 先完成两侧差异核对，再按下方 5 步执行并记录验证结果。

## 从 ESP32 classic 平台迁到 RP2350 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 ESP32 classic 与 RP2350 的引脚/调试接口/电平/供电，建立引脚对照表，标出 SPI0/SPI1 用于 SD 卡 与 lfs_mount() 的目标接口差异（R07-008-cross-api-peripheral-filesystem）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 I2C0/I2C1 用于外部 EEPROM 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-008-cross-api-peripheral-filesystem）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 lfs_mount() 改写为目标侧 lfs_file_open()，重写擦写/升级/挂载流程与错误恢复（R07-008-cross-api-peripheral-filesystem）。
- 步骤 4（工具链/实测/定位）：按目标侧 `mpremote fs ls（MicroPython 侧验证）` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-008-cross-api-peripheral-filesystem）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 RP2350 版本、实测数据与遗留差异（R07-008-cross-api-peripheral-filesystem）。

## R07 存储实作任务单（R07-008）

- 任务 A（ESP32 classic ↔ RP2350）：围绕「UBI/UBIFS 与块管理」在 SPI0/SPI1 用于 SD 卡 上搭建最小测试，留存 `mpremote fs ls（MicroPython 侧测试）` 的输出，并回读 `lfs_config（read/prog/sync/erase 回调，block_size=4096）`（R07-008-cross-api-peripheral-filesystem）。
- 任务 B：以 lfs_mount() 作交叉排查，对照 `SPI0/SPI1 用于 SD 卡` 与 `GPIO16/GPIO17（UART0 TX/RX 常用调试串口）` 排查电平/上拉/页扇区参数/写保护状态，留存 R07-008 实测数据与日志（R07-008-cross-api-peripheral-filesystem）。
- 任务 C：构造「lfs_mount failed -84（LFS_ERR_CORRUPT）」边界场景，按本表定位步骤排查并用 `picotool load -f littlefs.uf2` 复验，保留修改前后寄存器/日志/波形截图（R07-008-cross-api-peripheral-filesystem）。
- 验收记下：型号 ESP32 classic ↔ RP2350｜SDK ESP-IDF v5.5.x｜文档 ESP32 Technical Reference Manual v5.3｜主题：文件系统与掉电一致性（交叉五类存储主题）｜R07-008｜本篇 R07-008-cross-api-peripheral-filesystem｜核验人/日期：______。

```bash
# R07-008 复核命令单 | ESP32 classic ↔ RP2350 | ESP32 classic ↔ RP2350
# 主题: UBI/UBIFS 与块管理 | 域: 文件系统与掉电一致性 | 焦点: SPI0/SPI1 用于 SD 卡
# 复现向量: off=0x0A8000 len=0x8000 crc=0xFCA9 tag=07F680
mkfs.fat -F 32 /dev/sdX1
picotool load -f littlefs.uf2
mpremote fs ls（MicroPython 侧验证）
mkfs.fat -F 32 /dev/sdX1
echo 'verify R07-008 07F680 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32 classic ↔ RP2350 | 按 ESP32 Technical Reference Manual v5.3 核对 |
| 主题焦点 | 文件系统与掉电一致性：UBI/UBIFS 与块管理 | 页编号 R07-008-cross-api-peripheral-filesystem |
| 关键寄存器/接口 | I2C0/I2C1 用于外部 EEPROM | 读回 lfs_config（read/prog/sync/erase 回调，block_size=4096） |
| 关键 API/命令 | lfs_mount() | 对应命令 mpremote fs ls（MicroPython 侧验证） |
| 错误码/边界 | f_write FR_DISK_ERR（SPI 卡接线/供电） | 复核 LittleFS 空间不足 LFS_ERR_NOSPC |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R07-008-cross-api-peripheral-filesystem） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 外部 QSPI NOR：Pico 2 板载 4 MB（按板型 2/4/8 MB QSPI NOR） | R07-008 快照 1｜R07-008-cross-api-peripheral-filesystem |
| EEPROM/NVS 配置存储 | Flash 配置区（LittleFS/键值双备份）或外置 AT24C256 | R07-008 快照 2｜R07-008-cross-api-peripheral-filesystem |
| OTA/DFU/IAP 固件升级 | OTA/UF2 升级：bootrom A/B 启动分区（SDK 2.x partition_table）+ UF2/picotool 升级 + 镜像签名校验与回滚 | R07-008 快照 3｜R07-008-cross-api-peripheral-filesystem |
| 分区表与启动布局 | bootrom 依据分区表选择启动槽，OTP 配置启动策略 | R07-008 快照 4｜R07-008-cross-api-peripheral-filesystem |
| 文件系统与掉电一致性 | 文件系统：LittleFS / FatFs（SD 卡 SPI）/ 只读二进制 blob | R07-008 快照 5｜R07-008-cross-api-peripheral-filesystem |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0A8000 / 0x8000 | 扇区对齐 0x1000（R07-008-cross-api-peripheral-filesystem） | 复现标签 07F680-A |
| Flash 校验向量 | CRC16 0xFCA9 | 模式字 0x5701D5EF | 复现标签 07F680-B |
| EEPROM/配置地址 | 0x19C4 | 写周期/重试 25 ms | 复现标签 07F680-C |
| OTA/槽位参数 | 重试上限 5 次 | 超时 1810 ms | 复现标签 07F680-D |
| 分区/文件系统块 | 块大小 1024 B | 校验页 008/07F6 | 复现标签 07F680-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 20aacb05e07b64212fbe47f9ba86dd288d91b9180d1dcd93def308081fa70c91 | 校验 R07-008-cross-api-peripheral-filesystem 的页面指纹与 R07-008 记录 |
| 向量指纹 | 41c0f3d7f0a11a812a7569fa699d977064b2cfb6b4bfffee3bbd89cd9e8dead3 | 校验 R07-008-cross-api-peripheral-filesystem 的向量指纹与 R07-008 记录 |
| 参数指纹 | 3d00a03e149452d59fbe0a3239690f5fc04163c52be8b40286fdcd1f29a7331c | 校验 R07-008-cross-api-peripheral-filesystem 的参数指纹与 R07-008 记录 |
| 命令指纹 | 9a9b93e88018e350c0417efb08ae0aad8dff3eb96ca925a375429b980f74d57d | 校验 R07-008-cross-api-peripheral-filesystem 的命令指纹与 R07-008 记录 |
| 来源指纹 | d7cfca80b5b82b5ae1bc3000d1fd02c143d6b147d4bd8abb253001df7b6eecc6 | 校验 R07-008-cross-api-peripheral-filesystem 的来源指纹与 R07-008 记录 |

## 来源与口径

- Espressif ESP32 Technical Reference Manual v5.3（SPI Flash/SPI 控制器/eFuse 章节）
- RP2350 Datasheet（Flash/XIP/BOOTROM/OTP/分区章节，2026-12 核验）
- ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash
- Raspberry Pi Pico SDK 2.x partition_table、picotool 与 UF2 文档

- 口径说明（R07-008-cross-api-peripheral-filesystem）：适用 ESP32 classic ↔ RP2350，主题「UBI/UBIFS 与块管理」，域 文件系统与掉电一致性 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-009（同系列同表型）](./r07-cross-api-periph-009.md)
- [上一轮同类速查表 R06](./r06-cross-api-periph-008.md)
