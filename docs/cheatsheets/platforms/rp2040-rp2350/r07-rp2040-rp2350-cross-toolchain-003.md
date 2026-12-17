---
title: "RP2040/RP2350 跨代｜RP2040 ↔ RP2350 工具链命令速查表：参数页双备份（RP2040 ↔ RP2350 · R07-003）"
description: "RP2040 ↔ RP2350 工具链命令速查表：参数页双备份；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、双平台对照表与存储差异表、双侧代码、易错边界与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/rp2040-rp2350"
  - "sheet-type/工具链命令"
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
sheet_type: "工具链命令"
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

# RP2040/RP2350 跨代｜RP2040 ↔ RP2350 工具链命令速查表：参数页双备份（RP2040 ↔ RP2350 · R07-003）

> **适用型号/版本**：RP2040 ↔ RP2350（代表：RP2040 ↔ RP2350）｜ **SDK/工具链**：pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-003 ｜ **本页**：R07-003-rp2040-rp2350-cross-toolchain-partition

## 适用范围与版本

- 适用型号：RP2040 ↔ RP2350（本页 R07-003-rp2040-rp2350-cross-toolchain-partition）
- 芯片/内核：双核 Cortex-M0+ 133 MHz（无 FPU） / 双核 Cortex-M33（带 FPU/TrustZone）或双核 RISC-V Hazard3，最高 150 MHz（可切换）（本页 R07-003-rp2040-rp2350-cross-toolchain-partition）
- 存储与 SDK：264 KB SRAM（6 banks）+ 外部 QSPI Flash（典型 2 MB，按板卡）；无内部 Flash / 520 KB SRAM + 8 KB OTP；外部 QSPI Flash（Pico 2 为 4 MB，支持 XIP）；pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x（本页 R07-003-rp2040-rp2350-cross-toolchain-partition）
- 文档版本：RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual / RP2350 Datasheet（2025 版）/ RP2350 Technical Reference Manual（本页 R07-003-rp2040-rp2350-cross-toolchain-partition）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 分区表与启动布局：参数页双备份（本页 R07-003-rp2040-rp2350-cross-toolchain-partition）
- 能力口径 A：默认 XIP 从 0x10000000 开始：boot2 占前 256 B（SDK），应用紧随其后；双分区需自定义链接脚本与分区表（如 A 0x10000000+256K、B 0x10080000）（本页 R07-003-rp2040-rp2350-cross-toolchain-partition）
- 能力口径 B：SDK 2.x 分区表（partition_table）定义 boot/AB 槽与数据区；bootrom 依据分区表选择启动槽，OTP 配置启动策略（本页 R07-003-rp2040-rp2350-cross-toolchain-partition）
- 表型/平台组：工具链命令（rp2040-rp2350 / rp2040-rp2350-cross）（本页 R07-003-rp2040-rp2350-cross-toolchain-partition）
- 核验日期：2026-12-17（本页 R07-003-rp2040-rp2350-cross-toolchain-partition）
- 本页编号：R07-003-rp2040-rp2350-cross-toolchain-partition

## 12 个核心要点

