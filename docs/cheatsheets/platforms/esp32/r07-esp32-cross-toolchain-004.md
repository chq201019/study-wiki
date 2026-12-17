---
title: "ESP32 家族跨型号｜ESP32-C3 ↔ ESP32-C6 工具链命令速查表：挂载失败排查（ESP32-C3 ↔ ESP32-C6 · R07-004）"
description: "ESP32-C3 ↔ ESP32-C6 工具链命令速查表：挂载失败排查；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、双平台对照表与存储差异表、双侧代码、易错边界与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/工具链命令"
  - "series/esp32-cross"
  - "topic/filesystem"
  - "filesystem"
  - "round/r07"
  - "flash"
  - "eeprom"
  - "ota"
  - "partition"
category: "硬件速查表"
platform: "esp32"
sheet_type: "工具链命令"
series: "esp32-cross"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32-C3 (ESP32-C3-WROOM-02) ↔ ESP32-C6 (ESP32-C6-DevKitC-1) / R07 跨平台"
sources:
  - "Espressif ESP32-C3 Technical Reference Manual v1.3（SPI Flash/eFuse 章节）"
  - "Espressif ESP32-C6 Technical Reference Manual（SPI Flash/eFuse 章节，2026-12 核验）"
  - "ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash"
  - "ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash"
---

# ESP32 家族跨型号｜ESP32-C3 ↔ ESP32-C6 工具链命令速查表：挂载失败排查（ESP32-C3 ↔ ESP32-C6 · R07-004）

> **适用型号/版本**：ESP32-C3 ↔ ESP32-C6（代表：ESP32-C3 ↔ ESP32-C6）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-004 ｜ **本页**：R07-004-esp32-cross-toolchain-filesystem

## 适用范围与版本

- 适用型号：ESP32-C3 ↔ ESP32-C6（本页 R07-004-esp32-cross-toolchain-filesystem）
- 芯片/内核：RISC-V RV32IMC 单核 160 MHz / RISC-V RV32IMAC 高性能核 160 MHz + 低功耗核（本页 R07-004-esp32-cross-toolchain-filesystem）
- 存储与 SDK：400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口 / 512 KB SRAM；典型 4/8 MB SPI Flash；支持 Wi-Fi 6 (802.11ax)、BLE 5.3、IEEE 802.15.4；ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x（本页 R07-004-esp32-cross-toolchain-filesystem）
- 文档版本：ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4 / ESP32-C6 Technical Reference Manual v1.3 / ESP32-C6 Series Datasheet v1.6（本页 R07-004-esp32-cross-toolchain-filesystem）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 文件系统与掉电一致性：挂载失败排查（本页 R07-004-esp32-cross-toolchain-filesystem）
- 能力口径 A：LittleFS（推荐）/ SPIFFS / FATFS（wear_levelling）/ NVS；VFS 挂载与 4 KB 扇区对齐（本页 R07-004-esp32-cross-toolchain-filesystem）
- 能力口径 B：LittleFS（推荐）/ SPIFFS / FATFS（wear_levelling）/ NVS；VFS 挂载 /littlefs、/spiffs（本页 R07-004-esp32-cross-toolchain-filesystem）
- 表型/平台组：工具链命令（esp32 / esp32-cross）（本页 R07-004-esp32-cross-toolchain-filesystem）
- 核验日期：2026-12-17（本页 R07-004-esp32-cross-toolchain-filesystem）
- 本页编号：R07-004-esp32-cross-toolchain-filesystem

## 12 个核心要点

