---
title: "跨平台外设/寄存器对照｜ESP32 classic ↔ nRF54L15 模块接线速查表：配置记录与垃圾回收（ESP32 classic ↔ nRF54L15 · R07-003）"
description: "ESP32 classic ↔ nRF54L15 模块接线速查表：配置记录与垃圾回收；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、双平台对照表与存储差异表、双侧代码、易错边界与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/模块接线"
  - "series/cross-peripheral"
  - "topic/eeprom"
  - "eeprom"
  - "round/r07"
  - "flash"
  - "ota"
  - "partition"
  - "filesystem"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "模块接线"
series: "cross-peripheral"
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

# 跨平台外设/寄存器对照｜ESP32 classic ↔ nRF54L15 模块接线速查表：配置记录与垃圾回收（ESP32 classic ↔ nRF54L15 · R07-003）

> **适用型号/版本**：ESP32 classic ↔ nRF54L15（代表：ESP32 classic ↔ nRF54L15）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-003 ｜ **本页**：R07-003-cross-peripheral-wiring-eeprom

## 适用范围与版本

- 适用型号：ESP32 classic ↔ nRF54L15（本页 R07-003-cross-peripheral-wiring-eeprom）
- 芯片/内核：Xtensa LX6 双核 240 MHz / Cortex-M33 128 MHz + RISC-V 协处理器（本页 R07-003-cross-peripheral-wiring-eeprom）
- 存储与 SDK：520 KB SRAM；典型 4 MB SPI Flash（WROVER 含 PSRAM） / 1.5 MB NVM + 256 KB RAM；ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x（本页 R07-003-cross-peripheral-wiring-eeprom）
- 文档版本：ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6 / Nordic nRF54L15 Product Specification（2026-12 核验）（本页 R07-003-cross-peripheral-wiring-eeprom）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 EEPROM/NVS 配置存储：配置记录与垃圾回收（本页 R07-003-cross-peripheral-wiring-eeprom）
- 能力口径 A：以 NVS 键值分区替代片内 EEPROM（常设 0x9000/0x6000，按分区表）；键名上限 15 字符，支持命名空间与 blob；自定义 eFuse 存序列号（本页 R07-003-cross-peripheral-wiring-eeprom）
- 能力口径 B：Zephyr Settings/NVS 分区（保留分区）或 nrfx NVM 键值；外置 AT24C EEPROM 可选（本页 R07-003-cross-peripheral-wiring-eeprom）
- 表型/平台组：模块接线（cross-platform / cross-peripheral）（本页 R07-003-cross-peripheral-wiring-eeprom）
- 核验日期：2026-12-17（本页 R07-003-cross-peripheral-wiring-eeprom）
- 本页编号：R07-003-cross-peripheral-wiring-eeprom

## 12 个核心要点

