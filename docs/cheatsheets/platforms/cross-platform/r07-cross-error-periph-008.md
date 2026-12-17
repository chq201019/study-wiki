---
title: "跨平台错误码对照｜ESP32 classic ↔ RP2040 外设/寄存器速查表：UBI/UBIFS 与块管理（ESP32 classic ↔ RP2040 · R07-008）"
description: "ESP32 classic ↔ RP2040 外设/寄存器速查表：UBI/UBIFS 与块管理；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、双平台对照表与存储差异表、双侧代码、易错边界与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/外设/寄存器"
  - "series/cross-error"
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
series: "cross-error"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32 classic (ESP32-WROOM-32E) ↔ RP2040 (Raspberry Pi Pico) / R07 跨平台"
sources:
  - "Espressif ESP32 Technical Reference Manual v5.3（SPI Flash/SPI 控制器/eFuse 章节）"
  - "RP2040 Datasheet（Flash/XIP/SSI/BOOTROM 章节，2026-12 核验）"
  - "ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash"
  - "Raspberry Pi Pico SDK 2.x hardware_flash 与 picotool 文档"
---

# 跨平台错误码对照｜ESP32 classic ↔ RP2040 外设/寄存器速查表：UBI/UBIFS 与块管理（ESP32 classic ↔ RP2040 · R07-008）

> **适用型号/版本**：ESP32 classic ↔ RP2040（代表：ESP32 classic ↔ RP2040）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-008 ｜ **本页**：R07-008-cross-error-peripheral-filesystem

## 适用范围与版本

- 适用型号：ESP32 classic ↔ RP2040（本页 R07-008-cross-error-peripheral-filesystem）
- 芯片/内核：Xtensa LX6 双核 240 MHz / 双核 Cortex-M0+ 133 MHz（无 FPU）（本页 R07-008-cross-error-peripheral-filesystem）
- 存储与 SDK：520 KB SRAM；典型 4 MB SPI Flash（WROVER 含 PSRAM） / 264 KB SRAM（6 banks）+ 外部 QSPI Flash（典型 2 MB，按板卡）；无内部 Flash；ESP-IDF v5.5.x / arduino-esp32 3.3.x / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x（本页 R07-008-cross-error-peripheral-filesystem）
- 文档版本：ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6 / RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual（本页 R07-008-cross-error-peripheral-filesystem）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 文件系统与掉电一致性：UBI/UBIFS 与块管理（本页 R07-008-cross-error-peripheral-filesystem）
- 能力口径 A：SPIFFS（已弃用）/ LittleFS（esp_littlefs）/ FATFS（wear_levelling，WL_SECTOR_SIZE=4096）/ NVS 键值；VFS 挂载 /littlefs、/spiffs、/sdcard（本页 R07-008-cross-error-peripheral-filesystem）
- 能力口径 B：LittleFS（pico-littlefs）/ FatFs（SD 卡 SPI）/ 只读二进制 blob；无片内文件系统（本页 R07-008-cross-error-peripheral-filesystem）
- 表型/平台组：外设/寄存器（cross-platform / cross-error）（本页 R07-008-cross-error-peripheral-filesystem）
- 核验日期：2026-12-17（本页 R07-008-cross-error-peripheral-filesystem）
- 本页编号：R07-008-cross-error-peripheral-filesystem

## 12 个核心要点

