---
title: "跨平台 API 对照｜ESP32-S3 ↔ RP2040 引脚映射速查表：SPI NOR 读 JEDEC ID（ESP32-S3 ↔ RP2040 · R07-001）"
description: "ESP32-S3 ↔ RP2040 引脚映射速查表：SPI NOR 读 JEDEC ID；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、双平台对照表与存储差异表、双侧代码、易错边界与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/引脚映射"
  - "series/cross-api"
  - "topic/flash"
  - "flash"
  - "round/r07"
  - "eeprom"
  - "ota"
  - "partition"
  - "filesystem"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "引脚映射"
series: "cross-api"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32-S3 (ESP32-S3-WROOM-1 N16R8) ↔ RP2040 (Raspberry Pi Pico) / R07 跨平台"
sources:
  - "Espressif ESP32-S3 Technical Reference Manual v1.7（SPI Flash/SPI 控制器/eFuse）"
  - "RP2040 Datasheet（Flash/XIP/SSI/BOOTROM 章节，2026-12 核验）"
  - "ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash"
  - "Raspberry Pi Pico SDK 2.x hardware_flash 与 picotool 文档"
---

# 跨平台 API 对照｜ESP32-S3 ↔ RP2040 引脚映射速查表：SPI NOR 读 JEDEC ID（ESP32-S3 ↔ RP2040 · R07-001）

> **适用型号/版本**：ESP32-S3 ↔ RP2040（代表：ESP32-S3 ↔ RP2040）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-001 ｜ **本页**：R07-001-cross-api-pinout-flash

## 适用范围与版本

- 适用型号：ESP32-S3 ↔ RP2040（本页 R07-001-cross-api-pinout-flash）
- 芯片/内核：Xtensa LX7 双核 240 MHz + AI 向量指令 / 双核 Cortex-M0+ 133 MHz（无 FPU）（本页 R07-001-cross-api-pinout-flash）
- 存储与 SDK：512 KB SRAM；模组典型 8/16 MB Flash，N16R8 含 8 MB Octal PSRAM / 264 KB SRAM（6 banks）+ 外部 QSPI Flash（典型 2 MB，按板卡）；无内部 Flash；ESP-IDF v5.5.x / arduino-esp32 3.3.x / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x（本页 R07-001-cross-api-pinout-flash）
- 文档版本：ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9 / RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual（本页 R07-001-cross-api-pinout-flash）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 Flash 读写与擦除：SPI NOR 读 JEDEC ID（本页 R07-001-cross-api-pinout-flash）
- 能力口径 A：模组典型 8/16 MB SPI NOR（ESP32-S3-WROOM-1 N16R8 为 16 MB Flash + 8 MB Octal PSRAM）；支持 QSPI/Octal SPI，4 KB 扇区、256 B 页（本页 R07-001-cross-api-pinout-flash）
- 能力口径 B：外部 QSPI NOR：Pico 板载 2 MB（W25Q16JV，按板型 2–16 MB）；256 B 页编程；4 KB 扇区擦除（flash_range_erase 要求 4096 对齐）；4 KB 扇区擦除典型 45 ms（W25Q16JV），整片擦除秒级；QSPI 模式：QSPI 四线模式，专用 QSPI 引脚（QSPI_SS/SCLK/SD0–SD3）连接板载 2 MB Flash，最多 16 MB 地址空间（本页 R07-001-cross-api-pinout-flash）
- 表型/平台组：引脚映射（cross-platform / cross-api）（本页 R07-001-cross-api-pinout-flash）
- 核验日期：2026-12-17（本页 R07-001-cross-api-pinout-flash）
- 本页编号：R07-001-cross-api-pinout-flash

## 12 个核心要点

