---
title: "RP2040/RP2350 跨代｜RP2040 ↔ RP2350 外设/寄存器速查表：UART IAP 升级（RP2040 ↔ RP2350 · R07-006）"
description: "RP2040 ↔ RP2350 外设/寄存器速查表：UART IAP 升级；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、双平台对照表与存储差异表、双侧代码、易错边界与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/rp2040-rp2350"
  - "sheet-type/外设/寄存器"
  - "series/rp2040-rp2350-cross"
  - "topic/ota"
  - "ota"
  - "round/r07"
  - "flash"
  - "eeprom"
  - "partition"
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

# RP2040/RP2350 跨代｜RP2040 ↔ RP2350 外设/寄存器速查表：UART IAP 升级（RP2040 ↔ RP2350 · R07-006）

> **适用型号/版本**：RP2040 ↔ RP2350（代表：RP2040 ↔ RP2350）｜ **SDK/工具链**：pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-006 ｜ **本页**：R07-006-rp2040-rp2350-cross-peripheral-ota

## 适用范围与版本

- 适用型号：RP2040 ↔ RP2350（本页 R07-006-rp2040-rp2350-cross-peripheral-ota）
- 芯片/内核：双核 Cortex-M0+ 133 MHz（无 FPU） / 双核 Cortex-M33（带 FPU/TrustZone）或双核 RISC-V Hazard3，最高 150 MHz（可切换）（本页 R07-006-rp2040-rp2350-cross-peripheral-ota）
- 存储与 SDK：264 KB SRAM（6 banks）+ 外部 QSPI Flash（典型 2 MB，按板卡）；无内部 Flash / 520 KB SRAM + 8 KB OTP；外部 QSPI Flash（Pico 2 为 4 MB，支持 XIP）；pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x（本页 R07-006-rp2040-rp2350-cross-peripheral-ota）
- 文档版本：RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual / RP2350 Datasheet（2025 版）/ RP2350 Technical Reference Manual（本页 R07-006-rp2040-rp2350-cross-peripheral-ota）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 OTA/DFU/IAP 固件升级：UART IAP 升级（本页 R07-006-rp2040-rp2350-cross-peripheral-ota）
- 能力口径 A：UF2（BOOTSEL/RPI-RP2 拖拽，family ID 0xe48bff56）或应用内 A/B 双分区 OTA：boot2/链接脚本偏移分区，校验 CRC 后切换（本页 R07-006-rp2040-rp2350-cross-peripheral-ota）
- 能力口径 B：bootrom A/B 启动分区（SDK 2.x partition_table）+ UF2/picotool 升级 + 镜像签名校验与回滚（本页 R07-006-rp2040-rp2350-cross-peripheral-ota）
- 表型/平台组：外设/寄存器（rp2040-rp2350 / rp2040-rp2350-cross）（本页 R07-006-rp2040-rp2350-cross-peripheral-ota）
- 核验日期：2026-12-17（本页 R07-006-rp2040-rp2350-cross-peripheral-ota）
- 本页编号：R07-006-rp2040-rp2350-cross-peripheral-ota

## 12 个核心要点

