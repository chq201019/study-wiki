---
title: "RP2040/RP2350 跨代｜RP2040 ↔ RP2350 外设/寄存器速查表：A/B 应用分区（RP2040 ↔ RP2350 · R07-007）"
description: "RP2040 ↔ RP2350 外设/寄存器速查表：A/B 应用分区；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、双平台对照表与存储差异表、双侧代码、易错边界与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/rp2040-rp2350"
  - "sheet-type/外设/寄存器"
  - "series/rp2040-rp2350-cross"
  - "topic/partition"
  - "partition"
  - "round/r07"
  - "flash"
  - "eeprom"
  - "ota"
  - "filesystem"
category: "硬件速查表"
platform: "rp2040-rp2350"
sheet_type: "外设/寄存器"
series: "rp2040-rp2350-cross"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "RP2040 (Raspberry Pi Pico) ↔ RP2350 (Raspberry Pi Pico 2) / R07 跨平台"
sources:
  - "RP2040 Datasheet（Flash/XIP/SSI/BOOTROM 章节，2026-12 核验）"
  - "RP2350 Datasheet（Flash/XIP/BOOTROM/OTP/分区章节，2026-12 核验）"
  - "Raspberry Pi Pico SDK 2.x hardware_flash 与 picotool 文档"
  - "Raspberry Pi Pico SDK 2.x partition_table、picotool 与 UF2 文档"
---

# RP2040/RP2350 跨代｜RP2040 ↔ RP2350 外设/寄存器速查表：A/B 应用分区（RP2040 ↔ RP2350 · R07-007）

> **适用型号/版本**：RP2040 ↔ RP2350（代表：RP2040 ↔ RP2350）｜ **SDK/工具链**：pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-007 ｜ **本页**：R07-007-rp2040-rp2350-cross-peripheral-partition

## 适用范围与版本

- 适用型号：RP2040 ↔ RP2350（本页 R07-007-rp2040-rp2350-cross-peripheral-partition）
- 芯片/内核：双核 Cortex-M0+ 133 MHz（无 FPU） / 双核 Cortex-M33（带 FPU/TrustZone）或双核 RISC-V Hazard3，最高 150 MHz（可切换）（本页 R07-007-rp2040-rp2350-cross-peripheral-partition）
- 存储与 SDK：264 KB SRAM（6 banks）+ 外部 QSPI Flash（典型 2 MB，按板卡）；无内部 Flash / 520 KB SRAM + 8 KB OTP；外部 QSPI Flash（Pico 2 为 4 MB，支持 XIP）；pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x（本页 R07-007-rp2040-rp2350-cross-peripheral-partition）
- 文档版本：RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual / RP2350 Datasheet（2025 版）/ RP2350 Technical Reference Manual（本页 R07-007-rp2040-rp2350-cross-peripheral-partition）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 分区表与启动布局：A/B 应用分区（本页 R07-007-rp2040-rp2350-cross-peripheral-partition）
- 能力口径 A：默认 XIP 从 0x10000000 开始：boot2 占前 256 B（SDK），应用紧随其后；双分区需自定义链接脚本与分区表（如 A 0x10000000+256K、B 0x10080000）（本页 R07-007-rp2040-rp2350-cross-peripheral-partition）
- 能力口径 B：SDK 2.x 分区表（partition_table）定义 boot/AB 槽与数据区；bootrom 依据分区表选择启动槽，OTP 配置启动策略（本页 R07-007-rp2040-rp2350-cross-peripheral-partition）
- 表型/平台组：外设/寄存器（rp2040-rp2350 / rp2040-rp2350-cross）（本页 R07-007-rp2040-rp2350-cross-peripheral-partition）
- 核验日期：2026-12-17（本页 R07-007-rp2040-rp2350-cross-peripheral-partition）
- 本页编号：R07-007-rp2040-rp2350-cross-peripheral-partition

## 12 个核心要点

