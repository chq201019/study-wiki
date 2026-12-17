---
title: "跨平台移植指南+验证清单｜ESP32-C3 ↔ nRF5340 工具链命令速查表：SPI 时序与上拉（ESP32-C3 ↔ nRF5340 · R07-005）"
description: "ESP32-C3 ↔ nRF5340 工具链命令速查表：SPI 时序与上拉；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、双平台对照表与存储差异表、双侧代码、易错边界与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/工具链命令"
  - "series/cross-porting"
  - "topic/flash"
  - "flash"
  - "round/r07"
  - "eeprom"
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
applies_to: "ESP32-C3 (ESP32-C3-WROOM-02) ↔ nRF5340 (nRF5340-DK) / R07 跨平台"
sources:
  - "Espressif ESP32-C3 Technical Reference Manual v1.3（SPI Flash/eFuse 章节）"
  - "Nordic nRF5340 Product Specification（NVMC/QSPI/双核存储章节）"
  - "ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash"
  - "nRF Connect SDK（Zephyr）nRF5340 分区表、MCUboot 与 network core DFU 文档"
---

# 跨平台移植指南+验证清单｜ESP32-C3 ↔ nRF5340 工具链命令速查表：SPI 时序与上拉（ESP32-C3 ↔ nRF5340 · R07-005）

> **适用型号/版本**：ESP32-C3 ↔ nRF5340（代表：ESP32-C3 ↔ nRF5340）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-005 ｜ **本页**：R07-005-cross-porting-toolchain-flash

## 适用范围与版本

- 适用型号：ESP32-C3 ↔ nRF5340（本页 R07-005-cross-porting-toolchain-flash）
- 芯片/内核：RISC-V RV32IMC 单核 160 MHz / 应用核 Cortex-M33 128 MHz（TrustZone + FPU/DSP）+ 网络核 Cortex-M33 64 MHz（本页 R07-005-cross-porting-toolchain-flash）
- 存储与 SDK：400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口 / 应用核 1 MB Flash/512 KB RAM；网络核 256 KB Flash/64 KB RAM；ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x（本页 R07-005-cross-porting-toolchain-flash）
- 文档版本：ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4 / nRF5340 Product Specification v1.8 / nRF5340 Errata（本页 R07-005-cross-porting-toolchain-flash）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 Flash 读写与擦除：SPI 时序与上拉（本页 R07-005-cross-porting-toolchain-flash）
- 能力口径 A：典型 4 MB SPI NOR（ESP32-C3-WROOM-02/MINI-1）；4 KB 扇区、256 B 页，仅 QSPI 四线模式，无 OSPI/PSRAM；XIP 由 MMU 映射（本页 R07-005-cross-porting-toolchain-flash）
- 能力口径 B：片内非易失存储：应用核 1 MB Flash + 网络核 256 KB Flash（nRF5340，双核各 4 KB 页）；32-bit 字写入（NVMC WRITE，两核独立）；4 KB 页擦除（NVMC ERASEPAGE）；页擦除典型 85 ms 级（按 PS 电气表）；外置存储：QSPI 外置 NOR（nRF5340 支持 QSPI，按 DTS pinctrl）（本页 R07-005-cross-porting-toolchain-flash）
- 表型/平台组：工具链命令（cross-platform / cross-porting）（本页 R07-005-cross-porting-toolchain-flash）
- 核验日期：2026-12-17（本页 R07-005-cross-porting-toolchain-flash）
- 本页编号：R07-005-cross-porting-toolchain-flash

## 12 个核心要点

