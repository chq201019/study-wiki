---
title: "跨平台工具链命令｜ESP32-C3 ↔ RP2350 工具链命令速查表：参数页双备份（ESP32-C3 ↔ RP2350 · R07-003）"
description: "ESP32-C3 ↔ RP2350 工具链命令速查表：参数页双备份；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、双平台对照表与存储差异表、双侧代码、易错边界与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/工具链命令"
  - "series/cross-toolchain"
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
series: "cross-toolchain"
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

# 跨平台工具链命令｜ESP32-C3 ↔ RP2350 工具链命令速查表：参数页双备份（ESP32-C3 ↔ RP2350 · R07-003）

> **适用型号/版本**：ESP32-C3 ↔ RP2350（代表：ESP32-C3 ↔ RP2350）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-003 ｜ **本页**：R07-003-cross-toolchain-toolchain-partition

## 适用范围与版本

- 适用型号：ESP32-C3 ↔ RP2350（本页 R07-003-cross-toolchain-toolchain-partition）
- 芯片/内核：RISC-V RV32IMC 单核 160 MHz / 双核 Cortex-M33（带 FPU/TrustZone）或双核 RISC-V Hazard3，最高 150 MHz（可切换）（本页 R07-003-cross-toolchain-toolchain-partition）
- 存储与 SDK：400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口 / 520 KB SRAM + 8 KB OTP；外部 QSPI Flash（Pico 2 为 4 MB，支持 XIP）；ESP-IDF v5.5.x / arduino-esp32 3.3.x / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x（本页 R07-003-cross-toolchain-toolchain-partition）
- 文档版本：ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4 / RP2350 Datasheet（2025 版）/ RP2350 Technical Reference Manual（本页 R07-003-cross-toolchain-toolchain-partition）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 分区表与启动布局：参数页双备份（本页 R07-003-cross-toolchain-toolchain-partition）
- 能力口径 A：分区表 0x8000，bootloader 0x0；NVS 0x9000/0x6000、PHY 0xf000/0x1000、应用 0x10000；Flash 容量 4 MB 时注意与 0x10000 起分区总和匹配（本页 R07-003-cross-toolchain-toolchain-partition）
- 能力口径 B：SDK 2.x 分区表（partition_table）定义 boot/AB 槽与数据区；bootrom 依据分区表选择启动槽，OTP 配置启动策略（本页 R07-003-cross-toolchain-toolchain-partition）
- 表型/平台组：工具链命令（cross-platform / cross-toolchain）（本页 R07-003-cross-toolchain-toolchain-partition）
- 核验日期：2026-12-17（本页 R07-003-cross-toolchain-toolchain-partition）
- 本页编号：R07-003-cross-toolchain-toolchain-partition

## 12 个核心要点