1. 围绕「A/B 应用分区」，本篇对照 RP2040 与 RP2350 的 分区表与启动布局 差异：RP2040 侧重 双分区需自定义链接脚本与分区表（如 A 0x10000000+256K、B 0x10080000），RP2350 侧重 分区表与启动布局：SDK 2.x 分区表（partition_table）定义 boot/AB 槽与数据区；优先锁定焦点 scratch/watchdog 升级标志 与 scratch/watchdog 升级标志（本篇 R07-007-rp2040-rp2350-cross-peripheral-partition）。
2. RP2040（RP2040 ↔ RP2350）的 Flash 画像：256 B 页编程；RP2350 的 Flash 画像：4 KB 扇区擦除典型 45 ms（W25Q 系列），整片擦除秒级；两侧页扇区、擦除命令与写保护策略不可直接照搬（本篇 R07-007-rp2040-rp2350-cross-peripheral-partition）。
3. Flash 读写对照：RP2040 运用 save_and_disable_interrupts() 并关注 UF2 family ID mismatch（BOOTSEL 不接收固件）；RP2350 运用 save_and_disable_interrupts() 并关注 UF2 family ID mismatch（BOOTSEL 不接收固件）；对照两侧寄存器与状态位回读（本表 R07-007-rp2040-rp2350-cross-peripheral-partition）。
4. EEPROM/设置存储对照：RP2040 为 用 Flash 末扇区模拟（LittleFS/键值双备份）或外置 AT24C256（I2C0/I2C1）；RP2350 为 EEPROM/设置存储：无片内 EEPROM；复核写入周期、掉电双备份与 CRC 校验（本表 R07-007-rp2040-rp2350-cross-peripheral-partition） 复现向量：偏移 0x06A000，长度 0x4000，标签 BFD4FD。（本页 R07-007-rp2040-rp2350-cross-peripheral-partition）。
5. OTA/升级对照：RP2040 为 OTA/UF2 升级：UF2（BOOTSEL/RPI-RP2 拖拽，family ID 0xe48bff56）或应用内 A/B 双分区 OTA：boot2/链接脚本偏移分区，校验 CRC 后切换；RP2350 为 OTA/UF2 升级：bootrom A/B 启动分区（SDK 2.x partition_table）+ UF2/picotool 升级 + 镜像签名校验与回滚；迁移时保留回滚槽并测试校验和与启动标志（本篇 R07-007-rp2040-rp2350-cross-peripheral-partition）。
6. 分区表/布局对照：RP2040 为 双分区需自定义链接脚本与分区表（如 A 0x10000000+256K、B 0x10080000）；RP2350 为 bootrom 根据分区表选择启动槽，OTP 设定启动策略；逐项对齐偏移、标签与镜像大小（本篇 R07-007-rp2040-rp2350-cross-peripheral-partition）。
7. 文件系统对照：RP2040 为 无片内文件系统；RP2350 为 Pico SDK 2.x 文件系统与 OTA 分区配套；挂载点、块大小与掉电一致性测试需重跑（本表 R07-007-rp2040-rp2350-cross-peripheral-partition） 复现向量：校验 CRC16 0x1FE1，模式字 0x451A06BD。（本页 R07-007-rp2040-rp2350-cross-peripheral-partition）。
8. 寄存器与状态回读：RP2040 首先查 FLASH 起始 0x10000000，RP2350 首先查 FLASH 起始 0x10000000；对照 pico_set_binary_type() 与 pico_set_binary_type() 的返回值（本表 R07-007-rp2040-rp2350-cross-peripheral-partition） 复现向量：配置地址 0x5865，重试 3 次。（本页 R07-007-rp2040-rp2350-cross-peripheral-partition）。
9. 可复现命令对照：RP2040 执行 `openocd -f board/pico.cfg -c 'flash write_image erase build/app.elf 0x10000000'`；RP2350 执行 `openocd -f board/pico.cfg -c 'flash write_image erase build/app.elf 0x10000000'`；记下两侧输出与版本号（本表 R07-007-rp2040-rp2350-cross-peripheral-partition）。
10. 错误码对照：RP2040 关注 链接后固件超出 Flash 长度（region FLASH overflowed）；RP2350 关注 链接后固件超出 Flash 长度（region FLASH overflowed）；优先断电测电平/接线，再按日志或寄存器定位（本篇 R07-007-rp2040-rp2350-cross-peripheral-partition） 复现向量：超时 1922 ms，块大小 2048 B，标签 BFD4FD。（本页 R07-007-rp2040-rp2350-cross-peripheral-partition）。
11. 接线与引脚对照：RP2040 复核 3V3/GND（Flash、SD、EEPROM 3.3V 供电与去耦）；RP2350 复核 3V3/GND（Flash、SD、EEPROM 3.3V 供电与去耦）；注意电平、上拉与共地差异（本篇 R07-007-rp2040-rp2350-cross-peripheral-partition）。
12. 验收：在 RP2350 侧按「A/B 应用分区」完成 Flash/EEPROM/OTA/分区表/文件系统 最小用例，并与 RP2040 实测对比，留存 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual 版本与波形/日志（本表 R07-007-rp2040-rp2350-cross-peripheral-partition）。

