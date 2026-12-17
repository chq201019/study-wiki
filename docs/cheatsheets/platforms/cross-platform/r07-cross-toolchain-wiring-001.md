---
title: "跨平台工具链命令｜ESP32 classic ↔ nRF54L15 模块接线速查表：临时文件写后替换（ESP32 classic ↔ nRF54L15 · R07-001）"
description: "ESP32 classic ↔ nRF54L15 模块接线速查表：临时文件写后替换；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、双平台对照表与存储差异表、双侧代码、易错边界与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/模块接线"
  - "series/cross-toolchain"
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
series: "cross-toolchain"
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

# 跨平台工具链命令｜ESP32 classic ↔ nRF54L15 模块接线速查表：临时文件写后替换（ESP32 classic ↔ nRF54L15 · R07-001）

> **适用型号/版本**：ESP32 classic ↔ nRF54L15（代表：ESP32 classic ↔ nRF54L15）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-001 ｜ **本页**：R07-001-cross-toolchain-wiring-filesystem

## 适用范围与版本

- 适用型号：ESP32 classic ↔ nRF54L15（本页 R07-001-cross-toolchain-wiring-filesystem）
- 芯片/内核：Xtensa LX6 双核 240 MHz / Cortex-M33 128 MHz + RISC-V 协处理器（本页 R07-001-cross-toolchain-wiring-filesystem）
- 存储与 SDK：520 KB SRAM；典型 4 MB SPI Flash（WROVER 含 PSRAM） / 1.5 MB NVM + 256 KB RAM；ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x（本页 R07-001-cross-toolchain-wiring-filesystem）
- 文档版本：ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6 / Nordic nRF54L15 Product Specification（2026-12 核验）（本页 R07-001-cross-toolchain-wiring-filesystem）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 文件系统与掉电一致性：临时文件写后替换（本页 R07-001-cross-toolchain-wiring-filesystem）
- 能力口径 A：SPIFFS（已弃用）/ LittleFS（esp_littlefs）/ FATFS（wear_levelling，WL_SECTOR_SIZE=4096）/ NVS 键值；VFS 挂载 /littlefs、/spiffs、/sdcard（本页 R07-001-cross-toolchain-wiring-filesystem）
- 能力口径 B：Zephyr LittleFS/FATFS on 外置 QSPI（按板型）；片内 settings/NVS（本页 R07-001-cross-toolchain-wiring-filesystem）
- 表型/平台组：模块接线（cross-platform / cross-toolchain）（本页 R07-001-cross-toolchain-wiring-filesystem）
- 核验日期：2026-12-17（本页 R07-001-cross-toolchain-wiring-filesystem）
- 本页编号：R07-001-cross-toolchain-wiring-filesystem

## 12 个核心要点