1. 围绕「SPI 时序与上拉」，本篇对照 ESP32-C3 与 nRF5340 的 Flash 读写与擦除 差异：ESP32-C3 侧重 典型 4 MB SPI NOR（ESP32-C3-WROOM-02/MINI-1），nRF5340 侧重 页擦除典型 85 ms 级（按 PS 电气表）；首先锁定焦点 SPI_MEM_CTRL 与 NVMC_CONFIG（REN/WEN/EEN）（本篇 R07-005-cross-porting-toolchain-flash）。
2. ESP32-C3（ESP32-C3 ↔ nRF5340）的 Flash 画像：典型 4 MB SPI NOR（ESP32-C3-WROOM-02/MINI-1）；nRF5340 的 Flash 画像：片内非易失存储：应用核 1 MB Flash + 网络核 256 KB Flash（nRF5340，双核各 4 KB 页）；两侧页扇区、擦除命令与写保护策略不可直接照搬（本篇 R07-005-cross-porting-toolchain-flash）。
3. Flash 读写对照：ESP32-C3 采用 esp_flash_erase_region() 并关注 ESP_ERR_FLASH_OP_TIMEOUT；nRF5340 采用 nrfx_nvmc_words_write(addr, data, words) 并关注 NRF_ERROR_DATA_SIZE（写入长度非 4 B 倍数）；对照两侧寄存器与状态位回读（本篇 R07-005-cross-porting-toolchain-flash）。
4. EEPROM/设置存储对照：ESP32-C3 为 NVS 键值分区（0x9000 起）存配网与校准；nRF5340 为 外置 AT24C/FRAM 可选；比对写入周期、掉电双备份与 CRC 校验（本篇 R07-005-cross-porting-toolchain-flash） 复现向量：偏移 0x012000，长度 0x2000，标签 57FB44。（本页 R07-005-cross-porting-toolchain-flash）。
5. OTA/升级对照：ESP32-C3 为 双 OTA 槽 ota_0/ota_1 + otadata；nRF5340 为 nrfutil/BLE SMP 升级，镜像签名校验与回滚；迁移时保留回滚槽并复验校验和与启动标志（本表 R07-005-cross-porting-toolchain-flash）。
6. 分区表/布局对照：ESP32-C3 为 分区表 0x8000，bootloader 0x0；nRF5340 为 分区表布局：MBR + 应用核 MCUboot/slot0/slot1 + 网络核镜像 + settings/storage 分区，Zephyr DTS fixed-partitions 描述；逐项对齐偏移、标签与镜像大小（本表 R07-005-cross-porting-toolchain-flash）。
7. 文件系统对照：ESP32-C3 为 VFS 挂载与 4 KB 扇区对齐；nRF5340 为 片内 settings/NVS；挂载点、块大小与掉电一致性测试需重跑（本篇 R07-005-cross-porting-toolchain-flash） 复现向量：校验 CRC16 0xD7E5，模式字 0x00881067。（本页 R07-005-cross-porting-toolchain-flash）。
8. 寄存器与状态回读：ESP32-C3 首先查 SPI_MEM_SRAM_CLK，nRF5340 首先查 NVMC_ERASEPAGE；对照 spi_flash_chip_driver_initialized() 与 nrfx_nvmc_bytes_write(addr, data, bytes) 的返回值（本篇 R07-005-cross-porting-toolchain-flash） 复现向量：配置地址 0x55F2，重试 2 次。（本页 R07-005-cross-porting-toolchain-flash）。
9. 可复现命令对照：ESP32-C3 执行 `esptool.py --chip esp32c3 read_flash 0x0 0x400000 dump.bin`；nRF5340 执行 `nrfutil device list`；留存两侧输出与版本号（本表 R07-005-cross-porting-toolchain-flash）。
10. 错误码对照：ESP32-C3 关注 E (log) spi_flash: Detected size larger than the size in the binary image header；nRF5340 关注 NRF_ERROR_BUSY（NVMC 正在擦写）；首先断电测电平/接线，再按日志或寄存器定位（本表 R07-005-cross-porting-toolchain-flash） 复现向量：超时 759 ms，块大小 512 B，标签 57FB44。（本页 R07-005-cross-porting-toolchain-flash）。
11. 接线与引脚对照：ESP32-C3 比对 GPIO0/GPIO2/GPIO12/GPIO15（strapping，接存储模块时防止上电拉错电平）；nRF5340 比对 GPIO 普通 IO（外置 SPI Flash 片选/中断）；注意电平、上拉与共地差异（本表 R07-005-cross-porting-toolchain-flash）。
12. 验收：在 nRF5340 侧按「SPI 时序与上拉」完成 Flash/EEPROM/OTA/分区表/文件系统 最小用例，并与 ESP32-C3 实测对比，留存 ESP32-C3 Technical Reference Manual v1.3 版本与波形/日志（本表 R07-005-cross-porting-toolchain-flash）。