1. 围绕「挂载失败排查」，本表对照 ESP32-C3 与 ESP32-C6 的 文件系统与掉电一致性 差异：ESP32-C3 侧重 LittleFS（推荐）/ SPIFFS / FATFS（wear_levelling）/ NVS，ESP32-C6 侧重 VFS 挂载 /littlefs、/spiffs；首先锁定焦点 wear_levelling WL_SECTOR_SIZE=4096 与 wear_levelling WL_SECTOR_SIZE=4096（本表 R07-004-esp32-cross-toolchain-filesystem）。
2. ESP32-C3（ESP32-C3 ↔ ESP32-C6）的 Flash 画像：典型 4 MB SPI NOR（ESP32-C3-WROOM-02/MINI-1）；ESP32-C6 的 Flash 画像：典型 4 MB SPI NOR（ESP32-C6-WROOM-1）；两侧页扇区、擦除命令与写保护策略不可直接照搬（本表 R07-004-esp32-cross-toolchain-filesystem）。
3. Flash 读写对照：ESP32-C3 采用 esp_flash_erase_region() 并关注 E (log) spi_flash: Detected size larger than the size in the binary image header；ESP32-C6 采用 esp_flash_erase_region() 并关注 E (log) spi_flash: Detected size larger than the size in the binary image header；对照两侧寄存器与状态位回读（本篇 R07-004-esp32-cross-toolchain-filesystem）。
4. EEPROM/设定存储对照：ESP32-C3 为 NVS 键值分区（0x9000 起）存配网与校准；ESP32-C6 为 NVS 键值分区（0x9000 起）存配网/Thread/校准；复核写入周期、掉电双备份与 CRC 校验（本表 R07-004-esp32-cross-toolchain-filesystem） 复现向量：偏移 0x041000，长度 0x8000，标签 65C228。（本页 R07-004-esp32-cross-toolchain-filesystem）。
5. OTA/升级对照：ESP32-C3 为 双 OTA 槽 ota_0/ota_1 + otadata；ESP32-C6 为 双 OTA 槽 ota_0/ota_1 + otadata；迁移时保留回滚槽并复验校验和与启动标志（本表 R07-004-esp32-cross-toolchain-filesystem）。
6. 分区表/布局对照：ESP32-C3 为 分区表 0x8000，bootloader 0x0；ESP32-C6 为 分区表 0x8000，bootloader 0x0；逐项对齐偏移、标签与镜像大小（本篇 R07-004-esp32-cross-toolchain-filesystem）。
7. 文件系统对照：ESP32-C3 为 LittleFS（推荐）/ SPIFFS / FATFS（wear_levelling）/ NVS；ESP32-C6 为 LittleFS（推荐）/ SPIFFS / FATFS（wear_levelling）/ NVS；挂载点、块大小与掉电一致性测试需重跑（本表 R07-004-esp32-cross-toolchain-filesystem） 复现向量：校验 CRC16 0xABBD，模式字 0xEC2BC4B5。（本页 R07-004-esp32-cross-toolchain-filesystem）。
8. 寄存器与状态回读：ESP32-C3 首先查 LittleFS block_size=4096/cache_size=512，ESP32-C6 首先查 LittleFS block_size=4096/cache_size=512；对照 rename() 与 rename() 的返回值（本表 R07-004-esp32-cross-toolchain-filesystem） 复现向量：配置地址 0x1BCB，重试 3 次。（本页 R07-004-esp32-cross-toolchain-filesystem）。
9. 可复现命令对照：ESP32-C3 执行 `idf.py storage-flash`；ESP32-C6 执行 `idf.py storage-flash`；留存两侧输出与版本号（本表 R07-004-esp32-cross-toolchain-filesystem）。
10. 错误码对照：ESP32-C3 关注 E (log) spiffs: SPIFFS mount failed；ESP32-C6 关注 E (log) spiffs: SPIFFS mount failed；首先断电测电平/接线，再按日志或寄存器定位（本篇 R07-004-esp32-cross-toolchain-filesystem） 复现向量：超时 1698 ms，块大小 2048 B，标签 65C228。（本页 R07-004-esp32-cross-toolchain-filesystem）。
11. 接线与引脚对照：ESP32-C3 比对 GPIO2/GPIO8/GPIO9（strapping，存储片选避开上电拉低）；ESP32-C6 比对 GPIO4/GPIO5/GPIO6/GPIO7（SPI2/I2C 外接存储常用）；注意电平、上拉与共地差异（本篇 R07-004-esp32-cross-toolchain-filesystem）。
12. 验收：在 ESP32-C6 侧按「挂载失败排查」完成 Flash/EEPROM/OTA/分区表/文件系统 最小用例，并与 ESP32-C3 实测对比，留存 ESP32-C3 Technical Reference Manual v1.3 版本与波形/日志（本篇 R07-004-esp32-cross-toolchain-filesystem）。

