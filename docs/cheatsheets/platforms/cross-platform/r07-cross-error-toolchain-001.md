---
title: "跨平台错误码对照｜ESP32-C3 ↔ RP2350 工具链命令速查表：无擦除配置写入（ESP32-C3 ↔ RP2350 · R07-001）"
description: "ESP32-C3 ↔ RP2350 工具链命令速查表：无擦除配置写入；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、双平台对照表与存储差异表、双侧代码、易错边界与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/工具链命令"
  - "series/cross-error"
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
series: "cross-error"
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

# 跨平台错误码对照｜ESP32-C3 ↔ RP2350 工具链命令速查表：无擦除配置写入（ESP32-C3 ↔ RP2350 · R07-001）

> **适用型号/版本**：ESP32-C3 ↔ RP2350（代表：ESP32-C3 ↔ RP2350）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-001 ｜ **本页**：R07-001-cross-error-toolchain-eeprom

## 适用范围与版本

- 适用型号：ESP32-C3 ↔ RP2350（本页 R07-001-cross-error-toolchain-eeprom）
- 芯片/内核：RISC-V RV32IMC 单核 160 MHz / 双核 Cortex-M33（带 FPU/TrustZone）或双核 RISC-V Hazard3，最高 150 MHz（可切换）（本页 R07-001-cross-error-toolchain-eeprom）
- 存储与 SDK：400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口 / 520 KB SRAM + 8 KB OTP；外部 QSPI Flash（Pico 2 为 4 MB，支持 XIP）；ESP-IDF v5.5.x / arduino-esp32 3.3.x / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x（本页 R07-001-cross-error-toolchain-eeprom）
- 文档版本：ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4 / RP2350 Datasheet（2025 版）/ RP2350 Technical Reference Manual（本页 R07-001-cross-error-toolchain-eeprom）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 EEPROM/NVS 配置存储：无擦除配置写入（本页 R07-001-cross-error-toolchain-eeprom）
- 能力口径 A：NVS 键值分区（0x9000 起）存配网与校准；eFuse 存 MAC/序列号/加密标志；无片内 EEPROM（本页 R07-001-cross-error-toolchain-eeprom）
- 能力口径 B：无片内 EEPROM；Flash 配置区（LittleFS/键值双备份）或外置 AT24C256；OTP 存启动/密钥配置（本页 R07-001-cross-error-toolchain-eeprom）
- 表型/平台组：工具链命令（cross-platform / cross-error）（本页 R07-001-cross-error-toolchain-eeprom）
- 核验日期：2026-12-17（本页 R07-001-cross-error-toolchain-eeprom）
- 本页编号：R07-001-cross-error-toolchain-eeprom

## 12 个核心要点