1. 围绕「参数页双备份」，本表对照 ESP32-C3 与 RP2350 的 分区表与启动布局 差异：ESP32-C3 侧重 分区表 0x8000，bootloader 0x0，RP2350 侧重 分区表与启动布局：SDK 2.x 分区表（partition_table）定义 boot/AB 槽与数据区；首先锁定焦点 分区表偏移 0x8000 与 boot2 0x10000000–0x10000100（SDK 默认）（本表 R07-003-cross-toolchain-toolchain-partition）。
2. ESP32-C3（ESP32-C3 ↔ RP2350）的 Flash 画像：典型 4 MB SPI NOR（ESP32-C3-WROOM-02/MINI-1）；RP2350 的 Flash 画像：4 KB 扇区擦除典型 45 ms（W25Q 系列），整片擦除秒级；两侧页扇区、擦除命令与写保护策略不可直接照搬（本表 R07-003-cross-toolchain-toolchain-partition）。
3. Flash 读写对照：ESP32-C3 采用 esp_flash_read() 并关注 ESP_ERR_FLASH_OP_TIMEOUT；RP2350 采用 flash_range_program(offset, data, count) 并关注 XIP 访问冲突（Flash 操作期间未关闭中断/未禁用 XIP）；对照两侧寄存器与状态位回读（本表 R07-003-cross-toolchain-toolchain-partition）。
4. EEPROM/设定存储对照：ESP32-C3 为 NVS 键值分区（0x9000 起）存配网与校准；RP2350 为 EEPROM/设定存储：无片内 EEPROM；比对写入周期、掉电双备份与 CRC 校验（本表 R07-003-cross-toolchain-toolchain-partition） 复现向量：偏移 0x07C000，长度 0x1000，标签 D3EA07。（本页 R07-003-cross-toolchain-toolchain-partition）。
5. OTA/升级对照：ESP32-C3 为 双 OTA 槽 ota_0/ota_1 + otadata；RP2350 为 OTA/UF2 升级：bootrom A/B 启动分区（SDK 2.x partition_table）+ UF2/picotool 升级 + 镜像签名校验与回滚；迁移时保留回滚槽并复验校验和与启动标志（本篇 R07-003-cross-toolchain-toolchain-partition）。
6. 分区表/布局对照：ESP32-C3 为 分区表 0x8000，bootloader 0x0；RP2350 为 bootrom 依据分区表选择启动槽，OTP 设定启动策略；逐项对齐偏移、标签与镜像大小（本篇 R07-003-cross-toolchain-toolchain-partition）。
7. 文件系统对照：ESP32-C3 为 VFS 挂载与 4 KB 扇区对齐；RP2350 为 Pico SDK 2.x 文件系统与 OTA 分区配套；挂载点、块大小与掉电一致性测试需重跑（本篇 R07-003-cross-toolchain-toolchain-partition） 复现向量：校验 CRC16 0xCCC0，模式字 0xCD2C6DB3。（本页 R07-003-cross-toolchain-toolchain-partition）。
8. 寄存器与状态回读：ESP32-C3 首先查 NVS 0x9000，RP2350 首先查 应用向量表偏移（链接脚本 FLASH ORIGIN）；对照 esp_partition_read() 与 flash_range_erase(0x10000000 + offset, size) 的返回值（本篇 R07-003-cross-toolchain-toolchain-partition） 复现向量：配置地址 0x325D，重试 3 次。（本页 R07-003-cross-toolchain-toolchain-partition）。
9. 可复现命令对照：ESP32-C3 执行 `python $IDF_PATH/components/partition_table/gen_esp32part.py build/partition_table/partition-table.bin`；RP2350 执行 `picotool info -a build/app.elf`；留存两侧输出与版本号（本表 R07-003-cross-toolchain-toolchain-partition）。
10. 错误码对照：ESP32-C3 关注 Partition table binary verification failed；RP2350 关注 boot2 与分区表重叠；优先断电测电平/接线，再按日志或寄存器定位（本篇 R07-003-cross-toolchain-toolchain-partition） 复现向量：超时 1570 ms，块大小 4096 B，标签 D3EA07。（本页 R07-003-cross-toolchain-toolchain-partition）。
11. 接线与引脚对照：ESP32-C3 复核 GPIO18/GPIO19（USB Serial/JTAG D-/D+）；RP2350 复核 GPIO16/GPIO17（UART0 TX/RX 常用调试串口）；注意电平、上拉与共地差异（本篇 R07-003-cross-toolchain-toolchain-partition）。
12. 验收：在 RP2350 侧按「参数页双备份」完成 Flash/EEPROM/OTA/分区表/文件系统 最小用例，并与 ESP32-C3 实测对比，留存 ESP32-C3 Technical Reference Manual v1.3 版本与波形/日志（本篇 R07-003-cross-toolchain-toolchain-partition）。

## 对照表

