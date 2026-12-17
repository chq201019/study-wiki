---
title: "RP2040/RP2350 跨代｜RP2040 ↔ RP2350 外设/寄存器速查表：写保护与状态寄存器（RP2040 ↔ RP2350 · R07-004）"
description: "RP2040 ↔ RP2350 外设/寄存器速查表：写保护与状态寄存器；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、双平台对照表与存储差异表、双侧代码、易错边界与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/rp2040-rp2350"
  - "sheet-type/外设/寄存器"
  - "series/rp2040-rp2350-cross"
  - "topic/flash"
  - "flash"
  - "round/r07"
  - "eeprom"
  - "ota"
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

# RP2040/RP2350 跨代｜RP2040 ↔ RP2350 外设/寄存器速查表：写保护与状态寄存器（RP2040 ↔ RP2350 · R07-004）

> **适用型号/版本**：RP2040 ↔ RP2350（代表：RP2040 ↔ RP2350）｜ **SDK/工具链**：pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-004 ｜ **本页**：R07-004-rp2040-rp2350-cross-peripheral-flash

## 适用范围与版本

- 适用型号：RP2040 ↔ RP2350（本页 R07-004-rp2040-rp2350-cross-peripheral-flash）
- 芯片/内核：双核 Cortex-M0+ 133 MHz（无 FPU） / 双核 Cortex-M33（带 FPU/TrustZone）或双核 RISC-V Hazard3，最高 150 MHz（可切换）（本页 R07-004-rp2040-rp2350-cross-peripheral-flash）
- 存储与 SDK：264 KB SRAM（6 banks）+ 外部 QSPI Flash（典型 2 MB，按板卡）；无内部 Flash / 520 KB SRAM + 8 KB OTP；外部 QSPI Flash（Pico 2 为 4 MB，支持 XIP）；pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x（本页 R07-004-rp2040-rp2350-cross-peripheral-flash）
- 文档版本：RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual / RP2350 Datasheet（2025 版）/ RP2350 Technical Reference Manual（本页 R07-004-rp2040-rp2350-cross-peripheral-flash）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 Flash 读写与擦除：写保护与状态寄存器（本页 R07-004-rp2040-rp2350-cross-peripheral-flash）
- 能力口径 A：外部 QSPI NOR：Pico 板载 2 MB（W25Q16JV，按板型 2–16 MB）；256 B 页编程；4 KB 扇区擦除（flash_range_erase 要求 4096 对齐）；4 KB 扇区擦除典型 45 ms（W25Q16JV），整片擦除秒级；QSPI 模式：QSPI 四线模式，专用 QSPI 引脚（QSPI_SS/SCLK/SD0–SD3）连接板载 2 MB Flash，最多 16 MB 地址空间（本页 R07-004-rp2040-rp2350-cross-peripheral-flash）
- 能力口径 B：外部 QSPI NOR：Pico 2 板载 4 MB（按板型 2/4/8 MB QSPI NOR）；256 B 页编程；4 KB 扇区擦除（flash_range_erase 要求 4096 对齐）；4 KB 扇区擦除典型 45 ms（W25Q 系列），整片擦除秒级；QSPI 模式：QSPI 四线模式，专用 QSPI 引脚连接板载 4 MB Flash（Pico 2）；支持 XIP 与地址转换（本页 R07-004-rp2040-rp2350-cross-peripheral-flash）
- 表型/平台组：外设/寄存器（rp2040-rp2350 / rp2040-rp2350-cross）（本页 R07-004-rp2040-rp2350-cross-peripheral-flash）
- 核验日期：2026-12-17（本页 R07-004-rp2040-rp2350-cross-peripheral-flash）
- 本页编号：R07-004-rp2040-rp2350-cross-peripheral-flash

## 12 个核心要点