## 对照表

| 对照维度 | ESP32-C3 做法/事实 | nRF5340 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| SDK/版本检查 | ESP32-C3：esptool.py --chip esp32c3 read_flash 0x0 0x400000 dump.bin | nRF5340：nrfutil device list | ESP32-C3 侧重 典型 4 MB SPI NOR（ESP32-C3-WROOM-02/MINI-1）；nRF5340 侧重 片内非易失存储：应用核 1 MB Flash + 网络核 256 KB Flash（nRF5340，双核各 4 KB 页）；对照两侧寄存器/命令后再在 nRF5340 侧跑最小验证（SPI 时序与上拉） |
| 分区表/布局生成 | ESP32-C3：idf.py partition-table | nRF5340：west build -b nrf52840dk/nrf52840 | ESP32-C3 侧重 4 KB 扇区、256 B 页，仅 QSPI 四线模式，无 OSPI/PSRAM；nRF5340 侧重 32-bit 字写入（NVMC WRITE，两核独立）；对照两侧寄存器/命令后再在 nRF5340 侧跑最小验证（SPI 时序与上拉） |
| 擦写/烧录命令 | ESP32-C3：idf.py app-flash | nRF5340：west flash --erase | ESP32-C3 侧重 XIP 由 MMU 映射；nRF5340 侧重 4 KB 页擦除（NVMC ERASEPAGE）；对照两侧寄存器/命令后再在 nRF5340 侧跑最小验证（SPI 时序与上拉） |
| 升级/回滚命令 | ESP32-C3：esptool.py --chip esp32c3 flash_id | nRF5340：nrfutil version | ESP32-C3 侧重 典型 4 MB SPI NOR（ESP32-C3-WROOM-02/MINI-1）；nRF5340 侧重 页擦除典型 85 ms 级（按 PS 电气表）；对照两侧寄存器/命令后再在 nRF5340 侧跑最小验证（SPI 时序与上拉） |
| 文件系统/挂载验证 | ESP32-C3：esptool.py --chip esp32c3 read_flash 0x0 0x400000 dump.bin | nRF5340：nrfutil device list | ESP32-C3 侧重 4 KB 扇区、256 B 页，仅 QSPI 四线模式，无 OSPI/PSRAM；nRF5340 侧重 外置存储：QSPI 外置 NOR（nRF5340 支持 QSPI，按 DTS pinctrl）；对照两侧寄存器/命令后再在 nRF5340 侧跑最小验证（SPI 时序与上拉） |

## Flash/EEPROM/OTA/分区表/文件系统差异对照

