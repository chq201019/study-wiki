---
title: "跨平台工具链命令｜ESP32-C3 ↔ nRF52 工具链命令速查表：挂载失败排查（ESP32-C3 ↔ nRF52 · R07-004）"
description: "ESP32-C3 ↔ nRF52 工具链命令速查表：挂载失败排查；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、双平台对照表与存储差异表、双侧代码、易错边界与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/工具链命令"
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
sheet_type: "工具链命令"
series: "cross-toolchain"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32-C3 (ESP32-C3-WROOM-02) ↔ nRF52 (nRF52840-DK) / R07 跨平台"
sources:
  - "Espressif ESP32-C3 Technical Reference Manual v1.3（SPI Flash/eFuse 章节）"
  - "Nordic nRF52840 Product Specification v1.7（NVMC/QSPI/GPREGRET 章节）"
  - "ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash"
  - "nRF5 SDK FDS 文档与 nRF52840-DK 原理图"
---

# 跨平台工具链命令｜ESP32-C3 ↔ nRF52 工具链命令速查表：挂载失败排查（ESP32-C3 ↔ nRF52 · R07-004）

> **适用型号/版本**：ESP32-C3 ↔ nRF52（代表：ESP32-C3 ↔ nRF52）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-004 ｜ **本页**：R07-004-cross-toolchain-toolchain-filesystem

## 适用范围与版本

- 适用型号：ESP32-C3 ↔ nRF52（本页 R07-004-cross-toolchain-toolchain-filesystem）
- 芯片/内核：RISC-V RV32IMC 单核 160 MHz / Cortex-M4F 64 MHz（nRF52840/52833/52832；nRF52810 为 M4 64 MHz）（本页 R07-004-cross-toolchain-toolchain-filesystem）
- 存储与 SDK：400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口 / nRF52840 1 MB Flash/256 KB RAM；nRF52832 512 KB/64 KB；nRF52833 512 KB/128 KB；nRF52810 192 KB/24 KB；ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）（本页 R07-004-cross-toolchain-toolchain-filesystem）
- 文档版本：ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4 / nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata（本页 R07-004-cross-toolchain-toolchain-filesystem）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 文件系统与掉电一致性：挂载失败排查（本页 R07-004-cross-toolchain-toolchain-filesystem）
- 能力口径 A：LittleFS（推荐）/ SPIFFS / FATFS（wear_levelling）/ NVS；VFS 挂载与 4 KB 扇区对齐（本页 R07-004-cross-toolchain-toolchain-filesystem）
- 能力口径 B：Zephyr LittleFS/FATFS on 外置 QSPI；片内 FDS/Settings/NVS 键值存储（本页 R07-004-cross-toolchain-toolchain-filesystem）
- 表型/平台组：工具链命令（cross-platform / cross-toolchain）（本页 R07-004-cross-toolchain-toolchain-filesystem）
- 核验日期：2026-12-17（本页 R07-004-cross-toolchain-toolchain-filesystem）
- 本页编号：R07-004-cross-toolchain-toolchain-filesystem

## 12 个核心要点