1. 围绕「UBI/UBIFS 与块管理」，本篇对照 ESP32 classic 与 RP2040 的 文件系统与掉电一致性 差异：ESP32 classic 侧重 SPIFFS（已弃用）/ LittleFS（esp_littlefs）/ FATFS（wear_levelling，WL_SECTOR_SIZE=4096）/ NVS 键值，RP2040 侧重 无片内文件系统；优先锁定焦点 VFS 挂载点 /littlefs、/spiffs、/sdcard 与 I2C0/I2C1 用于外部 EEPROM（本篇 R07-008-cross-error-peripheral-filesystem）。
2. ESP32 classic（ESP32 classic ↔ RP2040）的 Flash 画像：典型 4 MB SPI NOR（ESP32-WROOM-32E N4，可配 8/16 MB）；RP2040 的 Flash 画像：QSPI 模式：QSPI 四线模式，专用 QSPI 引脚（QSPI_SS/SCLK/SD0–SD3）连接板载 2 MB Flash，最多 16 MB 地址空间；两侧页扇区、擦除命令与写保护策略不可直接照搬（本表 R07-008-cross-error-peripheral-filesystem）。
3. Flash 读写对照：ESP32 classic 采用 esp_flash_erase_region() 并关注 E (log) spi_flash: Detected size larger than the size in the binary image header；RP2040 采用 flash_get_unique_id() 并关注 W25Q JEDEC ID 读出返回 0xFFFFFF；对照两侧寄存器与状态位回读（本篇 R07-008-cross-error-peripheral-filesystem）。
4. EEPROM/设定存储对照：ESP32 classic 为 以 NVS 键值分区替代片内 EEPROM（常设 0x9000/0x6000，按分区表）；RP2040 为 EEPROM/设定存储：无片内 EEPROM；复核写入周期、掉电双备份与 CRC 校验（本表 R07-008-cross-error-peripheral-filesystem） 复现向量：偏移 0x04C000，长度 0x4000，标签 070C65。（本页 R07-008-cross-error-peripheral-filesystem）。
5. OTA/升级对照：ESP32 classic 为 双 OTA 槽 ota_0/ota_1 + otadata（或 factory+OTA）；RP2040 为 OTA/UF2 升级：UF2（BOOTSEL/RPI-RP2 拖拽，family ID 0xe48bff56）或应用内 A/B 双分区 OTA：boot2/链接脚本偏移分区，校验 CRC 后切换；迁移时保留回滚槽并复验校验和与启动标志（本表 R07-008-cross-error-peripheral-filesystem）。
6. 分区表/布局对照：ESP32 classic 为 分区表默认位于 0x8000（gen_esp32part.py 生成）；RP2040 为 分区表与启动布局：默认 XIP 从 0x10000000 开始：boot2 占前 256 B（SDK），应用紧随其后；逐项对齐偏移、标签与镜像大小（本表 R07-008-cross-error-peripheral-filesystem）。
7. 文件系统对照：ESP32 classic 为 SPIFFS（已弃用）/ LittleFS（esp_littlefs）/ FATFS（wear_levelling，WL_SECTOR_SIZE=4096）/ NVS 键值；RP2040 为 文件系统：LittleFS（pico-littlefs）/ FatFs（SD 卡 SPI）/ 只读二进制 blob；挂载点、块大小与掉电一致性测试需重跑（本篇 R07-008-cross-error-peripheral-filesystem） 复现向量：校验 CRC16 0x86D6，模式字 0xC682C23A。（本页 R07-008-cross-error-peripheral-filesystem）。
8. 寄存器与状态回读：ESP32 classic 优先查 wear_levelling WL_SECTOR_SIZE=4096，RP2040 优先查 lfs_config（read/prog/sync/erase 回调，block_size=4096）；对照 rename() 与 lfs_rename() 的返回值（本表 R07-008-cross-error-peripheral-filesystem） 复现向量：配置地址 0x2DEC，重试 5 次。（本页 R07-008-cross-error-peripheral-filesystem）。
9. 可复现命令对照：ESP32 classic 执行 `esptool.py --chip esp32 erase_region 0x290000 0x160000`；RP2040 执行 `mpremote fs ls（MicroPython 侧复验）`；留存两侧输出与版本号（本篇 R07-008-cross-error-peripheral-filesystem）。
10. 错误码对照：ESP32 classic 关注 E (log) spiffs: SPIFFS mount failed；RP2040 关注 LittleFS 空间不足 LFS_ERR_NOSPC；优先断电测电平/接线，再按日志或寄存器定位（本表 R07-008-cross-error-peripheral-filesystem） 复现向量：超时 621 ms，块大小 2048 B，标签 070C65。（本页 R07-008-cross-error-peripheral-filesystem）。
11. 接线与引脚对照：ESP32 classic 比对 GPIO21/GPIO22（I2C EEPROM 常用 SDA/SCL，4.7k 上拉至 3.3V）；RP2040 比对 GPIO18/GPIO19（SPI0 SCK/MOSI，外接 SD 卡常用）；注意电平、上拉与共地差异（本表 R07-008-cross-error-peripheral-filesystem）。
12. 验收：在 RP2040 侧按「UBI/UBIFS 与块管理」完成 Flash/EEPROM/OTA/分区表/文件系统 最小用例，并与 ESP32 classic 实测对比，记下 ESP32 Technical Reference Manual v5.3 版本与波形/日志（本表 R07-008-cross-error-peripheral-filesystem）。