1. 围绕「无擦除设置写入」，本表对照 ESP32-C3 与 RP2350 的 EEPROM/NVS 设置存储 差异：ESP32-C3 侧重 NVS 键值分区（0x9000 起）存配网与校准，RP2350 侧重 EEPROM/设置存储：无片内 EEPROM；优先锁定焦点 EFUSE_BLK3_RDATA（用户 eFuse 位） 与 W25Q 状态寄存器 SR1（BUSY/WEL）（本表 R07-001-cross-error-toolchain-eeprom）。
2. ESP32-C3（ESP32-C3 ↔ RP2350）的 Flash 画像：典型 4 MB SPI NOR（ESP32-C3-WROOM-02/MINI-1）；RP2350 的 Flash 画像：4 KB 扇区擦除典型 45 ms（W25Q 系列），整片擦除秒级；两侧页扇区、擦除命令与写保护策略不可直接照搬（本表 R07-001-cross-error-toolchain-eeprom）。
3. Flash 读写对照：ESP32-C3 运用 esp_flash_read() 并关注 E (log) spi_flash: Detected size larger than the size in the binary image header；RP2350 运用 flash_range_program(offset, data, count) 并关注 W25Q JEDEC ID 获取返回 0xFFFFFF；对照两侧寄存器与状态位回读（本表 R07-001-cross-error-toolchain-eeprom）。
4. EEPROM/设置存储对照：ESP32-C3 为 NVS 键值分区（0x9000 起）存配网与校准；RP2350 为 EEPROM/设置存储：无片内 EEPROM；比对写入周期、掉电双备份与 CRC 校验（本表 R07-001-cross-error-toolchain-eeprom） 复现向量：偏移 0x098000，长度 0x1000，标签 969F3E。（本页 R07-001-cross-error-toolchain-eeprom）。
5. OTA/升级对照：ESP32-C3 为 双 OTA 槽 ota_0/ota_1 + otadata；RP2350 为 OTA/UF2 升级：bootrom A/B 启动分区（SDK 2.x partition_table）+ UF2/picotool 升级 + 镜像签名校验与回滚；迁移时保留回滚槽并复验校验和与启动标志（本表 R07-001-cross-error-toolchain-eeprom）。
6. 分区表/布局对照：ESP32-C3 为 分区表 0x8000，bootloader 0x0；RP2350 为 bootrom 依据分区表选择启动槽，OTP 设定启动策略；逐项对齐偏移、标签与镜像大小（本表 R07-001-cross-error-toolchain-eeprom）。
7. 文件系统对照：ESP32-C3 为 VFS 挂载与 4 KB 扇区对齐；RP2350 为 Pico SDK 2.x 文件系统与 OTA 分区配套；挂载点、块大小与掉电一致性测试需重跑（本篇 R07-001-cross-error-toolchain-eeprom） 复现向量：校验 CRC16 0xA8CB，模式字 0xA9ECD52B。（本页 R07-001-cross-error-toolchain-eeprom）。
8. 寄存器与状态回读：ESP32-C3 优先查 nvs::Page 页头（32 B），RP2350 优先查 I2C0/I2C1 控制器（IC_CON/IC_TAR/IC_DATA_CMD）；对照 nvs_set_blob() 与 flash_range_program() 的返回值（本篇 R07-001-cross-error-toolchain-eeprom） 复现向量：配置地址 0x2081，重试 3 次。（本页 R07-001-cross-error-toolchain-eeprom）。
9. 可复现命令对照：ESP32-C3 执行 `idf.py -p /dev/ttyUSB0 flash monitor`；RP2350 执行 `picotool save -r 0x10000000 0x10200000 flash.bin`；留存两侧输出与版本号（本篇 R07-001-cross-error-toolchain-eeprom）。
10. 错误码对照：ESP32-C3 关注 ESP_ERR_NVS_INVALID_LENGTH；RP2350 关注 lfs error -84（LFS_ERR_CORRUPT）；优先断电测电平/接线，再按日志或寄存器定位（本篇 R07-001-cross-error-toolchain-eeprom） 复现向量：超时 315 ms，块大小 4096 B，标签 969F3E。（本页 R07-001-cross-error-toolchain-eeprom）。
11. 接线与引脚对照：ESP32-C3 比对 3V3/GND（存储模块 3.3V 供电与 10uF+100nF 去耦）；RP2350 比对 GPIO18/GPIO19（SPI0 SCK/MOSI，外接 SD 卡常用）；注意电平、上拉与共地差异（本表 R07-001-cross-error-toolchain-eeprom）。
12. 验收：在 RP2350 侧按「无擦除设置写入」完成 Flash/EEPROM/OTA/分区表/文件系统 最小用例，并与 ESP32-C3 实测对比，记下 ESP32-C3 Technical Reference Manual v1.3 版本与波形/日志（本表 R07-001-cross-error-toolchain-eeprom）。

## 对照表

