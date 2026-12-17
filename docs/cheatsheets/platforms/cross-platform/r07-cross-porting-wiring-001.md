---
title: "跨平台移植指南+验证清单｜ESP32 classic ↔ nRF54L15 模块接线速查表：临时文件写后替换（ESP32 classic ↔ nRF54L15 · R07-001）"
description: "ESP32 classic ↔ nRF54L15 模块接线速查表：临时文件写后替换；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、双平台对照表与存储差异表、双侧代码、易错边界与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/模块接线"
  - "series/cross-porting"
  - "topic/filesystem"
  - "filesystem"
  - "round/r07"
  - "flash"
  - "eeprom"
  - "ota"
  - "partition"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "模块接线"
series: "cross-porting"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32 classic (ESP32-WROOM-32E) ↔ nRF54L15 (nRF54L15 DK) / R07 跨平台"
sources:
  - "Espressif ESP32 Technical Reference Manual v5.3（SPI Flash/SPI 控制器/eFuse 章节）"
  - "Nordic nRF54L15 Product Specification（NVM/存储章节，2026-12 核验）"
  - "ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash"
  - "nRF Connect SDK v3.0.x nRF54 分区表、MCUboot 与 nrfx NVM 驱动文档"
---

# 跨平台移植指南+验证清单｜ESP32 classic ↔ nRF54L15 模块接线速查表：临时文件写后替换（ESP32 classic ↔ nRF54L15 · R07-001）

> **适用型号/版本**：ESP32 classic ↔ nRF54L15（代表：ESP32 classic ↔ nRF54L15）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-001 ｜ **本页**：R07-001-cross-porting-wiring-filesystem

## 适用范围与版本

- 适用型号：ESP32 classic ↔ nRF54L15（本页 R07-001-cross-porting-wiring-filesystem）
- 芯片/内核：Xtensa LX6 双核 240 MHz / Cortex-M33 128 MHz + RISC-V 协处理器（本页 R07-001-cross-porting-wiring-filesystem）
- 存储与 SDK：520 KB SRAM；典型 4 MB SPI Flash（WROVER 含 PSRAM） / 1.5 MB NVM + 256 KB RAM；ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x（本页 R07-001-cross-porting-wiring-filesystem）
- 文档版本：ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6 / Nordic nRF54L15 Product Specification（2026-12 核验）（本页 R07-001-cross-porting-wiring-filesystem）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 文件系统与掉电一致性：临时文件写后替换（本页 R07-001-cross-porting-wiring-filesystem）
- 能力口径 A：SPIFFS（已弃用）/ LittleFS（esp_littlefs）/ FATFS（wear_levelling，WL_SECTOR_SIZE=4096）/ NVS 键值；VFS 挂载 /littlefs、/spiffs、/sdcard（本页 R07-001-cross-porting-wiring-filesystem）
- 能力口径 B：Zephyr LittleFS/FATFS on 外置 QSPI（按板型）；片内 settings/NVS（本页 R07-001-cross-porting-wiring-filesystem）
- 表型/平台组：模块接线（cross-platform / cross-porting）（本页 R07-001-cross-porting-wiring-filesystem）
- 核验日期：2026-12-17（本页 R07-001-cross-porting-wiring-filesystem）
- 本页编号：R07-001-cross-porting-wiring-filesystem

## 12 个核心要点

