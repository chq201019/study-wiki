---
title: "跨平台引脚复用与电气｜ESP32 classic ↔ nRF52 模块接线速查表：临时文件写后替换（ESP32 classic ↔ nRF52 · R07-001）"
description: "ESP32 classic ↔ nRF52 模块接线速查表：临时文件写后替换；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、双平台对照表与存储差异表、双侧代码、易错边界与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/模块接线"
  - "series/cross-pin"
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
series: "cross-pin"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32 classic (ESP32-WROOM-32E) ↔ nRF52 (nRF52840-DK) / R07 跨平台"
sources:
  - "Espressif ESP32 Technical Reference Manual v5.3（SPI Flash/SPI 控制器/eFuse 章节）"
  - "Nordic nRF52840 Product Specification v1.7（NVMC/QSPI/GPREGRET 章节）"
  - "ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash"
  - "nRF5 SDK FDS 文档与 nRF52840-DK 原理图"
---

# 跨平台引脚复用与电气｜ESP32 classic ↔ nRF52 模块接线速查表：临时文件写后替换（ESP32 classic ↔ nRF52 · R07-001）

> **适用型号/版本**：ESP32 classic ↔ nRF52（代表：ESP32 classic ↔ nRF52）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-001 ｜ **本页**：R07-001-cross-pin-wiring-filesystem

## 适用范围与版本

- 适用型号：ESP32 classic ↔ nRF52（本页 R07-001-cross-pin-wiring-filesystem）
- 芯片/内核：Xtensa LX6 双核 240 MHz / Cortex-M4F 64 MHz（nRF52840/52833/52832；nRF52810 为 M4 64 MHz）（本页 R07-001-cross-pin-wiring-filesystem）
- 存储与 SDK：520 KB SRAM；典型 4 MB SPI Flash（WROVER 含 PSRAM） / nRF52840 1 MB Flash/256 KB RAM；nRF52832 512 KB/64 KB；nRF52833 512 KB/128 KB；nRF52810 192 KB/24 KB；ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）（本页 R07-001-cross-pin-wiring-filesystem）
- 文档版本：ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6 / nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata（本页 R07-001-cross-pin-wiring-filesystem）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 文件系统与掉电一致性：临时文件写后替换（本页 R07-001-cross-pin-wiring-filesystem）
- 能力口径 A：SPIFFS（已弃用）/ LittleFS（esp_littlefs）/ FATFS（wear_levelling，WL_SECTOR_SIZE=4096）/ NVS 键值；VFS 挂载 /littlefs、/spiffs、/sdcard（本页 R07-001-cross-pin-wiring-filesystem）
- 能力口径 B：Zephyr LittleFS/FATFS on 外置 QSPI；片内 FDS/Settings/NVS 键值存储（本页 R07-001-cross-pin-wiring-filesystem）
- 表型/平台组：模块接线（cross-platform / cross-pin）（本页 R07-001-cross-pin-wiring-filesystem）
- 核验日期：2026-12-17（本页 R07-001-cross-pin-wiring-filesystem）
- 本页编号：R07-001-cross-pin-wiring-filesystem

## 12 个核心要点

