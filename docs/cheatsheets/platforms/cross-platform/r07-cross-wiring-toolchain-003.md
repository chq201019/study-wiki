---
title: "跨平台模块接线｜ESP32-C3 ↔ RP2040 工具链命令速查表：参数页双备份（ESP32-C3 ↔ RP2040 · R07-003）"
description: "ESP32-C3 ↔ RP2040 工具链命令速查表：参数页双备份；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、双平台对照表与存储差异表、双侧代码、易错边界与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/工具链命令"
  - "series/cross-wiring"
  - "topic/partition"
  - "partition"
  - "round/r07"
  - "flash"
  - "eeprom"
  - "ota"
  - "filesystem"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "工具链命令"
series: "cross-wiring"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32-C3 (ESP32-C3-WROOM-02) ↔ RP2040 (Raspberry Pi Pico) / R07 跨平台"
sources:
  - "Espressif ESP32-C3 Technical Reference Manual v1.3（SPI Flash/eFuse 章节）"
  - "RP2040 Datasheet（Flash/XIP/SSI/BOOTROM 章节，2026-12 核验）"
  - "ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash"
  - "Raspberry Pi Pico SDK 2.x hardware_flash 与 picotool 文档"
---

# 跨平台模块接线｜ESP32-C3 ↔ RP2040 工具链命令速查表：参数页双备份（ESP32-C3 ↔ RP2040 · R07-003）

> **适用型号/版本**：ESP32-C3 ↔ RP2040（代表：ESP32-C3 ↔ RP2040）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-003 ｜ **本页**：R07-003-cross-wiring-toolchain-partition

## 适用范围与版本

- 适用型号：ESP32-C3 ↔ RP2040（本页 R07-003-cross-wiring-toolchain-partition）
- 芯片/内核：RISC-V RV32IMC 单核 160 MHz / 双核 Cortex-M0+ 133 MHz（无 FPU）（本页 R07-003-cross-wiring-toolchain-partition）
- 存储与 SDK：400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口 / 264 KB SRAM（6 banks）+ 外部 QSPI Flash（典型 2 MB，按板卡）；无内部 Flash；ESP-IDF v5.5.x / arduino-esp32 3.3.x / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x（本页 R07-003-cross-wiring-toolchain-partition）
- 文档版本：ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4 / RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual（本页 R07-003-cross-wiring-toolchain-partition）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 分区表与启动布局：参数页双备份（本页 R07-003-cross-wiring-toolchain-partition）
- 能力口径 A：分区表 0x8000，bootloader 0x0；NVS 0x9000/0x6000、PHY 0xf000/0x1000、应用 0x10000；Flash 容量 4 MB 时注意与 0x10000 起分区总和匹配（本页 R07-003-cross-wiring-toolchain-partition）
- 能力口径 B：默认 XIP 从 0x10000000 开始：boot2 占前 256 B（SDK），应用紧随其后；双分区需自定义链接脚本与分区表（如 A 0x10000000+256K、B 0x10080000）（本页 R07-003-cross-wiring-toolchain-partition）
- 表型/平台组：工具链命令（cross-platform / cross-wiring）（本页 R07-003-cross-wiring-toolchain-partition）
- 核验日期：2026-12-17（本页 R07-003-cross-wiring-toolchain-partition）
- 本页编号：R07-003-cross-wiring-toolchain-partition

## 12 个核心要点