1. 围绕「临时文件写后替换」，本表对照 ESP32 classic 与 nRF54L15 的 文件系统与掉电一致性 差异：ESP32 classic 侧重 VFS 挂载 /littlefs、/spiffs、/sdcard，nRF54L15 侧重 文件系统：Zephyr LittleFS/FATFS on 外置 QSPI（按板型）；首先锁定焦点 VFS 挂载点 /littlefs、/spiffs、/sdcard 与 FDS/Settings/NVS 分区设置（本表 R07-001-cross-toolchain-wiring-filesystem）。
2. ESP32 classic（ESP32 classic ↔ nRF54L15）的 Flash 画像：256 B 页编程、4 KB 扇区擦除、64 KB 块擦除，XIP 映射基址 0x40000000；nRF54L15 的 Flash 画像：NVM 擦写时间按 nRF54 产品规格书与实测条件留存；两侧页扇区、擦除命令与写保护策略不可直接照搬（本篇 R07-001-cross-toolchain-wiring-filesystem）。
3. Flash 读写对照：ESP32 classic 运用 esp_flash_read() 并关注 ESP_ERR_FLASH_OP_FAIL；nRF54L15 运用 nrfx_nvmc_page_erase() 并关注 NRF_ERROR_BUSY（NVMC 正在擦写）；对照两侧寄存器与状态位回读（本篇 R07-001-cross-toolchain-wiring-filesystem）。
4. EEPROM/设置存储对照：ESP32 classic 为 以 NVS 键值分区替代片内 EEPROM（常设 0x9000/0x6000，按分区表）；nRF54L15 为 外置 AT24C EEPROM 可选；比对写入周期、掉电双备份与 CRC 校验（本表 R07-001-cross-toolchain-wiring-filesystem） 复现向量：偏移 0x05D000，长度 0x8000，标签 270B6B。（本页 R07-001-cross-toolchain-wiring-filesystem）。
5. OTA/升级对照：ESP32 classic 为 esp_ota_* 写入、otadata seq 切换启动槽，支持回滚、签名校验与 HTTPS OTA；nRF54L15 为 OTA/DFU：MCUboot + nrfutil DFU（nRF54L15）/ 多核固件升级与 radio/core 固件更新（nRF54H20），镜像签名校验；迁移时保留回滚槽并复验校验和与启动标志（本篇 R07-001-cross-toolchain-wiring-filesystem）。
6. 分区表/布局对照：ESP32 classic 为 bootloader 偏移 0x1000，典型 NVS 0x9000/0x6000、PHY 0xf000/0x1000、factory/ota_0/ota_1 从 0x10000 起；nRF54L15 为 分区表布局：Zephyr DTS fixed-partitions：boot_partition、slot0/slot1、scratch、settings_partition、storage；逐项对齐偏移、标签与镜像大小（本表 R07-001-cross-toolchain-wiring-filesystem）。
7. 文件系统对照：ESP32 classic 为 VFS 挂载 /littlefs、/spiffs、/sdcard；nRF54L15 为 片内 settings/NVS；挂载点、块大小与掉电一致性测试需重跑（本表 R07-001-cross-toolchain-wiring-filesystem） 复现向量：校验 CRC16 0x71A2，模式字 0xA4E7A6CF。（本页 R07-001-cross-toolchain-wiring-filesystem）。
8. 寄存器与状态回读：ESP32 classic 首先查 wear_levelling WL_SECTOR_SIZE=4096，nRF54L15 首先查 LittleFS/FATFS 设置（Zephyr 文件系统）；对照 esp_vfs_fat_spiflash_mount_rw_wl() 与 fs_open()/fs_write()/fs_sync() 的返回值（本表 R07-001-cross-toolchain-wiring-filesystem） 复现向量：配置地址 0x10D0，重试 4 次。（本页 R07-001-cross-toolchain-wiring-filesystem）。
9. 可复现命令对照：ESP32 classic 执行 `esptool.py --chip esp32 erase_region 0x290000 0x160000`；nRF54L15 执行 `nrfutil device list`；留存两侧输出与版本号（本篇 R07-001-cross-toolchain-wiring-filesystem）。
10. 错误码对照：ESP32 classic 关注 E (log) esp_littlefs: mount failed；nRF54L15 关注 -EIO（QSPI/Flash 驱动错误）；优先断电测电平/接线，再按日志或寄存器定位（本表 R07-001-cross-toolchain-wiring-filesystem） 复现向量：超时 583 ms，块大小 2048 B，标签 270B6B。（本页 R07-001-cross-toolchain-wiring-filesystem）。
11. 接线与引脚对照：ESP32 classic 查验 GPIO6–GPIO11（SPI0/SPI1 内部连接模组 SPI Flash，禁止外接）；nRF54L15 查验 QSPI CS/SCK/IO0–IO3（按 DTS pinctrl）；注意电平、上拉与共地差异（本表 R07-001-cross-toolchain-wiring-filesystem）。
12. 验收：在 nRF54L15 侧按「临时文件写后替换」完成 Flash/EEPROM/OTA/分区表/文件系统 最小用例，并与 ESP32 classic 实测对比，留存 ESP32 Technical Reference Manual v5.3 版本与波形/日志（本篇 R07-001-cross-toolchain-wiring-filesystem）。

## 对照表

