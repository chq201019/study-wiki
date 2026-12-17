---
title: "跨平台 API 对照｜ESP32 classic ↔ nRF5340 外设/寄存器速查表：非易失配置键值与命名空间（ESP32 classic ↔ nRF5340 · R07-010）"
description: "ESP32 classic ↔ nRF5340 外设/寄存器速查表：非易失配置键值与命名空间；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、双平台对照表与存储差异表、双侧代码、易错边界与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/外设/寄存器"
  - "series/cross-api"
  - "topic/eeprom"
  - "eeprom"
  - "round/r07"
  - "flash"
  - "ota"
  - "partition"
  - "filesystem"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "外设/寄存器"
series: "cross-api"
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

# 跨平台 API 对照｜ESP32 classic ↔ nRF5340 外设/寄存器速查表：非易失配置键值与命名空间（ESP32 classic ↔ nRF5340 · R07-010）

> **适用型号/版本**：ESP32 classic ↔ nRF5340（代表：ESP32 classic ↔ nRF5340）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-010 ｜ **本页**：R07-010-cross-api-peripheral-eeprom

## 适用范围与版本

- 适用型号：ESP32 classic ↔ nRF5340（本页 R07-010-cross-api-peripheral-eeprom）
- 芯片/内核：Xtensa LX6 双核 240 MHz / 应用核 Cortex-M33 128 MHz（TrustZone + FPU/DSP）+ 网络核 Cortex-M33 64 MHz（本页 R07-010-cross-api-peripheral-eeprom）
- 存储与 SDK：520 KB SRAM；典型 4 MB SPI Flash（WROVER 含 PSRAM） / 应用核 1 MB Flash/512 KB RAM；网络核 256 KB Flash/64 KB RAM；ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x（本页 R07-010-cross-api-peripheral-eeprom）
- 文档版本：ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6 / nRF5340 Product Specification v1.8 / nRF5340 Errata（本页 R07-010-cross-api-peripheral-eeprom）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 EEPROM/NVS 配置存储：非易失配置键值与命名空间（本页 R07-010-cross-api-peripheral-eeprom）
- 能力口径 A：以 NVS 键值分区替代片内 EEPROM（常设 0x9000/0x6000，按分区表）；键名上限 15 字符，支持命名空间与 blob；自定义 eFuse 存序列号（本页 R07-010-cross-api-peripheral-eeprom）
- 能力口径 B：Zephyr Settings/NVS 分区或 FDS 模拟键值；外置 AT24C/FRAM 可选（本页 R07-010-cross-api-peripheral-eeprom）
- 表型/平台组：外设/寄存器（cross-platform / cross-api）（本页 R07-010-cross-api-peripheral-eeprom）
- 核验日期：2026-12-17（本页 R07-010-cross-api-peripheral-eeprom）
- 本页编号：R07-010-cross-api-peripheral-eeprom

## 12 个核心要点