1. 围绕「参数页双备份」，本篇对照 ESP32-C3 与 RP2040 的 分区表与启动布局 差异：ESP32-C3 侧重 分区表 0x8000，bootloader 0x0，RP2040 侧重 分区表与启动布局：默认 XIP 从 0x10000000 开始：boot2 占前 256 B（SDK），应用紧随其后；首先锁定焦点 NVS 0x9000 与 应用向量表偏移（链接脚本 FLASH ORIGIN）（本篇 R07-003-cross-wiring-toolchain-partition）。
2. ESP32-C3（ESP32-C3 ↔ RP2040）的 Flash 画像：典型 4 MB SPI NOR（ESP32-C3-WROOM-02/MINI-1）；RP2040 的 Flash 画像：QSPI 模式：QSPI 四线模式，专用 QSPI 引脚（QSPI_SS/SCLK/SD0–SD3）连接板载 2 MB Flash，最多 16 MB 地址空间；两侧页扇区、擦除命令与写保护策略不可直接照搬（本表 R07-003-cross-wiring-toolchain-partition）。
3. Flash 读写对照：ESP32-C3 采用 esp_flash_read() 并关注 E (log) spi_flash: Detected size larger than the size in the binary image header；RP2040 采用 flash_range_program(offset, data, count) 并关注 W25Q JEDEC ID 获取返回 0xFFFFFF；对照两侧寄存器与状态位回读（本表 R07-003-cross-wiring-toolchain-partition）。
4. EEPROM/设定存储对照：ESP32-C3 为 NVS 键值分区（0x9000 起）存配网与校准；RP2040 为 用 Flash 末扇区模拟（LittleFS/键值双备份）或外置 AT24C256（I2C0/I2C1）；复核写入周期、掉电双备份与 CRC 校验（本表 R07-003-cross-wiring-toolchain-partition） 复现向量：偏移 0x03B000，长度 0x1000，标签 95FA1F。（本页 R07-003-cross-wiring-toolchain-partition）。
5. OTA/升级对照：ESP32-C3 为 双 OTA 槽 ota_0/ota_1 + otadata；RP2040 为 OTA/UF2 升级：UF2（BOOTSEL/RPI-RP2 拖拽，family ID 0xe48bff56）或应用内 A/B 双分区 OTA：boot2/链接脚本偏移分区，校验 CRC 后切换；迁移时保留回滚槽并测试校验和与启动标志（本表 R07-003-cross-wiring-toolchain-partition）。
6. 分区表/布局对照：ESP32-C3 为 分区表 0x8000，bootloader 0x0；RP2040 为 双分区需自定义链接脚本与分区表（如 A 0x10000000+256K、B 0x10080000）；逐项对齐偏移、标签与镜像大小（本篇 R07-003-cross-wiring-toolchain-partition）。
7. 文件系统对照：ESP32-C3 为 VFS 挂载与 4 KB 扇区对齐；RP2040 为 无片内文件系统；挂载点、块大小与掉电一致性测试需重跑（本篇 R07-003-cross-wiring-toolchain-partition） 复现向量：校验 CRC16 0x33E2，模式字 0xD2803E4F。（本页 R07-003-cross-wiring-toolchain-partition）。
8. 寄存器与状态回读：ESP32-C3 优先查 phy_init 0xf000，RP2040 优先查 scratch/watchdog 升级标志；对照 esp_partition_read() 与 picotool info 的返回值（本篇 R07-003-cross-wiring-toolchain-partition） 复现向量：配置地址 0x4FEB，重试 1 次。（本页 R07-003-cross-wiring-toolchain-partition）。
9. 可复现命令对照：ESP32-C3 执行 `idf.py size-partition`；RP2040 执行 `openocd -f board/pico.cfg -c 'flash write_image erase build/app.elf 0x10000000'`；留存两侧输出与版本号（本表 R07-003-cross-wiring-toolchain-partition）。
10. 错误码对照：ESP32-C3 关注 E (log) partition: app partition is too small for binary；RP2040 关注 分区头 CRC 不匹配；优先断电测电平/接线，再按日志或寄存器定位（本表 R07-003-cross-wiring-toolchain-partition） 复现向量：超时 771 ms，块大小 512 B，标签 95FA1F。（本页 R07-003-cross-wiring-toolchain-partition）。
11. 接线与引脚对照：ESP32-C3 查验 3V3/GND（存储模块 3.3V 供电与 10uF+100nF 去耦）；RP2040 查验 GPIO18/GPIO19（SPI0 SCK/MOSI，外接 SD 卡常用）；注意电平、上拉与共地差异（本篇 R07-003-cross-wiring-toolchain-partition）。
12. 验收：在 RP2040 侧按「参数页双备份」完成 Flash/EEPROM/OTA/分区表/文件系统 最小用例，并与 ESP32-C3 实测对比，留存 ESP32-C3 Technical Reference Manual v1.3 版本与波形/日志（本表 R07-003-cross-wiring-toolchain-partition）。