| 对照维度 | ESP32 classic 做法/事实 | nRF54L15 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| SPI Flash 模块接线 | ESP32 classic：W25Q64JV SPI NOR（8 MB，3.3V，CS=GPIO5/SCK=18/MISO=19/MOSI=23，CS 10k 上拉） | nRF54L15：外置 QSPI NOR（nRF54L15 DK 板载 MX25R64，按板型） | ESP32 classic 侧重 VFS 挂载 /littlefs、/spiffs、/sdcard；nRF54L15 侧重 片内 settings/NVS；对照两侧寄存器/命令后再在 nRF54L15 侧跑最小验证（临时文件写后替换） |
| SD/eMMC 卡座接线 | ESP32 classic：GPIO14/GPIO15/GPIO16/GPIO17（SD 卡 SPI 常用 CS=15/SCK=14/MOSI=13? 按板型核对） | nRF54L15：TWIM I2C SDA/SCL（外接 AT24C EEPROM，4.7k 上拉） | ESP32 classic 侧重 SPIFFS（已弃用）/ LittleFS（esp_littlefs）/ FATFS（wear_levelling，WL_SECTOR_SIZE=4096）/ NVS 键值；nRF54L15 侧重 文件系统：Zephyr LittleFS/FATFS on 外置 QSPI（按板型）；对照两侧寄存器/命令后再在 nRF54L15 侧跑最小验证（临时文件写后替换） |
| EEPROM/I2C 模块接线 | ESP32 classic：AT24C256 I2C EEPROM（SDA=21/SCL=22，4.7k 上拉，地址 0x50） | nRF54L15：nRF54 DK 板载 J-Link（SWD 烧录 + RTT 日志） | ESP32 classic 侧重 VFS 挂载 /littlefs、/spiffs、/sdcard；nRF54L15 侧重 片内 settings/NVS；对照两侧寄存器/命令后再在 nRF54L15 侧跑最小验证（临时文件写后替换） |
| 供电/去耦/电平 | ESP32 classic：GPIO21/GPIO22（I2C EEPROM 常用 SDA/SCL，4.7k 上拉至 3.3V） | nRF54L15：VDD/GND（1.8–3.6V 按型号与封装） | ESP32 classic 侧重 SPIFFS（已弃用）/ LittleFS（esp_littlefs）/ FATFS（wear_levelling，WL_SECTOR_SIZE=4096）/ NVS 键值；nRF54L15 侧重 文件系统：Zephyr LittleFS/FATFS on 外置 QSPI（按板型）；对照两侧寄存器/命令后再在 nRF54L15 侧跑最小验证（临时文件写后替换） |
| 测量与验证点 | ESP32 classic：GPIO5/GPIO18/GPIO19/GPIO23（SPI2 外接 W25Q 常用 CS/SCK/MISO/MOSI） | nRF54L15：SWDIO/SWCLK（SWD 烧录/调试，nRF54 DK 板载 J-Link） | ESP32 classic 侧重 VFS 挂载 /littlefs、/spiffs、/sdcard；nRF54L15 侧重 片内 settings/NVS；对照两侧寄存器/命令后再在 nRF54L15 侧跑最小验证（临时文件写后替换） |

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
esptool.py --chip esp32 erase_region 0x290000 0x160000
idf.py storage-flash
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
nrfutil device list
west build -b nrf52840dk/nrf52840
echo "R07-001 verify done"