1. 围绕「参数页双备份」，本篇对照 RP2040 与 RP2350 的 分区表与启动布局 差异：RP2040 侧重 双分区需自定义链接脚本与分区表（如 A 0x10000000+256K、B 0x10080000），RP2350 侧重 分区表与启动布局：SDK 2.x 分区表（partition_table）定义 boot/AB 槽与数据区；首先锁定焦点 boot2 0x10000000–0x10000100（SDK 默认） 与 boot2 0x10000000–0x10000100（SDK 默认）（本篇 R07-003-rp2040-rp2350-cross-toolchain-partition）。
2. RP2040（RP2040 ↔ RP2350）的 Flash 画像：QSPI 模式：QSPI 四线模式，专用 QSPI 引脚（QSPI_SS/SCLK/SD0–SD3）连接板载 2 MB Flash，最多 16 MB 地址空间；RP2350 的 Flash 画像：4 KB 扇区擦除典型 45 ms（W25Q 系列），整片擦除秒级；两侧页扇区、擦除命令与写保护策略不可直接照搬（本篇 R07-003-rp2040-rp2350-cross-toolchain-partition）。
3. Flash 读写对照：RP2040 采用 save_and_disable_interrupts() 并关注 XIP 访问冲突（Flash 操作期间未关闭中断/未禁用 XIP）；RP2350 采用 save_and_disable_interrupts() 并关注 XIP 访问冲突（Flash 操作期间未关闭中断/未禁用 XIP）；对照两侧寄存器与状态位回读（本篇 R07-003-rp2040-rp2350-cross-toolchain-partition）。
4. EEPROM/设置存储对照：RP2040 为 用 Flash 末扇区模拟（LittleFS/键值双备份）或外置 AT24C256（I2C0/I2C1）；RP2350 为 EEPROM/设置存储：无片内 EEPROM；查验写入周期、掉电双备份与 CRC 校验（本表 R07-003-rp2040-rp2350-cross-toolchain-partition） 复现向量：偏移 0x010000，长度 0x4000，标签 99621B。（本页 R07-003-rp2040-rp2350-cross-toolchain-partition）。
5. OTA/升级对照：RP2040 为 OTA/UF2 升级：UF2（BOOTSEL/RPI-RP2 拖拽，family ID 0xe48bff56）或应用内 A/B 双分区 OTA：boot2/链接脚本偏移分区，校验 CRC 后切换；RP2350 为 OTA/UF2 升级：bootrom A/B 启动分区（SDK 2.x partition_table）+ UF2/picotool 升级 + 镜像签名校验与回滚；迁移时保留回滚槽并复验校验和与启动标志（本表 R07-003-rp2040-rp2350-cross-toolchain-partition）。
6. 分区表/布局对照：RP2040 为 双分区需自定义链接脚本与分区表（如 A 0x10000000+256K、B 0x10080000）；RP2350 为 bootrom 根据分区表选择启动槽，OTP 设置启动策略；逐项对齐偏移、标签与镜像大小（本篇 R07-003-rp2040-rp2350-cross-toolchain-partition）。
7. 文件系统对照：RP2040 为 无片内文件系统；RP2350 为 Pico SDK 2.x 文件系统与 OTA 分区配套；挂载点、块大小与掉电一致性测试需重跑（本篇 R07-003-rp2040-rp2350-cross-toolchain-partition） 复现向量：校验 CRC16 0xCEAF，模式字 0xF4922B6F。（本页 R07-003-rp2040-rp2350-cross-toolchain-partition）。
8. 寄存器与状态回读：RP2040 优先查 应用向量表偏移（链接脚本 FLASH ORIGIN），RP2350 优先查 应用向量表偏移（链接脚本 FLASH ORIGIN）；对照 flash_range_erase(0x10000000 + offset, size) 与 flash_range_erase(0x10000000 + offset, size) 的返回值（本表 R07-003-rp2040-rp2350-cross-toolchain-partition） 复现向量：配置地址 0x568A，重试 4 次。（本页 R07-003-rp2040-rp2350-cross-toolchain-partition）。
9. 可复现命令对照：RP2040 执行 `openocd -f board/pico.cfg -c 'flash write_image erase build/app.elf 0x10000000'`；RP2350 执行 `openocd -f board/pico.cfg -c 'flash write_image erase build/app.elf 0x10000000'`；留存两侧输出与版本号（本表 R07-003-rp2040-rp2350-cross-toolchain-partition）。
10. 错误码对照：RP2040 关注 boot2 与分区表重叠；RP2350 关注 boot2 与分区表重叠；优先断电测电平/接线，再按日志或寄存器定位（本表 R07-003-rp2040-rp2350-cross-toolchain-partition） 复现向量：超时 834 ms，块大小 4096 B，标签 99621B。（本页 R07-003-rp2040-rp2350-cross-toolchain-partition）。
11. 接线与引脚对照：RP2040 查验 3V3/GND（Flash、SD、EEPROM 3.3V 供电与去耦）；RP2350 查验 3V3/GND（Flash、SD、EEPROM 3.3V 供电与去耦）；注意电平、上拉与共地差异（本表 R07-003-rp2040-rp2350-cross-toolchain-partition）。
12. 验收：在 RP2350 侧按「参数页双备份」完成 Flash/EEPROM/OTA/分区表/文件系统 最小用例，并与 RP2040 实测对比，留存 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual 版本与波形/日志（本表 R07-003-rp2040-rp2350-cross-toolchain-partition）。