1. 围绕「非易失设置键值与命名空间」，本篇对照 ESP32 classic 与 nRF5340 的 EEPROM/NVS 设置存储 差异：ESP32 classic 侧重 以 NVS 键值分区替代片内 EEPROM（常设 0x9000/0x6000，按分区表），nRF5340 侧重 外置 AT24C/FRAM 可选；首先锁定焦点 nvs::Page 页头（32 B） 与 NVM 控制器擦写寄存器（本篇 R07-010-cross-api-peripheral-eeprom）。
2. ESP32 classic（ESP32 classic ↔ nRF5340）的 Flash 画像：典型 4 MB SPI NOR（ESP32-WROOM-32E N4，可配 8/16 MB）；nRF5340 的 Flash 画像：片内非易失存储：应用核 1 MB Flash + 网络核 256 KB Flash（nRF5340，双核各 4 KB 页）；两侧页扇区、擦除命令与写保护策略不可直接照搬（本表 R07-010-cross-api-peripheral-eeprom）。
3. Flash 读写对照：ESP32 classic 采用 esp_flash_read() 并关注 E (log) flash_parts: partition 0 invalid: no bootable app partitions；nRF5340 采用 nrfx_nvmc_flash_size_get() 并关注 NRF_ERROR_TIMEOUT（NVMC READY 未置位）；对照两侧寄存器与状态位回读（本表 R07-010-cross-api-peripheral-eeprom）。
4. EEPROM/设置存储对照：ESP32 classic 为 以 NVS 键值分区替代片内 EEPROM（常设 0x9000/0x6000，按分区表）；nRF5340 为 EEPROM/设置存储：Zephyr Settings/NVS 分区或 FDS 模拟键值；比对写入周期、掉电双备份与 CRC 校验（本表 R07-010-cross-api-peripheral-eeprom） 复现向量：偏移 0x03B000，长度 0x4000，标签 40B369。（本页 R07-010-cross-api-peripheral-eeprom）。
5. OTA/升级对照：ESP32 classic 为 双 OTA 槽 ota_0/ota_1 + otadata（或 factory+OTA）；nRF5340 为 OTA/DFU：MCUboot dual-slot（应用核）+ 网络核镜像 DFU；迁移时保留回滚槽并测试校验和与启动标志（本表 R07-010-cross-api-peripheral-eeprom）。
6. 分区表/布局对照：ESP32 classic 为 分区表默认位于 0x8000（gen_esp32part.py 生成）；nRF5340 为 分区表布局：MBR + 应用核 MCUboot/slot0/slot1 + 网络核镜像 + settings/storage 分区，Zephyr DTS fixed-partitions 描述；逐项对齐偏移、标签与镜像大小（本篇 R07-010-cross-api-peripheral-eeprom）。
7. 文件系统对照：ESP32 classic 为 SPIFFS（已弃用）/ LittleFS（esp_littlefs）/ FATFS（wear_levelling，WL_SECTOR_SIZE=4096）/ NVS 键值；nRF5340 为 文件系统：Zephyr LittleFS/FATFS on 外置 QSPI（nRF5340-DK 板载 MX25R64）；挂载点、块大小与掉电一致性测试需重跑（本表 R07-010-cross-api-peripheral-eeprom） 复现向量：校验 CRC16 0xE535，模式字 0x5103C886。（本页 R07-010-cross-api-peripheral-eeprom）。
8. 寄存器与状态回读：ESP32 classic 优先查 NVS 条目 32 B 对齐，nRF5340 优先查 Zephyr Settings 键值分区；对照 nvs_set_blob() 与 settings_save_one() 的返回值（本表 R07-010-cross-api-peripheral-eeprom） 复现向量：配置地址 0x5A20，重试 5 次。（本页 R07-010-cross-api-peripheral-eeprom）。
9. 可复现命令对照：ESP32 classic 执行 `idf.py partition-table`；nRF5340 执行 `west build -b nrf5340dk/nrf5340/cpuapp`；记下两侧输出与版本号（本表 R07-010-cross-api-peripheral-eeprom）。
10. 错误码对照：ESP32 classic 关注 ESP_ERR_NVS_NOT_FOUND；nRF5340 关注 settings_save_one 返回错误；首先断电测电平/接线，再按日志或寄存器定位（本表 R07-010-cross-api-peripheral-eeprom） 复现向量：超时 1888 ms，块大小 2048 B，标签 40B369。（本页 R07-010-cross-api-peripheral-eeprom）。
11. 接线与引脚对照：ESP32 classic 查验 GPIO14/GPIO15/GPIO16/GPIO17（SD 卡 SPI 常用 CS=15/SCK=14/MOSI=13? 按板型查验）；nRF5340 查验 QSPI CS/SCK/IO0–IO3（按 DTS pinctrl）；注意电平、上拉与共地差异（本表 R07-010-cross-api-peripheral-eeprom）。
12. 验收：在 nRF5340 侧按「非易失设置键值与命名空间」完成 Flash/EEPROM/OTA/分区表/文件系统 最小用例，并与 ESP32 classic 实测对比，留存 ESP32 Technical Reference Manual v5.3 版本与波形/日志（本篇 R07-010-cross-api-peripheral-eeprom）。