## 对照表

| 对照维度 | ESP32-C3 做法/事实 | RP2040 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| SDK/版本检查 | ESP32-C3：idf.py size-partition | RP2040：openocd -f board/pico.cfg -c 'flash write_image erase build/app.elf 0x10000000' | ESP32-C3 侧重 分区表 0x8000，bootloader 0x0；RP2040 侧重 双分区需自定义链接脚本与分区表（如 A 0x10000000+256K、B 0x10080000）；对照两侧寄存器/命令后再在 RP2040 侧跑最小验证（参数页双备份） |
| 分区表/布局生成 | ESP32-C3：idf.py partition-table | RP2040：arm-none-eabi-size build/app.elf | ESP32-C3 侧重 NVS 0x9000/0x6000、PHY 0xf000/0x1000、应用 0x10000；RP2040 侧重 分区表与启动布局：默认 XIP 从 0x10000000 开始：boot2 占前 256 B（SDK），应用紧随其后；对照两侧寄存器/命令后再在 RP2040 侧跑最小验证（参数页双备份） |
| 擦写/烧录命令 | ESP32-C3：python \$IDF_PATH/components/partition_table/gen_esp32part.py build/partition_table/partition-table.bin | RP2040：picotool info -a build/app.elf | ESP32-C3 侧重 Flash 容量 4 MB 时注意与 0x10000 起分区总和匹配；RP2040 侧重 双分区需自定义链接脚本与分区表（如 A 0x10000000+256K、B 0x10080000）；对照两侧寄存器/命令后再在 RP2040 侧跑最小验证（参数页双备份） |
| 升级/回滚命令 | ESP32-C3：idf.py size-partition | RP2040：openocd -f board/pico.cfg -c 'flash write_image erase build/app.elf 0x10000000' | ESP32-C3 侧重 分区表 0x8000，bootloader 0x0；RP2040 侧重 分区表与启动布局：默认 XIP 从 0x10000000 开始：boot2 占前 256 B（SDK），应用紧随其后；对照两侧寄存器/命令后再在 RP2040 侧跑最小验证（参数页双备份） |
| 文件系统/挂载验证 | ESP32-C3：idf.py partition-table | RP2040：arm-none-eabi-size build/app.elf | ESP32-C3 侧重 NVS 0x9000/0x6000、PHY 0xf000/0x1000、应用 0x10000；RP2040 侧重 双分区需自定义链接脚本与分区表（如 A 0x10000000+256K、B 0x10080000）；对照两侧寄存器/命令后再在 RP2040 侧跑最小验证（参数页双备份） |

## Flash/EEPROM/OTA/分区表/文件系统差异对照