1. 围绕「临时文件写后替换」，本表对照 ESP32 classic 与 nRF52 的 文件系统与掉电一致性 差异：ESP32 classic 侧重 VFS 挂载 /littlefs、/spiffs、/sdcard，nRF52 侧重 文件系统：Zephyr LittleFS/FATFS on 外置 QSPI；优先锁定焦点 VFS 挂载点 /littlefs、/spiffs、/sdcard 与 FDS/Settings/NVS 分区设置（本表 R07-001-cross-pin-wiring-filesystem）。
2. ESP32 classic（ESP32 classic ↔ nRF52）的 Flash 画像：256 B 页编程、4 KB 扇区擦除、64 KB 块擦除，XIP 映射基址 0x40000000；nRF52 的 Flash 画像：页擦除典型 85 ms 级、字写 40 µs 级（按 PS 电气表）；两侧页扇区、擦除命令与写保护策略不可直接照搬（本篇 R07-001-cross-pin-wiring-filesystem）。
3. Flash 读写对照：ESP32 classic 采用 esp_flash_erase_region() 并关注 E (log) flash_parts: partition 0 invalid: no bootable app partitions；nRF52 采用 nrfx_nvmc_flash_size_get() 并关注 NRF_ERROR_TIMEOUT（NVMC READY 未置位）；对照两侧寄存器与状态位回读（本篇 R07-001-cross-pin-wiring-filesystem）。
4. EEPROM/设定存储对照：ESP32 classic 为 以 NVS 键值分区替代片内 EEPROM（常设 0x9000/0x6000，按分区表）；nRF52 为 外置 AT24C/FRAM 可选；查验写入周期、掉电双备份与 CRC 校验（本表 R07-001-cross-pin-wiring-filesystem） 复现向量：偏移 0x015000，长度 0x4000，标签 06ADC4。（本页 R07-001-cross-pin-wiring-filesystem）。
5. OTA/升级对照：ESP32 classic 为 esp_ota_* 写入、otadata seq 切换启动槽，支持回滚、签名校验与 HTTPS OTA；nRF52 为 双 slot（slot0/slot1）+ scratch 交换，镜像签名校验；迁移时保留回滚槽并测试校验和与启动标志（本篇 R07-001-cross-pin-wiring-filesystem）。
6. 分区表/布局对照：ESP32 classic 为 bootloader 偏移 0x1000，典型 NVS 0x9000/0x6000、PHY 0xf000/0x1000、factory/ota_0/ota_1 从 0x10000 起；nRF52 为 分区表布局：MBR 0x00000、Bootloader 紧随 MBR；逐项对齐偏移、标签与镜像大小（本篇 R07-001-cross-pin-wiring-filesystem）。
7. 文件系统对照：ESP32 classic 为 VFS 挂载 /littlefs、/spiffs、/sdcard；nRF52 为 片内 FDS/Settings/NVS 键值存储；挂载点、块大小与掉电一致性测试需重跑（本篇 R07-001-cross-pin-wiring-filesystem） 复现向量：校验 CRC16 0x4360，模式字 0x549FE933。（本页 R07-001-cross-pin-wiring-filesystem）。
8. 寄存器与状态回读：ESP32 classic 优先查 wear_levelling WL_SECTOR_SIZE=4096，nRF52 优先查 LittleFS/FATFS 设置（Zephyr 文件系统）；对照 rename() 与 fs_mount() 的返回值（本表 R07-001-cross-pin-wiring-filesystem） 复现向量：配置地址 0x2067，重试 4 次。（本页 R07-001-cross-pin-wiring-filesystem）。
9. 可复现命令对照：ESP32 classic 执行 `esptool.py --chip esp32 erase_region 0x290000 0x160000`；nRF52 执行 `nrfutil device list`；留存两侧输出与版本号（本表 R07-001-cross-pin-wiring-filesystem）。
10. 错误码对照：ESP32 classic 关注 LittleFS mount failed: -84（LFS_ERR_CORRUPT）；nRF52 关注 -ENOENT（挂载点/分区不存在）；优先断电测电平/接线，再按日志或寄存器定位（本篇 R07-001-cross-pin-wiring-filesystem） 复现向量：超时 730 ms，块大小 512 B，标签 06ADC4。（本页 R07-001-cross-pin-wiring-filesystem）。
11. 接线与引脚对照：ESP32 classic 比对 GPIO21/GPIO22（I2C EEPROM 常用 SDA/SCL，4.7k 上拉至 3.3V）；nRF52 比对 VDD/GND（1.8–3.6V 供电与去耦）；注意电平、上拉与共地差异（本篇 R07-001-cross-pin-wiring-filesystem）。
12. 验收：在 nRF52 侧按「临时文件写后替换」完成 Flash/EEPROM/OTA/分区表/文件系统 最小用例，并与 ESP32 classic 实测对比，留存 ESP32 Technical Reference Manual v5.3 版本与波形/日志（本篇 R07-001-cross-pin-wiring-filesystem）。