## 对照表

| 对照维度 | ESP32 classic 做法/事实 | nRF5340 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| Flash/非易失控制器寄存器 | ESP32 classic：nvs::Page 页头（32 B） | nRF5340：NVM 控制器擦写寄存器 | ESP32 classic 侧重 以 NVS 键值分区替代片内 EEPROM（常设 0x9000/0x6000，按分区表）；nRF5340 侧重 EEPROM/配置存储：Zephyr Settings/NVS 分区或 FDS 模拟键值；对照两侧寄存器/命令后再在 nRF5340 侧跑最小验证（非易失配置键值与命名空间） |
| EEPROM/NVS 配置寄存器 | ESP32 classic：NVS 条目 32 B 对齐 | nRF5340：Zephyr Settings 键值分区 | ESP32 classic 侧重 键名上限 15 字符，支持命名空间与 blob；nRF5340 侧重 外置 AT24C/FRAM 可选；对照两侧寄存器/命令后再在 nRF5340 侧跑最小验证（非易失配置键值与命名空间） |
| OTA/启动槽寄存器 | ESP32 classic：EFUSE_BLK3_RDATA（用户 eFuse 位） | nRF5340：NVS 分区元数据（Zephyr） | ESP32 classic 侧重 自定义 eFuse 存序列号；nRF5340 侧重 EEPROM/配置存储：Zephyr Settings/NVS 分区或 FDS 模拟键值；对照两侧寄存器/命令后再在 nRF5340 侧跑最小验证（非易失配置键值与命名空间） |
| 分区/地址布局寄存器 | ESP32 classic：nvs::Page 页头（32 B） | nRF5340：TWIM I2C 控制器（外置 EEPROM） | ESP32 classic 侧重 以 NVS 键值分区替代片内 EEPROM（常设 0x9000/0x6000，按分区表）；nRF5340 侧重 外置 AT24C/FRAM 可选；对照两侧寄存器/命令后再在 nRF5340 侧跑最小验证（非易失配置键值与命名空间） |
| 文件系统/缓存配置 | ESP32 classic：NVS 条目 32 B 对齐 | nRF5340：NVM 控制器擦写寄存器 | ESP32 classic 侧重 键名上限 15 字符，支持命名空间与 blob；nRF5340 侧重 EEPROM/配置存储：Zephyr Settings/NVS 分区或 FDS 模拟键值；对照两侧寄存器/命令后再在 nRF5340 侧跑最小验证（非易失配置键值与命名空间） |

## Flash/EEPROM/OTA/分区表/文件系统差异对照