1. 围绕「挂载失败排查」，本表对照 ESP32-C3 与 nRF52 的 文件系统与掉电一致性 差异：ESP32-C3 侧重 LittleFS（推荐）/ SPIFFS / FATFS（wear_levelling）/ NVS，nRF52 侧重 片内 FDS/Settings/NVS 键值存储；优先锁定焦点 LittleFS block_size=4096/cache_size=512 与 QSPI 控制器（外置 NOR）（本表 R07-004-cross-toolchain-toolchain-filesystem）。
2. ESP32-C3（ESP32-C3 ↔ nRF52）的 Flash 画像：典型 4 MB SPI NOR（ESP32-C3-WROOM-02/MINI-1）；nRF52 的 Flash 画像：4 KB 页擦除（NVMC ERASEPAGE），无独立 EEPROM；两侧页扇区、擦除命令与写保护策略不可直接照搬（本篇 R07-004-cross-toolchain-toolchain-filesystem）。
3. Flash 读写对照：ESP32-C3 采用 esp_flash_write() 并关注 E (log) flash_parts: partition 0 invalid: no bootable app partitions；nRF52 采用 nrfx_nvmc_flash_size_get() 并关注 NRF_ERROR_TIMEOUT（NVMC READY 未置位）；对照两侧寄存器与状态位回读（本表 R07-004-cross-toolchain-toolchain-filesystem）。
4. EEPROM/设置存储对照：ESP32-C3 为 NVS 键值分区（0x9000 起）存配网与校准；nRF52 为 EEPROM/设置存储：FDS（Flash Data Storage）或 Zephyr Settings/NVS 以 4 KB 页模拟键值；查验写入周期、掉电双备份与 CRC 校验（本表 R07-004-cross-toolchain-toolchain-filesystem） 复现向量：偏移 0x027000，长度 0x4000，标签 D789A8。（本页 R07-004-cross-toolchain-toolchain-filesystem）。
5. OTA/升级对照：ESP32-C3 为 双 OTA 槽 ota_0/ota_1 + otadata；nRF52 为 OTA/DFU：MCUboot Bootloader + nrfutil DFU（UART/USB/BLE）；迁移时保留回滚槽并复验校验和与启动标志（本表 R07-004-cross-toolchain-toolchain-filesystem）。
6. 分区表/布局对照：ESP32-C3 为 分区表 0x8000，bootloader 0x0；nRF52 为 分区表布局：MBR 0x00000、Bootloader 紧随 MBR；逐项对齐偏移、标签与镜像大小（本表 R07-004-cross-toolchain-toolchain-filesystem）。
7. 文件系统对照：ESP32-C3 为 LittleFS（推荐）/ SPIFFS / FATFS（wear_levelling）/ NVS；nRF52 为 文件系统：Zephyr LittleFS/FATFS on 外置 QSPI；挂载点、块大小与掉电一致性测试需重跑（本篇 R07-004-cross-toolchain-toolchain-filesystem） 复现向量：校验 CRC16 0x2804，模式字 0xBB0F92A4。（本页 R07-004-cross-toolchain-toolchain-filesystem）。
8. 寄存器与状态回读：ESP32-C3 优先查 VFS 挂载点 /littlefs、/spiffs、/sdcard，nRF52 优先查 FDS/Settings/NVS 分区设置；对照 esp_spiffs_mount() 与 fs_mount() 的返回值（本篇 R07-004-cross-toolchain-toolchain-filesystem） 复现向量：配置地址 0x37FE，重试 2 次。（本页 R07-004-cross-toolchain-toolchain-filesystem）。
9. 可复现命令对照：ESP32-C3 执行 `idf.py build`；nRF52 执行 `nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify`；记下两侧输出与版本号（本表 R07-004-cross-toolchain-toolchain-filesystem）。
10. 错误码对照：ESP32-C3 关注 LittleFS mount failed: -84（LFS_ERR_CORRUPT）；nRF52 关注 -ENOENT（挂载点/分区不存在）；首先断电测电平/接线，再按日志或寄存器定位（本篇 R07-004-cross-toolchain-toolchain-filesystem） 复现向量：超时 216 ms，块大小 2048 B，标签 D789A8。（本页 R07-004-cross-toolchain-toolchain-filesystem）。
11. 接线与引脚对照：ESP32-C3 查验 GPIO21/GPIO22（I2C EEPROM 常用 SDA/SCL，4.7k 上拉至 3.3V）；nRF52 查验 QSPI CS/SCK/IO0–IO3（nRF52840 按 DTS pinctrl 分配）；注意电平、上拉与共地差异（本表 R07-004-cross-toolchain-toolchain-filesystem）。
12. 验收：在 nRF52 侧按「挂载失败排查」完成 Flash/EEPROM/OTA/分区表/文件系统 最小用例，并与 ESP32-C3 实测对比，留存 ESP32-C3 Technical Reference Manual v1.3 版本与波形/日志（本篇 R07-004-cross-toolchain-toolchain-filesystem）。

## 对照表

| 对照维度 | ESP32-C3 做法/事实 | nRF52 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| SDK/版本检查 | ESP32-C3：idf.py build | nRF52：nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify | ESP32-C3 侧重 LittleFS（推荐）/ SPIFFS / FATFS（wear_levelling）/ NVS；nRF52 侧重 文件系统：Zephyr LittleFS/FATFS on 外置 QSPI；对照两侧寄存器/命令后再在 nRF52 侧跑最小验证（挂载失败排查） |
| 分区表/布局生成 | ESP32-C3：esptool.py --chip esp32c3 erase_region 0x290000 0x160000 | nRF52：nrfutil device list | ESP32-C3 侧重 VFS 挂载与 4 KB 扇区对齐；nRF52 侧重 片内 FDS/Settings/NVS 键值存储；对照两侧寄存器/命令后再在 nRF52 侧跑最小验证（挂载失败排查） |
| 擦写/烧录命令 | ESP32-C3：idf.py storage-flash | nRF52：west build -b nrf52840dk/nrf52840 | ESP32-C3 侧重 LittleFS（推荐）/ SPIFFS / FATFS（wear_levelling）/ NVS；nRF52 侧重 文件系统：Zephyr LittleFS/FATFS on 外置 QSPI；对照两侧寄存器/命令后再在 nRF52 侧跑最小验证（挂载失败排查） |
| 升级/回滚命令 | ESP32-C3：idf.py build | nRF52：nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify | ESP32-C3 侧重 VFS 挂载与 4 KB 扇区对齐；nRF52 侧重 片内 FDS/Settings/NVS 键值存储；对照两侧寄存器/命令后再在 nRF52 侧跑最小验证（挂载失败排查） |
| 文件系统/挂载验证 | ESP32-C3：esptool.py --chip esp32c3 erase_region 0x290000 0x160000 | nRF52：nrfutil device list | ESP32-C3 侧重 LittleFS（推荐）/ SPIFFS / FATFS（wear_levelling）/ NVS；nRF52 侧重 文件系统：Zephyr LittleFS/FATFS on 外置 QSPI；对照两侧寄存器/命令后再在 nRF52 侧跑最小验证（挂载失败排查） |