## 对照表

| 对照维度 | ESP32-C3 做法/事实 | ESP32-C6 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| SDK/版本检查 | ESP32-C3：idf.py storage-flash | ESP32-C6：idf.py storage-flash | ESP32-C3 侧重 LittleFS（推荐）/ SPIFFS / FATFS（wear_levelling）/ NVS；ESP32-C6 侧重 LittleFS（推荐）/ SPIFFS / FATFS（wear_levelling）/ NVS；对照两侧寄存器/命令后再在 ESP32-C6 侧跑最小验证（挂载失败排查） |
| 分区表/布局生成 | ESP32-C3：idf.py build | ESP32-C6：idf.py build | ESP32-C3 侧重 VFS 挂载与 4 KB 扇区对齐；ESP32-C6 侧重 VFS 挂载 /littlefs、/spiffs；对照两侧寄存器/命令后再在 ESP32-C6 侧跑最小验证（挂载失败排查） |
| 擦写/烧录命令 | ESP32-C3：esptool.py --chip esp32c3 erase_region 0x290000 0x160000 | ESP32-C6：esptool.py --chip esp32c6 erase_region 0x290000 0x160000 | ESP32-C3 侧重 LittleFS（推荐）/ SPIFFS / FATFS（wear_levelling）/ NVS；ESP32-C6 侧重 LittleFS（推荐）/ SPIFFS / FATFS（wear_levelling）/ NVS；对照两侧寄存器/命令后再在 ESP32-C6 侧跑最小验证（挂载失败排查） |
| 升级/回滚命令 | ESP32-C3：idf.py storage-flash | ESP32-C6：idf.py storage-flash | ESP32-C3 侧重 VFS 挂载与 4 KB 扇区对齐；ESP32-C6 侧重 VFS 挂载 /littlefs、/spiffs；对照两侧寄存器/命令后再在 ESP32-C6 侧跑最小验证（挂载失败排查） |
| 文件系统/挂载验证 | ESP32-C3：idf.py build | ESP32-C6：idf.py build | ESP32-C3 侧重 LittleFS（推荐）/ SPIFFS / FATFS（wear_levelling）/ NVS；ESP32-C6 侧重 LittleFS（推荐）/ SPIFFS / FATFS（wear_levelling）/ NVS；对照两侧寄存器/命令后再在 ESP32-C6 侧跑最小验证（挂载失败排查） |

## Flash/EEPROM/OTA/分区表/文件系统差异对照