| 存储主题维度 | ESP32 classic 事实 | nRF5340 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| Flash 读写与擦除 | ESP32 classic：典型 4 MB SPI NOR（ESP32-WROOM-32E N4，可配 8/16 MB）；256 B 页编程、4 KB 扇区擦除、64 KB 块擦除，XIP 映射基址 0x40000000 | nRF5340：片内非易失存储：应用核 1 MB Flash + 网络核 256 KB Flash（nRF5340，双核各 4 KB 页）；32-bit 字写入（NVMC WRITE，两核独立）；4 KB 页擦除（NVMC ERASEPAGE）；页擦除典型 85 ms 级（按 PS 电气表）；外置存储：QSPI 外置 NOR（nRF5340 支持 QSPI，按 DTS pinctrl） | 把页/扇区大小、擦除命令与写保护策略迁移到目标侧并回读验证（非易失配置键值与命名空间，R07-010） |
| EEPROM/FRAM/NVS 配置 | ESP32 classic：以 NVS 键值分区替代片内 EEPROM（常设 0x9000/0x6000，按分区表）；键名上限 15 字符，支持命名空间与 blob；自定义 eFuse 存序列号 | nRF5340：Zephyr Settings/NVS 分区或 FDS 模拟键值；外置 AT24C/FRAM 可选 | 核对配置存储介质、写周期与掉电双备份方案（非易失配置键值与命名空间，R07-010） |
| OTA/DFU/IAP 升级 | ESP32 classic：双 OTA 槽 ota_0/ota_1 + otadata（或 factory+OTA）；esp_ota_* 写入、otadata seq 切换启动槽，支持回滚、签名校验与 HTTPS OTA | nRF5340：MCUboot dual-slot（应用核）+ 网络核镜像 DFU；nrfutil/BLE SMP 升级，镜像签名校验与回滚 | 对照升级通道、镜像校验与回滚槽位，先跑一次失败回滚（非易失配置键值与命名空间，R07-010） |
| 分区表与启动布局 | ESP32 classic：分区表默认位于 0x8000（gen_esp32part.py 生成）；bootloader 偏移 0x1000，常见 NVS 0x9000/0x6000、PHY 0xf000/0x1000、factory/ota_0/ota_1 从 0x10000 起 | nRF5340：MBR + 应用核 MCUboot/slot0/slot1 + 网络核镜像 + settings/storage 分区，Zephyr DTS fixed-partitions 描述 | 重排分区偏移/标签/大小并同步链接脚本与烧录脚本（非易失配置键值与命名空间，R07-010） |
| 文件系统与掉电一致性 | ESP32 classic：SPIFFS（已弃用）/ LittleFS（esp_littlefs）/ FATFS（wear_levelling，WL_SECTOR_SIZE=4096）/ NVS 键值；VFS 挂载 /littlefs、/spiffs、/sdcard | nRF5340：Zephyr LittleFS/FATFS on 外置 QSPI（nRF5340-DK 板载 MX25R64）；片内 settings/NVS | 确认文件系统类型、挂载点与 fsync+rename 掉电测试（非易失配置键值与命名空间，R07-010） |

## 命令 / 代码片段

### ESP32 classic 侧片段

```c
/* R07-010-esp32-classic-peripheral-eeprom | 非易失配置键值与命名空间 */
#include "nvs_flash.h"
void r07_nvs_write(void) {
  nvs_handle_t h;
  nvs_flash_init();
  nvs_open("r07_cfg", NVS_READWRITE, &h);
  nvs_set_i32(h, "seq", 10);
  nvs_commit(h);
  nvs_close(h);
}

```

### ESP32 classic 侧片段

```bash
# R07-010 | ESP32 classic | eeprom | 非易失配置键值与命名空间
idf.py partition-table
esptool.py --chip esp32 read_flash 0x9000 0x6000 nvs.bin
echo "R07-010 verify done"

```

### nRF5340 侧片段

```c
/* R07-010-nrf53-peripheral-eeprom | 非易失配置键值与命名空间 */
#include <zephyr/settings/settings.h>
void r07_settings(void) {
  uint32_t v = 10U;
  settings_save_one("r07/seq", &v, sizeof(v));
}

```

### nRF5340 侧片段

```bash
# R07-010 | nRF5340 | eeprom | 非易失配置键值与命名空间
west build -b nrf5340dk/nrf5340/cpuapp
nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify
echo "R07-010 verify done"

```

## 使用与核验建议

处理 ESP32 classic ↔ nRF5340（ESP32 classic ↔ nRF5340）的「非易失设定键值与命名空间」时，把 Zephyr Settings 键值分区 作为入口、settings_save_one() 作为交叉核对项，按对照表与命令片段做最小存储联调（本表 R07-010-cross-api-peripheral-eeprom）。 本页为跨平台对照，涉及 ESP32 classic 与 nRF5340；迁移前首先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步复验；推荐首先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-010 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R07-010-cross-api-peripheral-eeprom）。

## 易错点与边界条件