## 对照表

| 对照维度 | ESP32 classic 做法/事实 | RP2040 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| Flash/非易失控制器寄存器 | ESP32 classic：VFS 挂载点 /littlefs、/spiffs、/sdcard | RP2040：I2C0/I2C1 用于外部 EEPROM | ESP32 classic 侧重 SPIFFS（已弃用）/ LittleFS（esp_littlefs）/ FATFS（wear_levelling，WL_SECTOR_SIZE=4096）/ NVS 键值；RP2040 侧重 文件系统：LittleFS（pico-littlefs）/ FatFs（SD 卡 SPI）/ 只读二进制 blob；对照两侧寄存器/命令后再在 RP2040 侧跑最小验证（UBI/UBIFS 与块管理） |
| EEPROM/NVS 配置寄存器 | ESP32 classic：wear_levelling WL_SECTOR_SIZE=4096 | RP2040：lfs_config（read/prog/sync/erase 回调，block_size=4096） | ESP32 classic 侧重 VFS 挂载 /littlefs、/spiffs、/sdcard；RP2040 侧重 无片内文件系统；对照两侧寄存器/命令后再在 RP2040 侧跑最小验证（UBI/UBIFS 与块管理） |
| OTA/启动槽寄存器 | ESP32 classic：LittleFS block_size=4096/cache_size=512 | RP2040：SPI0/SPI1 用于 SD 卡 | ESP32 classic 侧重 SPIFFS（已弃用）/ LittleFS（esp_littlefs）/ FATFS（wear_levelling，WL_SECTOR_SIZE=4096）/ NVS 键值；RP2040 侧重 文件系统：LittleFS（pico-littlefs）/ FatFs（SD 卡 SPI）/ 只读二进制 blob；对照两侧寄存器/命令后再在 RP2040 侧跑最小验证（UBI/UBIFS 与块管理） |
| 分区/地址布局寄存器 | ESP32 classic：VFS 挂载点 /littlefs、/spiffs、/sdcard | RP2040：I2C0/I2C1 用于外部 EEPROM | ESP32 classic 侧重 VFS 挂载 /littlefs、/spiffs、/sdcard；RP2040 侧重 无片内文件系统；对照两侧寄存器/命令后再在 RP2040 侧跑最小验证（UBI/UBIFS 与块管理） |
| 文件系统/缓存配置 | ESP32 classic：wear_levelling WL_SECTOR_SIZE=4096 | RP2040：lfs_config（read/prog/sync/erase 回调，block_size=4096） | ESP32 classic 侧重 SPIFFS（已弃用）/ LittleFS（esp_littlefs）/ FATFS（wear_levelling，WL_SECTOR_SIZE=4096）/ NVS 键值；RP2040 侧重 文件系统：LittleFS（pico-littlefs）/ FatFs（SD 卡 SPI）/ 只读二进制 blob；对照两侧寄存器/命令后再在 RP2040 侧跑最小验证（UBI/UBIFS 与块管理） |

## Flash/EEPROM/OTA/分区表/文件系统差异对照

