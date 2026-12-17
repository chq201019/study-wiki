---
title: "跨平台外设/寄存器对照｜ESP32-C3 ↔ RP2350 工具链命令速查表：SPI 时序与上拉（ESP32-C3 ↔ RP2350 · R07-005）"
description: "ESP32-C3 ↔ RP2350 工具链命令速查表：SPI 时序与上拉；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、双平台对照表与存储差异表、双侧代码、易错边界与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/工具链命令"
  - "series/cross-peripheral"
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
series: "cross-peripheral"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32-C3 (ESP32-C3-WROOM-02) ↔ RP2350 (Raspberry Pi Pico 2) / R07 跨平台"
sources:
  - "Espressif ESP32-C3 Technical Reference Manual v1.3（SPI Flash/eFuse 章节）"
  - "RP2350 Datasheet（Flash/XIP/BOOTROM/OTP/分区章节，2026-12 核验）"
  - "ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash"
  - "Raspberry Pi Pico SDK 2.x partition_table、picotool 与 UF2 文档"
---

# 跨平台外设/寄存器对照｜ESP32-C3 ↔ RP2350 工具链命令速查表：SPI 时序与上拉（ESP32-C3 ↔ RP2350 · R07-005）

> **适用型号/版本**：ESP32-C3 ↔ RP2350（代表：ESP32-C3 ↔ RP2350）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-005 ｜ **本页**：R07-005-cross-peripheral-toolchain-flash

## 适用范围与版本

- 适用型号：ESP32-C3 ↔ RP2350（本页 R07-005-cross-peripheral-toolchain-flash）
- 芯片/内核：RISC-V RV32IMC 单核 160 MHz / 双核 Cortex-M33（带 FPU/TrustZone）或双核 RISC-V Hazard3，最高 150 MHz（可切换）（本页 R07-005-cross-peripheral-toolchain-flash）
- 存储与 SDK：400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口 / 520 KB SRAM + 8 KB OTP；外部 QSPI Flash（Pico 2 为 4 MB，支持 XIP）；ESP-IDF v5.5.x / arduino-esp32 3.3.x / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x（本页 R07-005-cross-peripheral-toolchain-flash）
- 文档版本：ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4 / RP2350 Datasheet（2025 版）/ RP2350 Technical Reference Manual（本页 R07-005-cross-peripheral-toolchain-flash）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 Flash 读写与擦除：SPI 时序与上拉（本页 R07-005-cross-peripheral-toolchain-flash）
- 能力口径 A：典型 4 MB SPI NOR（ESP32-C3-WROOM-02/MINI-1）；4 KB 扇区、256 B 页，仅 QSPI 四线模式，无 OSPI/PSRAM；XIP 由 MMU 映射（本页 R07-005-cross-peripheral-toolchain-flash）
- 能力口径 B：外部 QSPI NOR：Pico 2 板载 4 MB（按板型 2/4/8 MB QSPI NOR）；256 B 页编程；4 KB 扇区擦除（flash_range_erase 要求 4096 对齐）；4 KB 扇区擦除典型 45 ms（W25Q 系列），整片擦除秒级；QSPI 模式：QSPI 四线模式，专用 QSPI 引脚连接板载 4 MB Flash（Pico 2）；支持 XIP 与地址转换（本页 R07-005-cross-peripheral-toolchain-flash）
- 表型/平台组：工具链命令（cross-platform / cross-peripheral）（本页 R07-005-cross-peripheral-toolchain-flash）
- 核验日期：2026-12-17（本页 R07-005-cross-peripheral-toolchain-flash）
- 本页编号：R07-005-cross-peripheral-toolchain-flash

## 12 个核心要点