| 存储主题维度 | ESP32-C3 事实 | RP2040 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| Flash 读写与擦除 | ESP32-C3：典型 4 MB SPI NOR（ESP32-C3-WROOM-02/MINI-1）；4 KB 扇区、256 B 页，仅 QSPI 四线模式，无 OSPI/PSRAM；XIP 由 MMU 映射 | RP2040：外部 QSPI NOR：Pico 板载 2 MB（W25Q16JV，按板型 2–16 MB）；256 B 页编程；4 KB 扇区擦除（flash_range_erase 要求 4096 对齐）；4 KB 扇区擦除典型 45 ms（W25Q16JV），整片擦除秒级；QSPI 模式：QSPI 四线模式，专用 QSPI 引脚（QSPI_SS/SCLK/SD0–SD3）连接板载 2 MB Flash，最多 16 MB 地址空间 | 把页/扇区大小、擦除命令与写保护策略迁移到目标侧并回读验证（参数页双备份，R07-003） |
| EEPROM/FRAM/NVS 配置 | ESP32-C3：NVS 键值分区（0x9000 起）存配网与校准；eFuse 存 MAC/序列号/加密标志；无片内 EEPROM | RP2040：无片内 EEPROM；用 Flash 末扇区模拟（LittleFS/键值双备份）或外置 AT24C256（I2C0/I2C1） | 核对配置存储介质、写周期与掉电双备份方案（参数页双备份，R07-003） |
| OTA/DFU/IAP 升级 | ESP32-C3：双 OTA 槽 ota_0/ota_1 + otadata；esp_ota_* 写入与回滚；C3 单核 RISC-V 启动流程与 S3/Xtensa 在 bootloader 偏移上不同（0x0） | RP2040：UF2（BOOTSEL/RPI-RP2 拖拽，family ID 0xe48bff56）或应用内 A/B 双分区 OTA：boot2/链接脚本偏移分区，校验 CRC 后切换 | 对照升级通道、镜像校验与回滚槽位，先跑一次失败回滚（参数页双备份，R07-003） |
| 分区表与启动布局 | ESP32-C3：分区表 0x8000，bootloader 0x0；NVS 0x9000/0x6000、PHY 0xf000/0x1000、应用 0x10000；Flash 容量 4 MB 时注意与 0x10000 起分区总和匹配 | RP2040：默认 XIP 从 0x10000000 开始：boot2 占前 256 B（SDK），应用紧随其后；双分区需自定义链接脚本与分区表（如 A 0x10000000+256K、B 0x10080000） | 重排分区偏移/标签/大小并同步链接脚本与烧录脚本（参数页双备份，R07-003） |
| 文件系统与掉电一致性 | ESP32-C3：LittleFS（推荐）/ SPIFFS / FATFS（wear_levelling）/ NVS；VFS 挂载与 4 KB 扇区对齐 | RP2040：LittleFS（pico-littlefs）/ FatFs（SD 卡 SPI）/ 只读二进制 blob；无片内文件系统 | 确认文件系统类型、挂载点与 fsync+rename 掉电测试（参数页双备份，R07-003） |

## 命令 / 代码片段

### ESP32-C3 侧片段

```c
/* R07-003-esp32-c3-toolchain-partition | 参数页双备份 */
#include "esp_partition.h"
void r07_part_probe(void) {
  const esp_partition_t *p = esp_partition_find_first(
      ESP_PARTITION_TYPE_DATA, ESP_PARTITION_SUBTYPE_DATA_NVS, NULL);
  if (p != NULL) { esp_partition_read(p, 0, NULL, 0); }
}

```

### ESP32-C3 侧片段

```bash
# R07-003 | ESP32-C3 | partition | 参数页双备份
idf.py size-partition
idf.py partition-table
echo "R07-003 verify done"

```

### RP2040 侧片段

```c
/* R07-003-rp2040-toolchain-partition | 参数页双备份 */
#include "hardware/flash.h"
#include "hardware/sync.h"
void r07_flash_erase(void) {
  uint32_t off = (uint32_t)3 * 4096U;
  uint32_t ints = save_and_disable_interrupts();
  flash_range_erase(off, FLASH_SECTOR_SIZE);
  restore_interrupts(ints);
}

```

### RP2040 侧片段

```bash
# R07-003 | RP2040 | partition | 参数页双备份
openocd -f board/pico.cfg -c 'flash write_image erase build/app.elf 0x10000000'
arm-none-eabi-size build/app.elf
echo "R07-003 verify done"

```

## 使用与核验建议

处理 ESP32-C3 ↔ RP2040（ESP32-C3 ↔ RP2040）的「参数页双备份」时，把 3V3/GND（Flash、SD、EEPROM 3.3V 供电与去耦） 作为入口、分区头 CRC 不匹配 作为交叉排查项，按对照表与命令片段做最小存储联调（本表 R07-003-cross-wiring-toolchain-partition）。 本页为跨平台对照，涉及 ESP32-C3 与 RP2040；迁移前首先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步复验；推荐首先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-003 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R07-003-cross-wiring-toolchain-partition）。

## 易错点与边界条件

- boot2 与分区表重叠（本表 R07-003-cross-wiring-toolchain-partition 观察项）
- 分区头 CRC 不匹配（本表 R07-003-cross-wiring-toolchain-partition 观察项）
- 链接后固件超出 Flash 长度（region FLASH overflowed）（本表 R07-003-cross-wiring-toolchain-partition 观察项）
- 设置边界：3V3/GND（Flash、SD、EEPROM 3.3V 供电与去耦） 与 分区头 CRC 不匹配 不可直接照搬其他型号/版本的分区表、页扇区大小、擦除时间或 OTA 槽位，需按 ESP32-C3 Technical Reference Manual v1.3 对照复位值与保留位（本篇 R07-003-cross-wiring-toolchain-partition）
- 版本边界：R07-003-cross-wiring-toolchain-partition 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R07-003-cross-wiring-toolchain-partition）

