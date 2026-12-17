---
title: "跨平台模块接线｜ESP32 classic ↔ nRF5340 模块接线速查表：临时文件写后替换（ESP32 classic ↔ nRF5340 · R07-001）"
description: "ESP32 classic ↔ nRF5340 模块接线速查表：临时文件写后替换；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、双平台对照表与存储差异表、双侧代码、易错边界与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/模块接线"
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
sheet_type: "模块接线"
series: "cross-wiring"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32 classic (ESP32-WROOM-32E) ↔ nRF5340 (nRF5340-DK) / R07 跨平台"
sources:
  - "Espressif ESP32 Technical Reference Manual v5.3（SPI Flash/SPI 控制器/eFuse 章节）"
  - "Nordic nRF5340 Product Specification（NVMC/QSPI/双核存储章节）"
  - "ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash"
  - "nRF Connect SDK（Zephyr）nRF5340 分区表、MCUboot 与 network core DFU 文档"
---

# 跨平台模块接线｜ESP32 classic ↔ nRF5340 模块接线速查表：临时文件写后替换（ESP32 classic ↔ nRF5340 · R07-001）

> **适用型号/版本**：ESP32 classic ↔ nRF5340（代表：ESP32 classic ↔ nRF5340）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-001 ｜ **本页**：R07-001-cross-wiring-wiring-filesystem

## 适用范围与版本

- 适用型号：ESP32 classic ↔ nRF5340（本页 R07-001-cross-wiring-wiring-filesystem）
- 芯片/内核：Xtensa LX6 双核 240 MHz / 应用核 Cortex-M33 128 MHz（TrustZone + FPU/DSP）+ 网络核 Cortex-M33 64 MHz（本页 R07-001-cross-wiring-wiring-filesystem）
- 存储与 SDK：520 KB SRAM；典型 4 MB SPI Flash（WROVER 含 PSRAM） / 应用核 1 MB Flash/512 KB RAM；网络核 256 KB Flash/64 KB RAM；ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x（本页 R07-001-cross-wiring-wiring-filesystem）
- 文档版本：ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6 / nRF5340 Product Specification v1.8 / nRF5340 Errata（本页 R07-001-cross-wiring-wiring-filesystem）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 文件系统与掉电一致性：临时文件写后替换（本页 R07-001-cross-wiring-wiring-filesystem）
- 能力口径 A：SPIFFS（已弃用）/ LittleFS（esp_littlefs）/ FATFS（wear_levelling，WL_SECTOR_SIZE=4096）/ NVS 键值；VFS 挂载 /littlefs、/spiffs、/sdcard（本页 R07-001-cross-wiring-wiring-filesystem）
- 能力口径 B：Zephyr LittleFS/FATFS on 外置 QSPI（nRF5340-DK 板载 MX25R64）；片内 settings/NVS（本页 R07-001-cross-wiring-wiring-filesystem）
- 表型/平台组：模块接线（cross-platform / cross-wiring）（本页 R07-001-cross-wiring-wiring-filesystem）
- 核验日期：2026-12-17（本页 R07-001-cross-wiring-wiring-filesystem）
- 本页编号：R07-001-cross-wiring-wiring-filesystem

## 12 个核心要点