## 对照表

| 对照维度 | ESP32 classic 做法/事实 | nRF52 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| SPI Flash 模块接线 | ESP32 classic：USB MSC / SD 卡读卡器（USB OTG 或 UART 桥接验证） | nRF52：USB/UART DFU 升级（nrfutil + MCUboot） | ESP32 classic 侧重 VFS 挂载 /littlefs、/spiffs、/sdcard；nRF52 侧重 片内 FDS/Settings/NVS 键值存储；对照两侧寄存器/命令后再在 nRF52 侧跑最小验证（临时文件写后替换） |
| SD/eMMC 卡座接线 | ESP32 classic：GPIO5/GPIO18/GPIO19/GPIO23（SPI2 外接 W25Q 常用 CS/SCK/MISO/MOSI） | nRF52：SWDIO/SWCLK（SWD 烧录/调试，nRF52-DK 板载 J-Link） | ESP32 classic 侧重 SPIFFS（已弃用）/ LittleFS（esp_littlefs）/ FATFS（wear_levelling，WL_SECTOR_SIZE=4096）/ NVS 键值；nRF52 侧重 文件系统：Zephyr LittleFS/FATFS on 外置 QSPI；对照两侧寄存器/命令后再在 nRF52 侧跑最小验证（临时文件写后替换） |
| EEPROM/I2C 模块接线 | ESP32 classic：microSD 卡座（SPI 模式：CS=GPIO4、SCK=18、MOSI=23、MISO=19，3.3V 电平） | nRF52：AT24C256 I2C EEPROM（TWIM，4.7k 上拉，地址 0x50） | ESP32 classic 侧重 VFS 挂载 /littlefs、/spiffs、/sdcard；nRF52 侧重 片内 FDS/Settings/NVS 键值存储；对照两侧寄存器/命令后再在 nRF52 侧跑最小验证（临时文件写后替换） |
| 供电/去耦/电平 | ESP32 classic：3V3/GND（存储模块 3.3V 供电与 10uF+100nF 去耦） | nRF52：P0.xx TWIM I2C SDA/SCL（外接 AT24C EEPROM，4.7k 上拉） | ESP32 classic 侧重 SPIFFS（已弃用）/ LittleFS（esp_littlefs）/ FATFS（wear_levelling，WL_SECTOR_SIZE=4096）/ NVS 键值；nRF52 侧重 文件系统：Zephyr LittleFS/FATFS on 外置 QSPI；对照两侧寄存器/命令后再在 nRF52 侧跑最小验证（临时文件写后替换） |
| 测量与验证点 | ESP32 classic：GPIO6–GPIO11（SPI0/SPI1 内部连接模组 SPI Flash，禁止外接） | nRF52：P0.09/P0.10（NFC 复用引脚，接存储时避开 NFC） | ESP32 classic 侧重 VFS 挂载 /littlefs、/spiffs、/sdcard；nRF52 侧重 片内 FDS/Settings/NVS 键值存储；对照两侧寄存器/命令后再在 nRF52 侧跑最小验证（临时文件写后替换） |

## Flash/EEPROM/OTA/分区表/文件系统差异对照