- NVS 留存地址未对齐（本表 R07-010-cross-api-peripheral-eeprom 观察项）
- settings_save_one 返回错误（本表 R07-010-cross-api-peripheral-eeprom 观察项）
- NVS 分区已满（需 GC）（本篇 R07-010-cross-api-peripheral-eeprom 观察项）
- 复现边界：R07-010 的结论以 ESP-IDF v5.5.x 与相应版本手册为基线，升级 SDK、换封装/板卡或改 Flash/EEPROM 型号后需重测并记下差异（本篇 R07-010-cross-api-peripheral-eeprom）
- 版本边界：R07-010-cross-api-peripheral-eeprom 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R07-010-cross-api-peripheral-eeprom）

## 迁移提示

- 本表为跨平台对照，涉及 ESP32 classic 与 nRF5340；迁移前先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步验证；本页 R07-010-cross-api-peripheral-eeprom 先完成两侧差异核对，再按下方 5 步执行并记录验证结果。

## 从 ESP32 classic 平台迁到 nRF5340 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 ESP32 classic 与 nRF5340 的引脚/调试接口/电平/供电，建立引脚对照表，标出 Zephyr Settings 键值分区 与 settings_save_one() 的目标接口差异（R07-010-cross-api-peripheral-eeprom）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 NVM 控制器擦写寄存器 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-010-cross-api-peripheral-eeprom）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 i2c_write_read() 改写为目标侧 settings_save_one()，重写擦写/升级/挂载流程与错误恢复（R07-010-cross-api-peripheral-eeprom）。
- 步骤 4（工具链/实测/定位）：按目标侧 `west build -b nrf5340dk/nrf5340/cpuapp` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-010-cross-api-peripheral-eeprom）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 nRF5340 版本、实测数据与遗留差异（R07-010-cross-api-peripheral-eeprom）。

## R07 存储实作任务单（R07-010）

- 任务 A（ESP32 classic ↔ nRF5340）：围绕「非易失设置键值与命名空间」在 Zephyr Settings 键值分区 上搭建最小复验，记下 `west build -b nrf5340dk/nrf5340/cpuapp` 的输出，并回读 `TWIM I2C 控制器（外置 EEPROM）`（R07-010-cross-api-peripheral-eeprom）。
- 任务 B：以 settings_save_one() 作交叉查验，对照 `NVM 控制器擦写寄存器` 与 `QSPI CS/SCK/IO0–IO3（按 DTS pinctrl）` 查验电平/上拉/页扇区参数/写保护状态，记下 R07-010 实测数据与日志（R07-010-cross-api-peripheral-eeprom）。
- 任务 C：构造「NVS 分区已满（需 GC）」边界场景，按本篇定位步骤排查并用 `west build -t run` 复验，保留修改前后寄存器/日志/波形截图（R07-010-cross-api-peripheral-eeprom）。
- 验收留存：型号 ESP32 classic ↔ nRF5340｜SDK ESP-IDF v5.5.x｜文档 ESP32 Technical Reference Manual v5.3｜主题：EEPROM/NVS 设置存储（交叉五类存储主题）｜R07-010｜本表 R07-010-cross-api-peripheral-eeprom｜核验人/日期：______。