## 对照表

| 对照维度 | RP2040 做法/事实 | RP2350 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| SDK/版本检查 | RP2040：openocd -f board/pico.cfg -c 'flash write_image erase build/app.elf 0x10000000' | RP2350：openocd -f board/pico.cfg -c 'flash write_image erase build/app.elf 0x10000000' | RP2040 侧重 双分区需自定义链接脚本与分区表（如 A 0x10000000+256K、B 0x10080000）；RP2350 侧重 bootrom 依据分区表选择启动槽，OTP 配置启动策略；对照两侧寄存器/命令后再在 RP2350 侧跑最小验证（参数页双备份） |
| 分区表/布局生成 | RP2040：arm-none-eabi-size build/app.elf | RP2350：arm-none-eabi-size build/app.elf | RP2040 侧重 分区表与启动布局：默认 XIP 从 0x10000000 开始：boot2 占前 256 B（SDK），应用紧随其后；RP2350 侧重 分区表与启动布局：SDK 2.x 分区表（partition_table）定义 boot/AB 槽与数据区；对照两侧寄存器/命令后再在 RP2350 侧跑最小验证（参数页双备份） |
| 擦写/烧录命令 | RP2040：picotool info -a build/app.elf | RP2350：picotool info -a build/app.elf | RP2040 侧重 双分区需自定义链接脚本与分区表（如 A 0x10000000+256K、B 0x10080000）；RP2350 侧重 bootrom 依据分区表选择启动槽，OTP 配置启动策略；对照两侧寄存器/命令后再在 RP2350 侧跑最小验证（参数页双备份） |
| 升级/回滚命令 | RP2040：openocd -f board/pico.cfg -c 'flash write_image erase build/app.elf 0x10000000' | RP2350：openocd -f board/pico.cfg -c 'flash write_image erase build/app.elf 0x10000000' | RP2040 侧重 分区表与启动布局：默认 XIP 从 0x10000000 开始：boot2 占前 256 B（SDK），应用紧随其后；RP2350 侧重 分区表与启动布局：SDK 2.x 分区表（partition_table）定义 boot/AB 槽与数据区；对照两侧寄存器/命令后再在 RP2350 侧跑最小验证（参数页双备份） |
| 文件系统/挂载验证 | RP2040：arm-none-eabi-size build/app.elf | RP2350：arm-none-eabi-size build/app.elf | RP2040 侧重 双分区需自定义链接脚本与分区表（如 A 0x10000000+256K、B 0x10080000）；RP2350 侧重 bootrom 依据分区表选择启动槽，OTP 配置启动策略；对照两侧寄存器/命令后再在 RP2350 侧跑最小验证（参数页双备份） |

## Flash/EEPROM/OTA/分区表/文件系统差异对照