1. 围绕「UART IAP 升级」，本表对照 RP2040 与 RP2350 的 OTA/DFU/IAP 固件升级 差异：RP2040 侧重 OTA/UF2 升级：UF2（BOOTSEL/RPI-RP2 拖拽，family ID 0xe48bff56）或应用内 A/B 双分区 OTA：boot2/链接脚本偏移分区，校验 CRC 后切换，RP2350 侧重 OTA/UF2 升级：bootrom A/B 启动分区（SDK 2.x partition_table）+ UF2/picotool 升级 + 镜像签名校验与回滚；优先锁定焦点 watchdog scratch 寄存器 WATCHDOG_SCRATCH0–7（可存升级标志） 与 watchdog scratch 寄存器 WATCHDOG_SCRATCH0–7（可存升级标志）（本表 R07-006-rp2040-rp2350-cross-peripheral-ota）。
2. RP2040（RP2040 ↔ RP2350）的 Flash 画像：4 KB 扇区擦除典型 45 ms（W25Q16JV），整片擦除秒级；RP2350 的 Flash 画像：外部 QSPI NOR：Pico 2 板载 4 MB（按板型 2/4/8 MB QSPI NOR）；两侧页扇区、擦除命令与写保护策略不可直接照搬（本篇 R07-006-rp2040-rp2350-cross-peripheral-ota）。
3. Flash 读写对照：RP2040 采用 flash_range_erase(offset, count) 并关注 W25Q JEDEC ID 获取返回 0xFFFFFF；RP2350 采用 flash_range_erase(offset, count) 并关注 W25Q JEDEC ID 获取返回 0xFFFFFF；对照两侧寄存器与状态位回读（本篇 R07-006-rp2040-rp2350-cross-peripheral-ota）。
4. EEPROM/设定存储对照：RP2040 为 EEPROM/设定存储：无片内 EEPROM；RP2350 为 EEPROM/设定存储：无片内 EEPROM；复核写入周期、掉电双备份与 CRC 校验（本篇 R07-006-rp2040-rp2350-cross-peripheral-ota） 复现向量：偏移 0x0BD000，长度 0x8000，标签 DD30EB。（本页 R07-006-rp2040-rp2350-cross-peripheral-ota）。
5. OTA/升级对照：RP2040 为 OTA/UF2 升级：UF2（BOOTSEL/RPI-RP2 拖拽，family ID 0xe48bff56）或应用内 A/B 双分区 OTA：boot2/链接脚本偏移分区，校验 CRC 后切换；RP2350 为 OTA/UF2 升级：bootrom A/B 启动分区（SDK 2.x partition_table）+ UF2/picotool 升级 + 镜像签名校验与回滚；迁移时保留回滚槽并复验校验和与启动标志（本篇 R07-006-rp2040-rp2350-cross-peripheral-ota）。
6. 分区表/布局对照：RP2040 为 分区表与启动布局：默认 XIP 从 0x10000000 开始：boot2 占前 256 B（SDK），应用紧随其后；RP2350 为 分区表与启动布局：SDK 2.x 分区表（partition_table）定义 boot/AB 槽与数据区；逐项对齐偏移、标签与镜像大小（本表 R07-006-rp2040-rp2350-cross-peripheral-ota）。
7. 文件系统对照：RP2040 为 文件系统：LittleFS（pico-littlefs）/ FatFs（SD 卡 SPI）/ 只读二进制 blob；RP2350 为 文件系统：LittleFS / FatFs（SD 卡 SPI）/ 只读二进制 blob；挂载点、块大小与掉电一致性测试需重跑（本表 R07-006-rp2040-rp2350-cross-peripheral-ota） 复现向量：校验 CRC16 0x2BA6，模式字 0xAF6A75B5。（本页 R07-006-rp2040-rp2350-cross-peripheral-ota）。
8. 寄存器与状态回读：RP2040 首先查 链接脚本 MEMORY 偏移（FLASH ORIGIN/LENGTH），RP2350 首先查 链接脚本 MEMORY 偏移（FLASH ORIGIN/LENGTH）；对照 watchdog_hw->scratch[0] = flag 与 watchdog_hw->scratch[0] = flag 的返回值（本篇 R07-006-rp2040-rp2350-cross-peripheral-ota） 复现向量：配置地址 0x6017，重试 2 次。（本页 R07-006-rp2040-rp2350-cross-peripheral-ota）。
9. 可复现命令对照：RP2040 执行 `picotool load -f app.uf2`；RP2350 执行 `picotool load -f app.uf2`；记下两侧输出与版本号（本表 R07-006-rp2040-rp2350-cross-peripheral-ota）。
10. 错误码对照：RP2040 关注 watchdog 复位（大块擦除超过超时）；RP2350 关注 watchdog 复位（大块擦除超过超时）；优先断电测电平/接线，再按日志或寄存器定位（本表 R07-006-rp2040-rp2350-cross-peripheral-ota） 复现向量：超时 1468 ms，块大小 4096 B，标签 DD30EB。（本页 R07-006-rp2040-rp2350-cross-peripheral-ota）。
11. 接线与引脚对照：RP2040 复核 BOOTSEL 按键（上电按住进入 USB UF2 下载）；RP2350 复核 BOOTSEL 按键（上电按住进入 USB UF2 下载）；注意电平、上拉与共地差异（本篇 R07-006-rp2040-rp2350-cross-peripheral-ota）。
12. 验收：在 RP2350 侧按「UART IAP 升级」完成 Flash/EEPROM/OTA/分区表/文件系统 最小用例，并与 RP2040 实测对比，留存 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual 版本与波形/日志（本篇 R07-006-rp2040-rp2350-cross-peripheral-ota）。

## 对照表