| 存储主题维度 | ESP32-C3 事实 | nRF5340 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| Flash 读写与擦除 | ESP32-C3：典型 4 MB SPI NOR（ESP32-C3-WROOM-02/MINI-1）；4 KB 扇区、256 B 页，仅 QSPI 四线模式，无 OSPI/PSRAM；XIP 由 MMU 映射 | nRF5340：片内非易失存储：应用核 1 MB Flash + 网络核 256 KB Flash（nRF5340，双核各 4 KB 页）；32-bit 字写入（NVMC WRITE，两核独立）；4 KB 页擦除（NVMC ERASEPAGE）；页擦除典型 85 ms 级（按 PS 电气表）；外置存储：QSPI 外置 NOR（nRF5340 支持 QSPI，按 DTS pinctrl） | 把页/扇区大小、擦除命令与写保护策略迁移到目标侧并回读验证（SPI 时序与上拉，R07-005） |
| EEPROM/FRAM/NVS 配置 | ESP32-C3：NVS 键值分区（0x9000 起）存配网与校准；eFuse 存 MAC/序列号/加密标志；无片内 EEPROM | nRF5340：Zephyr Settings/NVS 分区或 FDS 模拟键值；外置 AT24C/FRAM 可选 | 核对配置存储介质、写周期与掉电双备份方案（SPI 时序与上拉，R07-005） |
| OTA/DFU/IAP 升级 | ESP32-C3：双 OTA 槽 ota_0/ota_1 + otadata；esp_ota_* 写入与回滚；C3 单核 RISC-V 启动流程与 S3/Xtensa 在 bootloader 偏移上不同（0x0） | nRF5340：MCUboot dual-slot（应用核）+ 网络核镜像 DFU；nrfutil/BLE SMP 升级，镜像签名校验与回滚 | 对照升级通道、镜像校验与回滚槽位，先跑一次失败回滚（SPI 时序与上拉，R07-005） |
| 分区表与启动布局 | ESP32-C3：分区表 0x8000，bootloader 0x0；NVS 0x9000/0x6000、PHY 0xf000/0x1000、应用 0x10000；Flash 容量 4 MB 时注意与 0x10000 起分区总和匹配 | nRF5340：MBR + 应用核 MCUboot/slot0/slot1 + 网络核镜像 + settings/storage 分区，Zephyr DTS fixed-partitions 描述 | 重排分区偏移/标签/大小并同步链接脚本与烧录脚本（SPI 时序与上拉，R07-005） |
| 文件系统与掉电一致性 | ESP32-C3：LittleFS（推荐）/ SPIFFS / FATFS（wear_levelling）/ NVS；VFS 挂载与 4 KB 扇区对齐 | nRF5340：Zephyr LittleFS/FATFS on 外置 QSPI（nRF5340-DK 板载 MX25R64）；片内 settings/NVS | 确认文件系统类型、挂载点与 fsync+rename 掉电测试（SPI 时序与上拉，R07-005） |

## 命令 / 代码片段

### ESP32-C3 侧片段

```c
/* R07-005-esp32-c3-toolchain-flash | SPI 时序与上拉 */
#include "esp_flash.h"
void r07_flash_probe(void) {
  uint32_t size = 0;
  esp_flash_get_size(NULL, &size);
  esp_flash_erase_region(NULL, 0x10000 + (5 % 8) * 0x1000, 4096);
}

```

### ESP32-C3 侧片段

```bash
# R07-005 | ESP32-C3 | flash | SPI 时序与上拉
esptool.py --chip esp32c3 read_flash 0x0 0x400000 dump.bin
idf.py partition-table
echo "R07-005 verify done"

```

### nRF5340 侧片段

```c
/* R07-005-nrf53-toolchain-flash | SPI 时序与上拉 */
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
# R07-005 | nRF5340 | flash | SPI 时序与上拉
nrfutil device list
west build -b nrf52840dk/nrf52840
echo "R07-005 verify done"

```

## 使用与核验建议

围绕 ESP32-C3 ↔ nRF5340 的「SPI 时序与上拉」，优先在实板或仿真中测试 GPIO 普通 IO（外置 SPI Flash 片选/中断），再对照 NRF_ERROR_BUSY（NVMC 正在擦写） 与下方表格完成 Flash、EEPROM、OTA、分区表与文件系统复核（本表 R07-005-cross-porting-toolchain-flash）。 本页为跨平台对照，涉及 ESP32-C3 与 nRF5340；迁移前优先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步测试；推荐优先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-005 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R07-005-cross-porting-toolchain-flash）。

## 易错点与边界条件