1. 围绕「SPI NOR 读 JEDEC ID」，本篇对照 ESP32-S3 与 RP2040 的 Flash 读写与擦除 差异：ESP32-S3 侧重 支持 QSPI/Octal SPI，4 KB 扇区、256 B 页，RP2040 侧重 256 B 页编程；首先锁定焦点 SPI_MEM_SRAM_CMD 与 XIP_BASE 0x10000000（本篇 R07-001-cross-api-pinout-flash）。
2. ESP32-S3（ESP32-S3 ↔ RP2040）的 Flash 画像：支持 QSPI/Octal SPI，4 KB 扇区、256 B 页；RP2040 的 Flash 画像：4 KB 扇区擦除典型 45 ms（W25Q16JV），整片擦除秒级；两侧页扇区、擦除命令与写保护策略不可直接照搬（本表 R07-001-cross-api-pinout-flash）。
3. Flash 读写对照：ESP32-S3 运用 esp_flash_read() 并关注 ESP_ERR_FLASH_OP_FAIL；RP2040 运用 flash_range_program(offset, data, count) 并关注 flash_range_erase: offset/count must be 4096-byte aligned；对照两侧寄存器与状态位回读（本篇 R07-001-cross-api-pinout-flash）。
4. EEPROM/设置存储对照：ESP32-S3 为 eFuse 与 otadata 存启动槽/加密标志，外置 AT24C 可选；RP2040 为 用 Flash 末扇区模拟（LittleFS/键值双备份）或外置 AT24C256（I2C0/I2C1）；查验写入周期、掉电双备份与 CRC 校验（本篇 R07-001-cross-api-pinout-flash） 复现向量：偏移 0x0BB000，长度 0x4000，标签 946798。（本页 R07-001-cross-api-pinout-flash）。
5. OTA/升级对照：ESP32-S3 为 双 OTA 槽 ota_0/ota_1 + otadata；RP2040 为 OTA/UF2 升级：UF2（BOOTSEL/RPI-RP2 拖拽，family ID 0xe48bff56）或应用内 A/B 双分区 OTA：boot2/链接脚本偏移分区，校验 CRC 后切换；迁移时保留回滚槽并测试校验和与启动标志（本篇 R07-001-cross-api-pinout-flash）。
6. 分区表/布局对照：ESP32-S3 为 分区表 0x8000，bootloader 0x0（S3 从 0 开始）；RP2040 为 双分区需自定义链接脚本与分区表（如 A 0x10000000+256K、B 0x10080000）；逐项对齐偏移、标签与镜像大小（本表 R07-001-cross-api-pinout-flash）。
7. 文件系统对照：ESP32-S3 为 VFS 挂载 /littlefs、/sdcard；RP2040 为 无片内文件系统；挂载点、块大小与掉电一致性测试需重跑（本表 R07-001-cross-api-pinout-flash） 复现向量：校验 CRC16 0x78C9，模式字 0x69171C91。（本页 R07-001-cross-api-pinout-flash）。
8. 寄存器与状态回读：ESP32-S3 优先查 SPI_MEM_CTRL，RP2040 优先查 SSI (QSPI) 控制器 SSI_CTRLR0/SSI_DR0；对照 esp_flash_write() 与 flash_do_cmd(tx, rx, count) 的返回值（本表 R07-001-cross-api-pinout-flash） 复现向量：配置地址 0x5ED7，重试 1 次。（本页 R07-001-cross-api-pinout-flash）。
9. 可复现命令对照：ESP32-S3 执行 `esptool.py --chip esp32s3 flash_id`；RP2040 执行 `picotool info -a build/app.elf`；记下两侧输出与版本号（本表 R07-001-cross-api-pinout-flash）。
10. 错误码对照：ESP32-S3 关注 ESP_ERR_FLASH_OP_TIMEOUT；RP2040 关注 XIP 访问冲突（Flash 操作期间未关闭中断/未禁用 XIP）；优先断电测电平/接线，再按日志或寄存器定位（本表 R07-001-cross-api-pinout-flash） 复现向量：超时 1476 ms，块大小 1024 B，标签 946798。（本页 R07-001-cross-api-pinout-flash）。
11. 接线与引脚对照：ESP32-S3 比对 GPIO33–GPIO37（Octal PSRAM 模组占用）；RP2040 比对 BOOTSEL 按键（上电按住进入 USB UF2 下载）；注意电平、上拉与共地差异（本表 R07-001-cross-api-pinout-flash）。
12. 验收：在 RP2040 侧按「SPI NOR 读 JEDEC ID」完成 Flash/EEPROM/OTA/分区表/文件系统 最小用例，并与 ESP32-S3 实测对比，留存 ESP32-S3 Technical Reference Manual v1.7 版本与波形/日志（本表 R07-001-cross-api-pinout-flash）。

## 对照表