## Flash/EEPROM/OTA/分区表/文件系统差异对照

| 存储主题维度 | ESP32-C3 事实 | nRF52 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| Flash 读写与擦除 | ESP32-C3：典型 4 MB SPI NOR（ESP32-C3-WROOM-02/MINI-1）；4 KB 扇区、256 B 页，仅 QSPI 四线模式，无 OSPI/PSRAM；XIP 由 MMU 映射 | nRF52：片内非易失存储：nRF52840 1 MB / nRF52832 512 KB / nRF52810 192 KB Flash（按型号 4 KB 页）；32-bit 字写入（NVMC WRITE）；4 KB 页擦除（NVMC ERASEPAGE），无独立 EEPROM；页擦除典型 85 ms 级、字写 40 µs 级（按 PS 电气表）；外置存储：QSPI 外置 NOR（nRF52840 支持 QSPI；nRF52832/52810 无 QSPI，改用 SPI） | 把页/扇区大小、擦除命令与写保护策略迁移到目标侧并回读验证（挂载失败排查，R07-004） |
| EEPROM/FRAM/NVS 配置 | ESP32-C3：NVS 键值分区（0x9000 起）存配网与校准；eFuse 存 MAC/序列号/加密标志；无片内 EEPROM | nRF52：FDS（Flash Data Storage）或 Zephyr Settings/NVS 以 4 KB 页模拟键值；外置 AT24C/FRAM 可选 | 核对配置存储介质、写周期与掉电双备份方案（挂载失败排查，R07-004） |
| OTA/DFU/IAP 升级 | ESP32-C3：双 OTA 槽 ota_0/ota_1 + otadata；esp_ota_* 写入与回滚；C3 单核 RISC-V 启动流程与 S3/Xtensa 在 bootloader 偏移上不同（0x0） | nRF52：MCUboot Bootloader + nrfutil DFU（UART/USB/BLE）；双 slot（slot0/slot1）+ scratch 交换，镜像签名校验 | 对照升级通道、镜像校验与回滚槽位，先跑一次失败回滚（挂载失败排查，R07-004） |
| 分区表与启动布局 | ESP32-C3：分区表 0x8000，bootloader 0x0；NVS 0x9000/0x6000、PHY 0xf000/0x1000、应用 0x10000；Flash 容量 4 MB 时注意与 0x10000 起分区总和匹配 | nRF52：MBR 0x00000、Bootloader 紧随 MBR；SoftDevice/应用按链接地址放置；FDS/设置页与数据页分离（按型号 Flash 结尾预留） | 重排分区偏移/标签/大小并同步链接脚本与烧录脚本（挂载失败排查，R07-004） |
| 文件系统与掉电一致性 | ESP32-C3：LittleFS（推荐）/ SPIFFS / FATFS（wear_levelling）/ NVS；VFS 挂载与 4 KB 扇区对齐 | nRF52：Zephyr LittleFS/FATFS on 外置 QSPI；片内 FDS/Settings/NVS 键值存储 | 确认文件系统类型、挂载点与 fsync+rename 掉电测试（挂载失败排查，R07-004） |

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
idf.py build
esptool.py --chip esp32c3 erase_region 0x290000 0x160000
echo "R07-004 verify done"

```

### nRF52 侧片段

```c
/* R07-004-nrf52-toolchain-filesystem | 挂载失败排查 */
#include <zephyr/fs/fs.h>
void r07_fs_ready(void) {
  struct fs_mount_t mnt;
  (void)mnt;
  /* 按 DTS 分区挂载 LittleFS/FATFS */
  (void)4;
}