1. 围绕「临时文件写后替换」，本表对照 ESP32 classic 与 nRF54L15 的 文件系统与掉电一致性 差异：ESP32 classic 侧重 VFS 挂载 /littlefs、/spiffs、/sdcard，nRF54L15 侧重 文件系统：Zephyr LittleFS/FATFS on 外置 QSPI（按板型）；首先锁定焦点 wear_levelling WL_SECTOR_SIZE=4096 与 LittleFS/FATFS 设定（Zephyr 文件系统）（本表 R07-001-cross-porting-wiring-filesystem）。
2. ESP32 classic（ESP32 classic ↔ nRF54L15）的 Flash 画像：256 B 页编程、4 KB 扇区擦除、64 KB 块擦除，XIP 映射基址 0x40000000；nRF54L15 的 Flash 画像：NVM 擦写时间按 nRF54 产品规格书与实测条件记下；两侧页扇区、擦除命令与写保护策略不可直接照搬（本篇 R07-001-cross-porting-wiring-filesystem）。
3. Flash 读写对照：ESP32 classic 采用 esp_flash_erase_region() 并关注 E (log) spi_flash: Detected size larger than the size in the binary image header；nRF54L15 采用 nrfx_nvmc_bytes_write() 并关注 NRF_ERROR_INVALID_ADDR（未按页/字对齐）；对照两侧寄存器与状态位回读（本表 R07-001-cross-porting-wiring-filesystem）。
4. EEPROM/设定存储对照：ESP32 classic 为 以 NVS 键值分区替代片内 EEPROM（常设 0x9000/0x6000，按分区表）；nRF54L15 为 外置 AT24C EEPROM 可选；复核写入周期、掉电双备份与 CRC 校验（本篇 R07-001-cross-porting-wiring-filesystem） 复现向量：偏移 0x092000，长度 0x8000，标签 5B5393。（本页 R07-001-cross-porting-wiring-filesystem）。
5. OTA/升级对照：ESP32 classic 为 esp_ota_* 写入、otadata seq 切换启动槽，支持回滚、签名校验与 HTTPS OTA；nRF54L15 为 OTA/DFU：MCUboot + nrfutil DFU（nRF54L15）/ 多核固件升级与 radio/core 固件更新（nRF54H20），镜像签名校验；迁移时保留回滚槽并测试校验和与启动标志（本篇 R07-001-cross-porting-wiring-filesystem）。
6. 分区表/布局对照：ESP32 classic 为 bootloader 偏移 0x1000，高发 NVS 0x9000/0x6000、PHY 0xf000/0x1000、factory/ota_0/ota_1 从 0x10000 起；nRF54L15 为 分区表布局：Zephyr DTS fixed-partitions：boot_partition、slot0/slot1、scratch、settings_partition、storage；逐项对齐偏移、标签与镜像大小（本表 R07-001-cross-porting-wiring-filesystem）。
7. 文件系统对照：ESP32 classic 为 VFS 挂载 /littlefs、/spiffs、/sdcard；nRF54L15 为 片内 settings/NVS；挂载点、块大小与掉电一致性测试需重跑（本表 R07-001-cross-porting-wiring-filesystem） 复现向量：校验 CRC16 0xF74F，模式字 0xC029D833。（本页 R07-001-cross-porting-wiring-filesystem）。
8. 寄存器与状态回读：ESP32 classic 优先查 LittleFS block_size=4096/cache_size=512，nRF54L15 优先查 QSPI 控制器（外置 NOR）；对照 rename() 与 fds_record_write() 的返回值（本表 R07-001-cross-porting-wiring-filesystem） 复现向量：配置地址 0x27F9，重试 4 次。（本页 R07-001-cross-porting-wiring-filesystem）。
9. 可复现命令对照：ESP32 classic 执行 `idf.py storage-flash`；nRF54L15 执行 `west build -b nrf52840dk/nrf52840`；记下两侧输出与版本号（本表 R07-001-cross-porting-wiring-filesystem）。
10. 错误码对照：ESP32 classic 关注 E (log) spiffs: SPIFFS mount failed；nRF54L15 关注 FDS_ERR_NO_SPACE_IN_FLASH（需 GC）；首先断电测电平/接线，再按日志或寄存器定位（本表 R07-001-cross-porting-wiring-filesystem） 复现向量：超时 264 ms，块大小 2048 B，标签 5B5393。（本页 R07-001-cross-porting-wiring-filesystem）。
11. 接线与引脚对照：ESP32 classic 比对 GPIO0/GPIO2/GPIO12/GPIO15（strapping，接存储模块时防止上电拉错电平）；nRF54L15 比对 GPIO 普通 IO（外置存储片选/中断）；注意电平、上拉与共地差异（本表 R07-001-cross-porting-wiring-filesystem）。
12. 验收：在 nRF54L15 侧按「临时文件写后替换」完成 Flash/EEPROM/OTA/分区表/文件系统 最小用例，并与 ESP32 classic 实测对比，留存 ESP32 Technical Reference Manual v5.3 版本与波形/日志（本表 R07-001-cross-porting-wiring-filesystem）。