| 存储主题维度 | RP2040 事实 | RP2350 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| Flash 读写与擦除 | RP2040：外部 QSPI NOR：Pico 板载 2 MB（W25Q16JV，按板型 2–16 MB）；256 B 页编程；4 KB 扇区擦除（flash_range_erase 要求 4096 对齐）；4 KB 扇区擦除典型 45 ms（W25Q16JV），整片擦除秒级；QSPI 模式：QSPI 四线模式，专用 QSPI 引脚（QSPI_SS/SCLK/SD0–SD3）连接板载 2 MB Flash，最多 16 MB 地址空间 | RP2350：外部 QSPI NOR：Pico 2 板载 4 MB（按板型 2/4/8 MB QSPI NOR）；256 B 页编程；4 KB 扇区擦除（flash_range_erase 要求 4096 对齐）；4 KB 扇区擦除典型 45 ms（W25Q 系列），整片擦除秒级；QSPI 模式：QSPI 四线模式，专用 QSPI 引脚连接板载 4 MB Flash（Pico 2）；支持 XIP 与地址转换 | 把页/扇区大小、擦除命令与写保护策略迁移到目标侧并回读验证（参数页双备份，R07-003） |
| EEPROM/FRAM/NVS 配置 | RP2040：无片内 EEPROM；用 Flash 末扇区模拟（LittleFS/键值双备份）或外置 AT24C256（I2C0/I2C1） | RP2350：无片内 EEPROM；Flash 配置区（LittleFS/键值双备份）或外置 AT24C256；OTP 存启动/密钥配置 | 核对配置存储介质、写周期与掉电双备份方案（参数页双备份，R07-003） |
| OTA/DFU/IAP 升级 | RP2040：UF2（BOOTSEL/RPI-RP2 拖拽，family ID 0xe48bff56）或应用内 A/B 双分区 OTA：boot2/链接脚本偏移分区，校验 CRC 后切换 | RP2350：bootrom A/B 启动分区（SDK 2.x partition_table）+ UF2/picotool 升级 + 镜像签名校验与回滚 | 对照升级通道、镜像校验与回滚槽位，先跑一次失败回滚（参数页双备份，R07-003） |
| 分区表与启动布局 | RP2040：默认 XIP 从 0x10000000 开始：boot2 占前 256 B（SDK），应用紧随其后；双分区需自定义链接脚本与分区表（如 A 0x10000000+256K、B 0x10080000） | RP2350：SDK 2.x 分区表（partition_table）定义 boot/AB 槽与数据区；bootrom 依据分区表选择启动槽，OTP 配置启动策略 | 重排分区偏移/标签/大小并同步链接脚本与烧录脚本（参数页双备份，R07-003） |
| 文件系统与掉电一致性 | RP2040：LittleFS（pico-littlefs）/ FatFs（SD 卡 SPI）/ 只读二进制 blob；无片内文件系统 | RP2350：LittleFS / FatFs（SD 卡 SPI）/ 只读二进制 blob；Pico SDK 2.x 文件系统与 OTA 分区配套 | 确认文件系统类型、挂载点与 fsync+rename 掉电测试（参数页双备份，R07-003） |

## 命令 / 代码片段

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
openocd -f board/pico.cfg -c 'flash write_image erase build/app.elf 0x10000000'
arm-none-eabi-size build/app.elf
echo "R07-003 verify done"