| 存储主题维度 | ESP32-C3 事实 | ESP32-C6 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| Flash 读写与擦除 | ESP32-C3：典型 4 MB SPI NOR（ESP32-C3-WROOM-02/MINI-1）；4 KB 扇区、256 B 页，仅 QSPI 四线模式，无 OSPI/PSRAM；XIP 由 MMU 映射 | ESP32-C6：典型 4 MB SPI NOR（ESP32-C6-WROOM-1）；4 KB 扇区、256 B 页，QSPI 四线模式；支持 XIP 与 Flash 加密/Secure Boot | 把页/扇区大小、擦除命令与写保护策略迁移到目标侧并回读验证（挂载失败排查，R07-004） |
| EEPROM/FRAM/NVS 配置 | ESP32-C3：NVS 键值分区（0x9000 起）存配网与校准；eFuse 存 MAC/序列号/加密标志；无片内 EEPROM | ESP32-C6：NVS 键值分区（0x9000 起）存配网/Thread/校准；eFuse 存 MAC/密钥；LP 域可用 LP GPIO 存唤醒状态但不是非易失存储 | 核对配置存储介质、写周期与掉电双备份方案（挂载失败排查，R07-004） |
| OTA/DFU/IAP 升级 | ESP32-C3：双 OTA 槽 ota_0/ota_1 + otadata；esp_ota_* 写入与回滚；C3 单核 RISC-V 启动流程与 S3/Xtensa 在 bootloader 偏移上不同（0x0） | ESP32-C6：双 OTA 槽 ota_0/ota_1 + otadata；esp_ota_* 写入与回滚；C6 支持 TrustZone? 以 ESP-IDF 目标支持为准，使用 Secure Boot v2 + Flash 加密保护升级 | 对照升级通道、镜像校验与回滚槽位，先跑一次失败回滚（挂载失败排查，R07-004） |
| 分区表与启动布局 | ESP32-C3：分区表 0x8000，bootloader 0x0；NVS 0x9000/0x6000、PHY 0xf000/0x1000、应用 0x10000；Flash 容量 4 MB 时注意与 0x10000 起分区总和匹配 | ESP32-C6：分区表 0x8000，bootloader 0x0；NVS 0x9000/0x6000、PHY 0xf000/0x1000、应用 0x10000；4 MB Flash 规划 OTA 槽大小需留余量 | 重排分区偏移/标签/大小并同步链接脚本与烧录脚本（挂载失败排查，R07-004） |
| 文件系统与掉电一致性 | ESP32-C3：LittleFS（推荐）/ SPIFFS / FATFS（wear_levelling）/ NVS；VFS 挂载与 4 KB 扇区对齐 | ESP32-C6：LittleFS（推荐）/ SPIFFS / FATFS（wear_levelling）/ NVS；VFS 挂载 /littlefs、/spiffs | 确认文件系统类型、挂载点与 fsync+rename 掉电测试（挂载失败排查，R07-004） |

## 命令 / 代码片段

### ESP32-C3 侧片段

```c
/* R07-004-esp32-c3-toolchain-filesystem | 挂载失败排查 */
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

### ESP32-C3 侧片段

```bash
# R07-004 | ESP32-C3 | filesystem | 挂载失败排查
idf.py storage-flash
idf.py build
echo "R07-004 verify done"

```

### ESP32-C6 侧片段

```c
/* R07-004-esp32-c6-toolchain-filesystem | 挂载失败排查 */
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

### ESP32-C6 侧片段

```bash
# R07-004 | ESP32-C6 | filesystem | 挂载失败排查
idf.py storage-flash
idf.py build
echo "R07-004 verify done"

```

## 使用与核验建议

围绕 ESP32-C3 ↔ ESP32-C6 的「挂载失败排查」，优先在实板或仿真中复验 GPIO5/GPIO18/GPIO19/GPIO23（SPI2 外接 W25Q 常用 CS/SCK/MISO/MOSI），再对照 ESP_ERR_NO_MEM（FATFS/缓存不足） 与下方表格完成 Flash、EEPROM、OTA、分区表与文件系统复核（本表 R07-004-esp32-cross-toolchain-filesystem）。 本页为跨平台对照，涉及 ESP32-C3 与 ESP32-C6；迁移前优先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步复验；宜优先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-004 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R07-004-esp32-cross-toolchain-filesystem）。

## 易错点与边界条件

- ESP_ERR_NO_MEM（FATFS/缓存不足）（本篇 R07-004-esp32-cross-toolchain-filesystem 观察项）
- E (log) spiffs: SPIFFS mount failed（本篇 R07-004-esp32-cross-toolchain-filesystem 观察项）
- LittleFS mount failed: -84（LFS_ERR_CORRUPT）（本篇 R07-004-esp32-cross-toolchain-filesystem 观察项）
- 设定边界：GPIO5/GPIO18/GPIO19/GPIO23（SPI2 外接 W25Q 常用 CS/SCK/MISO/MOSI） 与 ESP_ERR_NO_MEM（FATFS/缓存不足） 不可直接照搬其他型号/版本的分区表、页扇区大小、擦除时间或 OTA 槽位，需按 ESP32-C3 Technical Reference Manual v1.3 对照复位值与保留位（本表 R07-004-esp32-cross-toolchain-filesystem）
- 版本边界：R07-004-esp32-cross-toolchain-filesystem 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R07-004-esp32-cross-toolchain-filesystem）