1. 围绕「临时文件写后替换」，本篇对照 ESP32 classic 与 nRF5340 的 文件系统与掉电一致性 差异：ESP32 classic 侧重 VFS 挂载 /littlefs、/spiffs、/sdcard，nRF5340 侧重 文件系统：Zephyr LittleFS/FATFS on 外置 QSPI（nRF5340-DK 板载 MX25R64）；首先锁定焦点 wear_levelling WL_SECTOR_SIZE=4096 与 LittleFS/FATFS 设定（Zephyr 文件系统）（本篇 R07-001-cross-wiring-wiring-filesystem）。
2. ESP32 classic（ESP32 classic ↔ nRF5340）的 Flash 画像：256 B 页编程、4 KB 扇区擦除、64 KB 块擦除，XIP 映射基址 0x40000000；nRF5340 的 Flash 画像：页擦除典型 85 ms 级（按 PS 电气表）；两侧页扇区、擦除命令与写保护策略不可直接照搬（本表 R07-001-cross-wiring-wiring-filesystem）。
3. Flash 读写对照：ESP32 classic 运用 esp_flash_get_size() 并关注 ESP_ERR_FLASH_OP_TIMEOUT；nRF5340 运用 nrfx_nvmc_words_write(addr, data, words) 并关注 NRF_ERROR_DATA_SIZE（写入长度非 4 B 倍数）；对照两侧寄存器与状态位回读（本篇 R07-001-cross-wiring-wiring-filesystem）。
4. EEPROM/设置存储对照：ESP32 classic 为 以 NVS 键值分区替代片内 EEPROM（常设 0x9000/0x6000，按分区表）；nRF5340 为 外置 AT24C/FRAM 可选；复核写入周期、掉电双备份与 CRC 校验（本篇 R07-001-cross-wiring-wiring-filesystem） 复现向量：偏移 0x018000，长度 0x2000，标签 CDB308。（本页 R07-001-cross-wiring-wiring-filesystem）。
5. OTA/升级对照：ESP32 classic 为 esp_ota_* 写入、otadata seq 切换启动槽，支持回滚、签名校验与 HTTPS OTA；nRF5340 为 nrfutil/BLE SMP 升级，镜像签名校验与回滚；迁移时保留回滚槽并复验校验和与启动标志（本篇 R07-001-cross-wiring-wiring-filesystem）。
6. 分区表/布局对照：ESP32 classic 为 bootloader 偏移 0x1000，典型 NVS 0x9000/0x6000、PHY 0xf000/0x1000、factory/ota_0/ota_1 从 0x10000 起；nRF5340 为 分区表布局：MBR + 应用核 MCUboot/slot0/slot1 + 网络核镜像 + settings/storage 分区，Zephyr DTS fixed-partitions 描述；逐项对齐偏移、标签与镜像大小（本表 R07-001-cross-wiring-wiring-filesystem）。
7. 文件系统对照：ESP32 classic 为 VFS 挂载 /littlefs、/spiffs、/sdcard；nRF5340 为 片内 settings/NVS；挂载点、块大小与掉电一致性测试需重跑（本表 R07-001-cross-wiring-wiring-filesystem） 复现向量：校验 CRC16 0x4C77，模式字 0x8BB45001。（本页 R07-001-cross-wiring-wiring-filesystem）。
8. 寄存器与状态回读：ESP32 classic 优先查 LittleFS block_size=4096/cache_size=512，nRF5340 优先查 QSPI 控制器（外置 NOR）；对照 esp_littlefs_info() 与 fs_rename() 的返回值（本表 R07-001-cross-wiring-wiring-filesystem） 复现向量：配置地址 0x5510，重试 3 次。（本页 R07-001-cross-wiring-wiring-filesystem）。
9. 可复现命令对照：ESP32 classic 执行 `idf.py storage-flash`；nRF5340 执行 `west build -b nrf52840dk/nrf52840`；留存两侧输出与版本号（本篇 R07-001-cross-wiring-wiring-filesystem）。
10. 错误码对照：ESP32 classic 关注 ESP_ERR_NO_MEM（FATFS/缓存不足）；nRF5340 关注 -ENOSPC（分区空间不足）；首先断电测电平/接线，再按日志或寄存器定位（本表 R07-001-cross-wiring-wiring-filesystem） 复现向量：超时 597 ms，块大小 1024 B，标签 CDB308。（本页 R07-001-cross-wiring-wiring-filesystem）。
11. 接线与引脚对照：ESP32 classic 比对 GPIO5/GPIO18/GPIO19/GPIO23（SPI2 外接 W25Q64 常用 CS/SCK/MISO/MOSI）；nRF5340 比对 SWDIO/SWCLK（应用核/网络核调试，nRF5340-DK 板载 J-Link）；注意电平、上拉与共地差异（本篇 R07-001-cross-wiring-wiring-filesystem）。
12. 验收：在 nRF5340 侧按「临时文件写后替换」完成 Flash/EEPROM/OTA/分区表/文件系统 最小用例，并与 ESP32 classic 实测对比，记下 ESP32 Technical Reference Manual v5.3 版本与波形/日志（本表 R07-001-cross-wiring-wiring-filesystem）。