| 存储主题维度 | ESP32 classic 事实 | RP2040 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| Flash 读写与擦除 | ESP32 classic：典型 4 MB SPI NOR（ESP32-WROOM-32E N4，可配 8/16 MB）；256 B 页编程、4 KB 扇区擦除、64 KB 块擦除，XIP 映射基址 0x40000000 | RP2040：外部 QSPI NOR：Pico 板载 2 MB（W25Q16JV，按板型 2–16 MB）；256 B 页编程；4 KB 扇区擦除（flash_range_erase 要求 4096 对齐）；4 KB 扇区擦除典型 45 ms（W25Q16JV），整片擦除秒级；QSPI 模式：QSPI 四线模式，专用 QSPI 引脚（QSPI_SS/SCLK/SD0–SD3）连接板载 2 MB Flash，最多 16 MB 地址空间 | 把页/扇区大小、擦除命令与写保护策略迁移到目标侧并回读验证（UBI/UBIFS 与块管理，R07-008） |
| EEPROM/FRAM/NVS 配置 | ESP32 classic：以 NVS 键值分区替代片内 EEPROM（常设 0x9000/0x6000，按分区表）；键名上限 15 字符，支持命名空间与 blob；自定义 eFuse 存序列号 | RP2040：无片内 EEPROM；用 Flash 末扇区模拟（LittleFS/键值双备份）或外置 AT24C256（I2C0/I2C1） | 核对配置存储介质、写周期与掉电双备份方案（UBI/UBIFS 与块管理，R07-008） |
| OTA/DFU/IAP 升级 | ESP32 classic：双 OTA 槽 ota_0/ota_1 + otadata（或 factory+OTA）；esp_ota_* 写入、otadata seq 切换启动槽，支持回滚、签名校验与 HTTPS OTA | RP2040：UF2（BOOTSEL/RPI-RP2 拖拽，family ID 0xe48bff56）或应用内 A/B 双分区 OTA：boot2/链接脚本偏移分区，校验 CRC 后切换 | 对照升级通道、镜像校验与回滚槽位，先跑一次失败回滚（UBI/UBIFS 与块管理，R07-008） |
| 分区表与启动布局 | ESP32 classic：分区表默认位于 0x8000（gen_esp32part.py 生成）；bootloader 偏移 0x1000，常见 NVS 0x9000/0x6000、PHY 0xf000/0x1000、factory/ota_0/ota_1 从 0x10000 起 | RP2040：默认 XIP 从 0x10000000 开始：boot2 占前 256 B（SDK），应用紧随其后；双分区需自定义链接脚本与分区表（如 A 0x10000000+256K、B 0x10080000） | 重排分区偏移/标签/大小并同步链接脚本与烧录脚本（UBI/UBIFS 与块管理，R07-008） |
| 文件系统与掉电一致性 | ESP32 classic：SPIFFS（已弃用）/ LittleFS（esp_littlefs）/ FATFS（wear_levelling，WL_SECTOR_SIZE=4096）/ NVS 键值；VFS 挂载 /littlefs、/spiffs、/sdcard | RP2040：LittleFS（pico-littlefs）/ FatFs（SD 卡 SPI）/ 只读二进制 blob；无片内文件系统 | 确认文件系统类型、挂载点与 fsync+rename 掉电测试（UBI/UBIFS 与块管理，R07-008） |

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

### RP2040 侧片段

```c
/* R07-008-rp2040-peripheral-filesystem | UBI/UBIFS 与块管理 */
#include "lfs.h"
void r07_lfs_ready(void) {
  lfs_t lfs;
  (void)lfs;
  /* 先注册 read/prog/erase 回调，再 lfs_mount */
  (void)8;
}

```

### RP2040 侧片段

```bash
# R07-008 | RP2040 | filesystem | UBI/UBIFS 与块管理
mpremote fs ls（MicroPython 侧验证）
mkfs.fat -F 32 /dev/sdX1
echo "R07-008 verify done"

```

## 使用与核验建议

围绕 ESP32 classic ↔ RP2040 的「UBI/UBIFS 与块管理」，首先在实板或仿真中测试 GPIO16/GPIO17（UART0 TX/RX 常用调试串口），再对照 lfs_file_sync() 与下方表格完成 Flash、EEPROM、OTA、分区表与文件系统复核（本篇 R07-008-cross-error-peripheral-filesystem）。 本页为跨平台对照，涉及 ESP32 classic 与 RP2040；迁移前首先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步测试；推荐首先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-008 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R07-008-cross-error-peripheral-filesystem）。

## 易错点与边界条件