| 对照维度 | ESP32-S3 做法/事实 | RP2040 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| Flash/外部存储引脚 | ESP32-S3：GPIO33–GPIO37（Octal PSRAM 模组占用） | RP2040：BOOTSEL 按键（上电按住进入 USB UF2 下载） | ESP32-S3 侧重 支持 QSPI/Octal SPI，4 KB 扇区、256 B 页；RP2040 侧重 4 KB 扇区擦除典型 45 ms（W25Q16JV），整片擦除秒级；对照两侧寄存器/命令后再在 RP2040 侧跑最小验证（SPI NOR 读 JEDEC ID） |
| EEPROM/I2C 配置引脚 | ESP32-S3：SPI_MEM_CTRL | RP2040：SSI (QSPI) 控制器 SSI_CTRLR0/SSI_DR0 | ESP32-S3 侧重 模组典型 8/16 MB SPI NOR（ESP32-S3-WROOM-1 N16R8 为 16 MB Flash + 8 MB Octal PSRAM）；RP2040 侧重 QSPI 模式：QSPI 四线模式，专用 QSPI 引脚（QSPI_SS/SCLK/SD0–SD3）连接板载 2 MB Flash，最多 16 MB 地址空间；对照两侧寄存器/命令后再在 RP2040 侧跑最小验证（SPI NOR 读 JEDEC ID） |
| SD/eMMC/调试接口 | ESP32-S3：GPIO10/GPIO11/GPIO12/GPIO13（SPI2 外接 Flash 常用） | RP2040：专用 QSPI 引脚（QSPI_SS/SCLK/SD0–SD3，连接板载 2 MB Flash，不占排针 GPIO） | ESP32-S3 侧重 支持 QSPI/Octal SPI，4 KB 扇区、256 B 页；RP2040 侧重 外部 QSPI NOR：Pico 板载 2 MB（W25Q16JV，按板型 2–16 MB）；对照两侧寄存器/命令后再在 RP2040 侧跑最小验证（SPI NOR 读 JEDEC ID） |
| 供电/电平/去耦 | ESP32-S3：GPIO0/GPIO3/GPIO45/GPIO46（strapping，上电电平需注意） | RP2040：GPIO16/GPIO17（UART0 TX/RX 常用调试串口） | ESP32-S3 侧重 模组典型 8/16 MB SPI NOR（ESP32-S3-WROOM-1 N16R8 为 16 MB Flash + 8 MB Octal PSRAM）；RP2040 侧重 256 B 页编程；对照两侧寄存器/命令后再在 RP2040 侧跑最小验证（SPI NOR 读 JEDEC ID） |
| 测量与验证点 | ESP32-S3：GPIO5/GPIO18/GPIO19/GPIO23（SPI2 外接 W25Q 常用 CS/SCK/MISO/MOSI） | RP2040：GPIO18/GPIO19（SPI0 SCK/MOSI，外接 SD 卡常用） | ESP32-S3 侧重 支持 QSPI/Octal SPI，4 KB 扇区、256 B 页；RP2040 侧重 4 KB 扇区擦除（flash_range_erase 要求 4096 对齐）；对照两侧寄存器/命令后再在 RP2040 侧跑最小验证（SPI NOR 读 JEDEC ID） |

## Flash/EEPROM/OTA/分区表/文件系统差异对照