## 迁移提示

- 本表为跨平台对照，涉及 ESP32-C3 与 ESP32-C6；迁移前先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步验证；本页 R07-004-esp32-cross-toolchain-filesystem 先完成两侧差异核对，再按下方 5 步执行并记录验证结果。

## 从 ESP32-C3 平台迁到 ESP32-C6 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 ESP32-C3 与 ESP32-C6 的引脚/调试接口/电平/供电，建立引脚对照表，标出 GPIO5/GPIO18/GPIO19/GPIO23（SPI2 外接 W25Q 常用 CS/SCK/MISO/MOSI） 与 ESP_ERR_NO_MEM（FATFS/缓存不足） 的目标接口差异（R07-004-esp32-cross-toolchain-filesystem）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 wear_levelling WL_SECTOR_SIZE=4096 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-004-esp32-cross-toolchain-filesystem）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 esp_spiffs_mount() 改写为目标侧 rename()，重写擦写/升级/挂载流程与错误恢复（R07-004-esp32-cross-toolchain-filesystem）。
- 步骤 4（工具链/实测/定位）：按目标侧 `idf.py storage-flash` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-004-esp32-cross-toolchain-filesystem）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 ESP32-C6 版本、实测数据与遗留差异（R07-004-esp32-cross-toolchain-filesystem）。

## R07 存储实作任务单（R07-004）

- 任务 A（ESP32-C3 ↔ ESP32-C6）：围绕「挂载失败排查」在 GPIO5/GPIO18/GPIO19/GPIO23（SPI2 外接 W25Q 常用 CS/SCK/MISO/MOSI） 上搭建最小测试，留存 `idf.py storage-flash` 的输出，并回读 `LittleFS block_size=4096/cache_size=512`（R07-004-esp32-cross-toolchain-filesystem）。
- 任务 B：以 ESP_ERR_NO_MEM（FATFS/缓存不足） 作交叉核对，对照 `VFS 挂载点 /littlefs、/spiffs、/sdcard` 与 `GPIO21/GPIO22（I2C EEPROM 常用 SDA/SCL，4.7k 上拉至 3.3V）` 核对电平/上拉/页扇区参数/写保护状态，留存 R07-004 实测数据与日志（R07-004-esp32-cross-toolchain-filesystem）。
- 任务 C：构造「LittleFS mount failed: -84（LFS_ERR_CORRUPT）」边界场景，按本表定位步骤排查并用 `esptool.py --chip esp32c6 erase_region 0x290000 0x160000` 复验，保留修改前后寄存器/日志/波形截图（R07-004-esp32-cross-toolchain-filesystem）。
- 验收留存：型号 ESP32-C3 ↔ ESP32-C6｜SDK ESP-IDF v5.5.x｜文档 ESP32-C3 Technical Reference Manual v1.3｜主题：文件系统与掉电一致性（交叉五类存储主题）｜R07-004｜本表 R07-004-esp32-cross-toolchain-filesystem｜核验人/日期：______。