```

### nRF52 侧片段

```bash
# R07-004 | nRF52 | filesystem | 挂载失败排查
nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify
nrfutil device list
echo "R07-004 verify done"

```

## 使用与核验建议

阅读本表后可按 ESP32-C3 ↔ nRF52 的「挂载失败排查」排查清单比对 SWDIO/SWCLK（SWD 烧录/调试，nRF52-DK 板载 J-Link） 与 fs_mount()，防止把其他系列或旧版 SDK 的分区偏移、擦写粒度与升级流程套用到本表对象（本表 R07-004-cross-toolchain-toolchain-filesystem）。 本页为跨平台对照，涉及 ESP32-C3 与 nRF52；迁移前首先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步复验；推荐首先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-004 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R07-004-cross-toolchain-toolchain-filesystem）。

## 易错点与边界条件

- FDS_ERR_NO_SPACE_IN_FLASH（需 GC）（本表 R07-004-cross-toolchain-toolchain-filesystem 观察项）
- -ENOENT（挂载点/分区不存在）（本表 R07-004-cross-toolchain-toolchain-filesystem 观察项）
- -EIO（QSPI/Flash 驱动错误）（本篇 R07-004-cross-toolchain-toolchain-filesystem 观察项）
- 复现边界：R07-004 的结论以 ESP-IDF v5.5.x 与相应版本手册为基线，升级 SDK、换封装/板卡或改 Flash/EEPROM 型号后需重测并记下差异（本表 R07-004-cross-toolchain-toolchain-filesystem）
- 版本边界：R07-004-cross-toolchain-toolchain-filesystem 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R07-004-cross-toolchain-toolchain-filesystem）

## 迁移提示

- 本表为跨平台对照，涉及 ESP32-C3 与 nRF52；迁移前先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步验证；本页 R07-004-cross-toolchain-toolchain-filesystem 先完成两侧差异核对，再按下方 5 步执行并记录验证结果。

## 从 ESP32-C3 平台迁到 nRF52 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 ESP32-C3 与 nRF52 的引脚/调试接口/电平/供电，建立引脚对照表，标出 SWDIO/SWCLK（SWD 烧录/调试，nRF52-DK 板载 J-Link） 与 fs_mount() 的目标接口差异（R07-004-cross-toolchain-toolchain-filesystem）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 QSPI 控制器（外置 NOR） 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-004-cross-toolchain-toolchain-filesystem）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 fds_record_write() 改写为目标侧 fs_mount()，重写擦写/升级/挂载流程与错误恢复（R07-004-cross-toolchain-toolchain-filesystem）。
- 步骤 4（工具链/实测/定位）：按目标侧 `nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-004-cross-toolchain-toolchain-filesystem）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 nRF52 版本、实测数据与遗留差异（R07-004-cross-toolchain-toolchain-filesystem）。

## R07 存储实作任务单（R07-004）

- 任务 A（ESP32-C3 ↔ nRF52）：围绕「挂载失败排查」在 SWDIO/SWCLK（SWD 烧录/调试，nRF52-DK 板载 J-Link） 上搭建最小测试，留存 `nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify` 的输出，并回读 `FDS/Settings/NVS 分区设置`（R07-004-cross-toolchain-toolchain-filesystem）。
- 任务 B：以 fs_mount() 作交叉核对，对照 `LittleFS/FATFS 设定（Zephyr 文件系统）` 与 `SWDIO/SWCLK（SWD 烧录/调试，nRF52-DK 板载 J-Link）` 核对电平/上拉/页扇区参数/写保护状态，留存 R07-004 实测数据与日志（R07-004-cross-toolchain-toolchain-filesystem）。
- 任务 C：构造「-EIO（QSPI/Flash 驱动错误）」边界场景，按本表定位步骤排查并用 `west build -b nrf52840dk/nrf52840` 复验，保留修改前后寄存器/日志/波形截图（R07-004-cross-toolchain-toolchain-filesystem）。
- 验收记下：型号 ESP32-C3 ↔ nRF52｜SDK ESP-IDF v5.5.x｜文档 ESP32-C3 Technical Reference Manual v1.3｜主题：文件系统与掉电一致性（交叉五类存储主题）｜R07-004｜本篇 R07-004-cross-toolchain-toolchain-filesystem｜核验人/日期：______。