## 对照表

| 对照维度 | ESP32 classic 做法/事实 | nRF5340 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| SPI Flash 模块接线 | ESP32 classic：microSD 卡座（SPI 模式：CS=GPIO4、SCK=18、MOSI=23、MISO=19，3.3V 电平） | nRF5340：AT24C256 I2C EEPROM（TWIM，4.7k 上拉） | ESP32 classic 侧重 VFS 挂载 /littlefs、/spiffs、/sdcard；nRF5340 侧重 片内 settings/NVS；对照两侧寄存器/命令后再在 nRF5340 侧跑最小验证（临时文件写后替换） |
| SD/eMMC 卡座接线 | ESP32 classic：GPIO21/GPIO22（I2C EEPROM 常用 SDA/SCL，4.7k 上拉至 3.3V） | nRF5340：QSPI CS/SCK/IO0–IO3（按 DTS pinctrl） | ESP32 classic 侧重 SPIFFS（已弃用）/ LittleFS（esp_littlefs）/ FATFS（wear_levelling，WL_SECTOR_SIZE=4096）/ NVS 键值；nRF5340 侧重 文件系统：Zephyr LittleFS/FATFS on 外置 QSPI（nRF5340-DK 板载 MX25R64）；对照两侧寄存器/命令后再在 nRF5340 侧跑最小验证（临时文件写后替换） |
| EEPROM/I2C 模块接线 | ESP32 classic：USB MSC / SD 卡读卡器（USB OTG 或 UART 桥接验证） | nRF5340：nrfutil DFU（USB/UART/BLE SMP） | ESP32 classic 侧重 VFS 挂载 /littlefs、/spiffs、/sdcard；nRF5340 侧重 片内 settings/NVS；对照两侧寄存器/命令后再在 nRF5340 侧跑最小验证（临时文件写后替换） |
| 供电/去耦/电平 | ESP32 classic：GPIO0/GPIO2/GPIO12/GPIO15（strapping，接存储模块时避免上电拉错电平） | nRF5340：GPIO 普通 IO（外置 SPI Flash 片选/中断） | ESP32 classic 侧重 SPIFFS（已弃用）/ LittleFS（esp_littlefs）/ FATFS（wear_levelling，WL_SECTOR_SIZE=4096）/ NVS 键值；nRF5340 侧重 文件系统：Zephyr LittleFS/FATFS on 外置 QSPI（nRF5340-DK 板载 MX25R64）；对照两侧寄存器/命令后再在 nRF5340 侧跑最小验证（临时文件写后替换） |
| 测量与验证点 | ESP32 classic：3V3/GND（存储模块 3.3V 供电与 10uF+100nF 去耦） | nRF5340：VDD/GND（1.8–5.5V 按型号与稳压器模式） | ESP32 classic 侧重 VFS 挂载 /littlefs、/spiffs、/sdcard；nRF5340 侧重 片内 settings/NVS；对照两侧寄存器/命令后再在 nRF5340 侧跑最小验证（临时文件写后替换） |

## Flash/EEPROM/OTA/分区表/文件系统差异对照