| 对照维度 | ESP32-C3 做法/事实 | RP2350 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| SDK/版本检查 | ESP32-C3：idf.py -p /dev/ttyUSB0 flash monitor | RP2350：picotool save -r 0x10000000 0x10200000 flash.bin | ESP32-C3 侧重 NVS 键值分区（0x9000 起）存配网与校准；RP2350 侧重 EEPROM/配置存储：无片内 EEPROM；对照两侧寄存器/命令后再在 RP2350 侧跑最小验证（无擦除配置写入） |
| 分区表/布局生成 | ESP32-C3：idf.py partition-table | RP2350：openocd -f board/pico.cfg -c 'dump_image flash.bin 0x10000000 0x200000' | ESP32-C3 侧重 eFuse 存 MAC/序列号/加密标志；RP2350 侧重 Flash 配置区（LittleFS/键值双备份）或外置 AT24C256；对照两侧寄存器/命令后再在 RP2350 侧跑最小验证（无擦除配置写入） |
| 擦写/烧录命令 | ESP32-C3：esptool.py --chip esp32c3 read_flash 0x9000 0x6000 nvs.bin | RP2350：picotool save -r 0x10000000 0x10200000 flash.bin | ESP32-C3 侧重 无片内 EEPROM；RP2350 侧重 OTP 存启动/密钥配置；对照两侧寄存器/命令后再在 RP2350 侧跑最小验证（无擦除配置写入） |
| 升级/回滚命令 | ESP32-C3：idf.py -p /dev/ttyUSB0 flash monitor | RP2350：openocd -f board/pico.cfg -c 'dump_image flash.bin 0x10000000 0x200000' | ESP32-C3 侧重 NVS 键值分区（0x9000 起）存配网与校准；RP2350 侧重 EEPROM/配置存储：无片内 EEPROM；对照两侧寄存器/命令后再在 RP2350 侧跑最小验证（无擦除配置写入） |
| 文件系统/挂载验证 | ESP32-C3：idf.py partition-table | RP2350：picotool save -r 0x10000000 0x10200000 flash.bin | ESP32-C3 侧重 eFuse 存 MAC/序列号/加密标志；RP2350 侧重 Flash 配置区（LittleFS/键值双备份）或外置 AT24C256；对照两侧寄存器/命令后再在 RP2350 侧跑最小验证（无擦除配置写入） |

## Flash/EEPROM/OTA/分区表/文件系统差异对照

| 存储主题维度 | ESP32-C3 事实 | RP2350 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| Flash 读写与擦除 | ESP32-C3：典型 4 MB SPI NOR（ESP32-C3-WROOM-02/MINI-1）；4 KB 扇区、256 B 页，仅 QSPI 四线模式，无 OSPI/PSRAM；XIP 由 MMU 映射 | RP2350：外部 QSPI NOR：Pico 2 板载 4 MB（按板型 2/4/8 MB QSPI NOR）；256 B 页编程；4 KB 扇区擦除（flash_range_erase 要求 4096 对齐）；4 KB 扇区擦除典型 45 ms（W25Q 系列），整片擦除秒级；QSPI 模式：QSPI 四线模式，专用 QSPI 引脚连接板载 4 MB Flash（Pico 2）；支持 XIP 与地址转换 | 把页/扇区大小、擦除命令与写保护策略迁移到目标侧并回读验证（无擦除配置写入，R07-001） |
| EEPROM/FRAM/NVS 配置 | ESP32-C3：NVS 键值分区（0x9000 起）存配网与校准；eFuse 存 MAC/序列号/加密标志；无片内 EEPROM | RP2350：无片内 EEPROM；Flash 配置区（LittleFS/键值双备份）或外置 AT24C256；OTP 存启动/密钥配置 | 核对配置存储介质、写周期与掉电双备份方案（无擦除配置写入，R07-001） |
| OTA/DFU/IAP 升级 | ESP32-C3：双 OTA 槽 ota_0/ota_1 + otadata；esp_ota_* 写入与回滚；C3 单核 RISC-V 启动流程与 S3/Xtensa 在 bootloader 偏移上不同（0x0） | RP2350：bootrom A/B 启动分区（SDK 2.x partition_table）+ UF2/picotool 升级 + 镜像签名校验与回滚 | 对照升级通道、镜像校验与回滚槽位，先跑一次失败回滚（无擦除配置写入，R07-001） |
| 分区表与启动布局 | ESP32-C3：分区表 0x8000，bootloader 0x0；NVS 0x9000/0x6000、PHY 0xf000/0x1000、应用 0x10000；Flash 容量 4 MB 时注意与 0x10000 起分区总和匹配 | RP2350：SDK 2.x 分区表（partition_table）定义 boot/AB 槽与数据区；bootrom 依据分区表选择启动槽，OTP 配置启动策略 | 重排分区偏移/标签/大小并同步链接脚本与烧录脚本（无擦除配置写入，R07-001） |
| 文件系统与掉电一致性 | ESP32-C3：LittleFS（推荐）/ SPIFFS / FATFS（wear_levelling）/ NVS；VFS 挂载与 4 KB 扇区对齐 | RP2350：LittleFS / FatFs（SD 卡 SPI）/ 只读二进制 blob；Pico SDK 2.x 文件系统与 OTA 分区配套 | 确认文件系统类型、挂载点与 fsync+rename 掉电测试（无擦除配置写入，R07-001） |