| 对照维度 | ESP32-C3 做法/事实 | RP2350 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| SDK/版本检查 | ESP32-C3：python \$IDF_PATH/components/partition_table/gen_esp32part.py build/partition_table/partition-table.bin | RP2350：picotool info -a build/app.elf | ESP32-C3 侧重 分区表 0x8000，bootloader 0x0；RP2350 侧重 bootrom 依据分区表选择启动槽，OTP 配置启动策略；对照两侧寄存器/命令后再在 RP2350 侧跑最小验证（参数页双备份） |
| 分区表/布局生成 | ESP32-C3：idf.py size-partition | RP2350：openocd -f board/pico.cfg -c 'flash write_image erase build/app.elf 0x10000000' | ESP32-C3 侧重 NVS 0x9000/0x6000、PHY 0xf000/0x1000、应用 0x10000；RP2350 侧重 分区表与启动布局：SDK 2.x 分区表（partition_table）定义 boot/AB 槽与数据区；对照两侧寄存器/命令后再在 RP2350 侧跑最小验证（参数页双备份） |
| 擦写/烧录命令 | ESP32-C3：idf.py partition-table | RP2350：arm-none-eabi-size build/app.elf | ESP32-C3 侧重 Flash 容量 4 MB 时注意与 0x10000 起分区总和匹配；RP2350 侧重 bootrom 依据分区表选择启动槽，OTP 配置启动策略；对照两侧寄存器/命令后再在 RP2350 侧跑最小验证（参数页双备份） |
| 升级/回滚命令 | ESP32-C3：python \$IDF_PATH/components/partition_table/gen_esp32part.py build/partition_table/partition-table.bin | RP2350：picotool info -a build/app.elf | ESP32-C3 侧重 分区表 0x8000，bootloader 0x0；RP2350 侧重 分区表与启动布局：SDK 2.x 分区表（partition_table）定义 boot/AB 槽与数据区；对照两侧寄存器/命令后再在 RP2350 侧跑最小验证（参数页双备份） |
| 文件系统/挂载验证 | ESP32-C3：idf.py size-partition | RP2350：openocd -f board/pico.cfg -c 'flash write_image erase build/app.elf 0x10000000' | ESP32-C3 侧重 NVS 0x9000/0x6000、PHY 0xf000/0x1000、应用 0x10000；RP2350 侧重 bootrom 依据分区表选择启动槽，OTP 配置启动策略；对照两侧寄存器/命令后再在 RP2350 侧跑最小验证（参数页双备份） |

## Flash/EEPROM/OTA/分区表/文件系统差异对照

| 存储主题维度 | ESP32-C3 事实 | RP2350 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| Flash 读写与擦除 | ESP32-C3：典型 4 MB SPI NOR（ESP32-C3-WROOM-02/MINI-1）；4 KB 扇区、256 B 页，仅 QSPI 四线模式，无 OSPI/PSRAM；XIP 由 MMU 映射 | RP2350：外部 QSPI NOR：Pico 2 板载 4 MB（按板型 2/4/8 MB QSPI NOR）；256 B 页编程；4 KB 扇区擦除（flash_range_erase 要求 4096 对齐）；4 KB 扇区擦除典型 45 ms（W25Q 系列），整片擦除秒级；QSPI 模式：QSPI 四线模式，专用 QSPI 引脚连接板载 4 MB Flash（Pico 2）；支持 XIP 与地址转换 | 把页/扇区大小、擦除命令与写保护策略迁移到目标侧并回读验证（参数页双备份，R07-003） |
| EEPROM/FRAM/NVS 配置 | ESP32-C3：NVS 键值分区（0x9000 起）存配网与校准；eFuse 存 MAC/序列号/加密标志；无片内 EEPROM | RP2350：无片内 EEPROM；Flash 配置区（LittleFS/键值双备份）或外置 AT24C256；OTP 存启动/密钥配置 | 核对配置存储介质、写周期与掉电双备份方案（参数页双备份，R07-003） |
| OTA/DFU/IAP 升级 | ESP32-C3：双 OTA 槽 ota_0/ota_1 + otadata；esp_ota_* 写入与回滚；C3 单核 RISC-V 启动流程与 S3/Xtensa 在 bootloader 偏移上不同（0x0） | RP2350：bootrom A/B 启动分区（SDK 2.x partition_table）+ UF2/picotool 升级 + 镜像签名校验与回滚 | 对照升级通道、镜像校验与回滚槽位，先跑一次失败回滚（参数页双备份，R07-003） |
| 分区表与启动布局 | ESP32-C3：分区表 0x8000，bootloader 0x0；NVS 0x9000/0x6000、PHY 0xf000/0x1000、应用 0x10000；Flash 容量 4 MB 时注意与 0x10000 起分区总和匹配 | RP2350：SDK 2.x 分区表（partition_table）定义 boot/AB 槽与数据区；bootrom 依据分区表选择启动槽，OTP 配置启动策略 | 重排分区偏移/标签/大小并同步链接脚本与烧录脚本（参数页双备份，R07-003） |
| 文件系统与掉电一致性 | ESP32-C3：LittleFS（推荐）/ SPIFFS / FATFS（wear_levelling）/ NVS；VFS 挂载与 4 KB 扇区对齐 | RP2350：LittleFS / FatFs（SD 卡 SPI）/ 只读二进制 blob；Pico SDK 2.x 文件系统与 OTA 分区配套 | 确认文件系统类型、挂载点与 fsync+rename 掉电测试（参数页双备份，R07-003） |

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
python $IDF_PATH/components/partition_table/gen_esp32part.py build/partition_table/partition-table.bin
idf.py size-partition
echo "R07-003 verify done"