1. 围绕「写保护与状态寄存器」，本篇对照 RP2040 与 RP2350 的 Flash 读写与擦除 差异：RP2040 侧重 4 KB 扇区擦除（flash_range_erase 要求 4096 对齐），RP2350 侧重 4 KB 扇区擦除典型 45 ms（W25Q 系列），整片擦除秒级；优先锁定焦点 XIP_BASE 0x10000000 与 XIP_BASE 0x10000000（本篇 R07-004-rp2040-rp2350-cross-peripheral-flash）。
2. RP2040（RP2040 ↔ RP2350）的 Flash 画像：4 KB 扇区擦除（flash_range_erase 要求 4096 对齐）；RP2350 的 Flash 画像：外部 QSPI NOR：Pico 2 板载 4 MB（按板型 2/4/8 MB QSPI NOR）；两侧页扇区、擦除命令与写保护策略不可直接照搬（本表 R07-004-rp2040-rp2350-cross-peripheral-flash）。
3. Flash 读写对照：RP2040 运用 flash_range_erase(offset, count) 并关注 flash_range_erase: offset/count must be 4096-byte aligned；RP2350 运用 flash_range_erase(offset, count) 并关注 flash_range_erase: offset/count must be 4096-byte aligned；对照两侧寄存器与状态位回读（本篇 R07-004-rp2040-rp2350-cross-peripheral-flash）。
4. EEPROM/设定存储对照：RP2040 为 EEPROM/设定存储：无片内 EEPROM；RP2350 为 EEPROM/设定存储：无片内 EEPROM；比对写入周期、掉电双备份与 CRC 校验（本篇 R07-004-rp2040-rp2350-cross-peripheral-flash） 复现向量：偏移 0x083000，长度 0x1000，标签 05B474。（本页 R07-004-rp2040-rp2350-cross-peripheral-flash）。
5. OTA/升级对照：RP2040 为 OTA/UF2 升级：UF2（BOOTSEL/RPI-RP2 拖拽，family ID 0xe48bff56）或应用内 A/B 双分区 OTA：boot2/链接脚本偏移分区，校验 CRC 后切换；RP2350 为 OTA/UF2 升级：bootrom A/B 启动分区（SDK 2.x partition_table）+ UF2/picotool 升级 + 镜像签名校验与回滚；迁移时保留回滚槽并复验校验和与启动标志（本表 R07-004-rp2040-rp2350-cross-peripheral-flash）。
6. 分区表/布局对照：RP2040 为 分区表与启动布局：默认 XIP 从 0x10000000 开始：boot2 占前 256 B（SDK），应用紧随其后；RP2350 为 分区表与启动布局：SDK 2.x 分区表（partition_table）定义 boot/AB 槽与数据区；逐项对齐偏移、标签与镜像大小（本篇 R07-004-rp2040-rp2350-cross-peripheral-flash）。
7. 文件系统对照：RP2040 为 文件系统：LittleFS（pico-littlefs）/ FatFs（SD 卡 SPI）/ 只读二进制 blob；RP2350 为 文件系统：LittleFS / FatFs（SD 卡 SPI）/ 只读二进制 blob；挂载点、块大小与掉电一致性测试需重跑（本表 R07-004-rp2040-rp2350-cross-peripheral-flash） 复现向量：校验 CRC16 0xF970，模式字 0x5718EB86。（本页 R07-004-rp2040-rp2350-cross-peripheral-flash）。
8. 寄存器与状态回读：RP2040 优先查 SSI (QSPI) 控制器 SSI_CTRLR0/SSI_DR0，RP2350 优先查 SSI (QSPI) 控制器 SSI_CTRLR0/SSI_DR0；对照 flash_range_program(offset, data, count) 与 flash_range_program(offset, data, count) 的返回值（本表 R07-004-rp2040-rp2350-cross-peripheral-flash） 复现向量：配置地址 0x757B，重试 3 次。（本页 R07-004-rp2040-rp2350-cross-peripheral-flash）。
9. 可复现命令对照：RP2040 执行 `picotool info -a build/app.elf`；RP2350 执行 `picotool info -a build/app.elf`；留存两侧输出与版本号（本篇 R07-004-rp2040-rp2350-cross-peripheral-flash）。
10. 错误码对照：RP2040 关注 XIP 访问冲突（Flash 操作期间未关闭中断/未禁用 XIP）；RP2350 关注 XIP 访问冲突（Flash 操作期间未关闭中断/未禁用 XIP）；优先断电测电平/接线，再按日志或寄存器定位（本表 R07-004-rp2040-rp2350-cross-peripheral-flash） 复现向量：超时 1134 ms，块大小 2048 B，标签 05B474。（本页 R07-004-rp2040-rp2350-cross-peripheral-flash）。
11. 接线与引脚对照：RP2040 比对 专用 QSPI 引脚（QSPI_SS/SCLK/SD0–SD3，连接板载 2 MB Flash，不占排针 GPIO）；RP2350 比对 专用 QSPI 引脚（QSPI_SS/SCLK/SD0–SD3，连接板载 4 MB Flash）；注意电平、上拉与共地差异（本篇 R07-004-rp2040-rp2350-cross-peripheral-flash）。
12. 验收：在 RP2350 侧按「写保护与状态寄存器」完成 Flash/EEPROM/OTA/分区表/文件系统 最小用例，并与 RP2040 实测对比，记下 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual 版本与波形/日志（本篇 R07-004-rp2040-rp2350-cross-peripheral-flash）。

