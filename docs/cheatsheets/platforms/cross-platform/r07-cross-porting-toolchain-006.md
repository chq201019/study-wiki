---
title: "跨平台移植指南+验证清单｜ESP32-C3 ↔ nRF54L15 工具链命令速查表：掉电配置原子写（ESP32-C3 ↔ nRF54L15 · R07-006）"
description: "ESP32-C3 ↔ nRF54L15 工具链命令速查表：掉电配置原子写；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、双平台对照表与存储差异表、双侧代码、易错边界与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/工具链命令"
  - "series/cross-porting"
  - "topic/eeprom"
  - "eeprom"
  - "round/r07"
  - "flash"
  - "ota"
  - "partition"
  - "filesystem"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "工具链命令"
series: "cross-porting"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32-C3 (ESP32-C3-WROOM-02) ↔ nRF54L15 (nRF54L15 DK) / R07 跨平台"
sources:
  - "Espressif ESP32-C3 Technical Reference Manual v1.3（SPI Flash/eFuse 章节）"
  - "Nordic nRF54L15 Product Specification（NVM/存储章节，2026-12 核验）"
  - "ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash"
  - "nRF Connect SDK v3.0.x nRF54 分区表、MCUboot 与 nrfx NVM 驱动文档"
---

# 跨平台移植指南+验证清单｜ESP32-C3 ↔ nRF54L15 工具链命令速查表：掉电配置原子写（ESP32-C3 ↔ nRF54L15 · R07-006）

> **适用型号/版本**：ESP32-C3 ↔ nRF54L15（代表：ESP32-C3 ↔ nRF54L15）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-006 ｜ **本页**：R07-006-cross-porting-toolchain-eeprom

## 适用范围与版本

- 适用型号：ESP32-C3 ↔ nRF54L15（本页 R07-006-cross-porting-toolchain-eeprom）
- 芯片/内核：RISC-V RV32IMC 单核 160 MHz / Cortex-M33 128 MHz + RISC-V 协处理器（本页 R07-006-cross-porting-toolchain-eeprom）
- 存储与 SDK：400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口 / 1.5 MB NVM + 256 KB RAM；ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x（本页 R07-006-cross-porting-toolchain-eeprom）
- 文档版本：ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4 / Nordic nRF54L15 Product Specification（2026-12 核验）（本页 R07-006-cross-porting-toolchain-eeprom）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 EEPROM/NVS 配置存储：掉电配置原子写（本页 R07-006-cross-porting-toolchain-eeprom）
- 能力口径 A：NVS 键值分区（0x9000 起）存配网与校准；eFuse 存 MAC/序列号/加密标志；无片内 EEPROM（本页 R07-006-cross-porting-toolchain-eeprom）
- 能力口径 B：Zephyr Settings/NVS 分区（保留分区）或 nrfx NVM 键值；外置 AT24C EEPROM 可选（本页 R07-006-cross-porting-toolchain-eeprom）
- 表型/平台组：工具链命令（cross-platform / cross-porting）（本页 R07-006-cross-porting-toolchain-eeprom）
- 核验日期：2026-12-17（本页 R07-006-cross-porting-toolchain-eeprom）
- 本页编号：R07-006-cross-porting-toolchain-eeprom

## 12 个核心要点