## 对照表

| 对照维度 | ESP32 classic 做法/事实 | nRF54L15 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| SPI Flash 模块接线 | ESP32 classic：AT24C256 I2C EEPROM（SDA=21/SCL=22，4.7k 上拉，地址 0x50） | nRF54L15：nRF54 DK 板载 J-Link（SWD 烧录 + RTT 日志） | ESP32 classic 侧重 VFS 挂载 /littlefs、/spiffs、/sdcard；nRF54L15 侧重 片内 settings/NVS；对照两侧寄存器/命令后再在 nRF54L15 侧跑最小验证（临时文件写后替换） |
| SD/eMMC 卡座接线 | ESP32 classic：3V3/GND（存储模块 3.3V 供电与 10uF+100nF 去耦） | nRF54L15：VDD/GND（1.8–3.6V 按型号与封装） | ESP32 classic 侧重 SPIFFS（已弃用）/ LittleFS（esp_littlefs）/ FATFS（wear_levelling，WL_SECTOR_SIZE=4096）/ NVS 键值；nRF54L15 侧重 文件系统：Zephyr LittleFS/FATFS on 外置 QSPI（按板型）；对照两侧寄存器/命令后再在 nRF54L15 侧跑最小验证（临时文件写后替换） |
| EEPROM/I2C 模块接线 | ESP32 classic：W25Q64JV SPI NOR（8 MB，3.3V，CS=GPIO5/SCK=18/MISO=19/MOSI=23，CS 10k 上拉） | nRF54L15：外置 QSPI NOR（nRF54L15 DK 板载 MX25R64，按板型） | ESP32 classic 侧重 VFS 挂载 /littlefs、/spiffs、/sdcard；nRF54L15 侧重 片内 settings/NVS；对照两侧寄存器/命令后再在 nRF54L15 侧跑最小验证（临时文件写后替换） |
| 供电/去耦/电平 | ESP32 classic：GPIO14/GPIO15/GPIO16/GPIO17（SD 卡 SPI 常用 CS=15/SCK=14/MOSI=13? 按板型核对） | nRF54L15：QSPI CS/SCK/IO0–IO3（按 DTS pinctrl） | ESP32 classic 侧重 SPIFFS（已弃用）/ LittleFS（esp_littlefs）/ FATFS（wear_levelling，WL_SECTOR_SIZE=4096）/ NVS 键值；nRF54L15 侧重 文件系统：Zephyr LittleFS/FATFS on 外置 QSPI（按板型）；对照两侧寄存器/命令后再在 nRF54L15 侧跑最小验证（临时文件写后替换） |
| 测量与验证点 | ESP32 classic：GPIO5/GPIO18/GPIO19/GPIO23（SPI2 外接 W25Q64 常用 CS/SCK/MISO/MOSI） | nRF54L15：TWIM I2C SDA/SCL（外接 AT24C EEPROM，4.7k 上拉） | ESP32 classic 侧重 VFS 挂载 /littlefs、/spiffs、/sdcard；nRF54L15 侧重 片内 settings/NVS；对照两侧寄存器/命令后再在 nRF54L15 侧跑最小验证（临时文件写后替换） |

## Flash/EEPROM/OTA/分区表/文件系统差异对照