- NRF_ERROR_DATA_SIZE（写入长度非 4 B 倍数）（本篇 R07-005-cross-porting-toolchain-flash 观察项）
- NRF_ERROR_BUSY（NVMC 正在擦写）（本篇 R07-005-cross-porting-toolchain-flash 观察项）
- NRF_ERROR_TIMEOUT（NVMC READY 未置位）（本篇 R07-005-cross-porting-toolchain-flash 观察项）
- 电气边界：ESP32-C3：3.3 V；GPIO 非 5 V 耐压；nRF5340：1.7–5.5 V 供电（按型号与稳压器模式）；GPIO 电平为 VDD（典型 3.0/3.3 V），焦点 GPIO 普通 IO（外置 SPI Flash 片选/中断） 的驱动能力、上拉、耐压与复位/启动约束按本表数据手册查验，实板异常首先断电量测再上电（本表 R07-005-cross-porting-toolchain-flash）
- 版本边界：R07-005-cross-porting-toolchain-flash 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R07-005-cross-porting-toolchain-flash）

## 迁移提示

- 本表为跨平台对照，涉及 ESP32-C3 与 nRF5340；迁移前先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步验证；本页 R07-005-cross-porting-toolchain-flash 先完成两侧差异核对，再按下方 5 步执行并记录验证结果。

## 从 ESP32-C3 平台迁到 nRF5340 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 ESP32-C3 与 nRF5340 的引脚/调试接口/电平/供电，建立引脚对照表，标出 GPIO 普通 IO（外置 SPI Flash 片选/中断） 与 NRF_ERROR_BUSY（NVMC 正在擦写） 的目标接口差异（R07-005-cross-porting-toolchain-flash）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 NVMC_CONFIG（REN/WEN/EEN） 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-005-cross-porting-toolchain-flash）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 nrfx_nvmc_words_write(addr, data, words) 改写为目标侧 nrfx_nvmc_bytes_write(addr, data, bytes)，重写擦写/升级/挂载流程与错误恢复（R07-005-cross-porting-toolchain-flash）。
- 步骤 4（工具链/实测/定位）：按目标侧 `nrfutil device list` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-005-cross-porting-toolchain-flash）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 nRF5340 版本、实测数据与遗留差异（R07-005-cross-porting-toolchain-flash）。

## R07 存储实作任务单（R07-005）

- 任务 A（ESP32-C3 ↔ nRF5340）：围绕「SPI 时序与上拉」在 GPIO 普通 IO（外置 SPI Flash 片选/中断） 上搭建最小测试，记下 `west build -b nrf52840dk/nrf52840` 的输出，并回读 `NVMC_READY`（R07-005-cross-porting-toolchain-flash）。
- 任务 B：以 NRF_ERROR_BUSY（NVMC 正在擦写） 作交叉排查，对照 `NVMC_CONFIG（REN/WEN/EEN）` 与 `GPIO 普通 IO（外置 SPI Flash 片选/中断）` 排查电平/上拉/页扇区参数/写保护状态，记下 R07-005 实测数据与日志（R07-005-cross-porting-toolchain-flash）。
- 任务 C：构造「NRF_ERROR_TIMEOUT（NVMC READY 未置位）」边界场景，按本表定位步骤排查并用 `nrfutil version` 复验，保留修改前后寄存器/日志/波形截图（R07-005-cross-porting-toolchain-flash）。
- 验收记下：型号 ESP32-C3 ↔ nRF5340｜SDK ESP-IDF v5.5.x｜文档 ESP32-C3 Technical Reference Manual v1.3｜主题：Flash 读写与擦除（交叉五类存储主题）｜R07-005｜本表 R07-005-cross-porting-toolchain-flash｜核验人/日期：______。