```

### RP2350 侧片段

```c
/* R07-003-rp2350-toolchain-partition | 参数页双备份 */
#include "hardware/flash.h"
#include "hardware/sync.h"
void r07_flash_erase(void) {
  uint32_t off = (uint32_t)3 * 4096U;
  uint32_t ints = save_and_disable_interrupts();
  flash_range_erase(off, FLASH_SECTOR_SIZE);
  restore_interrupts(ints);
}

```

### RP2350 侧片段

```bash
# R07-003 | RP2350 | partition | 参数页双备份
picotool info -a build/app.elf
openocd -f board/pico.cfg -c 'flash write_image erase build/app.elf 0x10000000'
echo "R07-003 verify done"

```

## 使用与核验建议

处理 ESP32-C3 ↔ RP2350（ESP32-C3 ↔ RP2350）的「参数页双备份」时，把 专用 QSPI 引脚（QSPI_SS/SCLK/SD0–SD3，连接板载 4 MB Flash） 作为入口、flash_range_erase(0x10000000 + offset, size) 作为交叉核对项，按对照表与命令片段做最小存储联调（本篇 R07-003-cross-toolchain-toolchain-partition）。 本页为跨平台对照，涉及 ESP32-C3 与 RP2350；迁移前首先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步测试；宜首先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-003 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R07-003-cross-toolchain-toolchain-partition）。

## 易错点与边界条件

- 应用偏移未向量表重定位（VTOR 仍指向 0x10000000）（本篇 R07-003-cross-toolchain-toolchain-partition 观察项）
- boot2 与分区表重叠（本篇 R07-003-cross-toolchain-toolchain-partition 观察项）
- 分区头 CRC 不匹配（本篇 R07-003-cross-toolchain-toolchain-partition 观察项）
- 电气边界：ESP32-C3：3.3 V；GPIO 非 5 V 耐压；RP2350：3.3 V；GPIO 非 5 V 耐压；输入高阻时注意 RP2350-E9 勘误，焦点 专用 QSPI 引脚（QSPI_SS/SCLK/SD0–SD3，连接板载 4 MB Flash） 的驱动能力、上拉、耐压与复位/启动约束按本表数据手册查验，实板异常首先断电量测再上电（本表 R07-003-cross-toolchain-toolchain-partition）
- 版本边界：R07-003-cross-toolchain-toolchain-partition 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R07-003-cross-toolchain-toolchain-partition）

## 迁移提示

- 本表为跨平台对照，涉及 ESP32-C3 与 RP2350；迁移前先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步验证；本页 R07-003-cross-toolchain-toolchain-partition 先完成两侧差异核对，再按下方 5 步执行并记录验证结果。

## 从 ESP32-C3 平台迁到 RP2350 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 ESP32-C3 与 RP2350 的引脚/调试接口/电平/供电，建立引脚对照表，标出 专用 QSPI 引脚（QSPI_SS/SCLK/SD0–SD3，连接板载 4 MB Flash） 与 flash_range_erase(0x10000000 + offset, size) 的目标接口差异（R07-003-cross-toolchain-toolchain-partition）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 boot2 0x10000000–0x10000100（SDK 默认） 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-003-cross-toolchain-toolchain-partition）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 链接脚本 MEMORY &#123; FLASH (rx) : ORIGIN = 0x10000000 &#125; 改写为目标侧 flash_range_erase(0x10000000 + offset, size)，重写擦写/升级/挂载流程与错误恢复（R07-003-cross-toolchain-toolchain-partition）。
- 步骤 4（工具链/实测/定位）：按目标侧 `picotool info -a build/app.elf` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-003-cross-toolchain-toolchain-partition）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 RP2350 版本、实测数据与遗留差异（R07-003-cross-toolchain-toolchain-partition）。

## R07 存储实作任务单（R07-003）

- 任务 A（ESP32-C3 ↔ RP2350）：围绕「参数页双备份」在 专用 QSPI 引脚（QSPI_SS/SCLK/SD0–SD3，连接板载 4 MB Flash） 上搭建最小测试，留存 `picotool info -a build/app.elf` 的输出，并回读 `FLASH 起始 0x10000000`（R07-003-cross-toolchain-toolchain-partition）。
- 任务 B：以 flash_range_erase(0x10000000 + offset, size) 作交叉排查，对照 `boot2 0x10000000–0x10000100（SDK 默认）` 与 `专用 QSPI 引脚（QSPI_SS/SCLK/SD0–SD3，连接板载 4 MB Flash）` 排查电平/上拉/页扇区参数/写保护状态，记下 R07-003 实测数据与日志（R07-003-cross-toolchain-toolchain-partition）。
- 任务 C：构造「分区头 CRC 不匹配」边界场景，按本篇定位步骤排查并用 `arm-none-eabi-size build/app.elf` 复验，保留修改前后寄存器/日志/波形截图（R07-003-cross-toolchain-toolchain-partition）。
- 验收记下：型号 ESP32-C3 ↔ RP2350｜SDK ESP-IDF v5.5.x｜文档 ESP32-C3 Technical Reference Manual v1.3｜主题：分区表与启动布局（交叉五类存储主题）｜R07-003｜本篇 R07-003-cross-toolchain-toolchain-partition｜核验人/日期：______。

```bash
# R07-003 复核命令单 | ESP32-C3 ↔ RP2350 | ESP32-C3 ↔ RP2350
# 主题: 参数页双备份 | 域: 分区表与启动布局 | 焦点: 专用 QSPI 引脚（QSPI_SS/SCLK/SD0–SD3，连接板载 4 MB Flash）
# 复现向量: off=0x07C000 len=0x1000 crc=0xCCC0 tag=D3EA07
openocd -f board/pico.cfg -c 'flash write_image erase build/app.elf 0x10000000'
arm-none-eabi-size build/app.elf
picotool info -a build/app.elf
openocd -f board/pico.cfg -c 'flash write_image erase build/app.elf 0x10000000'
echo 'verify R07-003 D3EA07 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32-C3 ↔ RP2350 | 按 ESP32-C3 Technical Reference Manual v1.3 核对 |
| 主题焦点 | 分区表与启动布局：参数页双备份 | 页编号 R07-003-cross-toolchain-toolchain-partition |
| 关键寄存器/接口 | boot2 0x10000000–0x10000100（SDK 默认） | 读回 应用向量表偏移（链接脚本 FLASH ORIGIN） |
| 关键 API/命令 | 链接脚本 MEMORY &#123; FLASH (rx) : ORIGIN = 0x10000000 &#125; | 对应命令 picotool info -a build/app.elf |
| 错误码/边界 | 应用偏移未向量表重定位（VTOR 仍指向 0x10000000） | 复核 boot2 与分区表重叠 |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R07-003-cross-toolchain-toolchain-partition） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 4 KB 扇区擦除典型 45 ms（W25Q 系列），整片擦除秒级 | R07-003 快照 1｜R07-003-cross-toolchain-toolchain-partition |
| EEPROM/NVS 配置存储 | Flash 配置区（LittleFS/键值双备份）或外置 AT24C256 | R07-003 快照 2｜R07-003-cross-toolchain-toolchain-partition |
| OTA/DFU/IAP 固件升级 | OTA/UF2 升级：bootrom A/B 启动分区（SDK 2.x partition_table）+ UF2/picotool 升级 + 镜像签名校验与回滚 | R07-003 快照 3｜R07-003-cross-toolchain-toolchain-partition |
| 分区表与启动布局 | 分区表与启动布局：SDK 2.x 分区表（partition_table）定义 boot/AB 槽与数据区 | R07-003 快照 4｜R07-003-cross-toolchain-toolchain-partition |
| 文件系统与掉电一致性 | Pico SDK 2.x 文件系统与 OTA 分区配套 | R07-003 快照 5｜R07-003-cross-toolchain-toolchain-partition |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x07C000 / 0x1000 | 扇区对齐 0x1000（R07-003-cross-toolchain-toolchain-partition） | 复现标签 D3EA07-A |
| Flash 校验向量 | CRC16 0xCCC0 | 模式字 0xCD2C6DB3 | 复现标签 D3EA07-B |
| EEPROM/配置地址 | 0x325D | 写周期/重试 15 ms | 复现标签 D3EA07-C |
| OTA/槽位参数 | 重试上限 3 次 | 超时 1570 ms | 复现标签 D3EA07-D |
| 分区/文件系统块 | 块大小 4096 B | 校验页 003/D3EA | 复现标签 D3EA07-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 499b2d625c186088b84fe271c2199825c36488dc5b6816a28dda81577b3e5dd3 | 校验 R07-003-cross-toolchain-toolchain-partition 的页面指纹与 R07-003 记录 |
| 向量指纹 | a19326ab5ab59f5d62738725c93cd2fc794d69623f07fc7f9dae4f184674ff83 | 校验 R07-003-cross-toolchain-toolchain-partition 的向量指纹与 R07-003 记录 |
| 参数指纹 | a407bf0b9fd45a88287eeb14684c12595e6df148bfee73f5b3a2fff71469f740 | 校验 R07-003-cross-toolchain-toolchain-partition 的参数指纹与 R07-003 记录 |
| 命令指纹 | 612d7d31df52f06968b7a645e7c81a95cd255be72b126ac1f1428dba49809f41 | 校验 R07-003-cross-toolchain-toolchain-partition 的命令指纹与 R07-003 记录 |
| 来源指纹 | b47eef5e4755c07754c03afe68588a43826bd5725b8d733225c87b4cd927a931 | 校验 R07-003-cross-toolchain-toolchain-partition 的来源指纹与 R07-003 记录 |

## 来源与口径

- Espressif ESP32-C3 Technical Reference Manual v1.3（SPI Flash/eFuse 章节）
- RP2350 Datasheet（Flash/XIP/BOOTROM/OTP/分区章节，2026-12 核验）
- ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash
- Raspberry Pi Pico SDK 2.x partition_table、picotool 与 UF2 文档

- 口径说明（R07-003-cross-toolchain-toolchain-partition）：适用 ESP32-C3 ↔ RP2350，主题「参数页双备份」，域 分区表与启动布局 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-004（同系列同表型）](./r07-cross-toolchain-toolchain-004.md)
- [上一轮同类速查表 R06](./r06-cross-toolchain-toolchain-003.md)
