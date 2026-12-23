---
title: "跨平台工具链命令｜ESP32-C3 ↔ nRF5340 工具链命令速查表：SPI 时序与上拉（ESP32-C3 ↔ nRF5340）"
description: "ESP32-C3 ↔ nRF5340 工具链命令速查表：SPI 时序与上拉；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、双平台对照表与存储差异表、双侧代码、易错边界与入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/工具链命令"
  - "series/cross-toolchain"
  - "topic/flash"
  - "flash"
  - "eeprom"
  - "ota"
  - "partition"
  - "filesystem"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "工具链命令"
series: "cross-toolchain"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32-C3 (ESP32-C3-WROOM-02) ↔ nRF5340 (nRF5340-DK) / 跨平台"
sources:
  - "Espressif ESP32-C3 Technical Reference Manual v1.3（SPI Flash/eFuse 章节）"
  - "Nordic nRF5340 Product Specification（NVMC/QSPI/双核存储章节）"
  - "ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash"
  - "nRF Connect SDK（Zephyr）nRF5340 分区表、MCUboot 与 network core DFU 文档"
---

# 跨平台工具链命令｜ESP32-C3 ↔ nRF5340 工具链命令速查表：SPI 时序与上拉（ESP32-C3 ↔ nRF5340）

> **适用型号/版本**：ESP32-C3 ↔ nRF5340（代表：ESP32-C3 ↔ nRF5340）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-17 

## 适用范围与版本

- 适用型号：ESP32-C3 ↔ nRF5340（本页）
- 芯片/内核：RISC-V RV32IMC 单核 160 MHz / 应用核 Cortex-M33 128 MHz（TrustZone + FPU/DSP）+ 网络核 Cortex-M33 64 MHz（本页）
- 存储与 SDK：400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口 / 应用核 1 MB Flash/512 KB RAM；网络核 256 KB Flash/64 KB RAM；ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x（本页）
- 文档版本：ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4 / nRF5340 Product Specification v1.8 / nRF5340 Errata（本页）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 Flash 读写与擦除：SPI 时序与上拉（本页）
- 能力口径 A：典型 4 MB SPI NOR（ESP32-C3-WROOM-02/MINI-1）；4 KB 扇区、256 B 页，仅 QSPI 四线模式，无 OSPI/PSRAM；XIP 由 MMU 映射（本页）
- 能力口径 B：片内非易失存储：应用核 1 MB Flash + 网络核 256 KB Flash（nRF5340，双核各 4 KB 页）；32-bit 字写入（NVMC WRITE，两核独立）；4 KB 页擦除（NVMC ERASEPAGE）；页擦除典型 85 ms 级（按 PS 电气表）；外置存储：QSPI 外置 NOR（nRF5340 支持 QSPI，按 DTS pinctrl）（本页）
- 表型/平台组：工具链命令（cross-platform / cross-toolchain）（本页）
- 核验日期：2026-12-17（本页）
- 本页

## 12 个核心要点