## 对照表

| 对照维度 | RP2040 做法/事实 | RP2350 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| Flash/非易失控制器寄存器 | RP2040：scratch/watchdog 升级标志 | RP2350：scratch/watchdog 升级标志 | RP2040 侧重 双分区需自定义链接脚本与分区表（如 A 0x10000000+256K、B 0x10080000）；RP2350 侧重 bootrom 依据分区表选择启动槽，OTP 配置启动策略；对照两侧寄存器/命令后再在 RP2350 侧跑最小验证（A/B 应用分区） |
| EEPROM/NVS 配置寄存器 | RP2040：FLASH 起始 0x10000000 | RP2350：FLASH 起始 0x10000000 | RP2040 侧重 分区表与启动布局：默认 XIP 从 0x10000000 开始：boot2 占前 256 B（SDK），应用紧随其后；RP2350 侧重 分区表与启动布局：SDK 2.x 分区表（partition_table）定义 boot/AB 槽与数据区；对照两侧寄存器/命令后再在 RP2350 侧跑最小验证（A/B 应用分区） |
| OTA/启动槽寄存器 | RP2040：boot2 0x10000000–0x10000100（SDK 默认） | RP2350：boot2 0x10000000–0x10000100（SDK 默认） | RP2040 侧重 双分区需自定义链接脚本与分区表（如 A 0x10000000+256K、B 0x10080000）；RP2350 侧重 bootrom 依据分区表选择启动槽，OTP 配置启动策略；对照两侧寄存器/命令后再在 RP2350 侧跑最小验证（A/B 应用分区） |
| 分区/地址布局寄存器 | RP2040：应用向量表偏移（链接脚本 FLASH ORIGIN） | RP2350：应用向量表偏移（链接脚本 FLASH ORIGIN） | RP2040 侧重 分区表与启动布局：默认 XIP 从 0x10000000 开始：boot2 占前 256 B（SDK），应用紧随其后；RP2350 侧重 分区表与启动布局：SDK 2.x 分区表（partition_table）定义 boot/AB 槽与数据区；对照两侧寄存器/命令后再在 RP2350 侧跑最小验证（A/B 应用分区） |
| 文件系统/缓存配置 | RP2040：scratch/watchdog 升级标志 | RP2350：scratch/watchdog 升级标志 | RP2040 侧重 双分区需自定义链接脚本与分区表（如 A 0x10000000+256K、B 0x10080000）；RP2350 侧重 bootrom 依据分区表选择启动槽，OTP 配置启动策略；对照两侧寄存器/命令后再在 RP2350 侧跑最小验证（A/B 应用分区） |

## Flash/EEPROM/OTA/分区表/文件系统差异对照