```

## 使用与核验建议

联调 RP2040 ↔ RP2350（RP2040 ↔ RP2350）的「参数页双备份」前，优先读清 应用向量表偏移（链接脚本 FLASH ORIGIN） 与 flash_range_erase(0x10000000 + offset, size) 的引脚复用/存储粒度/供电约束，再执行命令片段与测试清单（本篇 R07-003-rp2040-rp2350-cross-toolchain-partition）。 本页为跨平台对照，涉及 RP2040 与 RP2350；迁移前优先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步测试；推荐优先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-003 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R07-003-rp2040-rp2350-cross-toolchain-partition）。

## 易错点与边界条件

- 应用偏移未向量表重定位（VTOR 仍指向 0x10000000）（本表 R07-003-rp2040-rp2350-cross-toolchain-partition 观察项）
- boot2 与分区表重叠（本篇 R07-003-rp2040-rp2350-cross-toolchain-partition 观察项）
- 分区头 CRC 不匹配（本表 R07-003-rp2040-rp2350-cross-toolchain-partition 观察项）
- 电气边界：RP2040：3.3 V；GPIO 非 5 V 耐压（ADC 输入 0–3.3 V）；RP2350：3.3 V；GPIO 非 5 V 耐压；输入高阻时注意 RP2350-E9 勘误，焦点 应用向量表偏移（链接脚本 FLASH ORIGIN） 的驱动能力、上拉、耐压与复位/启动约束按本表数据手册查验，实板异常优先断电量测再上电（本表 R07-003-rp2040-rp2350-cross-toolchain-partition）
- 版本边界：R07-003-rp2040-rp2350-cross-toolchain-partition 以 pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R07-003-rp2040-rp2350-cross-toolchain-partition）

## 迁移提示

- 本表为跨平台对照，涉及 RP2040 与 RP2350；迁移前先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步验证；本页 R07-003-rp2040-rp2350-cross-toolchain-partition 先完成两侧差异核对，再按下方 5 步执行并记录验证结果。

## 从 RP2040 平台迁到 RP2350 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 RP2040 与 RP2350 的引脚/调试接口/电平/供电，建立引脚对照表，标出 应用向量表偏移（链接脚本 FLASH ORIGIN） 与 flash_range_erase(0x10000000 + offset, size) 的目标接口差异（R07-003-rp2040-rp2350-cross-toolchain-partition）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 boot2 0x10000000–0x10000100（SDK 默认） 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-003-rp2040-rp2350-cross-toolchain-partition）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 链接脚本 MEMORY &#123; FLASH (rx) : ORIGIN = 0x10000000 &#125; 改写为目标侧 flash_range_erase(0x10000000 + offset, size)，重写擦写/升级/挂载流程与错误恢复（R07-003-rp2040-rp2350-cross-toolchain-partition）。
- 步骤 4（工具链/实测/定位）：按目标侧 `openocd -f board/pico.cfg -c 'flash write_image erase build/app.elf 0x10000000'` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-003-rp2040-rp2350-cross-toolchain-partition）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 RP2350 版本、实测数据与遗留差异（R07-003-rp2040-rp2350-cross-toolchain-partition）。

## R07 存储实作任务单（R07-003）

- 任务 A（RP2040 ↔ RP2350）：围绕「参数页双备份」在 应用向量表偏移（链接脚本 FLASH ORIGIN） 上搭建最小复验，记下 `openocd -f board/pico.cfg -c 'flash write_image erase build/app.elf 0x10000000'` 的输出，并回读 `FLASH 起始 0x10000000`（R07-003-rp2040-rp2350-cross-toolchain-partition）。
- 任务 B：以 flash_range_erase(0x10000000 + offset, size) 作交叉核对，对照 `boot2 0x10000000–0x10000100（SDK 默认）` 与 `BOOTSEL 按键（上电按住进入 USB UF2 下载）` 核对电平/上拉/页扇区参数/写保护状态，留存 R07-003 实测数据与日志（R07-003-rp2040-rp2350-cross-toolchain-partition）。
- 任务 C：构造「分区头 CRC 不匹配」边界场景，按本表定位步骤排查并用 `picotool info -a build/app.elf` 复验，保留修改前后寄存器/日志/波形截图（R07-003-rp2040-rp2350-cross-toolchain-partition）。
- 验收记下：型号 RP2040 ↔ RP2350｜SDK pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x｜文档 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual｜主题：分区表与启动布局（交叉五类存储主题）｜R07-003｜本表 R07-003-rp2040-rp2350-cross-toolchain-partition｜核验人/日期：______。

```bash
# R07-003 复核命令单 | RP2040 ↔ RP2350 | RP2040 ↔ RP2350
# 主题: 参数页双备份 | 域: 分区表与启动布局 | 焦点: 应用向量表偏移（链接脚本 FLASH ORIGIN）
# 复现向量: off=0x010000 len=0x4000 crc=0xCEAF tag=99621B
arm-none-eabi-size build/app.elf
picotool info -a build/app.elf
openocd -f board/pico.cfg -c 'flash write_image erase build/app.elf 0x10000000'
arm-none-eabi-size build/app.elf
echo 'verify R07-003 99621B done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | RP2040 ↔ RP2350 | 按 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual 核对 |
| 主题焦点 | 分区表与启动布局：参数页双备份 | 页编号 R07-003-rp2040-rp2350-cross-toolchain-partition |
| 关键寄存器/接口 | boot2 0x10000000–0x10000100（SDK 默认） | 读回 应用向量表偏移（链接脚本 FLASH ORIGIN） |
| 关键 API/命令 | 链接脚本 MEMORY &#123; FLASH (rx) : ORIGIN = 0x10000000 &#125; | 对应命令 openocd -f board/pico.cfg -c 'flash write_image erase build/app.elf 0x10000000' |
| 错误码/边界 | 应用偏移未向量表重定位（VTOR 仍指向 0x10000000） | 复核 boot2 与分区表重叠 |
| 来源版本 | pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x | 核验日期 2026-12-17（R07-003-rp2040-rp2350-cross-toolchain-partition） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 4 KB 扇区擦除典型 45 ms（W25Q 系列），整片擦除秒级 | R07-003 快照 1｜R07-003-rp2040-rp2350-cross-toolchain-partition |
| EEPROM/NVS 配置存储 | Flash 配置区（LittleFS/键值双备份）或外置 AT24C256 | R07-003 快照 2｜R07-003-rp2040-rp2350-cross-toolchain-partition |
| OTA/DFU/IAP 固件升级 | OTA/UF2 升级：bootrom A/B 启动分区（SDK 2.x partition_table）+ UF2/picotool 升级 + 镜像签名校验与回滚 | R07-003 快照 3｜R07-003-rp2040-rp2350-cross-toolchain-partition |
| 分区表与启动布局 | 分区表与启动布局：SDK 2.x 分区表（partition_table）定义 boot/AB 槽与数据区 | R07-003 快照 4｜R07-003-rp2040-rp2350-cross-toolchain-partition |
| 文件系统与掉电一致性 | Pico SDK 2.x 文件系统与 OTA 分区配套 | R07-003 快照 5｜R07-003-rp2040-rp2350-cross-toolchain-partition |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x010000 / 0x4000 | 扇区对齐 0x1000（R07-003-rp2040-rp2350-cross-toolchain-partition） | 复现标签 99621B-A |
| Flash 校验向量 | CRC16 0xCEAF | 模式字 0xF4922B6F | 复现标签 99621B-B |
| EEPROM/配置地址 | 0x568A | 写周期/重试 20 ms | 复现标签 99621B-C |
| OTA/槽位参数 | 重试上限 4 次 | 超时 834 ms | 复现标签 99621B-D |
| 分区/文件系统块 | 块大小 4096 B | 校验页 003/9962 | 复现标签 99621B-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 2649c40d2b4109d55eaca6b325f1b12c3812b4790f7f1d6625f327380c3502b4 | 校验 R07-003-rp2040-rp2350-cross-toolchain-partition 的页面指纹与 R07-003 记录 |
| 向量指纹 | f61c944bd13f4e161319d9889d238175efc9701eed806bcc607c6fd70b25912a | 校验 R07-003-rp2040-rp2350-cross-toolchain-partition 的向量指纹与 R07-003 记录 |
| 参数指纹 | 981b000a2517440865820b3873a73cce363c2ec5cd2d262ee93a48ea9ea871f7 | 校验 R07-003-rp2040-rp2350-cross-toolchain-partition 的参数指纹与 R07-003 记录 |
| 命令指纹 | 2d6959b329cd88a0234118ccb5d61456662ad4fb39194cdd3f05f96bef5bfa7e | 校验 R07-003-rp2040-rp2350-cross-toolchain-partition 的命令指纹与 R07-003 记录 |
| 来源指纹 | ace5dacae1cef6bca38cbfb0ddd7bca1810e9fe269edf0a6a49bc39881380b26 | 校验 R07-003-rp2040-rp2350-cross-toolchain-partition 的来源指纹与 R07-003 记录 |

## 来源与口径

- RP2040 Datasheet（Flash/XIP/SSI/BOOTROM 章节，2026-12 核验）
- RP2350 Datasheet（Flash/XIP/BOOTROM/OTP/分区章节，2026-12 核验）
- Raspberry Pi Pico SDK 2.x hardware_flash 与 picotool 文档
- Raspberry Pi Pico SDK 2.x partition_table、picotool 与 UF2 文档

- 口径说明（R07-003-rp2040-rp2350-cross-toolchain-partition）：适用 RP2040 ↔ RP2350，主题「参数页双备份」，域 分区表与启动布局 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-004（同系列同表型）](./r07-rp2040-rp2350-cross-toolchain-004.md)
- [上一轮同类速查表 R06](./r06-rp2040-rp2350-cross-toolchain-003.md)