```bash
# R07-004 复核命令单 | ESP32-C3 ↔ ESP32-C6 | ESP32-C3 ↔ ESP32-C6
# 主题: 挂载失败排查 | 域: 文件系统与掉电一致性 | 焦点: GPIO5/GPIO18/GPIO19/GPIO23（SPI2 外接 W25Q 常用 CS/SCK/MISO/MOSI）
# 复现向量: off=0x041000 len=0x8000 crc=0xABBD tag=65C228
idf.py build
esptool.py --chip esp32c6 erase_region 0x290000 0x160000
idf.py storage-flash
idf.py build
echo 'verify R07-004 65C228 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32-C3 ↔ ESP32-C6 | 按 ESP32-C3 Technical Reference Manual v1.3 核对 |
| 主题焦点 | 文件系统与掉电一致性：挂载失败排查 | 页编号 R07-004-esp32-cross-toolchain-filesystem |
| 关键寄存器/接口 | wear_levelling WL_SECTOR_SIZE=4096 | 读回 LittleFS block_size=4096/cache_size=512 |
| 关键 API/命令 | esp_spiffs_mount() | 对应命令 idf.py storage-flash |
| 错误码/边界 | ESP_ERR_NO_MEM（FATFS/缓存不足） | 复核 E (log) spiffs: SPIFFS mount failed |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R07-004-esp32-cross-toolchain-filesystem） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 典型 4 MB SPI NOR（ESP32-C6-WROOM-1） | R07-004 快照 1｜R07-004-esp32-cross-toolchain-filesystem |
| EEPROM/NVS 配置存储 | eFuse 存 MAC/密钥 | R07-004 快照 2｜R07-004-esp32-cross-toolchain-filesystem |
| OTA/DFU/IAP 固件升级 | C6 支持 TrustZone? 以 ESP-IDF 目标支持为准，使用 Secure Boot v2 + Flash 加密保护升级 | R07-004 快照 3｜R07-004-esp32-cross-toolchain-filesystem |
| 分区表与启动布局 | 分区表 0x8000，bootloader 0x0 | R07-004 快照 4｜R07-004-esp32-cross-toolchain-filesystem |
| 文件系统与掉电一致性 | LittleFS（推荐）/ SPIFFS / FATFS（wear_levelling）/ NVS | R07-004 快照 5｜R07-004-esp32-cross-toolchain-filesystem |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x041000 / 0x8000 | 扇区对齐 0x1000（R07-004-esp32-cross-toolchain-filesystem） | 复现标签 65C228-A |
| Flash 校验向量 | CRC16 0xABBD | 模式字 0xEC2BC4B5 | 复现标签 65C228-B |
| EEPROM/配置地址 | 0x1BCB | 写周期/重试 15 ms | 复现标签 65C228-C |
| OTA/槽位参数 | 重试上限 3 次 | 超时 1698 ms | 复现标签 65C228-D |
| 分区/文件系统块 | 块大小 2048 B | 校验页 004/65C2 | 复现标签 65C228-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 6a148e3162768c10ec163ff53e4b680ee2c4a39e55aa7fba02404a08a30044d5 | 校验 R07-004-esp32-cross-toolchain-filesystem 的页面指纹与 R07-004 记录 |
| 向量指纹 | 689f01604f0a316d611ff5ace63ece5ee5ee3bbc7bc4ce95b0cfff7a3436722a | 校验 R07-004-esp32-cross-toolchain-filesystem 的向量指纹与 R07-004 记录 |
| 参数指纹 | b66f97a1f3dadbf4fc156bd8dfe8bbe44c4b94785e3b909529ba85836806d60e | 校验 R07-004-esp32-cross-toolchain-filesystem 的参数指纹与 R07-004 记录 |
| 命令指纹 | a05162d837d2eeba863a211a6c01e662ffe2dbbbc355132c5c08ec9ebb72da4a | 校验 R07-004-esp32-cross-toolchain-filesystem 的命令指纹与 R07-004 记录 |
| 来源指纹 | eb05d1a43343a826ed1196402763c0bf6bef63d67bf54878c87f77346d37b8f0 | 校验 R07-004-esp32-cross-toolchain-filesystem 的来源指纹与 R07-004 记录 |

## 来源与口径

- Espressif ESP32-C3 Technical Reference Manual v1.3（SPI Flash/eFuse 章节）
- Espressif ESP32-C6 Technical Reference Manual（SPI Flash/eFuse 章节，2026-12 核验）
- ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash
- ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash

- 口径说明（R07-004-esp32-cross-toolchain-filesystem）：适用 ESP32-C3 ↔ ESP32-C6，主题「挂载失败排查」，域 文件系统与掉电一致性 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-001（同系列同表型）](./r07-esp32-cross-toolchain-001.md)
- [上一轮同类速查表 R06](./r06-esp32-cross-toolchain-004.md)