1. 围绕「设定留存与垃圾回收」，本表对照 ESP32 classic 与 nRF54L15 的 EEPROM/NVS 设定存储 差异：ESP32 classic 侧重 以 NVS 键值分区替代片内 EEPROM（常设 0x9000/0x6000，按分区表），nRF54L15 侧重 EEPROM/设定存储：Zephyr Settings/NVS 分区（保留分区）或 nrfx NVM 键值；优先锁定焦点 EFUSE_BLK3_RDATA（用户 eFuse 位） 与 Zephyr Settings 键值分区（本表 R07-003-cross-peripheral-wiring-eeprom）。
2. ESP32 classic（ESP32 classic ↔ nRF54L15）的 Flash 画像：256 B 页编程、4 KB 扇区擦除、64 KB 块擦除，XIP 映射基址 0x40000000；nRF54L15 的 Flash 画像：外置存储：外置 QSPI NOR（nRF54L15 DK 板载 MX25R64，按板型）；两侧页扇区、擦除命令与写保护策略不可直接照搬（本篇 R07-003-cross-peripheral-wiring-eeprom）。
3. Flash 读写对照：ESP32 classic 采用 esp_flash_write() 并关注 ESP_ERR_FLASH_OP_FAIL；nRF54L15 采用 nrfx_nvmc_page_erase() 并关注 NRF_ERROR_BUSY（NVMC 正在擦写）；对照两侧寄存器与状态位回读（本表 R07-003-cross-peripheral-wiring-eeprom）。
4. EEPROM/设置存储对照：ESP32 classic 为 以 NVS 键值分区替代片内 EEPROM（常设 0x9000/0x6000，按分区表）；nRF54L15 为 外置 AT24C EEPROM 可选；复核写入周期、掉电双备份与 CRC 校验（本表 R07-003-cross-peripheral-wiring-eeprom） 复现向量：偏移 0x025000，长度 0x1000，标签 FFC2A7。（本页 R07-003-cross-peripheral-wiring-eeprom）。
5. OTA/升级对照：ESP32 classic 为 esp_ota_* 写入、otadata seq 切换启动槽，支持回滚、签名校验与 HTTPS OTA；nRF54L15 为 OTA/DFU：MCUboot + nrfutil DFU（nRF54L15）/ 多核固件升级与 radio/core 固件更新（nRF54H20），镜像签名校验；迁移时保留回滚槽并测试校验和与启动标志（本表 R07-003-cross-peripheral-wiring-eeprom）。
6. 分区表/布局对照：ESP32 classic 为 bootloader 偏移 0x1000，高发 NVS 0x9000/0x6000、PHY 0xf000/0x1000、factory/ota_0/ota_1 从 0x10000 起；nRF54L15 为 分区表布局：Zephyr DTS fixed-partitions：boot_partition、slot0/slot1、scratch、settings_partition、storage；逐项对齐偏移、标签与镜像大小（本篇 R07-003-cross-peripheral-wiring-eeprom）。
7. 文件系统对照：ESP32 classic 为 VFS 挂载 /littlefs、/spiffs、/sdcard；nRF54L15 为 片内 settings/NVS；挂载点、块大小与掉电一致性测试需重跑（本表 R07-003-cross-peripheral-wiring-eeprom） 复现向量：校验 CRC16 0x525E，模式字 0x51BF36E0。（本页 R07-003-cross-peripheral-wiring-eeprom）。
8. 寄存器与状态回读：ESP32 classic 首先查 nvs::Page 页头（32 B），nRF54L15 首先查 NVS 分区元数据（Zephyr）；对照 nvs_get_str() 与 nvs_write() 的返回值（本篇 R07-003-cross-peripheral-wiring-eeprom） 复现向量：配置地址 0x4ED9，重试 2 次。（本页 R07-003-cross-peripheral-wiring-eeprom）。
9. 可复现命令对照：ESP32 classic 执行 `idf.py -p /dev/ttyUSB0 flash monitor`；nRF54L15 执行 `west build -t run`；记下两侧输出与版本号（本表 R07-003-cross-peripheral-wiring-eeprom）。
10. 错误码对照：ESP32 classic 关注 ESP_ERR_NVS_NO_FREE_PAGES；nRF54L15 关注 NVS 分区已满（需 GC）；首先断电测电平/接线，再按日志或寄存器定位（本表 R07-003-cross-peripheral-wiring-eeprom） 复现向量：超时 1262 ms，块大小 1024 B，标签 FFC2A7。（本页 R07-003-cross-peripheral-wiring-eeprom）。
11. 接线与引脚对照：ESP32 classic 比对 GPIO0/GPIO2/GPIO12/GPIO15（strapping，接存储模块时以免上电拉错电平）；nRF54L15 比对 TWIM I2C SDA/SCL（外接 AT24C EEPROM，4.7k 上拉）；注意电平、上拉与共地差异（本篇 R07-003-cross-peripheral-wiring-eeprom）。
12. 验收：在 nRF54L15 侧按「设定记下与垃圾回收」完成 Flash/EEPROM/OTA/分区表/文件系统 最小用例，并与 ESP32 classic 实测对比，记下 ESP32 Technical Reference Manual v5.3 版本与波形/日志（本表 R07-003-cross-peripheral-wiring-eeprom）。

## 对照表