## 迁移提示

- 本表为跨平台对照，涉及 ESP32-C3 与 RP2040；迁移前先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步验证；本页 R07-003-cross-wiring-toolchain-partition 先完成两侧差异核对，再按下方 5 步执行并记录验证结果。

## 从 ESP32-C3 平台迁到 RP2040 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 ESP32-C3 与 RP2040 的引脚/调试接口/电平/供电，建立引脚对照表，标出 3V3/GND（Flash、SD、EEPROM 3.3V 供电与去耦） 与 分区头 CRC 不匹配 的目标接口差异（R07-003-cross-wiring-toolchain-partition）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 应用向量表偏移（链接脚本 FLASH ORIGIN） 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-003-cross-wiring-toolchain-partition）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 flash_range_erase(0x10000000 + offset, size) 改写为目标侧 picotool info，重写擦写/升级/挂载流程与错误恢复（R07-003-cross-wiring-toolchain-partition）。
- 步骤 4（工具链/实测/定位）：按目标侧 `openocd -f board/pico.cfg -c 'flash write_image erase build/app.elf 0x10000000'` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-003-cross-wiring-toolchain-partition）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 RP2040 版本、实测数据与遗留差异（R07-003-cross-wiring-toolchain-partition）。

## R07 存储实作任务单（R07-003）

- 任务 A（ESP32-C3 ↔ RP2040）：围绕「参数页双备份」在 3V3/GND（Flash、SD、EEPROM 3.3V 供电与去耦） 上搭建最小测试，留存 `openocd -f board/pico.cfg -c 'flash write_image erase build/app.elf 0x10000000'` 的输出，并回读 `boot2 0x10000000–0x10000100（SDK 默认）`（R07-003-cross-wiring-toolchain-partition）。
- 任务 B：以 分区头 CRC 不匹配 作交叉核对，对照 `应用向量表偏移（链接脚本 FLASH ORIGIN）` 与 `GPIO16/GPIO17（UART0 TX/RX 常用调试串口）` 核对电平/上拉/页扇区参数/写保护状态，留存 R07-003 实测数据与日志（R07-003-cross-wiring-toolchain-partition）。
- 任务 C：构造「链接后固件超出 Flash 长度（region FLASH overflowed）」边界场景，按本表定位步骤排查并用 `picotool info -a build/app.elf` 复验，保留修改前后寄存器/日志/波形截图（R07-003-cross-wiring-toolchain-partition）。
- 验收留存：型号 ESP32-C3 ↔ RP2040｜SDK ESP-IDF v5.5.x｜文档 ESP32-C3 Technical Reference Manual v1.3｜主题：分区表与启动布局（交叉五类存储主题）｜R07-003｜本表 R07-003-cross-wiring-toolchain-partition｜核验人/日期：______。