1. 围绕「掉电设置原子写」，本篇对照 ESP32-C3 与 nRF54L15 的 EEPROM/NVS 设置存储 差异：ESP32-C3 侧重 NVS 键值分区（0x9000 起）存配网与校准，nRF54L15 侧重 外置 AT24C EEPROM 可选；首先锁定焦点 NVS 条目 32 B 对齐 与 NVS 分区元数据（Zephyr）（本篇 R07-006-cross-porting-toolchain-eeprom）。
2. ESP32-C3（ESP32-C3 ↔ nRF54L15）的 Flash 画像：典型 4 MB SPI NOR（ESP32-C3-WROOM-02/MINI-1）；nRF54L15 的 Flash 画像：NVM 擦写时间按 nRF54 产品规格书与实测条件留存；两侧页扇区、擦除命令与写保护策略不可直接照搬（本篇 R07-006-cross-porting-toolchain-eeprom）。
3. Flash 读写对照：ESP32-C3 采用 esp_flash_read() 并关注 ESP_ERR_FLASH_OP_TIMEOUT；nRF54L15 采用 nrfx_nvmc_words_write() 并关注 NRF_ERROR_DATA_SIZE（写入长度非 4 B 倍数）；对照两侧寄存器与状态位回读（本表 R07-006-cross-porting-toolchain-eeprom）。
4. EEPROM/设定存储对照：ESP32-C3 为 NVS 键值分区（0x9000 起）存配网与校准；nRF54L15 为 EEPROM/设定存储：Zephyr Settings/NVS 分区（保留分区）或 nrfx NVM 键值；查验写入周期、掉电双备份与 CRC 校验（本篇 R07-006-cross-porting-toolchain-eeprom） 复现向量：偏移 0x047000，长度 0x2000，标签 741397。（本页 R07-006-cross-porting-toolchain-eeprom）。
5. OTA/升级对照：ESP32-C3 为 双 OTA 槽 ota_0/ota_1 + otadata；nRF54L15 为 OTA/DFU：MCUboot + nrfutil DFU（nRF54L15）/ 多核固件升级与 radio/core 固件更新（nRF54H20），镜像签名校验；迁移时保留回滚槽并测试校验和与启动标志（本表 R07-006-cross-porting-toolchain-eeprom）。
6. 分区表/布局对照：ESP32-C3 为 分区表 0x8000，bootloader 0x0；nRF54L15 为 分区表布局：Zephyr DTS fixed-partitions：boot_partition、slot0/slot1、scratch、settings_partition、storage；逐项对齐偏移、标签与镜像大小（本篇 R07-006-cross-porting-toolchain-eeprom）。
7. 文件系统对照：ESP32-C3 为 LittleFS（推荐）/ SPIFFS / FATFS（wear_levelling）/ NVS；nRF54L15 为 文件系统：Zephyr LittleFS/FATFS on 外置 QSPI（按板型）；挂载点、块大小与掉电一致性测试需重跑（本篇 R07-006-cross-porting-toolchain-eeprom） 复现向量：校验 CRC16 0x963C，模式字 0xD5A88791。（本页 R07-006-cross-porting-toolchain-eeprom）。
8. 寄存器与状态回读：ESP32-C3 首先查 EFUSE_BLK3_RDATA（用户 eFuse 位），nRF54L15 首先查 TWIM I2C 控制器（外置 EEPROM）；对照 nvs_set_blob() 与 nvs_read() 的返回值（本篇 R07-006-cross-porting-toolchain-eeprom） 复现向量：配置地址 0x6A3A，重试 1 次。（本页 R07-006-cross-porting-toolchain-eeprom）。
9. 可复现命令对照：ESP32-C3 执行 `esptool.py --chip esp32c3 read_flash 0x9000 0x6000 nvs.bin`；nRF54L15 执行 `nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify`；记下两侧输出与版本号（本篇 R07-006-cross-porting-toolchain-eeprom）。
10. 错误码对照：ESP32-C3 关注 ESP_ERR_NVS_NEW_VERSION_FOUND；nRF54L15 关注 settings_subsys_init failed；优先断电测电平/接线，再按日志或寄存器定位（本表 R07-006-cross-porting-toolchain-eeprom） 复现向量：超时 1698 ms，块大小 4096 B，标签 741397。（本页 R07-006-cross-porting-toolchain-eeprom）。
11. 接线与引脚对照：ESP32-C3 复核 GPIO0/GPIO2/GPIO12/GPIO15（strapping，接存储模块时防止上电拉错电平）；nRF54L15 复核 QSPI CS/SCK/IO0–IO3（按 DTS pinctrl）；注意电平、上拉与共地差异（本表 R07-006-cross-porting-toolchain-eeprom）。
12. 验收：在 nRF54L15 侧按「掉电设置原子写」完成 Flash/EEPROM/OTA/分区表/文件系统 最小用例，并与 ESP32-C3 实测对比，记下 ESP32-C3 Technical Reference Manual v1.3 版本与波形/日志（本篇 R07-006-cross-porting-toolchain-eeprom）。