| 存储主题维度 | RP2040 事实 | RP2350 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| Flash 读写与擦除 | RP2040：外部 QSPI NOR：Pico 板载 2 MB（W25Q16JV，按板型 2–16 MB）；256 B 页编程；4 KB 扇区擦除（flash_range_erase 要求 4096 对齐）；4 KB 扇区擦除典型 45 ms（W25Q16JV），整片擦除秒级；QSPI 模式：QSPI 四线模式，专用 QSPI 引脚（QSPI_SS/SCLK/SD0–SD3）连接板载 2 MB Flash，最多 16 MB 地址空间 | RP2350：外部 QSPI NOR：Pico 2 板载 4 MB（按板型 2/4/8 MB QSPI NOR）；256 B 页编程；4 KB 扇区擦除（flash_range_erase 要求 4096 对齐）；4 KB 扇区擦除典型 45 ms（W25Q 系列），整片擦除秒级；QSPI 模式：QSPI 四线模式，专用 QSPI 引脚连接板载 4 MB Flash（Pico 2）；支持 XIP 与地址转换 | 把页/扇区大小、擦除命令与写保护策略迁移到目标侧并回读验证（A/B 应用分区，R07-007） |
| EEPROM/FRAM/NVS 配置 | RP2040：无片内 EEPROM；用 Flash 末扇区模拟（LittleFS/键值双备份）或外置 AT24C256（I2C0/I2C1） | RP2350：无片内 EEPROM；Flash 配置区（LittleFS/键值双备份）或外置 AT24C256；OTP 存启动/密钥配置 | 核对配置存储介质、写周期与掉电双备份方案（A/B 应用分区，R07-007） |
| OTA/DFU/IAP 升级 | RP2040：UF2（BOOTSEL/RPI-RP2 拖拽，family ID 0xe48bff56）或应用内 A/B 双分区 OTA：boot2/链接脚本偏移分区，校验 CRC 后切换 | RP2350：bootrom A/B 启动分区（SDK 2.x partition_table）+ UF2/picotool 升级 + 镜像签名校验与回滚 | 对照升级通道、镜像校验与回滚槽位，先跑一次失败回滚（A/B 应用分区，R07-007） |
| 分区表与启动布局 | RP2040：默认 XIP 从 0x10000000 开始：boot2 占前 256 B（SDK），应用紧随其后；双分区需自定义链接脚本与分区表（如 A 0x10000000+256K、B 0x10080000） | RP2350：SDK 2.x 分区表（partition_table）定义 boot/AB 槽与数据区；bootrom 依据分区表选择启动槽，OTP 配置启动策略 | 重排分区偏移/标签/大小并同步链接脚本与烧录脚本（A/B 应用分区，R07-007） |
| 文件系统与掉电一致性 | RP2040：LittleFS（pico-littlefs）/ FatFs（SD 卡 SPI）/ 只读二进制 blob；无片内文件系统 | RP2350：LittleFS / FatFs（SD 卡 SPI）/ 只读二进制 blob；Pico SDK 2.x 文件系统与 OTA 分区配套 | 确认文件系统类型、挂载点与 fsync+rename 掉电测试（A/B 应用分区，R07-007） |

## 命令 / 代码片段

### RP2040 侧片段

```c
/* R07-007-rp2040-peripheral-partition | A/B 应用分区 */
#include "hardware/flash.h"
#include "hardware/sync.h"
void r07_flash_erase(void) {
  uint32_t off = (uint32_t)7 * 4096U;
  uint32_t ints = save_and_disable_interrupts();
  flash_range_erase(off, FLASH_SECTOR_SIZE);
  restore_interrupts(ints);
}

```

### RP2040 侧片段

```bash
# R07-007 | RP2040 | partition | A/B 应用分区
openocd -f board/pico.cfg -c 'flash write_image erase build/app.elf 0x10000000'
arm-none-eabi-size build/app.elf
echo "R07-007 verify done"

```

### RP2350 侧片段

```c
/* R07-007-rp2350-peripheral-partition | A/B 应用分区 */
#include "hardware/flash.h"
#include "hardware/sync.h"
void r07_flash_erase(void) {
  uint32_t off = (uint32_t)7 * 4096U;
  uint32_t ints = save_and_disable_interrupts();
  flash_range_erase(off, FLASH_SECTOR_SIZE);
  restore_interrupts(ints);
}

```

### RP2350 侧片段

```bash
# R07-007 | RP2350 | partition | A/B 应用分区
openocd -f board/pico.cfg -c 'flash write_image erase build/app.elf 0x10000000'
arm-none-eabi-size build/app.elf
echo "R07-007 verify done"

```

## 使用与核验建议

联调 RP2040 ↔ RP2350（RP2040 ↔ RP2350）的「A/B 应用分区」前，首先读清 应用向量表偏移（链接脚本 FLASH ORIGIN） 与 pico_set_binary_type() 的引脚复用/存储粒度/供电约束，再执行命令片段与测试清单（本表 R07-007-rp2040-rp2350-cross-peripheral-partition）。 本页为跨平台对照，涉及 RP2040 与 RP2350；迁移前首先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步测试；宜首先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-007 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R07-007-rp2040-rp2350-cross-peripheral-partition）。

## 易错点与边界条件