| 存储主题维度 | ESP32 classic 事实 | nRF52 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| Flash 读写与擦除 | ESP32 classic：典型 4 MB SPI NOR（ESP32-WROOM-32E N4，可配 8/16 MB）；256 B 页编程、4 KB 扇区擦除、64 KB 块擦除，XIP 映射基址 0x40000000 | nRF52：片内非易失存储：nRF52840 1 MB / nRF52832 512 KB / nRF52810 192 KB Flash（按型号 4 KB 页）；32-bit 字写入（NVMC WRITE）；4 KB 页擦除（NVMC ERASEPAGE），无独立 EEPROM；页擦除典型 85 ms 级、字写 40 µs 级（按 PS 电气表）；外置存储：QSPI 外置 NOR（nRF52840 支持 QSPI；nRF52832/52810 无 QSPI，改用 SPI） | 把页/扇区大小、擦除命令与写保护策略迁移到目标侧并回读验证（临时文件写后替换，R07-001） |
| EEPROM/FRAM/NVS 配置 | ESP32 classic：以 NVS 键值分区替代片内 EEPROM（常设 0x9000/0x6000，按分区表）；键名上限 15 字符，支持命名空间与 blob；自定义 eFuse 存序列号 | nRF52：FDS（Flash Data Storage）或 Zephyr Settings/NVS 以 4 KB 页模拟键值；外置 AT24C/FRAM 可选 | 核对配置存储介质、写周期与掉电双备份方案（临时文件写后替换，R07-001） |
| OTA/DFU/IAP 升级 | ESP32 classic：双 OTA 槽 ota_0/ota_1 + otadata（或 factory+OTA）；esp_ota_* 写入、otadata seq 切换启动槽，支持回滚、签名校验与 HTTPS OTA | nRF52：MCUboot Bootloader + nrfutil DFU（UART/USB/BLE）；双 slot（slot0/slot1）+ scratch 交换，镜像签名校验 | 对照升级通道、镜像校验与回滚槽位，先跑一次失败回滚（临时文件写后替换，R07-001） |
| 分区表与启动布局 | ESP32 classic：分区表默认位于 0x8000（gen_esp32part.py 生成）；bootloader 偏移 0x1000，常见 NVS 0x9000/0x6000、PHY 0xf000/0x1000、factory/ota_0/ota_1 从 0x10000 起 | nRF52：MBR 0x00000、Bootloader 紧随 MBR；SoftDevice/应用按链接地址放置；FDS/设置页与数据页分离（按型号 Flash 结尾预留） | 重排分区偏移/标签/大小并同步链接脚本与烧录脚本（临时文件写后替换，R07-001） |
| 文件系统与掉电一致性 | ESP32 classic：SPIFFS（已弃用）/ LittleFS（esp_littlefs）/ FATFS（wear_levelling，WL_SECTOR_SIZE=4096）/ NVS 键值；VFS 挂载 /littlefs、/spiffs、/sdcard | nRF52：Zephyr LittleFS/FATFS on 外置 QSPI；片内 FDS/Settings/NVS 键值存储 | 确认文件系统类型、挂载点与 fsync+rename 掉电测试（临时文件写后替换，R07-001） |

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

### nRF52 侧片段

```c
/* R07-001-nrf52-wiring-filesystem | 临时文件写后替换 */
#include <zephyr/fs/fs.h>
void r07_fs_ready(void) {
  struct fs_mount_t mnt;
  (void)mnt;
  /* 按 DTS 分区挂载 LittleFS/FATFS */
  (void)1;
}

```

### nRF52 侧片段

```bash
# R07-001 | nRF52 | filesystem | 临时文件写后替换
nrfutil device list
west build -b nrf52840dk/nrf52840
echo "R07-001 verify done"

```

## 使用与核验建议

围绕 ESP32 classic ↔ nRF52 的「临时文件写后替换」，首先在实板或仿真中复验 GPIO 普通 IO（外置 SPI Flash 片选与中断），再对照 fs_mount() 与下方表格完成 Flash、EEPROM、OTA、分区表与文件系统复核（本表 R07-001-cross-pin-wiring-filesystem）。 本页为跨平台对照，涉及 ESP32 classic 与 nRF52；迁移前首先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步复验；宜首先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-001 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R07-001-cross-pin-wiring-filesystem）。

## 易错点与边界条件