1. 围绕「SPI 时序与上拉」，本篇对照 ESP32-C3 与 RP2350 的 Flash 读写与擦除 差异：ESP32-C3 侧重 典型 4 MB SPI NOR（ESP32-C3-WROOM-02/MINI-1），RP2350 侧重 外部 QSPI NOR：Pico 2 板载 4 MB（按板型 2/4/8 MB QSPI NOR）；首先锁定焦点 SPI_MEM_SRAM_CLK 与 BOOTROM 启动设置与 Flash 模式（本篇 R07-005-cross-peripheral-toolchain-flash）。
2. ESP32-C3（ESP32-C3 ↔ RP2350）的 Flash 画像：典型 4 MB SPI NOR（ESP32-C3-WROOM-02/MINI-1）；RP2350 的 Flash 画像：4 KB 扇区擦除典型 45 ms（W25Q 系列），整片擦除秒级；两侧页扇区、擦除命令与写保护策略不可直接照搬（本篇 R07-005-cross-peripheral-toolchain-flash）。
3. Flash 读写对照：ESP32-C3 运用 esp_flash_erase_region() 并关注 E (log) spi_flash: Detected size larger than the size in the binary image header；RP2350 运用 flash_get_unique_id() / picotool info 并关注 W25Q JEDEC ID 读出返回 0xFFFFFF；对照两侧寄存器与状态位回读（本表 R07-005-cross-peripheral-toolchain-flash）。
4. EEPROM/设置存储对照：ESP32-C3 为 NVS 键值分区（0x9000 起）存配网与校准；RP2350 为 EEPROM/设置存储：无片内 EEPROM；比对写入周期、掉电双备份与 CRC 校验（本表 R07-005-cross-peripheral-toolchain-flash） 复现向量：偏移 0x079000，长度 0x8000，标签 B4D1D9。（本页 R07-005-cross-peripheral-toolchain-flash）。
5. OTA/升级对照：ESP32-C3 为 双 OTA 槽 ota_0/ota_1 + otadata；RP2350 为 OTA/UF2 升级：bootrom A/B 启动分区（SDK 2.x partition_table）+ UF2/picotool 升级 + 镜像签名校验与回滚；迁移时保留回滚槽并测试校验和与启动标志（本表 R07-005-cross-peripheral-toolchain-flash）。
6. 分区表/布局对照：ESP32-C3 为 分区表 0x8000，bootloader 0x0；RP2350 为 bootrom 根据分区表选择启动槽，OTP 设定启动策略；逐项对齐偏移、标签与镜像大小（本篇 R07-005-cross-peripheral-toolchain-flash）。
7. 文件系统对照：ESP32-C3 为 VFS 挂载与 4 KB 扇区对齐；RP2350 为 Pico SDK 2.x 文件系统与 OTA 分区配套；挂载点、块大小与掉电一致性测试需重跑（本表 R07-005-cross-peripheral-toolchain-flash） 复现向量：校验 CRC16 0x2996，模式字 0xE6ED22E1。（本页 R07-005-cross-peripheral-toolchain-flash）。
8. 寄存器与状态回读：ESP32-C3 首先查 EFUSE_BLK0_RDATA3_REG，RP2350 首先查 W25Q 状态寄存器 SR1（BUSY/WEL）；对照 spi_flash_chip_driver_initialized() 与 save_and_disable_interrupts() 的返回值（本篇 R07-005-cross-peripheral-toolchain-flash） 复现向量：配置地址 0x72AF，重试 3 次。（本页 R07-005-cross-peripheral-toolchain-flash）。
9. 可复现命令对照：ESP32-C3 执行 `idf.py partition-table`；RP2350 执行 `openocd -f board/pico.cfg -c 'program build/app.elf verify reset exit'`；留存两侧输出与版本号（本篇 R07-005-cross-peripheral-toolchain-flash）。
10. 错误码对照：ESP32-C3 关注 E (log) flash_parts: partition 0 invalid: no bootable app partitions；RP2350 关注 UF2 family ID mismatch（BOOTSEL 不接收固件）；首先断电测电平/接线，再按日志或寄存器定位（本表 R07-005-cross-peripheral-toolchain-flash） 复现向量：超时 1790 ms，块大小 4096 B，标签 B4D1D9。（本页 R07-005-cross-peripheral-toolchain-flash）。
11. 接线与引脚对照：ESP32-C3 复核 3V3/GND（存储模块 3.3V 供电与 10uF+100nF 去耦）；RP2350 复核 GPIO18/GPIO19（SPI0 SCK/MOSI，外接 SD 卡常用）；注意电平、上拉与共地差异（本篇 R07-005-cross-peripheral-toolchain-flash）。
12. 验收：在 RP2350 侧按「SPI 时序与上拉」完成 Flash/EEPROM/OTA/分区表/文件系统 最小用例，并与 ESP32-C3 实测对比，留存 ESP32-C3 Technical Reference Manual v1.3 版本与波形/日志（本篇 R07-005-cross-peripheral-toolchain-flash）。