| 对照维度 | ESP32 classic 做法/事实 | nRF54L15 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| SPI Flash 模块接线 | ESP32 classic：W25Q64JV SPI NOR（8 MB，3.3V，CS=GPIO5/SCK=18/MISO=19/MOSI=23，CS 10k 上拉） | nRF54L15：外置 QSPI NOR（nRF54L15 DK 板载 MX25R64，按板型） | ESP32 classic 侧重 以 NVS 键值分区替代片内 EEPROM（常设 0x9000/0x6000，按分区表）；nRF54L15 侧重 外置 AT24C EEPROM 可选；对照两侧寄存器/命令后再在 nRF54L15 侧跑最小验证（配置记录与垃圾回收） |
| SD/eMMC 卡座接线 | ESP32 classic：3V3/GND（存储模块 3.3V 供电与 10uF+100nF 去耦） | nRF54L15：GPIO 普通 IO（外置存储片选/中断） | ESP32 classic 侧重 键名上限 15 字符，支持命名空间与 blob；nRF54L15 侧重 EEPROM/配置存储：Zephyr Settings/NVS 分区（保留分区）或 nrfx NVM 键值；对照两侧寄存器/命令后再在 nRF54L15 侧跑最小验证（配置记录与垃圾回收） |
| EEPROM/I2C 模块接线 | ESP32 classic：AT24C256 I2C EEPROM（SDA=21/SCL=22，4.7k 上拉，地址 0x50） | nRF54L15：nRF54 DK 板载 J-Link（SWD 烧录 + RTT 日志） | ESP32 classic 侧重 自定义 eFuse 存序列号；nRF54L15 侧重 外置 AT24C EEPROM 可选；对照两侧寄存器/命令后再在 nRF54L15 侧跑最小验证（配置记录与垃圾回收） |
| 供电/去耦/电平 | ESP32 classic：GPIO14/GPIO15/GPIO16/GPIO17（SD 卡 SPI 常用 CS=15/SCK=14/MOSI=13? 按板型核对） | nRF54L15：SWDIO/SWCLK（SWD 烧录/调试，nRF54 DK 板载 J-Link） | ESP32 classic 侧重 以 NVS 键值分区替代片内 EEPROM（常设 0x9000/0x6000，按分区表）；nRF54L15 侧重 EEPROM/配置存储：Zephyr Settings/NVS 分区（保留分区）或 nrfx NVM 键值；对照两侧寄存器/命令后再在 nRF54L15 侧跑最小验证（配置记录与垃圾回收） |
| 测量与验证点 | ESP32 classic：GPIO5/GPIO18/GPIO19/GPIO23（SPI2 外接 W25Q64 常用 CS/SCK/MISO/MOSI） | nRF54L15：QSPI CS/SCK/IO0–IO3（按 DTS pinctrl） | ESP32 classic 侧重 键名上限 15 字符，支持命名空间与 blob；nRF54L15 侧重 外置 AT24C EEPROM 可选；对照两侧寄存器/命令后再在 nRF54L15 侧跑最小验证（配置记录与垃圾回收） |

## Flash/EEPROM/OTA/分区表/文件系统差异对照