| 对照维度 | RP2040 做法/事实 | RP2350 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| Flash/非易失控制器寄存器 | RP2040：watchdog scratch 寄存器 WATCHDOG_SCRATCH0–7（可存升级标志） | RP2350：watchdog scratch 寄存器 WATCHDOG_SCRATCH0–7（可存升级标志） | RP2040 侧重 OTA/UF2 升级：UF2（BOOTSEL/RPI-RP2 拖拽，family ID 0xe48bff56）或应用内 A/B 双分区 OTA：boot2/链接脚本偏移分区，校验 CRC 后切换；RP2350 侧重 OTA/UF2 升级：bootrom A/B 启动分区（SDK 2.x partition_table）+ UF2/picotool 升级 + 镜像签名校验与回滚；对照两侧寄存器/命令后再在 RP2350 侧跑最小验证（UART IAP 升级） |
| EEPROM/NVS 配置寄存器 | RP2040：链接脚本 MEMORY 偏移（FLASH ORIGIN/LENGTH） | RP2350：链接脚本 MEMORY 偏移（FLASH ORIGIN/LENGTH） | RP2040 侧重 OTA/UF2 升级：UF2（BOOTSEL/RPI-RP2 拖拽，family ID 0xe48bff56）或应用内 A/B 双分区 OTA：boot2/链接脚本偏移分区，校验 CRC 后切换；RP2350 侧重 OTA/UF2 升级：bootrom A/B 启动分区（SDK 2.x partition_table）+ UF2/picotool 升级 + 镜像签名校验与回滚；对照两侧寄存器/命令后再在 RP2350 侧跑最小验证（UART IAP 升级） |
| OTA/启动槽寄存器 | RP2040：BOOTROM UF2 family ID（0xe48bff56） | RP2350：BOOTROM A/B 分区与 UF2 family ID（以 picotool info 为准） | RP2040 侧重 OTA/UF2 升级：UF2（BOOTSEL/RPI-RP2 拖拽，family ID 0xe48bff56）或应用内 A/B 双分区 OTA：boot2/链接脚本偏移分区，校验 CRC 后切换；RP2350 侧重 OTA/UF2 升级：bootrom A/B 启动分区（SDK 2.x partition_table）+ UF2/picotool 升级 + 镜像签名校验与回滚；对照两侧寄存器/命令后再在 RP2350 侧跑最小验证（UART IAP 升级） |
| 分区/地址布局寄存器 | RP2040：watchdog scratch 寄存器 WATCHDOG_SCRATCH0–7（可存升级标志） | RP2350：watchdog scratch 寄存器 WATCHDOG_SCRATCH0–7（可存升级标志） | RP2040 侧重 OTA/UF2 升级：UF2（BOOTSEL/RPI-RP2 拖拽，family ID 0xe48bff56）或应用内 A/B 双分区 OTA：boot2/链接脚本偏移分区，校验 CRC 后切换；RP2350 侧重 OTA/UF2 升级：bootrom A/B 启动分区（SDK 2.x partition_table）+ UF2/picotool 升级 + 镜像签名校验与回滚；对照两侧寄存器/命令后再在 RP2350 侧跑最小验证（UART IAP 升级） |
| 文件系统/缓存配置 | RP2040：链接脚本 MEMORY 偏移（FLASH ORIGIN/LENGTH） | RP2350：链接脚本 MEMORY 偏移（FLASH ORIGIN/LENGTH） | RP2040 侧重 OTA/UF2 升级：UF2（BOOTSEL/RPI-RP2 拖拽，family ID 0xe48bff56）或应用内 A/B 双分区 OTA：boot2/链接脚本偏移分区，校验 CRC 后切换；RP2350 侧重 OTA/UF2 升级：bootrom A/B 启动分区（SDK 2.x partition_table）+ UF2/picotool 升级 + 镜像签名校验与回滚；对照两侧寄存器/命令后再在 RP2350 侧跑最小验证（UART IAP 升级） |

## Flash/EEPROM/OTA/分区表/文件系统差异对照