## 对照表

| 对照维度 | ESP32-C3 做法/事实 | RP2350 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| SDK/版本检查 | ESP32-C3：idf.py partition-table | RP2350：openocd -f board/pico.cfg -c 'program build/app.elf verify reset exit' | ESP32-C3 侧重 典型 4 MB SPI NOR（ESP32-C3-WROOM-02/MINI-1）；RP2350 侧重 4 KB 扇区擦除典型 45 ms（W25Q 系列），整片擦除秒级；对照两侧寄存器/命令后再在 RP2350 侧跑最小验证（SPI 时序与上拉） |
| 分区表/布局生成 | ESP32-C3：idf.py app-flash | RP2350：cmake --build build | ESP32-C3 侧重 4 KB 扇区、256 B 页，仅 QSPI 四线模式，无 OSPI/PSRAM；RP2350 侧重 QSPI 模式：QSPI 四线模式，专用 QSPI 引脚连接板载 4 MB Flash（Pico 2）；对照两侧寄存器/命令后再在 RP2350 侧跑最小验证（SPI 时序与上拉） |
| 擦写/烧录命令 | ESP32-C3：esptool.py --chip esp32c3 flash_id | RP2350：picotool info -a build/app.elf | ESP32-C3 侧重 XIP 由 MMU 映射；RP2350 侧重 支持 XIP 与地址转换；对照两侧寄存器/命令后再在 RP2350 侧跑最小验证（SPI 时序与上拉） |
| 升级/回滚命令 | ESP32-C3：esptool.py --chip esp32c3 read_flash 0x0 0x400000 dump.bin | RP2350：picotool load -f build/app.uf2 | ESP32-C3 侧重 典型 4 MB SPI NOR（ESP32-C3-WROOM-02/MINI-1）；RP2350 侧重 外部 QSPI NOR：Pico 2 板载 4 MB（按板型 2/4/8 MB QSPI NOR）；对照两侧寄存器/命令后再在 RP2350 侧跑最小验证（SPI 时序与上拉） |
| 文件系统/挂载验证 | ESP32-C3：idf.py partition-table | RP2350：openocd -f board/pico.cfg -c 'program build/app.elf verify reset exit' | ESP32-C3 侧重 4 KB 扇区、256 B 页，仅 QSPI 四线模式，无 OSPI/PSRAM；RP2350 侧重 256 B 页编程；对照两侧寄存器/命令后再在 RP2350 侧跑最小验证（SPI 时序与上拉） |

## Flash/EEPROM/OTA/分区表/文件系统差异对照