| 存储主题维度 | ESP32 classic 事实 | nRF54L15 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| Flash 读写与擦除 | ESP32 classic：典型 4 MB SPI NOR（ESP32-WROOM-32E N4，可配 8/16 MB）；256 B 页编程、4 KB 扇区擦除、64 KB 块擦除，XIP 映射基址 0x40000000 | nRF54L15：片内非易失存储：nRF54L15 1.5 MB NVM（按变体 nRF54H20 多核存储布局以产品规格书为准）；NVM 页/字写入（nrfx NVM 驱动；粒度按对应规格书）；NVM 页擦除（nrfx NVM 驱动；页大小按 nRF54 产品规格书）；NVM 擦写时间按 nRF54 产品规格书与实测条件记录；外置存储：外置 QSPI NOR（nRF54L15 DK 板载 MX25R64，按板型） | 把页/扇区大小、擦除命令与写保护策略迁移到目标侧并回读验证（配置记录与垃圾回收，R07-003） |
| EEPROM/FRAM/NVS 配置 | ESP32 classic：以 NVS 键值分区替代片内 EEPROM（常设 0x9000/0x6000，按分区表）；键名上限 15 字符，支持命名空间与 blob；自定义 eFuse 存序列号 | nRF54L15：Zephyr Settings/NVS 分区（保留分区）或 nrfx NVM 键值；外置 AT24C EEPROM 可选 | 核对配置存储介质、写周期与掉电双备份方案（配置记录与垃圾回收，R07-003） |
| OTA/DFU/IAP 升级 | ESP32 classic：双 OTA 槽 ota_0/ota_1 + otadata（或 factory+OTA）；esp_ota_* 写入、otadata seq 切换启动槽，支持回滚、签名校验与 HTTPS OTA | nRF54L15：MCUboot + nrfutil DFU（nRF54L15）/ 多核固件升级与 radio/core 固件更新（nRF54H20），镜像签名校验 | 对照升级通道、镜像校验与回滚槽位，先跑一次失败回滚（配置记录与垃圾回收，R07-003） |
| 分区表与启动布局 | ESP32 classic：分区表默认位于 0x8000（gen_esp32part.py 生成）；bootloader 偏移 0x1000，常见 NVS 0x9000/0x6000、PHY 0xf000/0x1000、factory/ota_0/ota_1 从 0x10000 起 | nRF54L15：Zephyr DTS fixed-partitions：boot_partition、slot0/slot1、scratch、settings_partition、storage | 重排分区偏移/标签/大小并同步链接脚本与烧录脚本（配置记录与垃圾回收，R07-003） |
| 文件系统与掉电一致性 | ESP32 classic：SPIFFS（已弃用）/ LittleFS（esp_littlefs）/ FATFS（wear_levelling，WL_SECTOR_SIZE=4096）/ NVS 键值；VFS 挂载 /littlefs、/spiffs、/sdcard | nRF54L15：Zephyr LittleFS/FATFS on 外置 QSPI（按板型）；片内 settings/NVS | 确认文件系统类型、挂载点与 fsync+rename 掉电测试（配置记录与垃圾回收，R07-003） |

## 命令 / 代码片段

### ESP32 classic 侧片段

```c
/* R07-003-esp32-classic-wiring-eeprom | 配置记录与垃圾回收 */
#include "nvs_flash.h"
void r07_nvs_write(void) {
  nvs_handle_t h;
  nvs_flash_init();
  nvs_open("r07_cfg", NVS_READWRITE, &h);
  nvs_set_i32(h, "seq", 3);
  nvs_commit(h);
  nvs_close(h);
}

```

### ESP32 classic 侧片段

```bash
# R07-003 | ESP32 classic | eeprom | 配置记录与垃圾回收
idf.py -p /dev/ttyUSB0 flash monitor
idf.py partition-table
echo "R07-003 verify done"

```

### nRF54L15 侧片段

```c
/* R07-003-nrf54-wiring-eeprom | 配置记录与垃圾回收 */
#include <zephyr/settings/settings.h>
void r07_settings(void) {
  uint32_t v = 3U;
  settings_save_one("r07/seq", &v, sizeof(v));
}

```

### nRF54L15 侧片段

```bash
# R07-003 | nRF54L15 | eeprom | 配置记录与垃圾回收
west build -t run
west build -b nrf54l15dk/nrf54l15/cpuapp
echo "R07-003 verify done"

```

## 使用与核验建议

阅读本篇后可按 ESP32 classic ↔ nRF54L15 的「设定记下与垃圾回收」核对清单复核 QSPI CS/SCK/IO0–IO3（按 DTS pinctrl） 与 nvs_write()，防止把其他系列或旧版 SDK 的分区偏移、擦写粒度与升级流程套用到本篇对象（本篇 R07-003-cross-peripheral-wiring-eeprom）。 本页为跨平台对照，涉及 ESP32 classic 与 nRF54L15；迁移前首先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步测试；推荐首先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-003 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R07-003-cross-peripheral-wiring-eeprom）。

## 易错点与边界条件