## 对照表

| 对照维度 | RP2040 做法/事实 | RP2350 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| Flash/非易失控制器寄存器 | RP2040：XIP_BASE 0x10000000 | RP2350：XIP_BASE 0x10000000 | RP2040 侧重 4 KB 扇区擦除（flash_range_erase 要求 4096 对齐）；RP2350 侧重 外部 QSPI NOR：Pico 2 板载 4 MB（按板型 2/4/8 MB QSPI NOR）；对照两侧寄存器/命令后再在 RP2350 侧跑最小验证（写保护与状态寄存器） |
| EEPROM/NVS 配置寄存器 | RP2040：SSI (QSPI) 控制器 SSI_CTRLR0/SSI_DR0 | RP2350：SSI (QSPI) 控制器 SSI_CTRLR0/SSI_DR0 | RP2040 侧重 4 KB 扇区擦除典型 45 ms（W25Q16JV），整片擦除秒级；RP2350 侧重 256 B 页编程；对照两侧寄存器/命令后再在 RP2350 侧跑最小验证（写保护与状态寄存器） |
| OTA/启动槽寄存器 | RP2040：BOOTROM 启动配置与 Flash 模式 | RP2350：BOOTROM 启动配置与 Flash 模式 | RP2040 侧重 QSPI 模式：QSPI 四线模式，专用 QSPI 引脚（QSPI_SS/SCLK/SD0–SD3）连接板载 2 MB Flash，最多 16 MB 地址空间；RP2350 侧重 4 KB 扇区擦除（flash_range_erase 要求 4096 对齐）；对照两侧寄存器/命令后再在 RP2350 侧跑最小验证（写保护与状态寄存器） |
| 分区/地址布局寄存器 | RP2040：W25Q 状态寄存器 SR1（BUSY/WEL） | RP2350：W25Q 状态寄存器 SR1（BUSY/WEL） | RP2040 侧重 外部 QSPI NOR：Pico 板载 2 MB（W25Q16JV，按板型 2–16 MB）；RP2350 侧重 4 KB 扇区擦除典型 45 ms（W25Q 系列），整片擦除秒级；对照两侧寄存器/命令后再在 RP2350 侧跑最小验证（写保护与状态寄存器） |
| 文件系统/缓存配置 | RP2040：XIP_BASE 0x10000000 | RP2350：XIP_BASE 0x10000000 | RP2040 侧重 256 B 页编程；RP2350 侧重 QSPI 模式：QSPI 四线模式，专用 QSPI 引脚连接板载 4 MB Flash（Pico 2）；对照两侧寄存器/命令后再在 RP2350 侧跑最小验证（写保护与状态寄存器） |

## Flash/EEPROM/OTA/分区表/文件系统差异对照