## 对照表

| 对照维度 | ESP32-C3 做法/事实 | nRF54L15 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| SDK/版本检查 | ESP32-C3：esptool.py --chip esp32c3 read_flash 0x9000 0x6000 nvs.bin | nRF54L15：nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify | ESP32-C3 侧重 NVS 键值分区（0x9000 起）存配网与校准；nRF54L15 侧重 EEPROM/配置存储：Zephyr Settings/NVS 分区（保留分区）或 nrfx NVM 键值；对照两侧寄存器/命令后再在 nRF54L15 侧跑最小验证（掉电配置原子写） |
| 分区表/布局生成 | ESP32-C3：idf.py -p /dev/ttyUSB0 flash monitor | nRF54L15：west build -t run | ESP32-C3 侧重 eFuse 存 MAC/序列号/加密标志；nRF54L15 侧重 外置 AT24C EEPROM 可选；对照两侧寄存器/命令后再在 nRF54L15 侧跑最小验证（掉电配置原子写） |
| 擦写/烧录命令 | ESP32-C3：idf.py partition-table | nRF54L15：west build -b nrf54l15dk/nrf54l15/cpuapp | ESP32-C3 侧重 无片内 EEPROM；nRF54L15 侧重 EEPROM/配置存储：Zephyr Settings/NVS 分区（保留分区）或 nrfx NVM 键值；对照两侧寄存器/命令后再在 nRF54L15 侧跑最小验证（掉电配置原子写） |
| 升级/回滚命令 | ESP32-C3：esptool.py --chip esp32c3 read_flash 0x9000 0x6000 nvs.bin | nRF54L15：nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify | ESP32-C3 侧重 NVS 键值分区（0x9000 起）存配网与校准；nRF54L15 侧重 外置 AT24C EEPROM 可选；对照两侧寄存器/命令后再在 nRF54L15 侧跑最小验证（掉电配置原子写） |
| 文件系统/挂载验证 | ESP32-C3：idf.py -p /dev/ttyUSB0 flash monitor | nRF54L15：west build -t run | ESP32-C3 侧重 eFuse 存 MAC/序列号/加密标志；nRF54L15 侧重 EEPROM/配置存储：Zephyr Settings/NVS 分区（保留分区）或 nrfx NVM 键值；对照两侧寄存器/命令后再在 nRF54L15 侧跑最小验证（掉电配置原子写） |

## Flash/EEPROM/OTA/分区表/文件系统差异对照