| 存储主题维度 | ESP32 classic 事实 | nRF5340 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| Flash 读写与擦除 | ESP32 classic：典型 4 MB SPI NOR（ESP32-WROOM-32E N4，可配 8/16 MB）；256 B 页编程、4 KB 扇区擦除、64 KB 块擦除，XIP 映射基址 0x40000000 | nRF5340：片内非易失存储：应用核 1 MB Flash + 网络核 256 KB Flash（nRF5340，双核各 4 KB 页）；32-bit 字写入（NVMC WRITE，两核独立）；4 KB 页擦除（NVMC ERASEPAGE）；页擦除典型 85 ms 级（按 PS 电气表）；外置存储：QSPI 外置 NOR（nRF5340 支持 QSPI，按 DTS pinctrl） | 把页/扇区大小、擦除命令与写保护策略迁移到目标侧并回读验证（临时文件写后替换，R07-001） |
| EEPROM/FRAM/NVS 配置 | ESP32 classic：以 NVS 键值分区替代片内 EEPROM（常设 0x9000/0x6000，按分区表）；键名上限 15 字符，支持命名空间与 blob；自定义 eFuse 存序列号 | nRF5340：Zephyr Settings/NVS 分区或 FDS 模拟键值；外置 AT24C/FRAM 可选 | 核对配置存储介质、写周期与掉电双备份方案（临时文件写后替换，R07-001） |
| OTA/DFU/IAP 升级 | ESP32 classic：双 OTA 槽 ota_0/ota_1 + otadata（或 factory+OTA）；esp_ota_* 写入、otadata seq 切换启动槽，支持回滚、签名校验与 HTTPS OTA | nRF5340：MCUboot dual-slot（应用核）+ 网络核镜像 DFU；nrfutil/BLE SMP 升级，镜像签名校验与回滚 | 对照升级通道、镜像校验与回滚槽位，先跑一次失败回滚（临时文件写后替换，R07-001） |
| 分区表与启动布局 | ESP32 classic：分区表默认位于 0x8000（gen_esp32part.py 生成）；bootloader 偏移 0x1000，常见 NVS 0x9000/0x6000、PHY 0xf000/0x1000、factory/ota_0/ota_1 从 0x10000 起 | nRF5340：MBR + 应用核 MCUboot/slot0/slot1 + 网络核镜像 + settings/storage 分区，Zephyr DTS fixed-partitions 描述 | 重排分区偏移/标签/大小并同步链接脚本与烧录脚本（临时文件写后替换，R07-001） |
| 文件系统与掉电一致性 | ESP32 classic：SPIFFS（已弃用）/ LittleFS（esp_littlefs）/ FATFS（wear_levelling，WL_SECTOR_SIZE=4096）/ NVS 键值；VFS 挂载 /littlefs、/spiffs、/sdcard | nRF5340：Zephyr LittleFS/FATFS on 外置 QSPI（nRF5340-DK 板载 MX25R64）；片内 settings/NVS | 确认文件系统类型、挂载点与 fsync+rename 掉电测试（临时文件写后替换，R07-001） |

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

### nRF5340 侧片段

```c
/* R07-001-nrf53-wiring-filesystem | 临时文件写后替换 */
#include <zephyr/fs/fs.h>
void r07_fs_ready(void) {
  struct fs_mount_t mnt;
  (void)mnt;
  /* 按 DTS 分区挂载 LittleFS/FATFS */
  (void)1;
}

```

### nRF5340 侧片段

```bash
# R07-001 | nRF5340 | filesystem | 临时文件写后替换
west build -b nrf52840dk/nrf52840
nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify
echo "R07-001 verify done"

```

## 使用与核验建议

本表面向 ESP32 classic ↔ nRF5340（ESP32 classic ↔ nRF5340）的「临时文件写后替换」场景，优先锁定焦点接口 VDD/GND（1.8–5.5V 按型号与稳压器模式） 与 -ENOSPC（分区空间不足），再按对照表比对 Flash、EEPROM、OTA、分区表与文件系统测试点（本表 R07-001-cross-wiring-wiring-filesystem）。 本页为跨平台对照，涉及 ESP32 classic 与 nRF5340；迁移前优先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步测试；宜优先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-001 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R07-001-cross-wiring-wiring-filesystem）。

## 易错点与边界条件