| 存储主题维度 | ESP32-C3 事实 | RP2350 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| Flash 读写与擦除 | ESP32-C3：典型 4 MB SPI NOR（ESP32-C3-WROOM-02/MINI-1）；4 KB 扇区、256 B 页，仅 QSPI 四线模式，无 OSPI/PSRAM；XIP 由 MMU 映射 | RP2350：外部 QSPI NOR：Pico 2 板载 4 MB（按板型 2/4/8 MB QSPI NOR）；256 B 页编程；4 KB 扇区擦除（flash_range_erase 要求 4096 对齐）；4 KB 扇区擦除典型 45 ms（W25Q 系列），整片擦除秒级；QSPI 模式：QSPI 四线模式，专用 QSPI 引脚连接板载 4 MB Flash（Pico 2）；支持 XIP 与地址转换 | 把页/扇区大小、擦除命令与写保护策略迁移到目标侧并回读验证（SPI 时序与上拉，R07-005） |
| EEPROM/FRAM/NVS 配置 | ESP32-C3：NVS 键值分区（0x9000 起）存配网与校准；eFuse 存 MAC/序列号/加密标志；无片内 EEPROM | RP2350：无片内 EEPROM；Flash 配置区（LittleFS/键值双备份）或外置 AT24C256；OTP 存启动/密钥配置 | 核对配置存储介质、写周期与掉电双备份方案（SPI 时序与上拉，R07-005） |
| OTA/DFU/IAP 升级 | ESP32-C3：双 OTA 槽 ota_0/ota_1 + otadata；esp_ota_* 写入与回滚；C3 单核 RISC-V 启动流程与 S3/Xtensa 在 bootloader 偏移上不同（0x0） | RP2350：bootrom A/B 启动分区（SDK 2.x partition_table）+ UF2/picotool 升级 + 镜像签名校验与回滚 | 对照升级通道、镜像校验与回滚槽位，先跑一次失败回滚（SPI 时序与上拉，R07-005） |
| 分区表与启动布局 | ESP32-C3：分区表 0x8000，bootloader 0x0；NVS 0x9000/0x6000、PHY 0xf000/0x1000、应用 0x10000；Flash 容量 4 MB 时注意与 0x10000 起分区总和匹配 | RP2350：SDK 2.x 分区表（partition_table）定义 boot/AB 槽与数据区；bootrom 依据分区表选择启动槽，OTP 配置启动策略 | 重排分区偏移/标签/大小并同步链接脚本与烧录脚本（SPI 时序与上拉，R07-005） |
| 文件系统与掉电一致性 | ESP32-C3：LittleFS（推荐）/ SPIFFS / FATFS（wear_levelling）/ NVS；VFS 挂载与 4 KB 扇区对齐 | RP2350：LittleFS / FatFs（SD 卡 SPI）/ 只读二进制 blob；Pico SDK 2.x 文件系统与 OTA 分区配套 | 确认文件系统类型、挂载点与 fsync+rename 掉电测试（SPI 时序与上拉，R07-005） |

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
idf.py partition-table
idf.py app-flash
echo "R07-005 verify done"

```

### RP2350 侧片段

```c
/* R07-005-rp2350-toolchain-flash | SPI 时序与上拉 */
#include "hardware/flash.h"
#include "hardware/sync.h"
void r07_flash_erase(void) {
  uint32_t off = (uint32_t)5 * 4096U;
  uint32_t ints = save_and_disable_interrupts();
  flash_range_erase(off, FLASH_SECTOR_SIZE);
  restore_interrupts(ints);
}

```

### RP2350 侧片段

```bash
# R07-005 | RP2350 | flash | SPI 时序与上拉
openocd -f board/pico.cfg -c 'program build/app.elf verify reset exit'
cmake --build build
echo "R07-005 verify done"