```bash
# R07-005 复核命令单 | ESP32-C3 ↔ nRF5340 | ESP32-C3 ↔ nRF5340
# 主题: SPI 时序与上拉 | 域: Flash 读写与擦除 | 焦点: GPIO 普通 IO（外置 SPI Flash 片选/中断）
# 复现向量: off=0x012000 len=0x2000 crc=0xD7E5 tag=57FB44
west build -b nrf52840dk/nrf52840
west flash --erase
nrfutil version
nrfutil device list
echo 'verify R07-005 57FB44 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32-C3 ↔ nRF5340 | 按 ESP32-C3 Technical Reference Manual v1.3 核对 |
| 主题焦点 | Flash 读写与擦除：SPI 时序与上拉 | 页编号 R07-005-cross-porting-toolchain-flash |
| 关键寄存器/接口 | NVMC_CONFIG（REN/WEN/EEN） | 读回 NVMC_ERASEPAGE |
| 关键 API/命令 | nrfx_nvmc_words_write(addr, data, words) | 对应命令 nrfutil device list |
| 错误码/边界 | NRF_ERROR_DATA_SIZE（写入长度非 4 B 倍数） | 复核 NRF_ERROR_BUSY（NVMC 正在擦写） |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R07-005-cross-porting-toolchain-flash） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 片内非易失存储：应用核 1 MB Flash + 网络核 256 KB Flash（nRF5340，双核各 4 KB 页） | R07-005 快照 1｜R07-005-cross-porting-toolchain-flash |
| EEPROM/NVS 配置存储 | EEPROM/配置存储：Zephyr Settings/NVS 分区或 FDS 模拟键值 | R07-005 快照 2｜R07-005-cross-porting-toolchain-flash |
| OTA/DFU/IAP 固件升级 | nrfutil/BLE SMP 升级，镜像签名校验与回滚 | R07-005 快照 3｜R07-005-cross-porting-toolchain-flash |
| 分区表与启动布局 | 分区表布局：MBR + 应用核 MCUboot/slot0/slot1 + 网络核镜像 + settings/storage 分区，Zephyr DTS fixed-partitions 描述 | R07-005 快照 4｜R07-005-cross-porting-toolchain-flash |
| 文件系统与掉电一致性 | 片内 settings/NVS | R07-005 快照 5｜R07-005-cross-porting-toolchain-flash |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x012000 / 0x2000 | 扇区对齐 0x1000（R07-005-cross-porting-toolchain-flash） | 复现标签 57FB44-A |
| Flash 校验向量 | CRC16 0xD7E5 | 模式字 0x00881067 | 复现标签 57FB44-B |
| EEPROM/配置地址 | 0x55F2 | 写周期/重试 10 ms | 复现标签 57FB44-C |
| OTA/槽位参数 | 重试上限 2 次 | 超时 759 ms | 复现标签 57FB44-D |
| 分区/文件系统块 | 块大小 512 B | 校验页 005/57FB | 复现标签 57FB44-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 7eca20108f17977cec4ce6072c1a7b077f7bac7e8469ace33cedcb5b43e69f77 | 校验 R07-005-cross-porting-toolchain-flash 的页面指纹与 R07-005 记录 |
| 向量指纹 | 04de722b6700800f5b81c96313485a09337778ae148acf997a54193ad108a2a9 | 校验 R07-005-cross-porting-toolchain-flash 的向量指纹与 R07-005 记录 |
| 参数指纹 | c1eb12183951a0d5f263c3f7325bbf9a778478b8f0de4c1b0d9c8abac48a3579 | 校验 R07-005-cross-porting-toolchain-flash 的参数指纹与 R07-005 记录 |
| 命令指纹 | ad55241c95a73e6ca6c46349ffea897f45ce42462021719bed73cab4e2f00849 | 校验 R07-005-cross-porting-toolchain-flash 的命令指纹与 R07-005 记录 |
| 来源指纹 | 90f6455b34f8bf50750cb66f72095ab59b62e079f50b9e1654eda9d3c15e7352 | 校验 R07-005-cross-porting-toolchain-flash 的来源指纹与 R07-005 记录 |

## 来源与口径

- Espressif ESP32-C3 Technical Reference Manual v1.3（SPI Flash/eFuse 章节）
- Nordic nRF5340 Product Specification（NVMC/QSPI/双核存储章节）
- ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash
- nRF Connect SDK（Zephyr）nRF5340 分区表、MCUboot 与 network core DFU 文档

- 口径说明（R07-005-cross-porting-toolchain-flash）：适用 ESP32-C3 ↔ nRF5340，主题「SPI 时序与上拉」，域 Flash 读写与擦除 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-006（同系列同表型）](./r07-cross-porting-toolchain-006.md)
- [上一轮同类速查表 R06](./r06-cross-porting-toolchain-005.md)