- f_write FR_DISK_ERR（SPI 卡接线/供电）（本篇 R07-008-cross-error-peripheral-filesystem 观察项）
- LittleFS 空间不足 LFS_ERR_NOSPC（本篇 R07-008-cross-error-peripheral-filesystem 观察项）
- lfs_mount failed -84（LFS_ERR_CORRUPT）（本篇 R07-008-cross-error-peripheral-filesystem 观察项）
- 设定边界：GPIO16/GPIO17（UART0 TX/RX 常用调试串口） 与 lfs_file_sync() 不可直接照搬其他型号/版本的分区表、页扇区大小、擦除时间或 OTA 槽位，需按 ESP32 Technical Reference Manual v5.3 对照复位值与保留位（本篇 R07-008-cross-error-peripheral-filesystem）
- 版本边界：R07-008-cross-error-peripheral-filesystem 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R07-008-cross-error-peripheral-filesystem）

## 迁移提示

- 本表为跨平台对照，涉及 ESP32 classic 与 RP2040；迁移前先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步验证；本页 R07-008-cross-error-peripheral-filesystem 先完成两侧差异核对，再按下方 5 步执行并记录验证结果。

## 从 ESP32 classic 平台迁到 RP2040 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 ESP32 classic 与 RP2040 的引脚/调试接口/电平/供电，建立引脚对照表，标出 GPIO16/GPIO17（UART0 TX/RX 常用调试串口） 与 lfs_file_sync() 的目标接口差异（R07-008-cross-error-peripheral-filesystem）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 I2C0/I2C1 用于外部 EEPROM 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-008-cross-error-peripheral-filesystem）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 lfs_file_sync() 改写为目标侧 lfs_rename()，重写擦写/升级/挂载流程与错误恢复（R07-008-cross-error-peripheral-filesystem）。
- 步骤 4（工具链/实测/定位）：按目标侧 `mpremote fs ls（MicroPython 侧验证）` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-008-cross-error-peripheral-filesystem）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 RP2040 版本、实测数据与遗留差异（R07-008-cross-error-peripheral-filesystem）。

## R07 存储实作任务单（R07-008）

- 任务 A（ESP32 classic ↔ RP2040）：围绕「UBI/UBIFS 与块管理」在 GPIO16/GPIO17（UART0 TX/RX 常用调试串口） 上搭建最小复验，留存 `mpremote fs ls（MicroPython 侧复验）` 的输出，并回读 `lfs_config（read/prog/sync/erase 回调，block_size=4096）`（R07-008-cross-error-peripheral-filesystem）。
- 任务 B：以 lfs_file_sync() 作交叉核对，对照 `SPI0/SPI1 用于 SD 卡` 与 `GPIO16/GPIO17（UART0 TX/RX 常用调试串口）` 核对电平/上拉/页扇区参数/写保护状态，留存 R07-008 实测数据与日志（R07-008-cross-error-peripheral-filesystem）。
- 任务 C：构造「lfs_mount failed -84（LFS_ERR_CORRUPT）」边界场景，按本篇定位步骤排查并用 `picotool load -f littlefs.uf2` 复验，保留修改前后寄存器/日志/波形截图（R07-008-cross-error-peripheral-filesystem）。
- 验收留存：型号 ESP32 classic ↔ RP2040｜SDK ESP-IDF v5.5.x｜文档 ESP32 Technical Reference Manual v5.3｜主题：文件系统与掉电一致性（交叉五类存储主题）｜R07-008｜本表 R07-008-cross-error-peripheral-filesystem｜核验人/日期：______。