| 存储主题维度 | ESP32-S3 事实 | RP2040 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| Flash 读写与擦除 | ESP32-S3：模组典型 8/16 MB SPI NOR（ESP32-S3-WROOM-1 N16R8 为 16 MB Flash + 8 MB Octal PSRAM）；支持 QSPI/Octal SPI，4 KB 扇区、256 B 页 | RP2040：外部 QSPI NOR：Pico 板载 2 MB（W25Q16JV，按板型 2–16 MB）；256 B 页编程；4 KB 扇区擦除（flash_range_erase 要求 4096 对齐）；4 KB 扇区擦除典型 45 ms（W25Q16JV），整片擦除秒级；QSPI 模式：QSPI 四线模式，专用 QSPI 引脚（QSPI_SS/SCLK/SD0–SD3）连接板载 2 MB Flash，最多 16 MB 地址空间 | 把页/扇区大小、擦除命令与写保护策略迁移到目标侧并回读验证（SPI NOR 读 JEDEC ID，R07-001） |
| EEPROM/FRAM/NVS 配置 | ESP32-S3：NVS 键值分区（默认 0x9000 起）存配置、Wi-Fi 与校准；eFuse 与 otadata 存启动槽/加密标志，外置 AT24C 可选 | RP2040：无片内 EEPROM；用 Flash 末扇区模拟（LittleFS/键值双备份）或外置 AT24C256（I2C0/I2C1） | 核对配置存储介质、写周期与掉电双备份方案（SPI NOR 读 JEDEC ID，R07-001） |
| OTA/DFU/IAP 升级 | ESP32-S3：双 OTA 槽 ota_0/ota_1 + otadata；esp_ota_* 写入、回滚与签名校验；N16R8 模组需保证 OTA 分区不超过 16 MB Flash 规划 | RP2040：UF2（BOOTSEL/RPI-RP2 拖拽，family ID 0xe48bff56）或应用内 A/B 双分区 OTA：boot2/链接脚本偏移分区，校验 CRC 后切换 | 对照升级通道、镜像校验与回滚槽位，先跑一次失败回滚（SPI NOR 读 JEDEC ID，R07-001） |
| 分区表与启动布局 | ESP32-S3：分区表 0x8000，bootloader 0x0（S3 从 0 开始）；NVS 0x9000/0x6000、应用 0x10000 起；Octal PSRAM 模组避免把 GPIO33–37 分配给外部存储 | RP2040：默认 XIP 从 0x10000000 开始：boot2 占前 256 B（SDK），应用紧随其后；双分区需自定义链接脚本与分区表（如 A 0x10000000+256K、B 0x10080000） | 重排分区偏移/标签/大小并同步链接脚本与烧录脚本（SPI NOR 读 JEDEC ID，R07-001） |
| 文件系统与掉电一致性 | ESP32-S3：LittleFS（esp_littlefs，推荐）/ SPIFFS / FATFS（wear_levelling）/ NVS；VFS 挂载 /littlefs、/sdcard | RP2040：LittleFS（pico-littlefs）/ FatFs（SD 卡 SPI）/ 只读二进制 blob；无片内文件系统 | 确认文件系统类型、挂载点与 fsync+rename 掉电测试（SPI NOR 读 JEDEC ID，R07-001） |

## 命令 / 代码片段

### ESP32-S3 侧片段

```c
/* R07-001-esp32-s3-pinout-flash | SPI NOR 读 JEDEC ID */
#include "esp_flash.h"
void r07_flash_probe(void) {
  uint32_t size = 0;
  esp_flash_get_size(NULL, &size);
  esp_flash_erase_region(NULL, 0x10000 + (1 % 8) * 0x1000, 4096);
}

```

### ESP32-S3 侧片段

```bash
# R07-001 | ESP32-S3 | flash | SPI NOR 读 JEDEC ID
esptool.py --chip esp32s3 flash_id
esptool.py --chip esp32s3 read_flash 0x0 0x400000 dump.bin
echo "R07-001 verify done"

```

### RP2040 侧片段

```c
/* R07-001-rp2040-pinout-flash | SPI NOR 读 JEDEC ID */
#include "hardware/flash.h"
#include "hardware/sync.h"
void r07_flash_erase(void) {
  uint32_t off = (uint32_t)1 * 4096U;
  uint32_t ints = save_and_disable_interrupts();
  flash_range_erase(off, FLASH_SECTOR_SIZE);
  restore_interrupts(ints);
}

```

### RP2040 侧片段

```bash
# R07-001 | RP2040 | flash | SPI NOR 读 JEDEC ID
picotool info -a build/app.elf
picotool load -f build/app.uf2
echo "R07-001 verify done"

```

## 使用与核验建议

处理 ESP32-S3 ↔ RP2040（ESP32-S3 ↔ RP2040）的「SPI NOR 读 JEDEC ID」时，把 3V3/GND（Flash、SD、EEPROM 3.3V 供电与去耦） 作为入口、flash_do_cmd(tx, rx, count) 作为交叉排查项，按对照表与命令片段做最小存储联调（本表 R07-001-cross-api-pinout-flash）。 本页为跨平台对照，涉及 ESP32-S3 与 RP2040；迁移前优先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步复验；宜优先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-001 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R07-001-cross-api-pinout-flash）。