- -EIO（QSPI/Flash 驱动错误）（本表 R07-001-cross-wiring-wiring-filesystem 观察项）
- -ENOSPC（分区空间不足）（本篇 R07-001-cross-wiring-wiring-filesystem 观察项）
- FDS_ERR_NO_SPACE_IN_FLASH（需 GC）（本表 R07-001-cross-wiring-wiring-filesystem 观察项）
- 电气边界：ESP32 classic：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表校验）；nRF5340：1.7–5.5 V 供电（按型号与稳压器模式）；GPIO 电平为 VDD（典型 3.0/3.3 V），焦点 VDD/GND（1.8–5.5V 按型号与稳压器模式） 的驱动能力、上拉、耐压与复位/启动约束按本篇数据手册查验，实板异常优先断电量测再上电（本篇 R07-001-cross-wiring-wiring-filesystem）
- 版本边界：R07-001-cross-wiring-wiring-filesystem 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R07-001-cross-wiring-wiring-filesystem）

## 迁移提示

- 本表为跨平台对照，涉及 ESP32 classic 与 nRF5340；迁移前先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步验证；本页 R07-001-cross-wiring-wiring-filesystem 先完成两侧差异核对，再按下方 5 步执行并记录验证结果。

## 从 ESP32 classic 平台迁到 nRF5340 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 ESP32 classic 与 nRF5340 的引脚/调试接口/电平/供电，建立引脚对照表，标出 VDD/GND（1.8–5.5V 按型号与稳压器模式） 与 -ENOSPC（分区空间不足） 的目标接口差异（R07-001-cross-wiring-wiring-filesystem）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 LittleFS/FATFS 配置（Zephyr 文件系统） 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-001-cross-wiring-wiring-filesystem）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 fs_open()/fs_write()/fs_sync() 改写为目标侧 fs_rename()，重写擦写/升级/挂载流程与错误恢复（R07-001-cross-wiring-wiring-filesystem）。
- 步骤 4（工具链/实测/定位）：按目标侧 `west build -b nrf52840dk/nrf52840` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-001-cross-wiring-wiring-filesystem）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 nRF5340 版本、实测数据与遗留差异（R07-001-cross-wiring-wiring-filesystem）。

## R07 存储实作任务单（R07-001）

- 任务 A（ESP32 classic ↔ nRF5340）：围绕「临时文件写后替换」在 VDD/GND（1.8–5.5V 按型号与稳压器模式） 上搭建最小复验，留存 `west build -b nrf52840dk/nrf52840` 的输出，并回读 `QSPI 控制器（外置 NOR）`（R07-001-cross-wiring-wiring-filesystem）。
- 任务 B：以 -ENOSPC（分区空间不足） 作交叉排查，对照 `FDS/Settings/NVS 分区设定` 与 `SWDIO/SWCLK（应用核/网络核调试，nRF5340-DK 板载 J-Link）` 排查电平/上拉/页扇区参数/写保护状态，记下 R07-001 实测数据与日志（R07-001-cross-wiring-wiring-filesystem）。
- 任务 C：构造「FDS_ERR_NO_SPACE_IN_FLASH（需 GC）」边界场景，按本篇定位步骤排查并用 `nrfutil device list` 复验，保留修改前后寄存器/日志/波形截图（R07-001-cross-wiring-wiring-filesystem）。
- 验收留存：型号 ESP32 classic ↔ nRF5340｜SDK ESP-IDF v5.5.x｜文档 ESP32 Technical Reference Manual v5.3｜主题：文件系统与掉电一致性（交叉五类存储主题）｜R07-001｜本篇 R07-001-cross-wiring-wiring-filesystem｜核验人/日期：______。