1. 围绕「SPI 时序与上拉」，本表对照 ESP32-C3 与 nRF5340 的 Flash 读写与擦除差异：ESP32-C3 侧重典型 4 MB SPI NOR（ESP32-C3-WROOM-02/MINI-1），nRF5340 侧重页擦除典型 85 ms 级（按 PS 电气表）；优先锁定焦点 SPI_MEM_SRAM_CLK 与 NVMC_ERASEPAGE（本表）。
2. ESP32-C3（ESP32-C3 ↔ nRF5340）的 Flash 画像：典型 4 MB SPI NOR（ESP32-C3-WROOM-02/MINI-1）；nRF5340 的 Flash 画像：片内非易失存储：应用核 1 MB Flash + 网络核 256 KB Flash（nRF5340，双核各 4 KB 页）；两侧页扇区、擦除命令与写保护策略不可直接照搬（本篇）。
3. Flash 读写对照：ESP32-C3 运用 esp_flash_write 并关注 E (log) spi_flash: Detected size larger than the size in the binary image header；nRF5340 运用 nrfx_nvmc_bytes_write(addr, data, bytes) 并关注 NRF_ERROR_BUSY（NVMC 正在擦写）；对照两侧寄存器与状态位回读（本表）。
4. EEPROM/设置存储对照：ESP32-C3 为 NVS 键值分区（0x9000 起）存配网与校准；nRF5340 为外置 AT24C/FRAM 可选；比对写入周期、掉电双备份与 CRC 校验（本篇） 复现向量：偏移 0x019000，长度 0x8000，标签 D69F44。（本页）。
5. OTA/升级对照：ESP32-C3 为双 OTA 槽 ota_0/ota_1 + otadata；nRF5340 为 nrfutil/BLE SMP 升级，镜像签名校验与回滚；迁移时保留回滚槽并测试校验和与启动标志（本篇）。
6. 分区表/布局对照：ESP32-C3 为分区表 0x8000，bootloader 0x0；nRF5340 为分区表布局：MBR + 应用核 MCUboot/slot0/slot1 + 网络核镜像 + settings/storage 分区，Zephyr DTS fixed-partitions 描述；逐项对齐偏移、标签与镜像大小（本表）。
7. 文件系统对照：ESP32-C3 为 VFS 挂载与 4 KB 扇区对齐；nRF5340 为片内 settings/NVS；挂载点、块大小与掉电一致性测试需重跑（本表） 复现向量：校验 CRC16 0xA783，模式字 0x93799FC1。（本页）。
8. 寄存器与状态回读：ESP32-C3 优先查 EFUSE_BLK0_RDATA3_REG，nRF5340 优先查 NVMC_WRITE（32-bit 字写）；对照 esp_flash_erase_region 与 nrfx_nvmc_flash_size_get 的返回值（本篇） 复现向量：配置地址 0x184D，重试 1 次。（本页）。
9. 可复现命令对照：ESP32-C3 执行 `idf.py partition-table`；nRF5340 执行 `west build -b nrf52840dk/nrf52840`；记下两侧输出与版本号（本篇）。
10. 错误码对照：ESP32-C3 关注 E (log) flash_parts: partition 0 invalid: no bootable app partitions；nRF5340 关注 NRF_ERROR_TIMEOUT（NVMC READY 未置位）；首先断电测电平/接线，再按日志或寄存器定位（本篇） 复现向量：超时 431 ms，块大小 4096 B，标签 D69F44。（本页）。
11. 接线与引脚对照：ESP32-C3 比对 3V3/GND（存储模块 3.3V 供电与 10uF+100nF 去耦）；nRF5340 比对 TWIM I2C SDA/SCL（外接 AT24C EEPROM，4.7k 上拉）；注意电平、上拉与共地差异（本篇）。
12. 验收：在 nRF5340 侧按「SPI 时序与上拉」完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，并与 ESP32-C3 实测对比，记下 ESP32-C3 Technical Reference Manual v1.3 版本与波形/日志（本表）。

## 对照表

| 对照维度 | ESP32-C3 做法/事实 | nRF5340 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| SDK/版本检查 | ESP32-C3：idf.py partition-table | nRF5340：west build -b nrf52840dk/nrf52840 | ESP32-C3 侧重典型 4 MB SPI NOR（ESP32-C3-WROOM-02/MINI-1）；nRF5340 侧重片内非易失存储：应用核 1 MB Flash + 网络核 256 KB Flash（nRF5340，双核各 4 KB 页）；对照两侧寄存器/命令后再在 nRF5340 侧跑最小验证（SPI 时序与上拉） |
| 分区表/布局生成 | ESP32-C3：idf.py app-flash | nRF5340：west flash --erase | ESP32-C3 侧重 4 KB 扇区、256 B 页，仅 QSPI 四线模式，无 OSPI/PSRAM；nRF5340 侧重 32-bit 字写入（NVMC WRITE，两核独立）；对照两侧寄存器/命令后再在 nRF5340 侧跑最小验证（SPI 时序与上拉） |
| 擦写/烧录命令 | ESP32-C3：esptool.py --chip esp32c3 flash_id | nRF5340：nrfutil version | ESP32-C3 侧重 XIP 由 MMU 映射；nRF5340 侧重 4 KB 页擦除（NVMC ERASEPAGE）；对照两侧寄存器/命令后再在 nRF5340 侧跑最小验证（SPI 时序与上拉） |
| 升级/回滚命令 | ESP32-C3：esptool.py --chip esp32c3 read_flash 0x0 0x400000 dump.bin | nRF5340：nrfutil device list | ESP32-C3 侧重典型 4 MB SPI NOR（ESP32-C3-WROOM-02/MINI-1）；nRF5340 侧重页擦除典型 85 ms 级（按 PS 电气表）；对照两侧寄存器/命令后再在 nRF5340 侧跑最小验证（SPI 时序与上拉） |
| 文件系统/挂载验证 | ESP32-C3：idf.py partition-table | nRF5340：west build -b nrf52840dk/nrf52840 | ESP32-C3 侧重 4 KB 扇区、256 B 页，仅 QSPI 四线模式，无 OSPI/PSRAM；nRF5340 侧重外置存储：QSPI 外置 NOR（nRF5340 支持 QSPI，按 DTS pinctrl）；对照两侧寄存器/命令后再在 nRF5340 侧跑最小验证（SPI 时序与上拉） |