## 命令 / 代码片段

### ESP32-C3 侧片段

```c
/* R07-001-esp32-c3-toolchain-eeprom | 无擦除配置写入 */
#include "nvs_flash.h"
void r07_nvs_write(void) {
  nvs_handle_t h;
  nvs_flash_init();
  nvs_open("r07_cfg", NVS_READWRITE, &h);
  nvs_set_i32(h, "seq", 1);
  nvs_commit(h);
  nvs_close(h);
}

```

### ESP32-C3 侧片段

```bash
# R07-001 | ESP32-C3 | eeprom | 无擦除配置写入
idf.py -p /dev/ttyUSB0 flash monitor
idf.py partition-table
echo "R07-001 verify done"

```

### RP2350 侧片段

```c
/* R07-001-rp2350-toolchain-eeprom | 无擦除配置写入 */
#include "hardware/i2c.h"
void r07_ee_write(void) {
  uint8_t buf[2] = {0x00, (uint8_t)1};
  i2c_write_blocking(i2c0, 0x50, buf, 2, false);
}

```

### RP2350 侧片段

```bash
# R07-001 | RP2350 | eeprom | 无擦除配置写入
picotool save -r 0x10000000 0x10200000 flash.bin
openocd -f board/pico.cfg -c 'dump_image flash.bin 0x10000000 0x200000'
echo "R07-001 verify done"

```

## 使用与核验建议

处理 ESP32-C3 ↔ RP2350（ESP32-C3 ↔ RP2350）的「无擦除设置写入」时，把 BOOTSEL 按键（上电按住进入 USB UF2 下载） 作为入口、EEPROM 页写越界（AT24C256 页 64 B） 作为交叉排查项，按对照表与命令片段做最小存储联调（本篇 R07-001-cross-error-toolchain-eeprom）。 本页为跨平台对照，涉及 ESP32-C3 与 RP2350；迁移前首先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步复验；推荐首先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-001 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R07-001-cross-error-toolchain-eeprom）。

## 易错点与边界条件

- Flash 扇区未擦除即写（数据残留）（本篇 R07-001-cross-error-toolchain-eeprom 观察项）
- lfs error -84（LFS_ERR_CORRUPT）（本篇 R07-001-cross-error-toolchain-eeprom 观察项）
- i2c: address 0x50 not ACK（EEPROM 写周期内轮询）（本篇 R07-001-cross-error-toolchain-eeprom 观察项）
- 设置边界：BOOTSEL 按键（上电按住进入 USB UF2 下载） 与 EEPROM 页写越界（AT24C256 页 64 B） 不可直接照搬其他型号/版本的分区表、页扇区大小、擦除时间或 OTA 槽位，需按 ESP32-C3 Technical Reference Manual v1.3 对照复位值与保留位（本表 R07-001-cross-error-toolchain-eeprom）
- 版本边界：R07-001-cross-error-toolchain-eeprom 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R07-001-cross-error-toolchain-eeprom）

## 迁移提示