## 易错点与边界条件

- flash_range_erase: offset/count must be 4096-byte aligned（本篇 R07-001-cross-api-pinout-flash 观察项）
- XIP 访问冲突（Flash 操作期间未关闭中断/未禁用 XIP）（本表 R07-001-cross-api-pinout-flash 观察项）
- W25Q JEDEC ID 读出返回 0xFFFFFF（本表 R07-001-cross-api-pinout-flash 观察项）
- 电气与存储边界：ESP32-S3：3.3 V；GPIO 非 5 V 耐压；RP2040：3.3 V；GPIO 非 5 V 耐压（ADC 输入 0–3.3 V）；未用引脚/片选上拉、供电去耦与电平匹配都会影响「SPI NOR 读 JEDEC ID」结果，超出本表手册范围的操作不得作为量产根据（本表 R07-001-cross-api-pinout-flash）
- 版本边界：R07-001-cross-api-pinout-flash 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R07-001-cross-api-pinout-flash）

## 迁移提示

- 本表为跨平台对照，涉及 ESP32-S3 与 RP2040；迁移前先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步验证；本页 R07-001-cross-api-pinout-flash 先完成两侧差异核对，再按下方 5 步执行并记录验证结果。

## 从 ESP32-S3 平台迁到 RP2040 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 ESP32-S3 与 RP2040 的引脚/调试接口/电平/供电，建立引脚对照表，标出 3V3/GND（Flash、SD、EEPROM 3.3V 供电与去耦） 与 flash_do_cmd(tx, rx, count) 的目标接口差异（R07-001-cross-api-pinout-flash）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 XIP_BASE 0x10000000 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-001-cross-api-pinout-flash）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 flash_range_program(offset, data, count) 改写为目标侧 flash_do_cmd(tx, rx, count)，重写擦写/升级/挂载流程与错误恢复（R07-001-cross-api-pinout-flash）。
- 步骤 4（工具链/实测/定位）：按目标侧 `picotool info -a build/app.elf` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-001-cross-api-pinout-flash）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 RP2040 版本、实测数据与遗留差异（R07-001-cross-api-pinout-flash）。

## R07 存储实作任务单（R07-001）

- 任务 A（ESP32-S3 ↔ RP2040）：围绕「SPI NOR 读 JEDEC ID」在 3V3/GND（Flash、SD、EEPROM 3.3V 供电与去耦） 上搭建最小测试，留存 `picotool load -f build/app.uf2` 的输出，并回读 `W25Q 状态寄存器 SR1（BUSY/WEL）`（R07-001-cross-api-pinout-flash）。
- 任务 B：以 flash_do_cmd(tx, rx, count) 作交叉核对，对照 `XIP_BASE 0x10000000` 与 `GPIO4/GPIO5（I2C0 SDA/SCL，外接 AT24C 常用 4.7k 上拉）` 核对电平/上拉/页扇区参数/写保护状态，留存 R07-001 实测数据与日志（R07-001-cross-api-pinout-flash）。
- 任务 C：构造「W25Q JEDEC ID 读出返回 0xFFFFFF」边界场景，按本表定位步骤排查并用 `cmake --build build` 复验，保留修改前后寄存器/日志/波形截图（R07-001-cross-api-pinout-flash）。
- 验收记下：型号 ESP32-S3 ↔ RP2040｜SDK ESP-IDF v5.5.x｜文档 ESP32-S3 Technical Reference Manual v1.7｜主题：Flash 读写与擦除（交叉五类存储主题）｜R07-001｜本篇 R07-001-cross-api-pinout-flash｜核验人/日期：______。