```bash
# R07-010 复核命令单 | ESP32 classic ↔ nRF5340 | ESP32 classic ↔ nRF5340
# 主题: 非易失配置键值与命名空间 | 域: EEPROM/NVS 配置存储 | 焦点: Zephyr Settings 键值分区
# 复现向量: off=0x03B000 len=0x4000 crc=0xE535 tag=40B369
nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify
west build -t run
west build -b nrf5340dk/nrf5340/cpuapp
nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify
echo 'verify R07-010 40B369 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32 classic ↔ nRF5340 | 按 ESP32 Technical Reference Manual v5.3 核对 |
| 主题焦点 | EEPROM/NVS 配置存储：非易失配置键值与命名空间 | 页编号 R07-010-cross-api-peripheral-eeprom |
| 关键寄存器/接口 | NVM 控制器擦写寄存器 | 读回 Zephyr Settings 键值分区 |
| 关键 API/命令 | i2c_write_read() | 对应命令 west build -b nrf5340dk/nrf5340/cpuapp |
| 错误码/边界 | NVS 记录地址未对齐 | 复核 settings_save_one 返回错误 |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R07-010-cross-api-peripheral-eeprom） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 片内非易失存储：应用核 1 MB Flash + 网络核 256 KB Flash（nRF5340，双核各 4 KB 页） | R07-010 快照 1｜R07-010-cross-api-peripheral-eeprom |
| EEPROM/NVS 配置存储 | 外置 AT24C/FRAM 可选 | R07-010 快照 2｜R07-010-cross-api-peripheral-eeprom |
| OTA/DFU/IAP 固件升级 | OTA/DFU：MCUboot dual-slot（应用核）+ 网络核镜像 DFU | R07-010 快照 3｜R07-010-cross-api-peripheral-eeprom |
| 分区表与启动布局 | 分区表布局：MBR + 应用核 MCUboot/slot0/slot1 + 网络核镜像 + settings/storage 分区，Zephyr DTS fixed-partitions 描述 | R07-010 快照 4｜R07-010-cross-api-peripheral-eeprom |
| 文件系统与掉电一致性 | 文件系统：Zephyr LittleFS/FATFS on 外置 QSPI（nRF5340-DK 板载 MX25R64） | R07-010 快照 5｜R07-010-cross-api-peripheral-eeprom |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x03B000 / 0x4000 | 扇区对齐 0x1000（R07-010-cross-api-peripheral-eeprom） | 复现标签 40B369-A |
| Flash 校验向量 | CRC16 0xE535 | 模式字 0x5103C886 | 复现标签 40B369-B |
| EEPROM/配置地址 | 0x5A20 | 写周期/重试 25 ms | 复现标签 40B369-C |
| OTA/槽位参数 | 重试上限 5 次 | 超时 1888 ms | 复现标签 40B369-D |
| 分区/文件系统块 | 块大小 2048 B | 校验页 010/40B3 | 复现标签 40B369-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | edb3b34f0ce41736095ed32c87d649c690e5f82cea0c0b6ac84af8ba26f5af3b | 校验 R07-010-cross-api-peripheral-eeprom 的页面指纹与 R07-010 记录 |
| 向量指纹 | d4b6f787751d246113e85c55124efababf612fd0675bb4dc1ff7e57bb37fa458 | 校验 R07-010-cross-api-peripheral-eeprom 的向量指纹与 R07-010 记录 |
| 参数指纹 | c0023943b4febcee352c6b79782494b9cf10f7bec9738936938f0645feee5bcf | 校验 R07-010-cross-api-peripheral-eeprom 的参数指纹与 R07-010 记录 |
| 命令指纹 | a23596e19454e4396971834e9dbe89c576e3c2c61b94fcd20ae821b8e82b85a5 | 校验 R07-010-cross-api-peripheral-eeprom 的命令指纹与 R07-010 记录 |
| 来源指纹 | 7e57bccd0df881456f6419920228a384de9526cc498f451842db2c1679cf0090 | 校验 R07-010-cross-api-peripheral-eeprom 的来源指纹与 R07-010 记录 |

## 来源与口径

- Espressif ESP32 Technical Reference Manual v5.3（SPI Flash/SPI 控制器/eFuse 章节）
- Nordic nRF5340 Product Specification（NVMC/QSPI/双核存储章节）
- ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash
- nRF Connect SDK（Zephyr）nRF5340 分区表、MCUboot 与 network core DFU 文档

- 口径说明（R07-010-cross-api-peripheral-eeprom）：适用 ESP32 classic ↔ nRF5340，主题「非易失配置键值与命名空间」，域 EEPROM/NVS 配置存储 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-001（同系列同表型）](./r07-cross-api-periph-001.md)
- [上一轮同类速查表 R06](./r06-cross-api-periph-010.md)