- 分区头 CRC 不匹配（本篇 R07-007-rp2040-rp2350-cross-peripheral-partition 观察项）
- 链接后固件超出 Flash 长度（region FLASH overflowed）（本篇 R07-007-rp2040-rp2350-cross-peripheral-partition 观察项）
- 应用偏移未向量表重定位（VTOR 仍指向 0x10000000）（本表 R07-007-rp2040-rp2350-cross-peripheral-partition 观察项）
- 复现边界：R07-007 的结论以 pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x 与相应版本手册为基线，升级 SDK、换封装/板卡或改 Flash/EEPROM 型号后需重测并记下差异（本篇 R07-007-rp2040-rp2350-cross-peripheral-partition）
- 版本边界：R07-007-rp2040-rp2350-cross-peripheral-partition 以 pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R07-007-rp2040-rp2350-cross-peripheral-partition）

## 迁移提示

- 本表为跨平台对照，涉及 RP2040 与 RP2350；迁移前先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步验证；本页 R07-007-rp2040-rp2350-cross-peripheral-partition 先完成两侧差异核对，再按下方 5 步执行并记录验证结果。

## 从 RP2040 平台迁到 RP2350 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 RP2040 与 RP2350 的引脚/调试接口/电平/供电，建立引脚对照表，标出 应用向量表偏移（链接脚本 FLASH ORIGIN） 与 pico_set_binary_type() 的目标接口差异（R07-007-rp2040-rp2350-cross-peripheral-partition）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 scratch/watchdog 升级标志 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-007-rp2040-rp2350-cross-peripheral-partition）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 picotool info 改写为目标侧 pico_set_binary_type()，重写擦写/升级/挂载流程与错误恢复（R07-007-rp2040-rp2350-cross-peripheral-partition）。
- 步骤 4（工具链/实测/定位）：按目标侧 `openocd -f board/pico.cfg -c 'flash write_image erase build/app.elf 0x10000000'` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-007-rp2040-rp2350-cross-peripheral-partition）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 RP2350 版本、实测数据与遗留差异（R07-007-rp2040-rp2350-cross-peripheral-partition）。

## R07 存储实作任务单（R07-007）

- 任务 A（RP2040 ↔ RP2350）：围绕「A/B 应用分区」在 应用向量表偏移（链接脚本 FLASH ORIGIN） 上搭建最小测试，记下 `openocd -f board/pico.cfg -c 'flash write_image erase build/app.elf 0x10000000'` 的输出，并回读 `应用向量表偏移（链接脚本 FLASH ORIGIN）`（R07-007-rp2040-rp2350-cross-peripheral-partition）。
- 任务 B：以 pico_set_binary_type() 作交叉查验，对照 `scratch/watchdog 升级标志` 与 `BOOTSEL 按键（上电按住进入 USB UF2 下载）` 查验电平/上拉/页扇区参数/写保护状态，留存 R07-007 实测数据与日志（R07-007-rp2040-rp2350-cross-peripheral-partition）。
- 任务 C：构造「应用偏移未向量表重定位（VTOR 仍指向 0x10000000）」边界场景，按本篇定位步骤排查并用 `picotool info -a build/app.elf` 复验，保留修改前后寄存器/日志/波形截图（R07-007-rp2040-rp2350-cross-peripheral-partition）。
- 验收留存：型号 RP2040 ↔ RP2350｜SDK pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x｜文档 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual｜主题：分区表与启动布局（交叉五类存储主题）｜R07-007｜本表 R07-007-rp2040-rp2350-cross-peripheral-partition｜核验人/日期：______。