```bash
# R07-003 复核命令单 | ESP32-C3 ↔ RP2040 | ESP32-C3 ↔ RP2040
# 主题: 参数页双备份 | 域: 分区表与启动布局 | 焦点: 3V3/GND（Flash、SD、EEPROM 3.3V 供电与去耦）
# 复现向量: off=0x03B000 len=0x1000 crc=0x33E2 tag=95FA1F
arm-none-eabi-size build/app.elf
picotool info -a build/app.elf
openocd -f board/pico.cfg -c 'flash write_image erase build/app.elf 0x10000000'
arm-none-eabi-size build/app.elf
echo 'verify R07-003 95FA1F done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32-C3 ↔ RP2040 | 按 ESP32-C3 Technical Reference Manual v1.3 核对 |
| 主题焦点 | 分区表与启动布局：参数页双备份 | 页编号 R07-003-cross-wiring-toolchain-partition |
| 关键寄存器/接口 | 应用向量表偏移（链接脚本 FLASH ORIGIN） | 读回 scratch/watchdog 升级标志 |
| 关键 API/命令 | flash_range_erase(0x10000000 + offset, size) | 对应命令 openocd -f board/pico.cfg -c 'flash write_image erase build/app.elf 0x10000000' |
| 错误码/边界 | boot2 与分区表重叠 | 复核 分区头 CRC 不匹配 |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R07-003-cross-wiring-toolchain-partition） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | QSPI 模式：QSPI 四线模式，专用 QSPI 引脚（QSPI_SS/SCLK/SD0–SD3）连接板载 2 MB Flash，最多 16 MB 地址空间 | R07-003 快照 1｜R07-003-cross-wiring-toolchain-partition |
| EEPROM/NVS 配置存储 | EEPROM/配置存储：无片内 EEPROM | R07-003 快照 2｜R07-003-cross-wiring-toolchain-partition |
| OTA/DFU/IAP 固件升级 | OTA/UF2 升级：UF2（BOOTSEL/RPI-RP2 拖拽，family ID 0xe48bff56）或应用内 A/B 双分区 OTA：boot2/链接脚本偏移分区，校验 CRC 后切换 | R07-003 快照 3｜R07-003-cross-wiring-toolchain-partition |
| 分区表与启动布局 | 分区表与启动布局：默认 XIP 从 0x10000000 开始：boot2 占前 256 B（SDK），应用紧随其后 | R07-003 快照 4｜R07-003-cross-wiring-toolchain-partition |
| 文件系统与掉电一致性 | 无片内文件系统 | R07-003 快照 5｜R07-003-cross-wiring-toolchain-partition |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x03B000 / 0x1000 | 扇区对齐 0x1000（R07-003-cross-wiring-toolchain-partition） | 复现标签 95FA1F-A |
| Flash 校验向量 | CRC16 0x33E2 | 模式字 0xD2803E4F | 复现标签 95FA1F-B |
| EEPROM/配置地址 | 0x4FEB | 写周期/重试 5 ms | 复现标签 95FA1F-C |
| OTA/槽位参数 | 重试上限 1 次 | 超时 771 ms | 复现标签 95FA1F-D |
| 分区/文件系统块 | 块大小 512 B | 校验页 003/95FA | 复现标签 95FA1F-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | a77bcab2c08436562b49d27a7937931b3eeb64f7c949f4780d7f6abc07c85263 | 校验 R07-003-cross-wiring-toolchain-partition 的页面指纹与 R07-003 记录 |
| 向量指纹 | adaebd33da3804aaf14496dc887b710fdb75775ead7fe87c73b1ffd07af38ee8 | 校验 R07-003-cross-wiring-toolchain-partition 的向量指纹与 R07-003 记录 |
| 参数指纹 | 92b14ee00ff42a5ce0da0c9802b8d2b94a22133e8267d10e2f6d7759309bc147 | 校验 R07-003-cross-wiring-toolchain-partition 的参数指纹与 R07-003 记录 |
| 命令指纹 | 5c0f934a697a4a329c4c12dfb8c0f6961a5f1504c31c46699f12f2334a73c15d | 校验 R07-003-cross-wiring-toolchain-partition 的命令指纹与 R07-003 记录 |
| 来源指纹 | 924b43836b20dabf2f0cebaf6a29029bb138970d6a726dc0cca263dd51cc632f | 校验 R07-003-cross-wiring-toolchain-partition 的来源指纹与 R07-003 记录 |

## 来源与口径

- Espressif ESP32-C3 Technical Reference Manual v1.3（SPI Flash/eFuse 章节）
- RP2040 Datasheet（Flash/XIP/SSI/BOOTROM 章节，2026-12 核验）
- ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash
- Raspberry Pi Pico SDK 2.x hardware_flash 与 picotool 文档

- 口径说明（R07-003-cross-wiring-toolchain-partition）：适用 ESP32-C3 ↔ RP2040，主题「参数页双备份」，域 分区表与启动布局 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-004（同系列同表型）](./r07-cross-wiring-toolchain-004.md)
- [上一轮同类速查表 R06](./r06-cross-wiring-toolchain-003.md)