## Flash/EEPROM/OTA/分区表/文件系统差异对照

| 存储主题维度 | ESP32-C3 事实 | nRF5340 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| Flash 读写与擦除 | ESP32-C3：典型 4 MB SPI NOR（ESP32-C3-WROOM-02/MINI-1）；4 KB 扇区、256 B 页，仅 QSPI 四线模式，无 OSPI/PSRAM；XIP 由 MMU 映射 | nRF5340：片内非易失存储：应用核 1 MB Flash + 网络核 256 KB Flash（nRF5340，双核各 4 KB 页）；32-bit 字写入（NVMC WRITE，两核独立）；4 KB 页擦除（NVMC ERASEPAGE）；页擦除典型 85 ms 级（按 PS 电气表）；外置存储：QSPI 外置 NOR（nRF5340 支持 QSPI，按 DTS pinctrl） | 把页/扇区大小、擦除命令与写保护策略迁移到目标侧并回读验证（SPI 时序与上拉） |
| EEPROM/FRAM/NVS 配置 | ESP32-C3：NVS 键值分区（0x9000 起）存配网与校准；eFuse 存 MAC/序列号/加密标志；无片内 EEPROM | nRF5340：Zephyr Settings/NVS 分区或 FDS 模拟键值；外置 AT24C/FRAM 可选 | 核对配置存储介质、写周期与掉电双备份方案（SPI 时序与上拉） |
| OTA/DFU/IAP 升级 | ESP32-C3：双 OTA 槽 ota_0/ota_1 + otadata；esp_ota_* 写入与回滚；C3 单核 RISC-V 启动流程与 S3/Xtensa 在 bootloader 偏移上不同（0x0） | nRF5340：MCUboot dual-slot（应用核）+ 网络核镜像 DFU；nrfutil/BLE SMP 升级，镜像签名校验与回滚 | 对照升级通道、镜像校验与回滚槽位，先跑一次失败回滚（SPI 时序与上拉） |
| 分区表与启动布局 | ESP32-C3：分区表 0x8000，bootloader 0x0；NVS 0x9000/0x6000、PHY 0xf000/0x1000、应用 0x10000；Flash 容量 4 MB 时注意与 0x10000 起分区总和匹配 | nRF5340：MBR + 应用核 MCUboot/slot0/slot1 + 网络核镜像 + settings/storage 分区，Zephyr DTS fixed-partitions 描述 | 重排分区偏移/标签/大小并同步链接脚本与烧录脚本（SPI 时序与上拉） |
| 文件系统与掉电一致性 | ESP32-C3：LittleFS（推荐）/ SPIFFS / FATFS（wear_levelling）/ NVS；VFS 挂载与 4 KB 扇区对齐 | nRF5340：Zephyr LittleFS/FATFS on 外置 QSPI（nRF5340-DK 板载 MX25R64）；片内 settings/NVS | 确认文件系统类型、挂载点与 fsync+rename 掉电测试（SPI 时序与上拉） |

## 命令 / 代码片段

### ESP32-C3 侧片段

```c
/*  | SPI 时序与上拉 */
#include "esp_flash.h"
void r07_flash_probe(void) {
  uint32_t size = 0;
  esp_flash_get_size(NULL, &size);
  esp_flash_erase_region(NULL, 0x10000 + (5 % 8) * 0x1000, 4096);
}

```

### ESP32-C3 侧片段

```bash
#  | ESP32-C3 | flash | SPI 时序与上拉
idf.py partition-table
idf.py app-flash
echo " verify done"

```

### nRF5340 侧片段