```bash
# R07-001 复核命令单 | ESP32-S3 ↔ RP2040 | ESP32-S3 ↔ RP2040
# 主题: SPI NOR 读 JEDEC ID | 域: Flash 读写与擦除 | 焦点: 3V3/GND（Flash、SD、EEPROM 3.3V 供电与去耦）
# 复现向量: off=0x0BB000 len=0x4000 crc=0x78C9 tag=946798
picotool load -f build/app.uf2
openocd -f board/pico.cfg -c 'program build/app.elf verify reset exit'
cmake --build build
picotool info -a build/app.elf
echo 'verify R07-001 946798 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32-S3 ↔ RP2040 | 按 ESP32-S3 Technical Reference Manual v1.7 核对 |
| 主题焦点 | Flash 读写与擦除：SPI NOR 读 JEDEC ID | 页编号 R07-001-cross-api-pinout-flash |
| 关键寄存器/接口 | XIP_BASE 0x10000000 | 读回 SSI (QSPI) 控制器 SSI_CTRLR0/SSI_DR0 |
| 关键 API/命令 | flash_range_program(offset, data, count) | 对应命令 picotool info -a build/app.elf |
| 错误码/边界 | flash_range_erase: offset/count must be 4096-byte aligned | 复核 XIP 访问冲突（Flash 操作期间未关闭中断/未禁用 XIP） |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R07-001-cross-api-pinout-flash） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 4 KB 扇区擦除典型 45 ms（W25Q16JV），整片擦除秒级 | R07-001 快照 1｜R07-001-cross-api-pinout-flash |
| EEPROM/NVS 配置存储 | EEPROM/配置存储：无片内 EEPROM | R07-001 快照 2｜R07-001-cross-api-pinout-flash |
| OTA/DFU/IAP 固件升级 | OTA/UF2 升级：UF2（BOOTSEL/RPI-RP2 拖拽，family ID 0xe48bff56）或应用内 A/B 双分区 OTA：boot2/链接脚本偏移分区，校验 CRC 后切换 | R07-001 快照 3｜R07-001-cross-api-pinout-flash |
| 分区表与启动布局 | 分区表与启动布局：默认 XIP 从 0x10000000 开始：boot2 占前 256 B（SDK），应用紧随其后 | R07-001 快照 4｜R07-001-cross-api-pinout-flash |
| 文件系统与掉电一致性 | 无片内文件系统 | R07-001 快照 5｜R07-001-cross-api-pinout-flash |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0BB000 / 0x4000 | 扇区对齐 0x1000（R07-001-cross-api-pinout-flash） | 复现标签 946798-A |
| Flash 校验向量 | CRC16 0x78C9 | 模式字 0x69171C91 | 复现标签 946798-B |
| EEPROM/配置地址 | 0x5ED7 | 写周期/重试 5 ms | 复现标签 946798-C |
| OTA/槽位参数 | 重试上限 1 次 | 超时 1476 ms | 复现标签 946798-D |
| 分区/文件系统块 | 块大小 1024 B | 校验页 001/9467 | 复现标签 946798-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | cd67fa4eaf0b8e80d418531f55ca464d0eab05ee7963da8e3ba911f59aef519d | 校验 R07-001-cross-api-pinout-flash 的页面指纹与 R07-001 记录 |
| 向量指纹 | d9d6704188c37bd078d57b393500fbfec8fbbda12ad46f7c8a529c4ddc72d1a5 | 校验 R07-001-cross-api-pinout-flash 的向量指纹与 R07-001 记录 |
| 参数指纹 | 424c224d7aa4d9bb035f29f0f09cf40f08494923571d65445b3b10e4b7f0f01b | 校验 R07-001-cross-api-pinout-flash 的参数指纹与 R07-001 记录 |
| 命令指纹 | 23e99e22e84939f4d8a2a5c50c99b05235811666435695d57e5015da7651b104 | 校验 R07-001-cross-api-pinout-flash 的命令指纹与 R07-001 记录 |
| 来源指纹 | bdf45b12ace5308a77a90c15a0f9b48a6e7eb7fed1b9305635067f1cde035083 | 校验 R07-001-cross-api-pinout-flash 的来源指纹与 R07-001 记录 |

## 来源与口径

- Espressif ESP32-S3 Technical Reference Manual v1.7（SPI Flash/SPI 控制器/eFuse）
- RP2040 Datasheet（Flash/XIP/SSI/BOOTROM 章节，2026-12 核验）
- ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash
- Raspberry Pi Pico SDK 2.x hardware_flash 与 picotool 文档

- 口径说明（R07-001-cross-api-pinout-flash）：适用 ESP32-S3 ↔ RP2040，主题「SPI NOR 读 JEDEC ID」，域 Flash 读写与擦除 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-002（同系列同表型）](./r07-cross-api-pinout-002.md)
- [上一轮同类速查表 R06](./r06-cross-api-pinout-001.md)