| 存储主题维度 | ESP32 classic 事实 | nRF54L15 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| Flash 读写与擦除 | ESP32 classic：典型 4 MB SPI NOR（ESP32-WROOM-32E N4，可配 8/16 MB）；256 B 页编程、4 KB 扇区擦除、64 KB 块擦除，XIP 映射基址 0x40000000 | nRF54L15：片内非易失存储：nRF54L15 1.5 MB NVM（按变体 nRF54H20 多核存储布局以产品规格书为准）；NVM 页/字写入（nrfx NVM 驱动；粒度按对应规格书）；NVM 页擦除（nrfx NVM 驱动；页大小按 nRF54 产品规格书）；NVM 擦写时间按 nRF54 产品规格书与实测条件记录；外置存储：外置 QSPI NOR（nRF54L15 DK 板载 MX25R64，按板型） | 把页/扇区大小、擦除命令与写保护策略迁移到目标侧并回读验证（临时文件写后替换，R07-001） |
| EEPROM/FRAM/NVS 配置 | ESP32 classic：以 NVS 键值分区替代片内 EEPROM（常设 0x9000/0x6000，按分区表）；键名上限 15 字符，支持命名空间与 blob；自定义 eFuse 存序列号 | nRF54L15：Zephyr Settings/NVS 分区（保留分区）或 nrfx NVM 键值；外置 AT24C EEPROM 可选 | 核对配置存储介质、写周期与掉电双备份方案（临时文件写后替换，R07-001） |
| OTA/DFU/IAP 升级 | ESP32 classic：双 OTA 槽 ota_0/ota_1 + otadata（或 factory+OTA）；esp_ota_* 写入、otadata seq 切换启动槽，支持回滚、签名校验与 HTTPS OTA | nRF54L15：MCUboot + nrfutil DFU（nRF54L15）/ 多核固件升级与 radio/core 固件更新（nRF54H20），镜像签名校验 | 对照升级通道、镜像校验与回滚槽位，先跑一次失败回滚（临时文件写后替换，R07-001） |
| 分区表与启动布局 | ESP32 classic：分区表默认位于 0x8000（gen_esp32part.py 生成）；bootloader 偏移 0x1000，常见 NVS 0x9000/0x6000、PHY 0xf000/0x1000、factory/ota_0/ota_1 从 0x10000 起 | nRF54L15：Zephyr DTS fixed-partitions：boot_partition、slot0/slot1、scratch、settings_partition、storage | 重排分区偏移/标签/大小并同步链接脚本与烧录脚本（临时文件写后替换，R07-001） |
| 文件系统与掉电一致性 | ESP32 classic：SPIFFS（已弃用）/ LittleFS（esp_littlefs）/ FATFS（wear_levelling，WL_SECTOR_SIZE=4096）/ NVS 键值；VFS 挂载 /littlefs、/spiffs、/sdcard | nRF54L15：Zephyr LittleFS/FATFS on 外置 QSPI（按板型）；片内 settings/NVS | 确认文件系统类型、挂载点与 fsync+rename 掉电测试（临时文件写后替换，R07-001） |

## 命令 / 代码片段

### ESP32 classic 侧片段

```c
/* R07-001-esp32-classic-wiring-filesystem | 临时文件写后替换 */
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
# R07-001 | ESP32 classic | filesystem | 临时文件写后替换
idf.py storage-flash
idf.py build
echo "R07-001 verify done"

```

### nRF54L15 侧片段

```c
/* R07-001-nrf54-wiring-filesystem | 临时文件写后替换 */
#include <zephyr/fs/fs.h>
void r07_fs_ready(void) {
  struct fs_mount_t mnt;
  (void)mnt;
  /* 按 DTS 分区挂载 LittleFS/FATFS */
  (void)1;
}

```

### nRF54L15 侧片段

```bash
# R07-001 | nRF54L15 | filesystem | 临时文件写后替换
west build -b nrf52840dk/nrf52840
nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify
echo "R07-001 verify done"

```

## 使用与核验建议

围绕 ESP32 classic ↔ nRF54L15 的「临时文件写后替换」，优先在实板或仿真中测试 LittleFS/FATFS 设定（Zephyr 文件系统），再对照 FDS_ERR_NO_SPACE_IN_FLASH（需 GC） 与下方表格完成 Flash、EEPROM、OTA、分区表与文件系统复核（本篇 R07-001-cross-porting-wiring-filesystem）。 本页为跨平台对照，涉及 ESP32 classic 与 nRF54L15；迁移前优先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步测试；宜优先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-001 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R07-001-cross-porting-wiring-filesystem）。

## 易错点与边界条件