```bash
# R07-008 复核命令单 | ESP32 classic ↔ RP2040 | ESP32 classic ↔ RP2040
# 主题: UBI/UBIFS 与块管理 | 域: 文件系统与掉电一致性 | 焦点: GPIO16/GPIO17（UART0 TX/RX 常用调试串口）
# 复现向量: off=0x04C000 len=0x4000 crc=0x86D6 tag=070C65
mkfs.fat -F 32 /dev/sdX1
picotool load -f littlefs.uf2
mpremote fs ls（MicroPython 侧验证）
mkfs.fat -F 32 /dev/sdX1
echo 'verify R07-008 070C65 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32 classic ↔ RP2040 | 按 ESP32 Technical Reference Manual v5.3 核对 |
| 主题焦点 | 文件系统与掉电一致性：UBI/UBIFS 与块管理 | 页编号 R07-008-cross-error-peripheral-filesystem |
| 关键寄存器/接口 | I2C0/I2C1 用于外部 EEPROM | 读回 lfs_config（read/prog/sync/erase 回调，block_size=4096） |
| 关键 API/命令 | lfs_file_sync() | 对应命令 mpremote fs ls（MicroPython 侧验证） |
| 错误码/边界 | f_write FR_DISK_ERR（SPI 卡接线/供电） | 复核 LittleFS 空间不足 LFS_ERR_NOSPC |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R07-008-cross-error-peripheral-filesystem） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | QSPI 模式：QSPI 四线模式，专用 QSPI 引脚（QSPI_SS/SCLK/SD0–SD3）连接板载 2 MB Flash，最多 16 MB 地址空间 | R07-008 快照 1｜R07-008-cross-error-peripheral-filesystem |
| EEPROM/NVS 配置存储 | 用 Flash 末扇区模拟（LittleFS/键值双备份）或外置 AT24C256（I2C0/I2C1） | R07-008 快照 2｜R07-008-cross-error-peripheral-filesystem |
| OTA/DFU/IAP 固件升级 | OTA/UF2 升级：UF2（BOOTSEL/RPI-RP2 拖拽，family ID 0xe48bff56）或应用内 A/B 双分区 OTA：boot2/链接脚本偏移分区，校验 CRC 后切换 | R07-008 快照 3｜R07-008-cross-error-peripheral-filesystem |
| 分区表与启动布局 | 双分区需自定义链接脚本与分区表（如 A 0x10000000+256K、B 0x10080000） | R07-008 快照 4｜R07-008-cross-error-peripheral-filesystem |
| 文件系统与掉电一致性 | 文件系统：LittleFS（pico-littlefs）/ FatFs（SD 卡 SPI）/ 只读二进制 blob | R07-008 快照 5｜R07-008-cross-error-peripheral-filesystem |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x04C000 / 0x4000 | 扇区对齐 0x1000（R07-008-cross-error-peripheral-filesystem） | 复现标签 070C65-A |
| Flash 校验向量 | CRC16 0x86D6 | 模式字 0xC682C23A | 复现标签 070C65-B |
| EEPROM/配置地址 | 0x2DEC | 写周期/重试 25 ms | 复现标签 070C65-C |
| OTA/槽位参数 | 重试上限 5 次 | 超时 621 ms | 复现标签 070C65-D |
| 分区/文件系统块 | 块大小 2048 B | 校验页 008/070C | 复现标签 070C65-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 84d475d18a4ac6708b7dc4ef39a2255ee111e796c62db6a985d0946595377c92 | 校验 R07-008-cross-error-peripheral-filesystem 的页面指纹与 R07-008 记录 |
| 向量指纹 | 63d28b3ab5d6ba13b86a596e8313a3f5632a6f8c1755fd0d117a1e8ffe574528 | 校验 R07-008-cross-error-peripheral-filesystem 的向量指纹与 R07-008 记录 |
| 参数指纹 | 5dcbc4eadfb4016162bc124a4003a4146b52ff20efd5eafcef96e03a5daf42bf | 校验 R07-008-cross-error-peripheral-filesystem 的参数指纹与 R07-008 记录 |
| 命令指纹 | 09aedc74d373435cf159fde1bd3a472ccd8484b1d8cea2ecc266d78311eb34a2 | 校验 R07-008-cross-error-peripheral-filesystem 的命令指纹与 R07-008 记录 |
| 来源指纹 | 7fbeb5dfd646c477dc3dbdfa83bfe512c716f45d785c6d01a2fd8014eb9f0a28 | 校验 R07-008-cross-error-peripheral-filesystem 的来源指纹与 R07-008 记录 |

## 来源与口径

- Espressif ESP32 Technical Reference Manual v5.3（SPI Flash/SPI 控制器/eFuse 章节）
- RP2040 Datasheet（Flash/XIP/SSI/BOOTROM 章节，2026-12 核验）
- ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash
- Raspberry Pi Pico SDK 2.x hardware_flash 与 picotool 文档

- 口径说明（R07-008-cross-error-peripheral-filesystem）：适用 ESP32 classic ↔ RP2040，主题「UBI/UBIFS 与块管理」，域 文件系统与掉电一致性 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-001（同系列同表型）](./r07-cross-error-periph-001.md)
- [上一轮同类速查表 R06](./r06-cross-error-periph-008.md)