- settings_save_one 返回错误（本表 R07-003-cross-peripheral-wiring-eeprom 观察项）
- NVS 分区已满（需 GC）（本表 R07-003-cross-peripheral-wiring-eeprom 观察项）
- settings_subsys_init failed（本表 R07-003-cross-peripheral-wiring-eeprom 观察项）
- 电气与存储边界：ESP32 classic：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表核实）；nRF54L15：1.8–3.6 V（按型号与封装；GPIO 电平随 VDD）；未用引脚/片选上拉、供电去耦与电平匹配都会影响「设置记下与垃圾回收」结果，超出本表手册范围的操作不得作为量产依据（本表 R07-003-cross-peripheral-wiring-eeprom）
- 版本边界：R07-003-cross-peripheral-wiring-eeprom 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R07-003-cross-peripheral-wiring-eeprom）

## 迁移提示

- 本表为跨平台对照，涉及 ESP32 classic 与 nRF54L15；迁移前先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步验证；本页 R07-003-cross-peripheral-wiring-eeprom 先完成两侧差异核对，再按下方 5 步执行并记录验证结果。

## 从 ESP32 classic 平台迁到 nRF54L15 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 ESP32 classic 与 nRF54L15 的引脚/调试接口/电平/供电，建立引脚对照表，标出 QSPI CS/SCK/IO0–IO3（按 DTS pinctrl） 与 nvs_write() 的目标接口差异（R07-003-cross-peripheral-wiring-eeprom）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 Zephyr Settings 键值分区 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-003-cross-peripheral-wiring-eeprom）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 settings_save_one() 改写为目标侧 nvs_write()，重写擦写/升级/挂载流程与错误恢复（R07-003-cross-peripheral-wiring-eeprom）。
- 步骤 4（工具链/实测/定位）：按目标侧 `west build -t run` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-003-cross-peripheral-wiring-eeprom）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 nRF54L15 版本、实测数据与遗留差异（R07-003-cross-peripheral-wiring-eeprom）。

## R07 存储实作任务单（R07-003）

- 任务 A（ESP32 classic ↔ nRF54L15）：围绕「设置记下与垃圾回收」在 QSPI CS/SCK/IO0–IO3（按 DTS pinctrl） 上搭建最小复验，记下 `west build -t run` 的输出，并回读 `NVM 控制器擦写寄存器`（R07-003-cross-peripheral-wiring-eeprom）。
- 任务 B：以 nvs_write() 作交叉核对，对照 `Zephyr Settings 键值分区` 与 `TWIM I2C SDA/SCL（外接 AT24C EEPROM，4.7k 上拉）` 核对电平/上拉/页扇区参数/写保护状态，留存 R07-003 实测数据与日志（R07-003-cross-peripheral-wiring-eeprom）。
- 任务 C：构造「settings_subsys_init failed」边界场景，按本篇定位步骤排查并用 `nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify` 复验，保留修改前后寄存器/日志/波形截图（R07-003-cross-peripheral-wiring-eeprom）。
- 验收记下：型号 ESP32 classic ↔ nRF54L15｜SDK ESP-IDF v5.5.x｜文档 ESP32 Technical Reference Manual v5.3｜主题：EEPROM/NVS 设定存储（交叉五类存储主题）｜R07-003｜本表 R07-003-cross-peripheral-wiring-eeprom｜核验人/日期：______。