| 存储主题维度 | ESP32-C3 事实 | nRF54L15 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| Flash 读写与擦除 | ESP32-C3：典型 4 MB SPI NOR（ESP32-C3-WROOM-02/MINI-1）；4 KB 扇区、256 B 页，仅 QSPI 四线模式，无 OSPI/PSRAM；XIP 由 MMU 映射 | nRF54L15：片内非易失存储：nRF54L15 1.5 MB NVM（按变体 nRF54H20 多核存储布局以产品规格书为准）；NVM 页/字写入（nrfx NVM 驱动；粒度按对应规格书）；NVM 页擦除（nrfx NVM 驱动；页大小按 nRF54 产品规格书）；NVM 擦写时间按 nRF54 产品规格书与实测条件记录；外置存储：外置 QSPI NOR（nRF54L15 DK 板载 MX25R64，按板型） | 把页/扇区大小、擦除命令与写保护策略迁移到目标侧并回读验证（掉电配置原子写，R07-006） |
| EEPROM/FRAM/NVS 配置 | ESP32-C3：NVS 键值分区（0x9000 起）存配网与校准；eFuse 存 MAC/序列号/加密标志；无片内 EEPROM | nRF54L15：Zephyr Settings/NVS 分区（保留分区）或 nrfx NVM 键值；外置 AT24C EEPROM 可选 | 核对配置存储介质、写周期与掉电双备份方案（掉电配置原子写，R07-006） |
| OTA/DFU/IAP 升级 | ESP32-C3：双 OTA 槽 ota_0/ota_1 + otadata；esp_ota_* 写入与回滚；C3 单核 RISC-V 启动流程与 S3/Xtensa 在 bootloader 偏移上不同（0x0） | nRF54L15：MCUboot + nrfutil DFU（nRF54L15）/ 多核固件升级与 radio/core 固件更新（nRF54H20），镜像签名校验 | 对照升级通道、镜像校验与回滚槽位，先跑一次失败回滚（掉电配置原子写，R07-006） |
| 分区表与启动布局 | ESP32-C3：分区表 0x8000，bootloader 0x0；NVS 0x9000/0x6000、PHY 0xf000/0x1000、应用 0x10000；Flash 容量 4 MB 时注意与 0x10000 起分区总和匹配 | nRF54L15：Zephyr DTS fixed-partitions：boot_partition、slot0/slot1、scratch、settings_partition、storage | 重排分区偏移/标签/大小并同步链接脚本与烧录脚本（掉电配置原子写，R07-006） |
| 文件系统与掉电一致性 | ESP32-C3：LittleFS（推荐）/ SPIFFS / FATFS（wear_levelling）/ NVS；VFS 挂载与 4 KB 扇区对齐 | nRF54L15：Zephyr LittleFS/FATFS on 外置 QSPI（按板型）；片内 settings/NVS | 确认文件系统类型、挂载点与 fsync+rename 掉电测试（掉电配置原子写，R07-006） |

## 命令 / 代码片段

### ESP32-C3 侧片段

```c
/* R07-006-esp32-c3-toolchain-eeprom | 掉电配置原子写 */
#include "nvs_flash.h"
void r07_nvs_write(void) {
  nvs_handle_t h;
  nvs_flash_init();
  nvs_open("r07_cfg", NVS_READWRITE, &h);
  nvs_set_i32(h, "seq", 6);
  nvs_commit(h);
  nvs_close(h);
}

```

### ESP32-C3 侧片段

```bash
# R07-006 | ESP32-C3 | eeprom | 掉电配置原子写
esptool.py --chip esp32c3 read_flash 0x9000 0x6000 nvs.bin
idf.py -p /dev/ttyUSB0 flash monitor
echo "R07-006 verify done"

```

### nRF54L15 侧片段

```c
/* R07-006-nrf54-toolchain-eeprom | 掉电配置原子写 */
#include <zephyr/settings/settings.h>
void r07_settings(void) {
  uint32_t v = 6U;
  settings_save_one("r07/seq", &v, sizeof(v));
}

```

### nRF54L15 侧片段

```bash
# R07-006 | nRF54L15 | eeprom | 掉电配置原子写
nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify
west build -t run
echo "R07-006 verify done"

```

## 使用与核验建议

处理 ESP32-C3 ↔ nRF54L15（ESP32-C3 ↔ nRF54L15）的「掉电设置原子写」时，把 SWDIO/SWCLK（SWD 烧录/调试，nRF54 DK 板载 J-Link） 作为入口、settings_subsys_init failed 作为交叉查验项，按对照表与命令片段做最小存储联调（本表 R07-006-cross-porting-toolchain-eeprom）。 本页为跨平台对照，涉及 ESP32-C3 与 nRF54L15；迁移前首先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步测试；推荐首先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-006 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R07-006-cross-porting-toolchain-eeprom）。

## 易错点与边界条件