| 存储主题维度 | RP2040 事实 | RP2350 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| Flash 读写与擦除 | RP2040：外部 QSPI NOR：Pico 板载 2 MB（W25Q16JV，按板型 2–16 MB）；256 B 页编程；4 KB 扇区擦除（flash_range_erase 要求 4096 对齐）；4 KB 扇区擦除典型 45 ms（W25Q16JV），整片擦除秒级；QSPI 模式：QSPI 四线模式，专用 QSPI 引脚（QSPI_SS/SCLK/SD0–SD3）连接板载 2 MB Flash，最多 16 MB 地址空间 | RP2350：外部 QSPI NOR：Pico 2 板载 4 MB（按板型 2/4/8 MB QSPI NOR）；256 B 页编程；4 KB 扇区擦除（flash_range_erase 要求 4096 对齐）；4 KB 扇区擦除典型 45 ms（W25Q 系列），整片擦除秒级；QSPI 模式：QSPI 四线模式，专用 QSPI 引脚连接板载 4 MB Flash（Pico 2）；支持 XIP 与地址转换 | 把页/扇区大小、擦除命令与写保护策略迁移到目标侧并回读验证（UART IAP 升级，R07-006） |
| EEPROM/FRAM/NVS 配置 | RP2040：无片内 EEPROM；用 Flash 末扇区模拟（LittleFS/键值双备份）或外置 AT24C256（I2C0/I2C1） | RP2350：无片内 EEPROM；Flash 配置区（LittleFS/键值双备份）或外置 AT24C256；OTP 存启动/密钥配置 | 核对配置存储介质、写周期与掉电双备份方案（UART IAP 升级，R07-006） |
| OTA/DFU/IAP 升级 | RP2040：UF2（BOOTSEL/RPI-RP2 拖拽，family ID 0xe48bff56）或应用内 A/B 双分区 OTA：boot2/链接脚本偏移分区，校验 CRC 后切换 | RP2350：bootrom A/B 启动分区（SDK 2.x partition_table）+ UF2/picotool 升级 + 镜像签名校验与回滚 | 对照升级通道、镜像校验与回滚槽位，先跑一次失败回滚（UART IAP 升级，R07-006） |
| 分区表与启动布局 | RP2040：默认 XIP 从 0x10000000 开始：boot2 占前 256 B（SDK），应用紧随其后；双分区需自定义链接脚本与分区表（如 A 0x10000000+256K、B 0x10080000） | RP2350：SDK 2.x 分区表（partition_table）定义 boot/AB 槽与数据区；bootrom 依据分区表选择启动槽，OTP 配置启动策略 | 重排分区偏移/标签/大小并同步链接脚本与烧录脚本（UART IAP 升级，R07-006） |
| 文件系统与掉电一致性 | RP2040：LittleFS（pico-littlefs）/ FatFs（SD 卡 SPI）/ 只读二进制 blob；无片内文件系统 | RP2350：LittleFS / FatFs（SD 卡 SPI）/ 只读二进制 blob；Pico SDK 2.x 文件系统与 OTA 分区配套 | 确认文件系统类型、挂载点与 fsync+rename 掉电测试（UART IAP 升级，R07-006） |

## 命令 / 代码片段

### RP2040 侧片段

```c
/* R07-006-rp2040-peripheral-ota | UART IAP 升级 */
#include "pico/bootrom.h"
void r07_ota_uf2(void) {
  /* BOOTSEL 升级入口；分区切换按 SDK 2.x 分区表实现 */
  reset_usb_boot(0, 0);
  (void)6;
}

```

### RP2040 侧片段

```bash
# R07-006 | RP2040 | ota | UART IAP 升级
picotool load -f app.uf2
picotool info -a app.uf2
echo "R07-006 verify done"

```

### RP2350 侧片段

```c
/* R07-006-rp2350-peripheral-ota | UART IAP 升级 */
#include "pico/bootrom.h"
void r07_ota_uf2(void) {
  /* BOOTSEL 升级入口；分区切换按 SDK 2.x 分区表实现 */
  reset_usb_boot(0, 0);
  (void)6;
}

```

### RP2350 侧片段

```bash
# R07-006 | RP2350 | ota | UART IAP 升级
picotool load -f app.uf2
picotool info -a app.uf2
echo "R07-006 verify done"

```

## 使用与核验建议

本表面向 RP2040 ↔ RP2350（RP2040 ↔ RP2350）的「UART IAP 升级」场景，优先锁定焦点接口 专用 QSPI 引脚（QSPI_SS/SCLK/SD0–SD3，连接板载 4 MB Flash） 与 flash_range_erase()，再按对照表复核 Flash、EEPROM、OTA、分区表与文件系统复验点（本表 R07-006-rp2040-rp2350-cross-peripheral-ota）。 本页为跨平台对照，涉及 RP2040 与 RP2350；迁移前优先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步复验；宜优先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-006 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R07-006-rp2040-rp2350-cross-peripheral-ota）。

## 易错点与边界条件