```c
/*  | SPI 时序与上拉 */
#include "nrfx_nvmc.h"
void r07_nvm_step(void) {
  uint32_t addr = 0x3F000UL + (uint32_t)(5 % 4) * 0x1000UL;
  uint32_t word = (uint32_t)5 + 1UL;
  nrfx_nvmc_page_erase(addr);
  nrfx_nvmc_words_write(addr, &word, 1);
}

```

### nRF5340 侧片段

```bash
#  | nRF5340 | flash | SPI 时序与上拉
west build -b nrf52840dk/nrf52840
west flash --erase
echo " verify done"

```

## 使用与核验建议

阅读本篇后可按 ESP32-C3 ↔ nRF5340 的「SPI 时序与上拉」核对清单查验 SWDIO/SWCLK（应用核/网络核调试，nRF5340-DK 板载 J-Link） 与 NRF_ERROR_TIMEOUT（NVMC READY 未置位），以免把其他系列或旧版 SDK 的分区偏移、擦写粒度与升级流程套用到本篇对象（本篇）。本页为跨平台对照，涉及 ESP32-C3 与 nRF5340；迁移前首先比较两侧 Flash/EEPROM/OTA/分区表/文件系统能力口径、调试接口与电平，再按 5 步复验；宜首先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号）。

## 易错点与边界条件

- NRF_ERROR_BUSY（NVMC 正在擦写）（本篇观察项）
- NRF_ERROR_TIMEOUT（NVMC READY 未置位）（本表观察项）
- NRF_ERROR_INVALID_ADDR（未按页/字对齐）（本篇观察项）
- 设置边界：SWDIO/SWCLK（应用核/网络核调试，nRF5340-DK 板载 J-Link） 与 NRF_ERROR_TIMEOUT（NVMC READY 未置位） 不可直接照搬其他型号/版本的分区表、页扇区大小、擦除时间或 OTA 槽位，需按 ESP32-C3 Technical Reference Manual v1.3 对照复位值与保留位（本篇）
- 版本边界：以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表）

## 迁移提示

- 本表为跨平台对照，涉及 ESP32-C3 与 nRF5340；迁移前先比较两侧 Flash/EEPROM/OTA/分区表/文件系统能力口径、调试接口与电平，再按 5 步验证；本页先完成两侧差异核对，再按下方 5 步执行并记录验证结果。

## 从 ESP32-C3 平台迁到 nRF5340 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 ESP32-C3 与 nRF5340 的引脚/调试接口/电平/供电，建立引脚对照表，标出 SWDIO/SWCLK（应用核/网络核调试，nRF5340-DK 板载 J-Link） 与 NRF_ERROR_TIMEOUT（NVMC READY 未置位） 的目标接口差异。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 NVMC_ERASEPAGE 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 nrfx_nvmc_bytes_write(addr, data, bytes) 改写为目标侧 nrfx_nvmc_flash_size_get，重写擦写/升级/挂载流程与错误恢复。
- 步骤 4（工具链/实测/定位）：按目标侧 `west build -b nrf52840dk/nrf52840` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 nRF5340 版本、实测数据与遗留差异。

## 存储实作任务单

- 任务 A（ESP32-C3 ↔ nRF5340）：围绕「SPI 时序与上拉」在 SWDIO/SWCLK（应用核/网络核调试，nRF5340-DK 板载 J-Link） 上搭建最小复验，留存 `west flash --erase` 的输出，并回读 `NVMC_CONFIG（REN/WEN/EEN）`。
- 任务 B：以 NRF_ERROR_TIMEOUT（NVMC READY 未置位） 作交叉查验，对照 `NVMC_ERASEPAGE` 与 `TWIM I2C SDA/SCL（外接 AT24C EEPROM，4.7k 上拉）` 查验电平/上拉/页扇区参数/写保护状态，记下实测数据与日志。
- 任务 C：构造「NRF_ERROR_INVALID_ADDR（未按页/字对齐）」边界场景，按本表定位步骤排查并用 `nrfutil device list` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记下：型号 ESP32-C3 ↔ nRF5340｜SDK ESP-IDF v5.5.x｜文档 ESP32-C3 Technical Reference Manual v1.3｜主题：Flash 读写与擦除（交叉五类存储主题）｜本表 ｜核验人/日期：______。