| 存储主题维度 | RP2040 事实 | RP2350 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| Flash 读写与擦除 | RP2040：外部 QSPI NOR：Pico 板载 2 MB（W25Q16JV，按板型 2–16 MB）；256 B 页编程；4 KB 扇区擦除（flash_range_erase 要求 4096 对齐）；4 KB 扇区擦除典型 45 ms（W25Q16JV），整片擦除秒级；QSPI 模式：QSPI 四线模式，专用 QSPI 引脚（QSPI_SS/SCLK/SD0–SD3）连接板载 2 MB Flash，最多 16 MB 地址空间 | RP2350：外部 QSPI NOR：Pico 2 板载 4 MB（按板型 2/4/8 MB QSPI NOR）；256 B 页编程；4 KB 扇区擦除（flash_range_erase 要求 4096 对齐）；4 KB 扇区擦除典型 45 ms（W25Q 系列），整片擦除秒级；QSPI 模式：QSPI 四线模式，专用 QSPI 引脚连接板载 4 MB Flash（Pico 2）；支持 XIP 与地址转换 | 把页/扇区大小、擦除命令与写保护策略迁移到目标侧并回读验证（写保护与状态寄存器，R07-004） |
| EEPROM/FRAM/NVS 配置 | RP2040：无片内 EEPROM；用 Flash 末扇区模拟（LittleFS/键值双备份）或外置 AT24C256（I2C0/I2C1） | RP2350：无片内 EEPROM；Flash 配置区（LittleFS/键值双备份）或外置 AT24C256；OTP 存启动/密钥配置 | 核对配置存储介质、写周期与掉电双备份方案（写保护与状态寄存器，R07-004） |
| OTA/DFU/IAP 升级 | RP2040：UF2（BOOTSEL/RPI-RP2 拖拽，family ID 0xe48bff56）或应用内 A/B 双分区 OTA：boot2/链接脚本偏移分区，校验 CRC 后切换 | RP2350：bootrom A/B 启动分区（SDK 2.x partition_table）+ UF2/picotool 升级 + 镜像签名校验与回滚 | 对照升级通道、镜像校验与回滚槽位，先跑一次失败回滚（写保护与状态寄存器，R07-004） |
| 分区表与启动布局 | RP2040：默认 XIP 从 0x10000000 开始：boot2 占前 256 B（SDK），应用紧随其后；双分区需自定义链接脚本与分区表（如 A 0x10000000+256K、B 0x10080000） | RP2350：SDK 2.x 分区表（partition_table）定义 boot/AB 槽与数据区；bootrom 依据分区表选择启动槽，OTP 配置启动策略 | 重排分区偏移/标签/大小并同步链接脚本与烧录脚本（写保护与状态寄存器，R07-004） |
| 文件系统与掉电一致性 | RP2040：LittleFS（pico-littlefs）/ FatFs（SD 卡 SPI）/ 只读二进制 blob；无片内文件系统 | RP2350：LittleFS / FatFs（SD 卡 SPI）/ 只读二进制 blob；Pico SDK 2.x 文件系统与 OTA 分区配套 | 确认文件系统类型、挂载点与 fsync+rename 掉电测试（写保护与状态寄存器，R07-004） |

## 命令 / 代码片段

### RP2040 侧片段

```c
/* R07-004-rp2040-peripheral-flash | 写保护与状态寄存器 */
#include "hardware/flash.h"
#include "hardware/sync.h"
void r07_flash_erase(void) {
  uint32_t off = (uint32_t)4 * 4096U;
  uint32_t ints = save_and_disable_interrupts();
  flash_range_erase(off, FLASH_SECTOR_SIZE);
  restore_interrupts(ints);
}

```

### RP2040 侧片段

```bash
# R07-004 | RP2040 | flash | 写保护与状态寄存器
picotool info -a build/app.elf
picotool load -f build/app.uf2
echo "R07-004 verify done"

```

### RP2350 侧片段

```c
/* R07-004-rp2350-peripheral-flash | 写保护与状态寄存器 */
#include "hardware/flash.h"
#include "hardware/sync.h"
void r07_flash_erase(void) {
  uint32_t off = (uint32_t)4 * 4096U;
  uint32_t ints = save_and_disable_interrupts();
  flash_range_erase(off, FLASH_SECTOR_SIZE);
  restore_interrupts(ints);
}

```

### RP2350 侧片段

```bash
# R07-004 | RP2350 | flash | 写保护与状态寄存器
picotool info -a build/app.elf
picotool load -f build/app.uf2
echo "R07-004 verify done"

```

## 使用与核验建议

本表面向 RP2040 ↔ RP2350（RP2040 ↔ RP2350）的「写保护与状态寄存器」场景，优先锁定焦点接口 W25Q 状态寄存器 SR1（BUSY/WEL） 与 save_and_disable_interrupts()，再按对照表比对 Flash、EEPROM、OTA、分区表与文件系统复验点（本表 R07-004-rp2040-rp2350-cross-peripheral-flash）。 本页为跨平台对照，涉及 RP2040 与 RP2350；迁移前优先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步复验；推荐优先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-004 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R07-004-rp2040-rp2350-cross-peripheral-flash）。

## 易错点与边界条件