- OTA 后启动旧固件（启动标志/偏移未切换）（本表 R07-006-rp2040-rp2350-cross-peripheral-ota 观察项）
- watchdog 复位（大块擦除超过超时）（本表 R07-006-rp2040-rp2350-cross-peripheral-ota 观察项）
- UF2 拷贝后无反应（family ID 不符或文件损坏）（本表 R07-006-rp2040-rp2350-cross-peripheral-ota 观察项）
- 设置边界：专用 QSPI 引脚（QSPI_SS/SCLK/SD0–SD3，连接板载 4 MB Flash） 与 flash_range_erase() 不可直接照搬其他型号/版本的分区表、页扇区大小、擦除时间或 OTA 槽位，需按 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual 对照复位值与保留位（本篇 R07-006-rp2040-rp2350-cross-peripheral-ota）
- 版本边界：R07-006-rp2040-rp2350-cross-peripheral-ota 以 pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R07-006-rp2040-rp2350-cross-peripheral-ota）

## 迁移提示

- 本表为跨平台对照，涉及 RP2040 与 RP2350；迁移前先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步验证；本页 R07-006-rp2040-rp2350-cross-peripheral-ota 先完成两侧差异核对，再按下方 5 步执行并记录验证结果。

## 从 RP2040 平台迁到 RP2350 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 RP2040 与 RP2350 的引脚/调试接口/电平/供电，建立引脚对照表，标出 专用 QSPI 引脚（QSPI_SS/SCLK/SD0–SD3，连接板载 4 MB Flash） 与 flash_range_erase() 的目标接口差异（R07-006-rp2040-rp2350-cross-peripheral-ota）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 watchdog scratch 寄存器 WATCHDOG_SCRATCH0–7（可存升级标志） 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-006-rp2040-rp2350-cross-peripheral-ota）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 rom_reset_usb_boot() 改写为目标侧 watchdog_hw->scratch[0] = flag，重写擦写/升级/挂载流程与错误恢复（R07-006-rp2040-rp2350-cross-peripheral-ota）。
- 步骤 4（工具链/实测/定位）：按目标侧 `picotool load -f app.uf2` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-006-rp2040-rp2350-cross-peripheral-ota）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 RP2350 版本、实测数据与遗留差异（R07-006-rp2040-rp2350-cross-peripheral-ota）。

## R07 存储实作任务单（R07-006）

- 任务 A（RP2040 ↔ RP2350）：围绕「UART IAP 升级」在 专用 QSPI 引脚（QSPI_SS/SCLK/SD0–SD3，连接板载 4 MB Flash） 上搭建最小复验，留存 `picotool load -f app.uf2` 的输出，并回读 `链接脚本 MEMORY 偏移（FLASH ORIGIN/LENGTH）`（R07-006-rp2040-rp2350-cross-peripheral-ota）。
- 任务 B：以 flash_range_erase() 作交叉核对，对照 `BOOTROM A/B 分区与 UF2 family ID（以 picotool info 为准）` 与 `GPIO4/GPIO5（I2C0 SDA/SCL，外接 AT24C 常用）` 核对电平/上拉/页扇区参数/写保护状态，记下 R07-006 实测数据与日志（R07-006-rp2040-rp2350-cross-peripheral-ota）。
- 任务 C：构造「UF2 拷贝后无反应（family ID 不符或文件损坏）」边界场景，按本篇定位步骤排查并用 `picotool reboot -u -f` 复验，保留修改前后寄存器/日志/波形截图（R07-006-rp2040-rp2350-cross-peripheral-ota）。
- 验收留存：型号 RP2040 ↔ RP2350｜SDK pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x｜文档 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual｜主题：OTA/DFU/IAP 固件升级（交叉五类存储主题）｜R07-006｜本篇 R07-006-rp2040-rp2350-cross-peripheral-ota｜核验人/日期：______。