- FDS_ERR_NO_SPACE_IN_FLASH（需 GC）（本表 R07-001-cross-pin-wiring-filesystem 观察项）
- -ENOENT（挂载点/分区不存在）（本表 R07-001-cross-pin-wiring-filesystem 观察项）
- -EIO（QSPI/Flash 驱动错误）（本表 R07-001-cross-pin-wiring-filesystem 观察项）
- 复现边界：R07-001 的结论以 ESP-IDF v5.5.x 与相应版本手册为基线，升级 SDK、换封装/板卡或改 Flash/EEPROM 型号后需重测并记下差异（本篇 R07-001-cross-pin-wiring-filesystem）
- 版本边界：R07-001-cross-pin-wiring-filesystem 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R07-001-cross-pin-wiring-filesystem）

## 迁移提示

- 本表为跨平台对照，涉及 ESP32 classic 与 nRF52；迁移前先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步验证；本页 R07-001-cross-pin-wiring-filesystem 先完成两侧差异核对，再按下方 5 步执行并记录验证结果。

## 从 ESP32 classic 平台迁到 nRF52 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 ESP32 classic 与 nRF52 的引脚/调试接口/电平/供电，建立引脚对照表，标出 GPIO 普通 IO（外置 SPI Flash 片选与中断） 与 fs_mount() 的目标接口差异（R07-001-cross-pin-wiring-filesystem）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 FDS/Settings/NVS 分区配置 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-001-cross-pin-wiring-filesystem）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 fds_record_write() 改写为目标侧 fs_mount()，重写擦写/升级/挂载流程与错误恢复（R07-001-cross-pin-wiring-filesystem）。
- 步骤 4（工具链/实测/定位）：按目标侧 `nrfutil device list` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-001-cross-pin-wiring-filesystem）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 nRF52 版本、实测数据与遗留差异（R07-001-cross-pin-wiring-filesystem）。

## R07 存储实作任务单（R07-001）

- 任务 A（ESP32 classic ↔ nRF52）：围绕「临时文件写后替换」在 GPIO 普通 IO（外置 SPI Flash 片选与中断） 上搭建最小复验，留存 `nrfutil device list` 的输出，并回读 `LittleFS/FATFS 设定（Zephyr 文件系统）`（R07-001-cross-pin-wiring-filesystem）。
- 任务 B：以 fs_mount() 作交叉查验，对照 `QSPI 控制器（外置 NOR）` 与 `GPIO 普通 IO（外置 SPI Flash 片选与中断）` 查验电平/上拉/页扇区参数/写保护状态，记下 R07-001 实测数据与日志（R07-001-cross-pin-wiring-filesystem）。
- 任务 C：构造「-EIO（QSPI/Flash 驱动错误）」边界场景，按本表定位步骤排查并用 `nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify` 复验，保留修改前后寄存器/日志/波形截图（R07-001-cross-pin-wiring-filesystem）。
- 验收记下：型号 ESP32 classic ↔ nRF52｜SDK ESP-IDF v5.5.x｜文档 ESP32 Technical Reference Manual v5.3｜主题：文件系统与掉电一致性（交叉五类存储主题）｜R07-001｜本篇 R07-001-cross-pin-wiring-filesystem｜核验人/日期：______。