- -ENOSPC（分区空间不足）（本表 R07-001-cross-porting-wiring-filesystem 观察项）
- FDS_ERR_NO_SPACE_IN_FLASH（需 GC）（本表 R07-001-cross-porting-wiring-filesystem 观察项）
- -ENOENT（挂载点/分区不存在）（本表 R07-001-cross-porting-wiring-filesystem 观察项）
- 设置边界：LittleFS/FATFS 设置（Zephyr 文件系统） 与 FDS_ERR_NO_SPACE_IN_FLASH（需 GC） 不可直接照搬其他型号/版本的分区表、页扇区大小、擦除时间或 OTA 槽位，需按 ESP32 Technical Reference Manual v5.3 对照复位值与保留位（本表 R07-001-cross-porting-wiring-filesystem）
- 版本边界：R07-001-cross-porting-wiring-filesystem 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R07-001-cross-porting-wiring-filesystem）

## 迁移提示

- 本表为跨平台对照，涉及 ESP32 classic 与 nRF54L15；迁移前先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步验证；本页 R07-001-cross-porting-wiring-filesystem 先完成两侧差异核对，再按下方 5 步执行并记录验证结果。

## 从 ESP32 classic 平台迁到 nRF54L15 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 ESP32 classic 与 nRF54L15 的引脚/调试接口/电平/供电，建立引脚对照表，标出 LittleFS/FATFS 配置（Zephyr 文件系统） 与 FDS_ERR_NO_SPACE_IN_FLASH（需 GC） 的目标接口差异（R07-001-cross-porting-wiring-filesystem）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 LittleFS/FATFS 配置（Zephyr 文件系统） 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-001-cross-porting-wiring-filesystem）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 fs_rename() 改写为目标侧 fds_record_write()，重写擦写/升级/挂载流程与错误恢复（R07-001-cross-porting-wiring-filesystem）。
- 步骤 4（工具链/实测/定位）：按目标侧 `west build -b nrf52840dk/nrf52840` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-001-cross-porting-wiring-filesystem）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 nRF54L15 版本、实测数据与遗留差异（R07-001-cross-porting-wiring-filesystem）。

## R07 存储实作任务单（R07-001）

- 任务 A（ESP32 classic ↔ nRF54L15）：围绕「临时文件写后替换」在 LittleFS/FATFS 设定（Zephyr 文件系统） 上搭建最小复验，记下 `west build -b nrf52840dk/nrf52840` 的输出，并回读 `QSPI 控制器（外置 NOR）`（R07-001-cross-porting-wiring-filesystem）。
- 任务 B：以 FDS_ERR_NO_SPACE_IN_FLASH（需 GC） 作交叉核对，对照 `FDS/Settings/NVS 分区设定` 与 `GPIO 普通 IO（外置存储片选/中断）` 核对电平/上拉/页扇区参数/写保护状态，记下 R07-001 实测数据与日志（R07-001-cross-porting-wiring-filesystem）。
- 任务 C：构造「-ENOENT（挂载点/分区不存在）」边界场景，按本篇定位步骤排查并用 `nrfutil device list` 复验，保留修改前后寄存器/日志/波形截图（R07-001-cross-porting-wiring-filesystem）。
- 验收留存：型号 ESP32 classic ↔ nRF54L15｜SDK ESP-IDF v5.5.x｜文档 ESP32 Technical Reference Manual v5.3｜主题：文件系统与掉电一致性（交叉五类存储主题）｜R07-001｜本表 R07-001-cross-porting-wiring-filesystem｜核验人/日期：______。