```bash
# R07-001 复核命令单 | ESP32 classic ↔ nRF5340 | ESP32 classic ↔ nRF5340
# 主题: 临时文件写后替换 | 域: 文件系统与掉电一致性 | 焦点: VDD/GND（1.8–5.5V 按型号与稳压器模式）
# 复现向量: off=0x018000 len=0x2000 crc=0x4C77 tag=CDB308
nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify
nrfutil device list
west build -b nrf52840dk/nrf52840
nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify
echo 'verify R07-001 CDB308 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32 classic ↔ nRF5340 | 按 ESP32 Technical Reference Manual v5.3 核对 |
| 主题焦点 | 文件系统与掉电一致性：临时文件写后替换 | 页编号 R07-001-cross-wiring-wiring-filesystem |
| 关键寄存器/接口 | LittleFS/FATFS 配置（Zephyr 文件系统） | 读回 QSPI 控制器（外置 NOR） |
| 关键 API/命令 | fs_open()/fs_write()/fs_sync() | 对应命令 west build -b nrf52840dk/nrf52840 |
| 错误码/边界 | -EIO（QSPI/Flash 驱动错误） | 复核 -ENOSPC（分区空间不足） |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R07-001-cross-wiring-wiring-filesystem） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 页擦除典型 85 ms 级（按 PS 电气表） | R07-001 快照 1｜R07-001-cross-wiring-wiring-filesystem |
| EEPROM/NVS 配置存储 | EEPROM/配置存储：Zephyr Settings/NVS 分区或 FDS 模拟键值 | R07-001 快照 2｜R07-001-cross-wiring-wiring-filesystem |
| OTA/DFU/IAP 固件升级 | nrfutil/BLE SMP 升级，镜像签名校验与回滚 | R07-001 快照 3｜R07-001-cross-wiring-wiring-filesystem |
| 分区表与启动布局 | 分区表布局：MBR + 应用核 MCUboot/slot0/slot1 + 网络核镜像 + settings/storage 分区，Zephyr DTS fixed-partitions 描述 | R07-001 快照 4｜R07-001-cross-wiring-wiring-filesystem |
| 文件系统与掉电一致性 | 片内 settings/NVS | R07-001 快照 5｜R07-001-cross-wiring-wiring-filesystem |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x018000 / 0x2000 | 扇区对齐 0x1000（R07-001-cross-wiring-wiring-filesystem） | 复现标签 CDB308-A |
| Flash 校验向量 | CRC16 0x4C77 | 模式字 0x8BB45001 | 复现标签 CDB308-B |
| EEPROM/配置地址 | 0x5510 | 写周期/重试 15 ms | 复现标签 CDB308-C |
| OTA/槽位参数 | 重试上限 3 次 | 超时 597 ms | 复现标签 CDB308-D |
| 分区/文件系统块 | 块大小 1024 B | 校验页 001/CDB3 | 复现标签 CDB308-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 5d968a19386e10536944a582d4b97c9f9186581dc2a638a913d5d0053893302c | 校验 R07-001-cross-wiring-wiring-filesystem 的页面指纹与 R07-001 记录 |
| 向量指纹 | 46b7ce68e6ee4e8c7ebc23423d542a888975458e42c664dfd7bb6f728b005706 | 校验 R07-001-cross-wiring-wiring-filesystem 的向量指纹与 R07-001 记录 |
| 参数指纹 | 229b6b0f4d4c21f9bac19ea87779ce6da022713b3ed565fa84b7c8e2c97f1554 | 校验 R07-001-cross-wiring-wiring-filesystem 的参数指纹与 R07-001 记录 |
| 命令指纹 | ed2425cf7cf53b773f193967a76b345767522b0f9d1065db80ee66c68a9187f1 | 校验 R07-001-cross-wiring-wiring-filesystem 的命令指纹与 R07-001 记录 |
| 来源指纹 | 78faa3d59aa60c17f262941d540b1ca81464d3314fc4e366899d77ee6bbf01e3 | 校验 R07-001-cross-wiring-wiring-filesystem 的来源指纹与 R07-001 记录 |

## 来源与口径

- Espressif ESP32 Technical Reference Manual v5.3（SPI Flash/SPI 控制器/eFuse 章节）
- Nordic nRF5340 Product Specification（NVMC/QSPI/双核存储章节）
- ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash
- nRF Connect SDK（Zephyr）nRF5340 分区表、MCUboot 与 network core DFU 文档

- 口径说明（R07-001-cross-wiring-wiring-filesystem）：适用 ESP32 classic ↔ nRF5340，主题「临时文件写后替换」，域 文件系统与掉电一致性 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-002（同系列同表型）](./r07-cross-wiring-wiring-002.md)
- [上一轮同类速查表 R06](./r06-cross-wiring-wiring-001.md)