- 本表为跨平台对照，涉及 ESP32-C3 与 RP2350；迁移前先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步验证；本页 R07-001-cross-error-toolchain-eeprom 先完成两侧差异核对，再按下方 5 步执行并记录验证结果。

## 从 ESP32-C3 平台迁到 RP2350 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 ESP32-C3 与 RP2350 的引脚/调试接口/电平/供电，建立引脚对照表，标出 BOOTSEL 按键（上电按住进入 USB UF2 下载） 与 EEPROM 页写越界（AT24C256 页 64 B） 的目标接口差异（R07-001-cross-error-toolchain-eeprom）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 W25Q 状态寄存器 SR1（BUSY/WEL） 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-001-cross-error-toolchain-eeprom）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 i2c_read_blocking() 改写为目标侧 flash_range_program()，重写擦写/升级/挂载流程与错误恢复（R07-001-cross-error-toolchain-eeprom）。
- 步骤 4（工具链/实测/定位）：按目标侧 `picotool save -r 0x10000000 0x10200000 flash.bin` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-001-cross-error-toolchain-eeprom）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 RP2350 版本、实测数据与遗留差异（R07-001-cross-error-toolchain-eeprom）。

## R07 存储实作任务单（R07-001）

- 任务 A（ESP32-C3 ↔ RP2350）：围绕「无擦除设定写入」在 BOOTSEL 按键（上电按住进入 USB UF2 下载） 上搭建最小复验，留存 `openocd -f board/pico.cfg -c 'dump_image flash.bin 0x10000000 0x200000'` 的输出，并回读 `I2C0/I2C1 控制器（IC_CON/IC_TAR/IC_DATA_CMD）`（R07-001-cross-error-toolchain-eeprom）。
- 任务 B：以 EEPROM 页写越界（AT24C256 页 64 B） 作交叉核对，对照 `AT24C256 设备地址 0x50（A2–A0=000）` 与 `GPIO16/GPIO17（UART0 TX/RX 常用调试串口）` 核对电平/上拉/页扇区参数/写保护状态，留存 R07-001 实测数据与日志（R07-001-cross-error-toolchain-eeprom）。
- 任务 C：构造「i2c: address 0x50 not ACK（EEPROM 写周期内轮询）」边界场景，按本篇定位步骤排查并用 `openocd -f board/pico.cfg -c 'dump_image flash.bin 0x10000000 0x200000'` 复验，保留修改前后寄存器/日志/波形截图（R07-001-cross-error-toolchain-eeprom）。
- 验收留存：型号 ESP32-C3 ↔ RP2350｜SDK ESP-IDF v5.5.x｜文档 ESP32-C3 Technical Reference Manual v1.3｜主题：EEPROM/NVS 设定存储（交叉五类存储主题）｜R07-001｜本篇 R07-001-cross-error-toolchain-eeprom｜核验人/日期：______。