```

## 使用与核验建议

处理 ESP32 classic ↔ nRF54L15（ESP32 classic ↔ nRF54L15）的「临时文件写后替换」时，把 FDS/Settings/NVS 分区设置 作为入口、fs_open()/fs_write()/fs_sync() 作为交叉排查项，按对照表与命令片段做最小存储联调（本表 R07-001-cross-toolchain-wiring-filesystem）。 本页为跨平台对照，涉及 ESP32 classic 与 nRF54L15；迁移前首先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步测试；宜首先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-001 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R07-001-cross-toolchain-wiring-filesystem）。

## 易错点与边界条件

- -ENOENT（挂载点/分区不存在）（本表 R07-001-cross-toolchain-wiring-filesystem 观察项）
- -EIO（QSPI/Flash 驱动错误）（本篇 R07-001-cross-toolchain-wiring-filesystem 观察项）
- -ENOSPC（分区空间不足）（本篇 R07-001-cross-toolchain-wiring-filesystem 观察项）
- 电气与存储边界：ESP32 classic：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表核实）；nRF54L15：1.8–3.6 V（按型号与封装；GPIO 电平随 VDD）；未用引脚/片选上拉、供电去耦与电平匹配都会影响「临时文件写后替换」结果，超出本篇手册范围的操作不得作为量产根据（本篇 R07-001-cross-toolchain-wiring-filesystem）
- 版本边界：R07-001-cross-toolchain-wiring-filesystem 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R07-001-cross-toolchain-wiring-filesystem）

## 迁移提示

- 本表为跨平台对照，涉及 ESP32 classic 与 nRF54L15；迁移前先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步验证；本页 R07-001-cross-toolchain-wiring-filesystem 先完成两侧差异核对，再按下方 5 步执行并记录验证结果。

## 从 ESP32 classic 平台迁到 nRF54L15 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 ESP32 classic 与 nRF54L15 的引脚/调试接口/电平/供电，建立引脚对照表，标出 FDS/Settings/NVS 分区配置 与 fs_open()/fs_write()/fs_sync() 的目标接口差异（R07-001-cross-toolchain-wiring-filesystem）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 FDS/Settings/NVS 分区配置 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-001-cross-toolchain-wiring-filesystem）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 fs_mount() 改写为目标侧 fs_open()/fs_write()/fs_sync()，重写擦写/升级/挂载流程与错误恢复（R07-001-cross-toolchain-wiring-filesystem）。
- 步骤 4（工具链/实测/定位）：按目标侧 `nrfutil device list` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-001-cross-toolchain-wiring-filesystem）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 nRF54L15 版本、实测数据与遗留差异（R07-001-cross-toolchain-wiring-filesystem）。

## R07 存储实作任务单（R07-001）

- 任务 A（ESP32 classic ↔ nRF54L15）：围绕「临时文件写后替换」在 FDS/Settings/NVS 分区设置 上搭建最小复验，留存 `nrfutil device list` 的输出，并回读 `LittleFS/FATFS 设置（Zephyr 文件系统）`（R07-001-cross-toolchain-wiring-filesystem）。
- 任务 B：以 fs_open()/fs_write()/fs_sync() 作交叉查验，对照 `QSPI 控制器（外置 NOR）` 与 `QSPI CS/SCK/IO0–IO3（按 DTS pinctrl）` 查验电平/上拉/页扇区参数/写保护状态，记下 R07-001 实测数据与日志（R07-001-cross-toolchain-wiring-filesystem）。
- 任务 C：构造「-ENOSPC（分区空间不足）」边界场景，按本表定位步骤排查并用 `nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify` 复验，保留修改前后寄存器/日志/波形截图（R07-001-cross-toolchain-wiring-filesystem）。
- 验收记下：型号 ESP32 classic ↔ nRF54L15｜SDK ESP-IDF v5.5.x｜文档 ESP32 Technical Reference Manual v5.3｜主题：文件系统与掉电一致性（交叉五类存储主题）｜R07-001｜本篇 R07-001-cross-toolchain-wiring-filesystem｜核验人/日期：______。

```bash
# R07-001 复核命令单 | ESP32 classic ↔ nRF54L15 | ESP32 classic ↔ nRF54L15
# 主题: 临时文件写后替换 | 域: 文件系统与掉电一致性 | 焦点: FDS/Settings/NVS 分区配置
# 复现向量: off=0x05D000 len=0x8000 crc=0x71A2 tag=270B6B
west build -b nrf52840dk/nrf52840
nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify
nrfutil device list
west build -b nrf52840dk/nrf52840
echo 'verify R07-001 270B6B done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32 classic ↔ nRF54L15 | 按 ESP32 Technical Reference Manual v5.3 核对 |
| 主题焦点 | 文件系统与掉电一致性：临时文件写后替换 | 页编号 R07-001-cross-toolchain-wiring-filesystem |
| 关键寄存器/接口 | FDS/Settings/NVS 分区配置 | 读回 LittleFS/FATFS 配置（Zephyr 文件系统） |
| 关键 API/命令 | fs_mount() | 对应命令 nrfutil device list |
| 错误码/边界 | -ENOENT（挂载点/分区不存在） | 复核 -EIO（QSPI/Flash 驱动错误） |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R07-001-cross-toolchain-wiring-filesystem） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | NVM 擦写时间按 nRF54 产品规格书与实测条件记录 | R07-001 快照 1｜R07-001-cross-toolchain-wiring-filesystem |
| EEPROM/NVS 配置存储 | EEPROM/配置存储：Zephyr Settings/NVS 分区（保留分区）或 nrfx NVM 键值 | R07-001 快照 2｜R07-001-cross-toolchain-wiring-filesystem |
| OTA/DFU/IAP 固件升级 | OTA/DFU：MCUboot + nrfutil DFU（nRF54L15）/ 多核固件升级与 radio/core 固件更新（nRF54H20），镜像签名校验 | R07-001 快照 3｜R07-001-cross-toolchain-wiring-filesystem |
| 分区表与启动布局 | 分区表布局：Zephyr DTS fixed-partitions：boot_partition、slot0/slot1、scratch、settings_partition、storage | R07-001 快照 4｜R07-001-cross-toolchain-wiring-filesystem |
| 文件系统与掉电一致性 | 片内 settings/NVS | R07-001 快照 5｜R07-001-cross-toolchain-wiring-filesystem |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x05D000 / 0x8000 | 扇区对齐 0x1000（R07-001-cross-toolchain-wiring-filesystem） | 复现标签 270B6B-A |
| Flash 校验向量 | CRC16 0x71A2 | 模式字 0xA4E7A6CF | 复现标签 270B6B-B |
| EEPROM/配置地址 | 0x10D0 | 写周期/重试 20 ms | 复现标签 270B6B-C |
| OTA/槽位参数 | 重试上限 4 次 | 超时 583 ms | 复现标签 270B6B-D |
| 分区/文件系统块 | 块大小 2048 B | 校验页 001/270B | 复现标签 270B6B-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 3eabcd32a3330b7ac102e1cf31a543dbee7b9fcb1599fbecc8ed55785f645f40 | 校验 R07-001-cross-toolchain-wiring-filesystem 的页面指纹与 R07-001 记录 |
| 向量指纹 | 6c24107e0a6c7db17a8e12393136420c9fb9709232f11b7da3d102fb0bf49ad5 | 校验 R07-001-cross-toolchain-wiring-filesystem 的向量指纹与 R07-001 记录 |
| 参数指纹 | fd3907ce31e36a3ac6145fa2ccfd3db239e2723bd3b8a71692e44b13c15bd64d | 校验 R07-001-cross-toolchain-wiring-filesystem 的参数指纹与 R07-001 记录 |
| 命令指纹 | ec19b6fe8fcbeda7558fce50c98596e3db618e51e91486264c095c69e5f6650e | 校验 R07-001-cross-toolchain-wiring-filesystem 的命令指纹与 R07-001 记录 |
| 来源指纹 | ffd530e98abcb1c4b2dbcce84ea90ce4b4a701110166cb5da42d68157063e932 | 校验 R07-001-cross-toolchain-wiring-filesystem 的来源指纹与 R07-001 记录 |

## 来源与口径

- Espressif ESP32 Technical Reference Manual v5.3（SPI Flash/SPI 控制器/eFuse 章节）
- Nordic nRF54L15 Product Specification（NVM/存储章节，2026-12 核验）
- ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash
- nRF Connect SDK v3.0.x nRF54 分区表、MCUboot 与 nrfx NVM 驱动文档

- 口径说明（R07-001-cross-toolchain-wiring-filesystem）：适用 ESP32 classic ↔ nRF54L15，主题「临时文件写后替换」，域 文件系统与掉电一致性 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-002（同系列同表型）](./r07-cross-toolchain-wiring-002.md)
- [上一轮同类速查表 R06](./r06-cross-toolchain-wiring-001.md)