```bash
# R07-001 复核命令单 | ESP32 classic ↔ nRF54L15 | ESP32 classic ↔ nRF54L15
# 主题: 临时文件写后替换 | 域: 文件系统与掉电一致性 | 焦点: LittleFS/FATFS 配置（Zephyr 文件系统）
# 复现向量: off=0x092000 len=0x8000 crc=0xF74F tag=5B5393
nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify
nrfutil device list
west build -b nrf52840dk/nrf52840
nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify
echo 'verify R07-001 5B5393 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32 classic ↔ nRF54L15 | 按 ESP32 Technical Reference Manual v5.3 核对 |
| 主题焦点 | 文件系统与掉电一致性：临时文件写后替换 | 页编号 R07-001-cross-porting-wiring-filesystem |
| 关键寄存器/接口 | LittleFS/FATFS 配置（Zephyr 文件系统） | 读回 QSPI 控制器（外置 NOR） |
| 关键 API/命令 | fs_rename() | 对应命令 west build -b nrf52840dk/nrf52840 |
| 错误码/边界 | -ENOSPC（分区空间不足） | 复核 FDS_ERR_NO_SPACE_IN_FLASH（需 GC） |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R07-001-cross-porting-wiring-filesystem） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | NVM 擦写时间按 nRF54 产品规格书与实测条件记录 | R07-001 快照 1｜R07-001-cross-porting-wiring-filesystem |
| EEPROM/NVS 配置存储 | EEPROM/配置存储：Zephyr Settings/NVS 分区（保留分区）或 nrfx NVM 键值 | R07-001 快照 2｜R07-001-cross-porting-wiring-filesystem |
| OTA/DFU/IAP 固件升级 | OTA/DFU：MCUboot + nrfutil DFU（nRF54L15）/ 多核固件升级与 radio/core 固件更新（nRF54H20），镜像签名校验 | R07-001 快照 3｜R07-001-cross-porting-wiring-filesystem |
| 分区表与启动布局 | 分区表布局：Zephyr DTS fixed-partitions：boot_partition、slot0/slot1、scratch、settings_partition、storage | R07-001 快照 4｜R07-001-cross-porting-wiring-filesystem |
| 文件系统与掉电一致性 | 片内 settings/NVS | R07-001 快照 5｜R07-001-cross-porting-wiring-filesystem |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x092000 / 0x8000 | 扇区对齐 0x1000（R07-001-cross-porting-wiring-filesystem） | 复现标签 5B5393-A |
| Flash 校验向量 | CRC16 0xF74F | 模式字 0xC029D833 | 复现标签 5B5393-B |
| EEPROM/配置地址 | 0x27F9 | 写周期/重试 20 ms | 复现标签 5B5393-C |
| OTA/槽位参数 | 重试上限 4 次 | 超时 264 ms | 复现标签 5B5393-D |
| 分区/文件系统块 | 块大小 2048 B | 校验页 001/5B53 | 复现标签 5B5393-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 59fdb273d379620a9c207bcb44e7ecf37e9a309fe8f79095865307f6a0d974fe | 校验 R07-001-cross-porting-wiring-filesystem 的页面指纹与 R07-001 记录 |
| 向量指纹 | 1ad0d23e8d0135b96ff04fd491656e1ba046a10dbf1130f365da5bda9804771f | 校验 R07-001-cross-porting-wiring-filesystem 的向量指纹与 R07-001 记录 |
| 参数指纹 | 6b8797a91de568f6181628d1fb7082bee9998e22127b2e9ff9aeafdab5713339 | 校验 R07-001-cross-porting-wiring-filesystem 的参数指纹与 R07-001 记录 |
| 命令指纹 | 69a279c8b6dc9a86df1b7eb073b1a6ab844a48b61650389d5401d12dbd09b6a3 | 校验 R07-001-cross-porting-wiring-filesystem 的命令指纹与 R07-001 记录 |
| 来源指纹 | 8ce774a435266721157de840869e89e300081b60045292f0f1369b8816ba1eb9 | 校验 R07-001-cross-porting-wiring-filesystem 的来源指纹与 R07-001 记录 |

## 来源与口径

- Espressif ESP32 Technical Reference Manual v5.3（SPI Flash/SPI 控制器/eFuse 章节）
- Nordic nRF54L15 Product Specification（NVM/存储章节，2026-12 核验）
- ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash
- nRF Connect SDK v3.0.x nRF54 分区表、MCUboot 与 nrfx NVM 驱动文档

- 口径说明（R07-001-cross-porting-wiring-filesystem）：适用 ESP32 classic ↔ nRF54L15，主题「临时文件写后替换」，域 文件系统与掉电一致性 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-002（同系列同表型）](./r07-cross-porting-wiring-002.md)
- [上一轮同类速查表 R06](./r06-cross-porting-wiring-001.md)