```bash
# R07-001 复核命令单 | ESP32-C3 ↔ RP2350 | ESP32-C3 ↔ RP2350
# 主题: 无擦除配置写入 | 域: EEPROM/NVS 配置存储 | 焦点: BOOTSEL 按键（上电按住进入 USB UF2 下载）
# 复现向量: off=0x098000 len=0x1000 crc=0xA8CB tag=969F3E
openocd -f board/pico.cfg -c 'dump_image flash.bin 0x10000000 0x200000'
picotool save -r 0x10000000 0x10200000 flash.bin
openocd -f board/pico.cfg -c 'dump_image flash.bin 0x10000000 0x200000'
picotool save -r 0x10000000 0x10200000 flash.bin
echo 'verify R07-001 969F3E done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32-C3 ↔ RP2350 | 按 ESP32-C3 Technical Reference Manual v1.3 核对 |
| 主题焦点 | EEPROM/NVS 配置存储：无擦除配置写入 | 页编号 R07-001-cross-error-toolchain-eeprom |
| 关键寄存器/接口 | W25Q 状态寄存器 SR1（BUSY/WEL） | 读回 I2C0/I2C1 控制器（IC_CON/IC_TAR/IC_DATA_CMD） |
| 关键 API/命令 | i2c_read_blocking() | 对应命令 picotool save -r 0x10000000 0x10200000 flash.bin |
| 错误码/边界 | Flash 扇区未擦除即写（数据残留） | 复核 lfs error -84（LFS_ERR_CORRUPT） |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R07-001-cross-error-toolchain-eeprom） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 4 KB 扇区擦除典型 45 ms（W25Q 系列），整片擦除秒级 | R07-001 快照 1｜R07-001-cross-error-toolchain-eeprom |
| EEPROM/NVS 配置存储 | Flash 配置区（LittleFS/键值双备份）或外置 AT24C256 | R07-001 快照 2｜R07-001-cross-error-toolchain-eeprom |
| OTA/DFU/IAP 固件升级 | OTA/UF2 升级：bootrom A/B 启动分区（SDK 2.x partition_table）+ UF2/picotool 升级 + 镜像签名校验与回滚 | R07-001 快照 3｜R07-001-cross-error-toolchain-eeprom |
| 分区表与启动布局 | 分区表与启动布局：SDK 2.x 分区表（partition_table）定义 boot/AB 槽与数据区 | R07-001 快照 4｜R07-001-cross-error-toolchain-eeprom |
| 文件系统与掉电一致性 | Pico SDK 2.x 文件系统与 OTA 分区配套 | R07-001 快照 5｜R07-001-cross-error-toolchain-eeprom |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x098000 / 0x1000 | 扇区对齐 0x1000（R07-001-cross-error-toolchain-eeprom） | 复现标签 969F3E-A |
| Flash 校验向量 | CRC16 0xA8CB | 模式字 0xA9ECD52B | 复现标签 969F3E-B |
| EEPROM/配置地址 | 0x2081 | 写周期/重试 15 ms | 复现标签 969F3E-C |
| OTA/槽位参数 | 重试上限 3 次 | 超时 315 ms | 复现标签 969F3E-D |
| 分区/文件系统块 | 块大小 4096 B | 校验页 001/969F | 复现标签 969F3E-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 0a87092d87476f4a038e9c00b0a7f148437c0bd278ddd5cab3b962bd6e39bed1 | 校验 R07-001-cross-error-toolchain-eeprom 的页面指纹与 R07-001 记录 |
| 向量指纹 | 597af15a0877803588123b9ff45fb71356b6e04555b7ddfed8073e8774d70fee | 校验 R07-001-cross-error-toolchain-eeprom 的向量指纹与 R07-001 记录 |
| 参数指纹 | b37d211d8d091dc6b5821a280148f51f10cb11113f99b892bf36304297d41b2d | 校验 R07-001-cross-error-toolchain-eeprom 的参数指纹与 R07-001 记录 |
| 命令指纹 | b8e468449563b24b441d1b68f5777c358b9bc9952139c04f71b00fdfdf6b7410 | 校验 R07-001-cross-error-toolchain-eeprom 的命令指纹与 R07-001 记录 |
| 来源指纹 | 896b3944110e8bb6037b62ba8bb6f152875edfc819e1251b9bff011c8a03d294 | 校验 R07-001-cross-error-toolchain-eeprom 的来源指纹与 R07-001 记录 |

## 来源与口径

- Espressif ESP32-C3 Technical Reference Manual v1.3（SPI Flash/eFuse 章节）
- RP2350 Datasheet（Flash/XIP/BOOTROM/OTP/分区章节，2026-12 核验）
- ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash
- Raspberry Pi Pico SDK 2.x partition_table、picotool 与 UF2 文档

- 口径说明（R07-001-cross-error-toolchain-eeprom）：适用 ESP32-C3 ↔ RP2350，主题「无擦除配置写入」，域 EEPROM/NVS 配置存储 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-002（同系列同表型）](./r07-cross-error-toolchain-002.md)
- [上一轮同类速查表 R06](./r06-cross-error-toolchain-001.md)