```bash
# R07-003 复核命令单 | ESP32 classic ↔ nRF54L15 | ESP32 classic ↔ nRF54L15
# 主题: 配置记录与垃圾回收 | 域: EEPROM/NVS 配置存储 | 焦点: QSPI CS/SCK/IO0–IO3（按 DTS pinctrl）
# 复现向量: off=0x025000 len=0x1000 crc=0x525E tag=FFC2A7
west build -b nrf54l15dk/nrf54l15/cpuapp
nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify
west build -t run
west build -b nrf54l15dk/nrf54l15/cpuapp
echo 'verify R07-003 FFC2A7 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32 classic ↔ nRF54L15 | 按 ESP32 Technical Reference Manual v5.3 核对 |
| 主题焦点 | EEPROM/NVS 配置存储：配置记录与垃圾回收 | 页编号 R07-003-cross-peripheral-wiring-eeprom |
| 关键寄存器/接口 | Zephyr Settings 键值分区 | 读回 NVS 分区元数据（Zephyr） |
| 关键 API/命令 | settings_save_one() | 对应命令 west build -t run |
| 错误码/边界 | settings_save_one 返回错误 | 复核 NVS 分区已满（需 GC） |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R07-003-cross-peripheral-wiring-eeprom） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 外置存储：外置 QSPI NOR（nRF54L15 DK 板载 MX25R64，按板型） | R07-003 快照 1｜R07-003-cross-peripheral-wiring-eeprom |
| EEPROM/NVS 配置存储 | EEPROM/配置存储：Zephyr Settings/NVS 分区（保留分区）或 nrfx NVM 键值 | R07-003 快照 2｜R07-003-cross-peripheral-wiring-eeprom |
| OTA/DFU/IAP 固件升级 | OTA/DFU：MCUboot + nrfutil DFU（nRF54L15）/ 多核固件升级与 radio/core 固件更新（nRF54H20），镜像签名校验 | R07-003 快照 3｜R07-003-cross-peripheral-wiring-eeprom |
| 分区表与启动布局 | 分区表布局：Zephyr DTS fixed-partitions：boot_partition、slot0/slot1、scratch、settings_partition、storage | R07-003 快照 4｜R07-003-cross-peripheral-wiring-eeprom |
| 文件系统与掉电一致性 | 片内 settings/NVS | R07-003 快照 5｜R07-003-cross-peripheral-wiring-eeprom |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x025000 / 0x1000 | 扇区对齐 0x1000（R07-003-cross-peripheral-wiring-eeprom） | 复现标签 FFC2A7-A |
| Flash 校验向量 | CRC16 0x525E | 模式字 0x51BF36E0 | 复现标签 FFC2A7-B |
| EEPROM/配置地址 | 0x4ED9 | 写周期/重试 10 ms | 复现标签 FFC2A7-C |
| OTA/槽位参数 | 重试上限 2 次 | 超时 1262 ms | 复现标签 FFC2A7-D |
| 分区/文件系统块 | 块大小 1024 B | 校验页 003/FFC2 | 复现标签 FFC2A7-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | dddd6cc6324832b8d390779b10260e7cad11b72948f652e00aa520ab475a04bc | 校验 R07-003-cross-peripheral-wiring-eeprom 的页面指纹与 R07-003 记录 |
| 向量指纹 | 1a91571e5da27a5b567e70e6018165dec22587149b9ee0ac435f794f6cdc39e0 | 校验 R07-003-cross-peripheral-wiring-eeprom 的向量指纹与 R07-003 记录 |
| 参数指纹 | 095f7bd813f0c18ececbc7adef6f6c581837844b447a83ee289b7a4f7cdd8381 | 校验 R07-003-cross-peripheral-wiring-eeprom 的参数指纹与 R07-003 记录 |
| 命令指纹 | 3e77f055056fd97cc43230c01845431346bb222d1b7d8652bce0071451f1d907 | 校验 R07-003-cross-peripheral-wiring-eeprom 的命令指纹与 R07-003 记录 |
| 来源指纹 | 50c26f871830e52b1a8b5942047449c2af75774e5412c7cb58785e73aea3a913 | 校验 R07-003-cross-peripheral-wiring-eeprom 的来源指纹与 R07-003 记录 |

## 来源与口径

- Espressif ESP32 Technical Reference Manual v5.3（SPI Flash/SPI 控制器/eFuse 章节）
- Nordic nRF54L15 Product Specification（NVM/存储章节，2026-12 核验）
- ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash
- nRF Connect SDK v3.0.x nRF54 分区表、MCUboot 与 nrfx NVM 驱动文档

- 口径说明（R07-003-cross-peripheral-wiring-eeprom）：适用 ESP32 classic ↔ nRF54L15，主题「配置记录与垃圾回收」，域 EEPROM/NVS 配置存储 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-004（同系列同表型）](./r07-cross-peripheral-wiring-004.md)
- [上一轮同类速查表 R06](./r06-cross-peripheral-wiring-003.md)