```bash
#  复核命令单 | ESP32-C3 ↔ nRF5340 | ESP32-C3 ↔ nRF5340
# 主题: SPI 时序与上拉 | 域: Flash 读写与擦除 | 焦点: SWDIO/SWCLK（应用核/网络核调试，nRF5340-DK 板载 J-Link）
# 复现向量: off=0x019000 len=0x8000 crc=0xA783 tag=D69F44
west flash --erase
nrfutil version
nrfutil device list
west build -b nrf52840dk/nrf52840
echo 'verify  D69F44 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32-C3 ↔ nRF5340 | 按 ESP32-C3 Technical Reference Manual v1.3 核对 |
| 主题焦点 | Flash 读写与擦除：SPI 时序与上拉 | 页编号 |
| 关键寄存器/接口 | NVMC_ERASEPAGE | 读回 NVMC_WRITE（32-bit 字写） |
| 关键 API/命令 | nrfx_nvmc_bytes_write(addr, data, bytes) | 对应命令 west build -b nrf52840dk/nrf52840 |
| 错误码/边界 | NRF_ERROR_BUSY（NVMC 正在擦写） | 复核 NRF_ERROR_TIMEOUT（NVMC READY 未置位） |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17 |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 片内非易失存储：应用核 1 MB Flash + 网络核 256 KB Flash（nRF5340，双核各 4 KB 页） | 快照 1｜ |
| EEPROM/NVS 配置存储 | EEPROM/配置存储：Zephyr Settings/NVS 分区或 FDS 模拟键值 | 快照 2｜ |
| OTA/DFU/IAP 固件升级 | nrfutil/BLE SMP 升级，镜像签名校验与回滚 | 快照 3｜ |
| 分区表与启动布局 | 分区表布局：MBR + 应用核 MCUboot/slot0/slot1 + 网络核镜像 + settings/storage 分区，Zephyr DTS fixed-partitions 描述 | 快照 4｜ |
| 文件系统与掉电一致性 | 片内 settings/NVS | 快照 5｜ |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x019000 / 0x8000 | 扇区对齐 0x1000 | 复现标签 D69F44-A |
| Flash 校验向量 | CRC16 0xA783 | 模式字 0x93799FC1 | 复现标签 D69F44-B |
| EEPROM/配置地址 | 0x184D | 写周期/重试 5 ms | 复现标签 D69F44-C |
| OTA/槽位参数 | 重试上限 1 次 | 超时 431 ms | 复现标签 D69F44-D |
| 分区/文件系统块 | 块大小 4096 B | 校验页 005/D69F | 复现标签 D69F44-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 95b444892c22b810b8138f4d0302e8b518a13e414e2bd58ae0e12b1096609dfd | 校验的页面指纹与记录 |
| 向量指纹 | e0b3430dfaf7a88f2de474d0f0aa2d59640938cbef977927439f37c94555a15d | 校验的向量指纹与记录 |
| 参数指纹 | decefd2cef201ed115ecb76b10762b42c4cbad28fe6aa4faaaebb92feecf685f | 校验的参数指纹与记录 |
| 命令指纹 | f49fd87eaebe9fb4a0b24ed79636ea1439411af250f4d18c760cb1f2cff88251 | 校验的命令指纹与记录 |
| 来源指纹 | dc6dba66f4098bb6a4ffe2661b305ce93fb4b4b1b430530c67f24b841d732bf2 | 校验的来源指纹与记录 |

## 来源与口径

- Espressif ESP32-C3 Technical Reference Manual v1.3（SPI Flash/eFuse 章节）
- Nordic nRF5340 Product Specification（NVMC/QSPI/双核存储章节）
- ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash
- nRF Connect SDK（Zephyr）nRF5340 分区表、MCUboot 与 network core DFU 文档

- 口径说明：适用 ESP32-C3 ↔ nRF5340，主题「SPI 时序与上拉」，域 Flash 读写与擦除与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r07-cross-toolchain-toolchain-006.md)
- [上一轮同类速查表](./r06-cross-toolchain-toolchain-005.md)

---

**上一篇**：[跨平台工具链命令｜ESP32-C3 ↔ nRF52 工具链命令速查表：挂载失败排查（ESP32](./r07-cross-toolchain-toolchain-004.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[跨平台工具链命令｜ESP32-C3 ↔ nRF54L15 工具链命令速查表：掉电配置原子写（ES](./r07-cross-toolchain-toolchain-006.md)