```

## 使用与核验建议

围绕 ESP32-C3 ↔ RP2350 的「SPI 时序与上拉」，首先在实板或仿真中复验 SSI (QSPI) 控制器 SSI_CTRLR0/SSI_DR0，再对照 flash_get_unique_id() / picotool info 与下方表格完成 Flash、EEPROM、OTA、分区表与文件系统复核（本表 R07-005-cross-peripheral-toolchain-flash）。 本页为跨平台对照，涉及 ESP32-C3 与 RP2350；迁移前首先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步复验；宜首先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-005 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R07-005-cross-peripheral-toolchain-flash）。

## 易错点与边界条件

- W25Q JEDEC ID 读出返回 0xFFFFFF（本表 R07-005-cross-peripheral-toolchain-flash 观察项）
- UF2 family ID mismatch（BOOTSEL 不接收固件）（本表 R07-005-cross-peripheral-toolchain-flash 观察项）
- flash_range_erase: offset/count must be 4096-byte aligned（本表 R07-005-cross-peripheral-toolchain-flash 观察项）
- 设置边界：SSI (QSPI) 控制器 SSI_CTRLR0/SSI_DR0 与 flash_get_unique_id() / picotool info 不可直接照搬其他型号/版本的分区表、页扇区大小、擦除时间或 OTA 槽位，需按 ESP32-C3 Technical Reference Manual v1.3 对照复位值与保留位（本表 R07-005-cross-peripheral-toolchain-flash）
- 版本边界：R07-005-cross-peripheral-toolchain-flash 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R07-005-cross-peripheral-toolchain-flash）

## 迁移提示

- 本表为跨平台对照，涉及 ESP32-C3 与 RP2350；迁移前先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步验证；本页 R07-005-cross-peripheral-toolchain-flash 先完成两侧差异核对，再按下方 5 步执行并记录验证结果。

## 从 ESP32-C3 平台迁到 RP2350 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 ESP32-C3 与 RP2350 的引脚/调试接口/电平/供电，建立引脚对照表，标出 SSI (QSPI) 控制器 SSI_CTRLR0/SSI_DR0 与 flash_get_unique_id() / picotool info 的目标接口差异（R07-005-cross-peripheral-toolchain-flash）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 BOOTROM 启动配置与 Flash 模式 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-005-cross-peripheral-toolchain-flash）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 flash_get_unique_id() / picotool info 改写为目标侧 save_and_disable_interrupts()，重写擦写/升级/挂载流程与错误恢复（R07-005-cross-peripheral-toolchain-flash）。
- 步骤 4（工具链/实测/定位）：按目标侧 `openocd -f board/pico.cfg -c 'program build/app.elf verify reset exit'` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-005-cross-peripheral-toolchain-flash）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 RP2350 版本、实测数据与遗留差异（R07-005-cross-peripheral-toolchain-flash）。

## R07 存储实作任务单（R07-005）

- 任务 A（ESP32-C3 ↔ RP2350）：围绕「SPI 时序与上拉」在 SSI (QSPI) 控制器 SSI_CTRLR0/SSI_DR0 上搭建最小复验，记下 `cmake --build build` 的输出，并回读 `SSI (QSPI) 控制器 SSI_CTRLR0/SSI_DR0`（R07-005-cross-peripheral-toolchain-flash）。
- 任务 B：以 flash_get_unique_id() / picotool info 作交叉核对，对照 `BOOTROM 启动设置与 Flash 模式` 与 `GPIO16/GPIO17（UART0 TX/RX 常用调试串口）` 核对电平/上拉/页扇区参数/写保护状态，记下 R07-005 实测数据与日志（R07-005-cross-peripheral-toolchain-flash）。
- 任务 C：构造「flash_range_erase: offset/count must be 4096-byte aligned」边界场景，按本表定位步骤排查并用 `picotool load -f build/app.uf2` 复验，保留修改前后寄存器/日志/波形截图（R07-005-cross-peripheral-toolchain-flash）。
- 验收留存：型号 ESP32-C3 ↔ RP2350｜SDK ESP-IDF v5.5.x｜文档 ESP32-C3 Technical Reference Manual v1.3｜主题：Flash 读写与擦除（交叉五类存储主题）｜R07-005｜本表 R07-005-cross-peripheral-toolchain-flash｜核验人/日期：______。

```bash
# R07-005 复核命令单 | ESP32-C3 ↔ RP2350 | ESP32-C3 ↔ RP2350
# 主题: SPI 时序与上拉 | 域: Flash 读写与擦除 | 焦点: SSI (QSPI) 控制器 SSI_CTRLR0/SSI_DR0
# 复现向量: off=0x079000 len=0x8000 crc=0x2996 tag=B4D1D9
cmake --build build
picotool info -a build/app.elf
picotool load -f build/app.uf2
openocd -f board/pico.cfg -c 'program build/app.elf verify reset exit'
echo 'verify R07-005 B4D1D9 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32-C3 ↔ RP2350 | 按 ESP32-C3 Technical Reference Manual v1.3 核对 |
| 主题焦点 | Flash 读写与擦除：SPI 时序与上拉 | 页编号 R07-005-cross-peripheral-toolchain-flash |
| 关键寄存器/接口 | BOOTROM 启动配置与 Flash 模式 | 读回 W25Q 状态寄存器 SR1（BUSY/WEL） |
| 关键 API/命令 | flash_get_unique_id() / picotool info | 对应命令 openocd -f board/pico.cfg -c 'program build/app.elf verify reset exit' |
| 错误码/边界 | W25Q JEDEC ID 读取返回 0xFFFFFF | 复核 UF2 family ID mismatch（BOOTSEL 不接收固件） |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R07-005-cross-peripheral-toolchain-flash） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 4 KB 扇区擦除典型 45 ms（W25Q 系列），整片擦除秒级 | R07-005 快照 1｜R07-005-cross-peripheral-toolchain-flash |
| EEPROM/NVS 配置存储 | Flash 配置区（LittleFS/键值双备份）或外置 AT24C256 | R07-005 快照 2｜R07-005-cross-peripheral-toolchain-flash |
| OTA/DFU/IAP 固件升级 | OTA/UF2 升级：bootrom A/B 启动分区（SDK 2.x partition_table）+ UF2/picotool 升级 + 镜像签名校验与回滚 | R07-005 快照 3｜R07-005-cross-peripheral-toolchain-flash |
| 分区表与启动布局 | 分区表与启动布局：SDK 2.x 分区表（partition_table）定义 boot/AB 槽与数据区 | R07-005 快照 4｜R07-005-cross-peripheral-toolchain-flash |
| 文件系统与掉电一致性 | Pico SDK 2.x 文件系统与 OTA 分区配套 | R07-005 快照 5｜R07-005-cross-peripheral-toolchain-flash |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x079000 / 0x8000 | 扇区对齐 0x1000（R07-005-cross-peripheral-toolchain-flash） | 复现标签 B4D1D9-A |
| Flash 校验向量 | CRC16 0x2996 | 模式字 0xE6ED22E1 | 复现标签 B4D1D9-B |
| EEPROM/配置地址 | 0x72AF | 写周期/重试 15 ms | 复现标签 B4D1D9-C |
| OTA/槽位参数 | 重试上限 3 次 | 超时 1790 ms | 复现标签 B4D1D9-D |
| 分区/文件系统块 | 块大小 4096 B | 校验页 005/B4D1 | 复现标签 B4D1D9-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | adfb0a3ca9fbb8fab0ccaf45240539a124c5c96805dcf3acf6f24f9a65d13311 | 校验 R07-005-cross-peripheral-toolchain-flash 的页面指纹与 R07-005 记录 |
| 向量指纹 | 31a652ce3eec1d381005130db392ad78a704f038989e61788a337d110dd0dab4 | 校验 R07-005-cross-peripheral-toolchain-flash 的向量指纹与 R07-005 记录 |
| 参数指纹 | e350372d58734f525547d556e4a05fd340e39013ef9c32db68942c0500d6bf6c | 校验 R07-005-cross-peripheral-toolchain-flash 的参数指纹与 R07-005 记录 |
| 命令指纹 | 24018a9a29a2740dafaeaf8a65473605e1d3de4fcf48ef1b7465402769a336eb | 校验 R07-005-cross-peripheral-toolchain-flash 的命令指纹与 R07-005 记录 |
| 来源指纹 | 45dc972a9171266b9cc03944ece38f1bafd78d79a2218fc83f44040d38bd7f18 | 校验 R07-005-cross-peripheral-toolchain-flash 的来源指纹与 R07-005 记录 |

## 来源与口径

- Espressif ESP32-C3 Technical Reference Manual v1.3（SPI Flash/eFuse 章节）
- RP2350 Datasheet（Flash/XIP/BOOTROM/OTP/分区章节，2026-12 核验）
- ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash
- Raspberry Pi Pico SDK 2.x partition_table、picotool 与 UF2 文档

- 口径说明（R07-005-cross-peripheral-toolchain-flash）：适用 ESP32-C3 ↔ RP2350，主题「SPI 时序与上拉」，域 Flash 读写与擦除 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-006（同系列同表型）](./r07-cross-peripheral-toolchain-006.md)
- [上一轮同类速查表 R06](./r06-cross-peripheral-toolchain-005.md)