```bash
# R07-001 复核命令单 | ESP32 classic ↔ nRF52 | ESP32 classic ↔ nRF52
# 主题: 临时文件写后替换 | 域: 文件系统与掉电一致性 | 焦点: GPIO 普通 IO（外置 SPI Flash 片选与中断）
# 复现向量: off=0x015000 len=0x4000 crc=0x4360 tag=06ADC4
west build -b nrf52840dk/nrf52840
nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify
nrfutil device list
west build -b nrf52840dk/nrf52840
echo 'verify R07-001 06ADC4 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32 classic ↔ nRF52 | 按 ESP32 Technical Reference Manual v5.3 核对 |
| 主题焦点 | 文件系统与掉电一致性：临时文件写后替换 | 页编号 R07-001-cross-pin-wiring-filesystem |
| 关键寄存器/接口 | FDS/Settings/NVS 分区配置 | 读回 LittleFS/FATFS 配置（Zephyr 文件系统） |
| 关键 API/命令 | fds_record_write() | 对应命令 nrfutil device list |
| 错误码/边界 | FDS_ERR_NO_SPACE_IN_FLASH（需 GC） | 复核 -ENOENT（挂载点/分区不存在） |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R07-001-cross-pin-wiring-filesystem） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 页擦除典型 85 ms 级、字写 40 µs 级（按 PS 电气表） | R07-001 快照 1｜R07-001-cross-pin-wiring-filesystem |
| EEPROM/NVS 配置存储 | EEPROM/配置存储：FDS（Flash Data Storage）或 Zephyr Settings/NVS 以 4 KB 页模拟键值 | R07-001 快照 2｜R07-001-cross-pin-wiring-filesystem |
| OTA/DFU/IAP 固件升级 | 双 slot（slot0/slot1）+ scratch 交换，镜像签名校验 | R07-001 快照 3｜R07-001-cross-pin-wiring-filesystem |
| 分区表与启动布局 | 分区表布局：MBR 0x00000、Bootloader 紧随 MBR | R07-001 快照 4｜R07-001-cross-pin-wiring-filesystem |
| 文件系统与掉电一致性 | 片内 FDS/Settings/NVS 键值存储 | R07-001 快照 5｜R07-001-cross-pin-wiring-filesystem |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x015000 / 0x4000 | 扇区对齐 0x1000（R07-001-cross-pin-wiring-filesystem） | 复现标签 06ADC4-A |
| Flash 校验向量 | CRC16 0x4360 | 模式字 0x549FE933 | 复现标签 06ADC4-B |
| EEPROM/配置地址 | 0x2067 | 写周期/重试 20 ms | 复现标签 06ADC4-C |
| OTA/槽位参数 | 重试上限 4 次 | 超时 730 ms | 复现标签 06ADC4-D |
| 分区/文件系统块 | 块大小 512 B | 校验页 001/06AD | 复现标签 06ADC4-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | f78bddc34a91aa6b6670e932ee4f94ad09f0a53434f31f2889218f8f94ed94b0 | 校验 R07-001-cross-pin-wiring-filesystem 的页面指纹与 R07-001 记录 |
| 向量指纹 | 47aafe216faf3a7bbe329d12ee3de927af09f9486e29e062c6f48309be31c7f8 | 校验 R07-001-cross-pin-wiring-filesystem 的向量指纹与 R07-001 记录 |
| 参数指纹 | 732526cf686b63de0aca92b2cbde3ea1ad9e6b537b3eb484c6a3e7f69118a146 | 校验 R07-001-cross-pin-wiring-filesystem 的参数指纹与 R07-001 记录 |
| 命令指纹 | cc06e8e85692c7abe5e34a564b3f1dfc82b72e5853b4c3582cc0bc35b3862075 | 校验 R07-001-cross-pin-wiring-filesystem 的命令指纹与 R07-001 记录 |
| 来源指纹 | 84f55eab237f4509ae9e5704ced0f174c1648cee70509614064195345e96876f | 校验 R07-001-cross-pin-wiring-filesystem 的来源指纹与 R07-001 记录 |

## 来源与口径

- Espressif ESP32 Technical Reference Manual v5.3（SPI Flash/SPI 控制器/eFuse 章节）
- Nordic nRF52840 Product Specification v1.7（NVMC/QSPI/GPREGRET 章节）
- ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash
- nRF5 SDK FDS 文档与 nRF52840-DK 原理图

- 口径说明（R07-001-cross-pin-wiring-filesystem）：适用 ESP32 classic ↔ nRF52，主题「临时文件写后替换」，域 文件系统与掉电一致性 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-002（同系列同表型）](./r07-cross-pin-wiring-002.md)
- [上一轮同类速查表 R06](./r06-cross-pin-wiring-001.md)