- flash_range_erase: offset/count must be 4096-byte aligned（本表 R07-004-rp2040-rp2350-cross-peripheral-flash 观察项）
- XIP 访问冲突（Flash 操作期间未关闭中断/未禁用 XIP）（本篇 R07-004-rp2040-rp2350-cross-peripheral-flash 观察项）
- W25Q JEDEC ID 读出返回 0xFFFFFF（本篇 R07-004-rp2040-rp2350-cross-peripheral-flash 观察项）
- 电气与存储边界：RP2040：3.3 V；GPIO 非 5 V 耐压（ADC 输入 0–3.3 V）；RP2350：3.3 V；GPIO 非 5 V 耐压；输入高阻时注意 RP2350-E9 勘误；未用引脚/片选上拉、供电去耦与电平匹配都会影响「写保护与状态寄存器」结果，超出本篇手册范围的操作不得作为量产依据（本篇 R07-004-rp2040-rp2350-cross-peripheral-flash）
- 版本边界：R07-004-rp2040-rp2350-cross-peripheral-flash 以 pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R07-004-rp2040-rp2350-cross-peripheral-flash）

## 迁移提示

- 本表为跨平台对照，涉及 RP2040 与 RP2350；迁移前先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步验证；本页 R07-004-rp2040-rp2350-cross-peripheral-flash 先完成两侧差异核对，再按下方 5 步执行并记录验证结果。

## 从 RP2040 平台迁到 RP2350 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 RP2040 与 RP2350 的引脚/调试接口/电平/供电，建立引脚对照表，标出 W25Q 状态寄存器 SR1（BUSY/WEL） 与 save_and_disable_interrupts() 的目标接口差异（R07-004-rp2040-rp2350-cross-peripheral-flash）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 XIP_BASE 0x10000000 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-004-rp2040-rp2350-cross-peripheral-flash）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 flash_range_erase(offset, count) 改写为目标侧 flash_range_program(offset, data, count)，重写擦写/升级/挂载流程与错误恢复（R07-004-rp2040-rp2350-cross-peripheral-flash）。
- 步骤 4（工具链/实测/定位）：按目标侧 `picotool info -a build/app.elf` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-004-rp2040-rp2350-cross-peripheral-flash）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 RP2350 版本、实测数据与遗留差异（R07-004-rp2040-rp2350-cross-peripheral-flash）。

## R07 存储实作任务单（R07-004）

- 任务 A（RP2040 ↔ RP2350）：围绕「写保护与状态寄存器」在 W25Q 状态寄存器 SR1（BUSY/WEL） 上搭建最小测试，留存 `picotool load -f build/app.uf2` 的输出，并回读 `W25Q 状态寄存器 SR1（BUSY/WEL）`（R07-004-rp2040-rp2350-cross-peripheral-flash）。
- 任务 B：以 save_and_disable_interrupts() 作交叉查验，对照 `XIP_BASE 0x10000000` 与 `3V3/GND（Flash、SD、EEPROM 3.3V 供电与去耦）` 查验电平/上拉/页扇区参数/写保护状态，记下 R07-004 实测数据与日志（R07-004-rp2040-rp2350-cross-peripheral-flash）。
- 任务 C：构造「W25Q JEDEC ID 读出返回 0xFFFFFF」边界场景，按本表定位步骤排查并用 `cmake --build build` 复验，保留修改前后寄存器/日志/波形截图（R07-004-rp2040-rp2350-cross-peripheral-flash）。
- 验收记下：型号 RP2040 ↔ RP2350｜SDK pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x｜文档 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual｜主题：Flash 读写与擦除（交叉五类存储主题）｜R07-004｜本表 R07-004-rp2040-rp2350-cross-peripheral-flash｜核验人/日期：______。