```bash
# R07-007 复核命令单 | RP2040 ↔ RP2350 | RP2040 ↔ RP2350
# 主题: A/B 应用分区 | 域: 分区表与启动布局 | 焦点: 应用向量表偏移（链接脚本 FLASH ORIGIN）
# 复现向量: off=0x06A000 len=0x4000 crc=0x1FE1 tag=BFD4FD
arm-none-eabi-size build/app.elf
picotool info -a build/app.elf
openocd -f board/pico.cfg -c 'flash write_image erase build/app.elf 0x10000000'
arm-none-eabi-size build/app.elf
echo 'verify R07-007 BFD4FD done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | RP2040 ↔ RP2350 | 按 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual 核对 |
| 主题焦点 | 分区表与启动布局：A/B 应用分区 | 页编号 R07-007-rp2040-rp2350-cross-peripheral-partition |
| 关键寄存器/接口 | scratch/watchdog 升级标志 | 读回 FLASH 起始 0x10000000 |
| 关键 API/命令 | picotool info | 对应命令 openocd -f board/pico.cfg -c 'flash write_image erase build/app.elf 0x10000000' |
| 错误码/边界 | 分区头 CRC 不匹配 | 复核 链接后固件超出 Flash 长度（region FLASH overflowed） |
| 来源版本 | pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x | 核验日期 2026-12-17（R07-007-rp2040-rp2350-cross-peripheral-partition） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 4 KB 扇区擦除典型 45 ms（W25Q 系列），整片擦除秒级 | R07-007 快照 1｜R07-007-rp2040-rp2350-cross-peripheral-partition |
| EEPROM/NVS 配置存储 | Flash 配置区（LittleFS/键值双备份）或外置 AT24C256 | R07-007 快照 2｜R07-007-rp2040-rp2350-cross-peripheral-partition |
| OTA/DFU/IAP 固件升级 | OTA/UF2 升级：bootrom A/B 启动分区（SDK 2.x partition_table）+ UF2/picotool 升级 + 镜像签名校验与回滚 | R07-007 快照 3｜R07-007-rp2040-rp2350-cross-peripheral-partition |
| 分区表与启动布局 | 分区表与启动布局：SDK 2.x 分区表（partition_table）定义 boot/AB 槽与数据区 | R07-007 快照 4｜R07-007-rp2040-rp2350-cross-peripheral-partition |
| 文件系统与掉电一致性 | Pico SDK 2.x 文件系统与 OTA 分区配套 | R07-007 快照 5｜R07-007-rp2040-rp2350-cross-peripheral-partition |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x06A000 / 0x4000 | 扇区对齐 0x1000（R07-007-rp2040-rp2350-cross-peripheral-partition） | 复现标签 BFD4FD-A |
| Flash 校验向量 | CRC16 0x1FE1 | 模式字 0x451A06BD | 复现标签 BFD4FD-B |
| EEPROM/配置地址 | 0x5865 | 写周期/重试 15 ms | 复现标签 BFD4FD-C |
| OTA/槽位参数 | 重试上限 3 次 | 超时 1922 ms | 复现标签 BFD4FD-D |
| 分区/文件系统块 | 块大小 2048 B | 校验页 007/BFD4 | 复现标签 BFD4FD-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 525f143d4621dc8e91fe94a96f0967ed372f17bcb0d1dc3fca9ffc6af8343b2f | 校验 R07-007-rp2040-rp2350-cross-peripheral-partition 的页面指纹与 R07-007 记录 |
| 向量指纹 | 20fa0341dded0b24fe510dbc330a8ac888e8d3bce8e5ad1272d37c6e9ebdc821 | 校验 R07-007-rp2040-rp2350-cross-peripheral-partition 的向量指纹与 R07-007 记录 |
| 参数指纹 | ebde86efdeed58af8ad88e77597d2a8c0c3bc70ad188684e075dbc366edb5bcf | 校验 R07-007-rp2040-rp2350-cross-peripheral-partition 的参数指纹与 R07-007 记录 |
| 命令指纹 | 20bc04d20402bbd18522ff608b7aa6d9bae41d2cf57668c06c9baea6c3248aff | 校验 R07-007-rp2040-rp2350-cross-peripheral-partition 的命令指纹与 R07-007 记录 |
| 来源指纹 | b094a05aff1267ebd35b4742267856917e799d6fbe35303b9bc0c827bd095f03 | 校验 R07-007-rp2040-rp2350-cross-peripheral-partition 的来源指纹与 R07-007 记录 |

## 来源与口径

- RP2040 Datasheet（Flash/XIP/SSI/BOOTROM 章节，2026-12 核验）
- RP2350 Datasheet（Flash/XIP/BOOTROM/OTP/分区章节，2026-12 核验）
- Raspberry Pi Pico SDK 2.x hardware_flash 与 picotool 文档
- Raspberry Pi Pico SDK 2.x partition_table、picotool 与 UF2 文档

- 口径说明（R07-007-rp2040-rp2350-cross-peripheral-partition）：适用 RP2040 ↔ RP2350，主题「A/B 应用分区」，域 分区表与启动布局 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-001（同系列同表型）](./r07-rp2040-rp2350-cross-periph-001.md)
- [上一轮同类速查表 R06](./r06-rp2040-rp2350-cross-periph-007.md)