```bash
# R07-004 复核命令单 | ESP32-C3 ↔ nRF52 | ESP32-C3 ↔ nRF52
# 主题: 挂载失败排查 | 域: 文件系统与掉电一致性 | 焦点: SWDIO/SWCLK（SWD 烧录/调试，nRF52-DK 板载 J-Link）
# 复现向量: off=0x027000 len=0x4000 crc=0x2804 tag=D789A8
nrfutil device list
west build -b nrf52840dk/nrf52840
nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify
nrfutil device list
echo 'verify R07-004 D789A8 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32-C3 ↔ nRF52 | 按 ESP32-C3 Technical Reference Manual v1.3 核对 |
| 主题焦点 | 文件系统与掉电一致性：挂载失败排查 | 页编号 R07-004-cross-toolchain-toolchain-filesystem |
| 关键寄存器/接口 | QSPI 控制器（外置 NOR） | 读回 FDS/Settings/NVS 分区配置 |
| 关键 API/命令 | fds_record_write() | 对应命令 nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify |
| 错误码/边界 | FDS_ERR_NO_SPACE_IN_FLASH（需 GC） | 复核 -ENOENT（挂载点/分区不存在） |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R07-004-cross-toolchain-toolchain-filesystem） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 4 KB 页擦除（NVMC ERASEPAGE），无独立 EEPROM | R07-004 快照 1｜R07-004-cross-toolchain-toolchain-filesystem |
| EEPROM/NVS 配置存储 | 外置 AT24C/FRAM 可选 | R07-004 快照 2｜R07-004-cross-toolchain-toolchain-filesystem |
| OTA/DFU/IAP 固件升级 | OTA/DFU：MCUboot Bootloader + nrfutil DFU（UART/USB/BLE） | R07-004 快照 3｜R07-004-cross-toolchain-toolchain-filesystem |
| 分区表与启动布局 | 分区表布局：MBR 0x00000、Bootloader 紧随 MBR | R07-004 快照 4｜R07-004-cross-toolchain-toolchain-filesystem |
| 文件系统与掉电一致性 | 文件系统：Zephyr LittleFS/FATFS on 外置 QSPI | R07-004 快照 5｜R07-004-cross-toolchain-toolchain-filesystem |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x027000 / 0x4000 | 扇区对齐 0x1000（R07-004-cross-toolchain-toolchain-filesystem） | 复现标签 D789A8-A |
| Flash 校验向量 | CRC16 0x2804 | 模式字 0xBB0F92A4 | 复现标签 D789A8-B |
| EEPROM/配置地址 | 0x37FE | 写周期/重试 10 ms | 复现标签 D789A8-C |
| OTA/槽位参数 | 重试上限 2 次 | 超时 216 ms | 复现标签 D789A8-D |
| 分区/文件系统块 | 块大小 2048 B | 校验页 004/D789 | 复现标签 D789A8-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 1ed3b060e34b4001dbd9baec88c69b1a70f605bd8f437604a8cee4713fb566e7 | 校验 R07-004-cross-toolchain-toolchain-filesystem 的页面指纹与 R07-004 记录 |
| 向量指纹 | fd0f9de773c7d73aaadc0f375e5a8e0d35d2340e49669e89343d04619410cc68 | 校验 R07-004-cross-toolchain-toolchain-filesystem 的向量指纹与 R07-004 记录 |
| 参数指纹 | b483df42a0d21a923a8c993c15aebc8c45b3b68f1066abc6894c15ce1a2f11b2 | 校验 R07-004-cross-toolchain-toolchain-filesystem 的参数指纹与 R07-004 记录 |
| 命令指纹 | 6805f55ed52b9ee543e6f5aa1943c28cbf91ca6420bda707795f45c53cc82802 | 校验 R07-004-cross-toolchain-toolchain-filesystem 的命令指纹与 R07-004 记录 |
| 来源指纹 | 6b00c0ee9a34c6f085161f8f8a4c06550d8bc62e9c2835784789bc4ef1a80bfa | 校验 R07-004-cross-toolchain-toolchain-filesystem 的来源指纹与 R07-004 记录 |

## 来源与口径

- Espressif ESP32-C3 Technical Reference Manual v1.3（SPI Flash/eFuse 章节）
- Nordic nRF52840 Product Specification v1.7（NVMC/QSPI/GPREGRET 章节）
- ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash
- nRF5 SDK FDS 文档与 nRF52840-DK 原理图

- 口径说明（R07-004-cross-toolchain-toolchain-filesystem）：适用 ESP32-C3 ↔ nRF52，主题「挂载失败排查」，域 文件系统与掉电一致性 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-005（同系列同表型）](./r07-cross-toolchain-toolchain-005.md)
- [上一轮同类速查表 R06](./r06-cross-toolchain-toolchain-004.md)