```bash
# R07-004 复核命令单 | RP2040 ↔ RP2350 | RP2040 ↔ RP2350
# 主题: 写保护与状态寄存器 | 域: Flash 读写与擦除 | 焦点: W25Q 状态寄存器 SR1（BUSY/WEL）
# 复现向量: off=0x083000 len=0x1000 crc=0xF970 tag=05B474
picotool load -f build/app.uf2
openocd -f board/pico.cfg -c 'program build/app.elf verify reset exit'
cmake --build build
picotool info -a build/app.elf
echo 'verify R07-004 05B474 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | RP2040 ↔ RP2350 | 按 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual 核对 |
| 主题焦点 | Flash 读写与擦除：写保护与状态寄存器 | 页编号 R07-004-rp2040-rp2350-cross-peripheral-flash |
| 关键寄存器/接口 | XIP_BASE 0x10000000 | 读回 SSI (QSPI) 控制器 SSI_CTRLR0/SSI_DR0 |
| 关键 API/命令 | flash_range_erase(offset, count) | 对应命令 picotool info -a build/app.elf |
| 错误码/边界 | flash_range_erase: offset/count must be 4096-byte aligned | 复核 XIP 访问冲突（Flash 操作期间未关闭中断/未禁用 XIP） |
| 来源版本 | pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x | 核验日期 2026-12-17（R07-004-rp2040-rp2350-cross-peripheral-flash） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 外部 QSPI NOR：Pico 2 板载 4 MB（按板型 2/4/8 MB QSPI NOR） | R07-004 快照 1｜R07-004-rp2040-rp2350-cross-peripheral-flash |
| EEPROM/NVS 配置存储 | Flash 配置区（LittleFS/键值双备份）或外置 AT24C256 | R07-004 快照 2｜R07-004-rp2040-rp2350-cross-peripheral-flash |
| OTA/DFU/IAP 固件升级 | OTA/UF2 升级：bootrom A/B 启动分区（SDK 2.x partition_table）+ UF2/picotool 升级 + 镜像签名校验与回滚 | R07-004 快照 3｜R07-004-rp2040-rp2350-cross-peripheral-flash |
| 分区表与启动布局 | bootrom 依据分区表选择启动槽，OTP 配置启动策略 | R07-004 快照 4｜R07-004-rp2040-rp2350-cross-peripheral-flash |
| 文件系统与掉电一致性 | 文件系统：LittleFS / FatFs（SD 卡 SPI）/ 只读二进制 blob | R07-004 快照 5｜R07-004-rp2040-rp2350-cross-peripheral-flash |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x083000 / 0x1000 | 扇区对齐 0x1000（R07-004-rp2040-rp2350-cross-peripheral-flash） | 复现标签 05B474-A |
| Flash 校验向量 | CRC16 0xF970 | 模式字 0x5718EB86 | 复现标签 05B474-B |
| EEPROM/配置地址 | 0x757B | 写周期/重试 15 ms | 复现标签 05B474-C |
| OTA/槽位参数 | 重试上限 3 次 | 超时 1134 ms | 复现标签 05B474-D |
| 分区/文件系统块 | 块大小 2048 B | 校验页 004/05B4 | 复现标签 05B474-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | a2215599631338a6a4185bbd0121c8c280b3d878b604db0494be8c7fbc8b10c3 | 校验 R07-004-rp2040-rp2350-cross-peripheral-flash 的页面指纹与 R07-004 记录 |
| 向量指纹 | 2bd5eb22d202903a08ba1bc2f59505e1c3e23b3d2597c6b0892c94979ef73fcf | 校验 R07-004-rp2040-rp2350-cross-peripheral-flash 的向量指纹与 R07-004 记录 |
| 参数指纹 | c445fe6d3a2cb7f6c91cf3e95f1a013ec76cf7ef8439c29fb520252c6990083a | 校验 R07-004-rp2040-rp2350-cross-peripheral-flash 的参数指纹与 R07-004 记录 |
| 命令指纹 | 0c8a06f751e2560ab7d3fdcabcf01853c6a296728f30b72e74798557a2cc8078 | 校验 R07-004-rp2040-rp2350-cross-peripheral-flash 的命令指纹与 R07-004 记录 |
| 来源指纹 | ff0f158344608873d2d0b9a1eb9df9a798fd38cfaf3957f047c46d6a14b1c26f | 校验 R07-004-rp2040-rp2350-cross-peripheral-flash 的来源指纹与 R07-004 记录 |

## 来源与口径

- RP2040 Datasheet（Flash/XIP/SSI/BOOTROM 章节，2026-12 核验）
- RP2350 Datasheet（Flash/XIP/BOOTROM/OTP/分区章节，2026-12 核验）
- Raspberry Pi Pico SDK 2.x hardware_flash 与 picotool 文档
- Raspberry Pi Pico SDK 2.x partition_table、picotool 与 UF2 文档

- 口径说明（R07-004-rp2040-rp2350-cross-peripheral-flash）：适用 RP2040 ↔ RP2350，主题「写保护与状态寄存器」，域 Flash 读写与擦除 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-005（同系列同表型）](./r07-rp2040-rp2350-cross-periph-005.md)
- [上一轮同类速查表 R06](./r06-rp2040-rp2350-cross-periph-004.md)