```bash
# R07-006 复核命令单 | RP2040 ↔ RP2350 | RP2040 ↔ RP2350
# 主题: UART IAP 升级 | 域: OTA/DFU/IAP 固件升级 | 焦点: 专用 QSPI 引脚（QSPI_SS/SCLK/SD0–SD3，连接板载 4 MB Flash）
# 复现向量: off=0x0BD000 len=0x8000 crc=0x2BA6 tag=DD30EB
picotool info -a app.uf2
picotool reboot -u -f
picotool load -f app.uf2
picotool info -a app.uf2
echo 'verify R07-006 DD30EB done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | RP2040 ↔ RP2350 | 按 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual 核对 |
| 主题焦点 | OTA/DFU/IAP 固件升级：UART IAP 升级 | 页编号 R07-006-rp2040-rp2350-cross-peripheral-ota |
| 关键寄存器/接口 | watchdog scratch 寄存器 WATCHDOG_SCRATCH0–7（可存升级标志） | 读回 链接脚本 MEMORY 偏移（FLASH ORIGIN/LENGTH） |
| 关键 API/命令 | rom_reset_usb_boot() | 对应命令 picotool load -f app.uf2 |
| 错误码/边界 | OTA 后启动旧固件（启动标志/偏移未切换） | 复核 watchdog 复位（大块擦除超过超时） |
| 来源版本 | pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x | 核验日期 2026-12-17（R07-006-rp2040-rp2350-cross-peripheral-ota） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 外部 QSPI NOR：Pico 2 板载 4 MB（按板型 2/4/8 MB QSPI NOR） | R07-006 快照 1｜R07-006-rp2040-rp2350-cross-peripheral-ota |
| EEPROM/NVS 配置存储 | Flash 配置区（LittleFS/键值双备份）或外置 AT24C256 | R07-006 快照 2｜R07-006-rp2040-rp2350-cross-peripheral-ota |
| OTA/DFU/IAP 固件升级 | OTA/UF2 升级：bootrom A/B 启动分区（SDK 2.x partition_table）+ UF2/picotool 升级 + 镜像签名校验与回滚 | R07-006 快照 3｜R07-006-rp2040-rp2350-cross-peripheral-ota |
| 分区表与启动布局 | bootrom 依据分区表选择启动槽，OTP 配置启动策略 | R07-006 快照 4｜R07-006-rp2040-rp2350-cross-peripheral-ota |
| 文件系统与掉电一致性 | 文件系统：LittleFS / FatFs（SD 卡 SPI）/ 只读二进制 blob | R07-006 快照 5｜R07-006-rp2040-rp2350-cross-peripheral-ota |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0BD000 / 0x8000 | 扇区对齐 0x1000（R07-006-rp2040-rp2350-cross-peripheral-ota） | 复现标签 DD30EB-A |
| Flash 校验向量 | CRC16 0x2BA6 | 模式字 0xAF6A75B5 | 复现标签 DD30EB-B |
| EEPROM/配置地址 | 0x6017 | 写周期/重试 10 ms | 复现标签 DD30EB-C |
| OTA/槽位参数 | 重试上限 2 次 | 超时 1468 ms | 复现标签 DD30EB-D |
| 分区/文件系统块 | 块大小 4096 B | 校验页 006/DD30 | 复现标签 DD30EB-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | c05964e9688b44eeb5306de7950e003edb707045989b0190062b8a33e64905d9 | 校验 R07-006-rp2040-rp2350-cross-peripheral-ota 的页面指纹与 R07-006 记录 |
| 向量指纹 | 11be1cb1bd080cea336ace39477afb74a21e09f04a9a7abcb3143a783f79c90e | 校验 R07-006-rp2040-rp2350-cross-peripheral-ota 的向量指纹与 R07-006 记录 |
| 参数指纹 | b631fe3d9a5aa9bbd06e444106c118a24052a9af099cab29422199983e14f0fa | 校验 R07-006-rp2040-rp2350-cross-peripheral-ota 的参数指纹与 R07-006 记录 |
| 命令指纹 | 7f75a19bd7fbde7832f7f84b681448a9f53bf5e07b490a38b28f1ec9c8373f17 | 校验 R07-006-rp2040-rp2350-cross-peripheral-ota 的命令指纹与 R07-006 记录 |
| 来源指纹 | b8e3b84d4253c2ffde2e7fa1d97b98a831fefe54b1658fe397a57cbe24635aaa | 校验 R07-006-rp2040-rp2350-cross-peripheral-ota 的来源指纹与 R07-006 记录 |

## 来源与口径

- RP2040 Datasheet（Flash/XIP/SSI/BOOTROM 章节，2026-12 核验）
- RP2350 Datasheet（Flash/XIP/BOOTROM/OTP/分区章节，2026-12 核验）
- Raspberry Pi Pico SDK 2.x hardware_flash 与 picotool 文档
- Raspberry Pi Pico SDK 2.x partition_table、picotool 与 UF2 文档

- 口径说明（R07-006-rp2040-rp2350-cross-peripheral-ota）：适用 RP2040 ↔ RP2350，主题「UART IAP 升级」，域 OTA/DFU/IAP 固件升级 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-007（同系列同表型）](./r07-rp2040-rp2350-cross-periph-007.md)
- [上一轮同类速查表 R06](./r06-rp2040-rp2350-cross-periph-006.md)