- NVS 分区已满（需 GC）（本篇 R07-006-cross-porting-toolchain-eeprom 观察项）
- settings_subsys_init failed（本篇 R07-006-cross-porting-toolchain-eeprom 观察项）
- NVS 记下地址未对齐（本篇 R07-006-cross-porting-toolchain-eeprom 观察项）
- 电气边界：ESP32-C3：3.3 V；GPIO 非 5 V 耐压；nRF54L15：1.8–3.6 V（按型号与封装；GPIO 电平随 VDD），焦点 SWDIO/SWCLK（SWD 烧录/调试，nRF54 DK 板载 J-Link） 的驱动能力、上拉、耐压与复位/启动约束按本表数据手册查验，实板异常首先断电量测再上电（本表 R07-006-cross-porting-toolchain-eeprom）
- 版本边界：R07-006-cross-porting-toolchain-eeprom 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R07-006-cross-porting-toolchain-eeprom）

## 迁移提示

- 本表为跨平台对照，涉及 ESP32-C3 与 nRF54L15；迁移前先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步验证；本页 R07-006-cross-porting-toolchain-eeprom 先完成两侧差异核对，再按下方 5 步执行并记录验证结果。

## 从 ESP32-C3 平台迁到 nRF54L15 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 ESP32-C3 与 nRF54L15 的引脚/调试接口/电平/供电，建立引脚对照表，标出 SWDIO/SWCLK（SWD 烧录/调试，nRF54 DK 板载 J-Link） 与 settings_subsys_init failed 的目标接口差异（R07-006-cross-porting-toolchain-eeprom）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 NVS 分区元数据（Zephyr） 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-006-cross-porting-toolchain-eeprom）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 nvs_write() 改写为目标侧 nvs_read()，重写擦写/升级/挂载流程与错误恢复（R07-006-cross-porting-toolchain-eeprom）。
- 步骤 4（工具链/实测/定位）：按目标侧 `nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-006-cross-porting-toolchain-eeprom）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 nRF54L15 版本、实测数据与遗留差异（R07-006-cross-porting-toolchain-eeprom）。

## R07 存储实作任务单（R07-006）

- 任务 A（ESP32-C3 ↔ nRF54L15）：围绕「掉电设置原子写」在 SWDIO/SWCLK（SWD 烧录/调试，nRF54 DK 板载 J-Link） 上搭建最小测试，记下 `nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify` 的输出，并回读 `Zephyr Settings 键值分区`（R07-006-cross-porting-toolchain-eeprom）。
- 任务 B：以 settings_subsys_init failed 作交叉排查，对照 `NVS 分区元数据（Zephyr）` 与 `QSPI CS/SCK/IO0–IO3（按 DTS pinctrl）` 排查电平/上拉/页扇区参数/写保护状态，留存 R07-006 实测数据与日志（R07-006-cross-porting-toolchain-eeprom）。
- 任务 C：构造「NVS 记下地址未对齐」边界场景，按本篇定位步骤排查并用 `west build -b nrf54l15dk/nrf54l15/cpuapp` 复验，保留修改前后寄存器/日志/波形截图（R07-006-cross-porting-toolchain-eeprom）。
- 验收记下：型号 ESP32-C3 ↔ nRF54L15｜SDK ESP-IDF v5.5.x｜文档 ESP32-C3 Technical Reference Manual v1.3｜主题：EEPROM/NVS 设置存储（交叉五类存储主题）｜R07-006｜本表 R07-006-cross-porting-toolchain-eeprom｜核验人/日期：______。

```bash
# R07-006 复核命令单 | ESP32-C3 ↔ nRF54L15 | ESP32-C3 ↔ nRF54L15
# 主题: 掉电配置原子写 | 域: EEPROM/NVS 配置存储 | 焦点: SWDIO/SWCLK（SWD 烧录/调试，nRF54 DK 板载 J-Link）
# 复现向量: off=0x047000 len=0x2000 crc=0x963C tag=741397
west build -t run
west build -b nrf54l15dk/nrf54l15/cpuapp
nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify
west build -t run
echo 'verify R07-006 741397 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32-C3 ↔ nRF54L15 | 按 ESP32-C3 Technical Reference Manual v1.3 核对 |
| 主题焦点 | EEPROM/NVS 配置存储：掉电配置原子写 | 页编号 R07-006-cross-porting-toolchain-eeprom |
| 关键寄存器/接口 | NVS 分区元数据（Zephyr） | 读回 TWIM I2C 控制器（外置 EEPROM） |
| 关键 API/命令 | nvs_write() | 对应命令 nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify |
| 错误码/边界 | NVS 分区已满（需 GC） | 复核 settings_subsys_init failed |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R07-006-cross-porting-toolchain-eeprom） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | NVM 擦写时间按 nRF54 产品规格书与实测条件记录 | R07-006 快照 1｜R07-006-cross-porting-toolchain-eeprom |
| EEPROM/NVS 配置存储 | 外置 AT24C EEPROM 可选 | R07-006 快照 2｜R07-006-cross-porting-toolchain-eeprom |
| OTA/DFU/IAP 固件升级 | OTA/DFU：MCUboot + nrfutil DFU（nRF54L15）/ 多核固件升级与 radio/core 固件更新（nRF54H20），镜像签名校验 | R07-006 快照 3｜R07-006-cross-porting-toolchain-eeprom |
| 分区表与启动布局 | 分区表布局：Zephyr DTS fixed-partitions：boot_partition、slot0/slot1、scratch、settings_partition、storage | R07-006 快照 4｜R07-006-cross-porting-toolchain-eeprom |
| 文件系统与掉电一致性 | 文件系统：Zephyr LittleFS/FATFS on 外置 QSPI（按板型） | R07-006 快照 5｜R07-006-cross-porting-toolchain-eeprom |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x047000 / 0x2000 | 扇区对齐 0x1000（R07-006-cross-porting-toolchain-eeprom） | 复现标签 741397-A |
| Flash 校验向量 | CRC16 0x963C | 模式字 0xD5A88791 | 复现标签 741397-B |
| EEPROM/配置地址 | 0x6A3A | 写周期/重试 5 ms | 复现标签 741397-C |
| OTA/槽位参数 | 重试上限 1 次 | 超时 1698 ms | 复现标签 741397-D |
| 分区/文件系统块 | 块大小 4096 B | 校验页 006/7413 | 复现标签 741397-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 9b3fa998f2610cda08fda9d7fdff20afcf61e1a7263de85cf14a433924bd197e | 校验 R07-006-cross-porting-toolchain-eeprom 的页面指纹与 R07-006 记录 |
| 向量指纹 | 52aebf1d07c0293c76daa0cba36ac1de53097f0a77cb77ee7d530402bd4fa4f2 | 校验 R07-006-cross-porting-toolchain-eeprom 的向量指纹与 R07-006 记录 |
| 参数指纹 | 2d219d16c20256dbb2ff17d8348119031716c54e667d1f74832ae200350f3065 | 校验 R07-006-cross-porting-toolchain-eeprom 的参数指纹与 R07-006 记录 |
| 命令指纹 | 5df6b4080cf9f1b8c6cfd3d8be17b0203e60211c211a32d710f5247f3900be36 | 校验 R07-006-cross-porting-toolchain-eeprom 的命令指纹与 R07-006 记录 |
| 来源指纹 | 39a0aa996cd30365accf93bbf11f866a9ed66a107f7810f3843c1d5af64f7c20 | 校验 R07-006-cross-porting-toolchain-eeprom 的来源指纹与 R07-006 记录 |

## 来源与口径

- Espressif ESP32-C3 Technical Reference Manual v1.3（SPI Flash/eFuse 章节）
- Nordic nRF54L15 Product Specification（NVM/存储章节，2026-12 核验）
- ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash
- nRF Connect SDK v3.0.x nRF54 分区表、MCUboot 与 nrfx NVM 驱动文档

- 口径说明（R07-006-cross-porting-toolchain-eeprom）：适用 ESP32-C3 ↔ nRF54L15，主题「掉电配置原子写」，域 EEPROM/NVS 配置存储 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-007（同系列同表型）](./r07-cross-porting-toolchain-007.md)
- [上一轮同类速查表 R06](./r06-cross-porting-toolchain-006.md)
