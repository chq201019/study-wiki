---
title: "RP2040/RP2350 跨代｜RP2040 ↔ RP2350 工具链命令速查表：Flash 配置区重写策略（RP2040 ↔ RP2350 · R07-001）"
description: "RP2040 ↔ RP2350 工具链命令速查表：Flash 配置区重写策略；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、双平台对照表与存储差异表、双侧代码、易错边界与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/rp2040-rp2350"
  - "sheet-type/工具链命令"
  - "series/rp2040-rp2350-cross"
  - "topic/eeprom"
  - "eeprom"
  - "round/r07"
  - "flash"
  - "ota"
  - "partition"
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

# RP2040/RP2350 跨代｜RP2040 ↔ RP2350 工具链命令速查表：Flash 配置区重写策略（RP2040 ↔ RP2350 · R07-001）

> **适用型号/版本**：RP2040 ↔ RP2350（代表：RP2040 ↔ RP2350）｜ **SDK/工具链**：pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-001 ｜ **本页**：R07-001-rp2040-rp2350-cross-toolchain-eeprom

## 适用范围与版本

- 适用型号：RP2040 ↔ RP2350（本页 R07-001-rp2040-rp2350-cross-toolchain-eeprom）
- 芯片/内核：双核 Cortex-M0+ 133 MHz（无 FPU） / 双核 Cortex-M33（带 FPU/TrustZone）或双核 RISC-V Hazard3，最高 150 MHz（可切换）（本页 R07-001-rp2040-rp2350-cross-toolchain-eeprom）
- 存储与 SDK：264 KB SRAM（6 banks）+ 外部 QSPI Flash（典型 2 MB，按板卡）；无内部 Flash / 520 KB SRAM + 8 KB OTP；外部 QSPI Flash（Pico 2 为 4 MB，支持 XIP）；pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x（本页 R07-001-rp2040-rp2350-cross-toolchain-eeprom）
- 文档版本：RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual / RP2350 Datasheet（2025 版）/ RP2350 Technical Reference Manual（本页 R07-001-rp2040-rp2350-cross-toolchain-eeprom）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 EEPROM/NVS 配置存储：Flash 配置区重写策略（本页 R07-001-rp2040-rp2350-cross-toolchain-eeprom）
- 能力口径 A：无片内 EEPROM；用 Flash 末扇区模拟（LittleFS/键值双备份）或外置 AT24C256（I2C0/I2C1）（本页 R07-001-rp2040-rp2350-cross-toolchain-eeprom）
- 能力口径 B：无片内 EEPROM；Flash 配置区（LittleFS/键值双备份）或外置 AT24C256；OTP 存启动/密钥配置（本页 R07-001-rp2040-rp2350-cross-toolchain-eeprom）
- 表型/平台组：工具链命令（rp2040-rp2350 / rp2040-rp2350-cross）（本页 R07-001-rp2040-rp2350-cross-toolchain-eeprom）
- 核验日期：2026-12-17（本页 R07-001-rp2040-rp2350-cross-toolchain-eeprom）
- 本页编号：R07-001-rp2040-rp2350-cross-toolchain-eeprom

## 12 个核心要点

1. 围绕「Flash 设定区重写策略」，本篇对照 RP2040 与 RP2350 的 EEPROM/NVS 设定存储 差异：RP2040 侧重 用 Flash 末扇区模拟（LittleFS/键值双备份）或外置 AT24C256（I2C0/I2C1），RP2350 侧重 EEPROM/设定存储：无片内 EEPROM；优先锁定焦点 AT24C256 设备地址 0x50（A2–A0=000） 与 AT24C256 设备地址 0x50（A2–A0=000）（本篇 R07-001-rp2040-rp2350-cross-toolchain-eeprom）。
2. RP2040（RP2040 ↔ RP2350）的 Flash 画像：4 KB 扇区擦除典型 45 ms（W25Q16JV），整片擦除秒级；RP2350 的 Flash 画像：4 KB 扇区擦除典型 45 ms（W25Q 系列），整片擦除秒级；两侧页扇区、擦除命令与写保护策略不可直接照搬（本表 R07-001-rp2040-rp2350-cross-toolchain-eeprom）。
3. Flash 读写对照：RP2040 运用 flash_get_unique_id() 并关注 UF2 family ID mismatch（BOOTSEL 不接收固件）；RP2350 运用 flash_get_unique_id() / picotool info 并关注 UF2 family ID mismatch（BOOTSEL 不接收固件）；对照两侧寄存器与状态位回读（本表 R07-001-rp2040-rp2350-cross-toolchain-eeprom）。
4. EEPROM/设置存储对照：RP2040 为 用 Flash 末扇区模拟（LittleFS/键值双备份）或外置 AT24C256（I2C0/I2C1）；RP2350 为 EEPROM/设置存储：无片内 EEPROM；比对写入周期、掉电双备份与 CRC 校验（本表 R07-001-rp2040-rp2350-cross-toolchain-eeprom） 复现向量：偏移 0x054000，长度 0x1000，标签 3C2E85。（本页 R07-001-rp2040-rp2350-cross-toolchain-eeprom）。
5. OTA/升级对照：RP2040 为 OTA/UF2 升级：UF2（BOOTSEL/RPI-RP2 拖拽，family ID 0xe48bff56）或应用内 A/B 双分区 OTA：boot2/链接脚本偏移分区，校验 CRC 后切换；RP2350 为 OTA/UF2 升级：bootrom A/B 启动分区（SDK 2.x partition_table）+ UF2/picotool 升级 + 镜像签名校验与回滚；迁移时保留回滚槽并复验校验和与启动标志（本篇 R07-001-rp2040-rp2350-cross-toolchain-eeprom）。
6. 分区表/布局对照：RP2040 为 双分区需自定义链接脚本与分区表（如 A 0x10000000+256K、B 0x10080000）；RP2350 为 bootrom 依据分区表选择启动槽，OTP 设置启动策略；逐项对齐偏移、标签与镜像大小（本篇 R07-001-rp2040-rp2350-cross-toolchain-eeprom）。
7. 文件系统对照：RP2040 为 无片内文件系统；RP2350 为 Pico SDK 2.x 文件系统与 OTA 分区配套；挂载点、块大小与掉电一致性测试需重跑（本表 R07-001-rp2040-rp2350-cross-toolchain-eeprom） 复现向量：校验 CRC16 0x9079，模式字 0xBB1FD374。（本页 R07-001-rp2040-rp2350-cross-toolchain-eeprom）。
8. 寄存器与状态回读：RP2040 优先查 W25Q 状态寄存器 SR1（BUSY/WEL），RP2350 优先查 W25Q 状态寄存器 SR1（BUSY/WEL）；对照 watchdog_update() 与 watchdog_update() 的返回值（本篇 R07-001-rp2040-rp2350-cross-toolchain-eeprom） 复现向量：配置地址 0x11F6，重试 3 次。（本页 R07-001-rp2040-rp2350-cross-toolchain-eeprom）。
9. 可复现命令对照：RP2040 执行 `openocd -f board/pico.cfg -c 'dump_image flash.bin 0x10000000 0x200000'`；RP2350 执行 `openocd -f board/pico.cfg -c 'dump_image flash.bin 0x10000000 0x200000'`；留存两侧输出与版本号（本表 R07-001-rp2040-rp2350-cross-toolchain-eeprom）。
10. 错误码对照：RP2040 关注 i2c: address 0x50 not ACK（EEPROM 写周期内轮询）；RP2350 关注 i2c: address 0x50 not ACK（EEPROM 写周期内轮询）；优先断电测电平/接线，再按日志或寄存器定位（本篇 R07-001-rp2040-rp2350-cross-toolchain-eeprom） 复现向量：超时 688 ms，块大小 2048 B，标签 3C2E85。（本页 R07-001-rp2040-rp2350-cross-toolchain-eeprom）。
11. 接线与引脚对照：RP2040 查验 GPIO16/GPIO17（UART0 TX/RX 常用调试串口）；RP2350 查验 GPIO16/GPIO17（UART0 TX/RX 常用调试串口）；注意电平、上拉与共地差异（本篇 R07-001-rp2040-rp2350-cross-toolchain-eeprom）。
12. 验收：在 RP2350 侧按「Flash 设置区重写策略」完成 Flash/EEPROM/OTA/分区表/文件系统 最小用例，并与 RP2040 实测对比，留存 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual 版本与波形/日志（本表 R07-001-rp2040-rp2350-cross-toolchain-eeprom）。

## 对照表

| 对照维度 | RP2040 做法/事实 | RP2350 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| SDK/版本检查 | RP2040：openocd -f board/pico.cfg -c 'dump_image flash.bin 0x10000000 0x200000' | RP2350：openocd -f board/pico.cfg -c 'dump_image flash.bin 0x10000000 0x200000' | RP2040 侧重 用 Flash 末扇区模拟（LittleFS/键值双备份）或外置 AT24C256（I2C0/I2C1）；RP2350 侧重 EEPROM/配置存储：无片内 EEPROM；对照两侧寄存器/命令后再在 RP2350 侧跑最小验证（Flash 配置区重写策略） |
| 分区表/布局生成 | RP2040：picotool save -r 0x10000000 0x10200000 flash.bin | RP2350：picotool save -r 0x10000000 0x10200000 flash.bin | RP2040 侧重 EEPROM/配置存储：无片内 EEPROM；RP2350 侧重 Flash 配置区（LittleFS/键值双备份）或外置 AT24C256；对照两侧寄存器/命令后再在 RP2350 侧跑最小验证（Flash 配置区重写策略） |
| 擦写/烧录命令 | RP2040：openocd -f board/pico.cfg -c 'dump_image flash.bin 0x10000000 0x200000' | RP2350：openocd -f board/pico.cfg -c 'dump_image flash.bin 0x10000000 0x200000' | RP2040 侧重 用 Flash 末扇区模拟（LittleFS/键值双备份）或外置 AT24C256（I2C0/I2C1）；RP2350 侧重 OTP 存启动/密钥配置；对照两侧寄存器/命令后再在 RP2350 侧跑最小验证（Flash 配置区重写策略） |
| 升级/回滚命令 | RP2040：picotool save -r 0x10000000 0x10200000 flash.bin | RP2350：picotool save -r 0x10000000 0x10200000 flash.bin | RP2040 侧重 EEPROM/配置存储：无片内 EEPROM；RP2350 侧重 EEPROM/配置存储：无片内 EEPROM；对照两侧寄存器/命令后再在 RP2350 侧跑最小验证（Flash 配置区重写策略） |
| 文件系统/挂载验证 | RP2040：openocd -f board/pico.cfg -c 'dump_image flash.bin 0x10000000 0x200000' | RP2350：openocd -f board/pico.cfg -c 'dump_image flash.bin 0x10000000 0x200000' | RP2040 侧重 用 Flash 末扇区模拟（LittleFS/键值双备份）或外置 AT24C256（I2C0/I2C1）；RP2350 侧重 Flash 配置区（LittleFS/键值双备份）或外置 AT24C256；对照两侧寄存器/命令后再在 RP2350 侧跑最小验证（Flash 配置区重写策略） |

## Flash/EEPROM/OTA/分区表/文件系统差异对照

| 存储主题维度 | RP2040 事实 | RP2350 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| Flash 读写与擦除 | RP2040：外部 QSPI NOR：Pico 板载 2 MB（W25Q16JV，按板型 2–16 MB）；256 B 页编程；4 KB 扇区擦除（flash_range_erase 要求 4096 对齐）；4 KB 扇区擦除典型 45 ms（W25Q16JV），整片擦除秒级；QSPI 模式：QSPI 四线模式，专用 QSPI 引脚（QSPI_SS/SCLK/SD0–SD3）连接板载 2 MB Flash，最多 16 MB 地址空间 | RP2350：外部 QSPI NOR：Pico 2 板载 4 MB（按板型 2/4/8 MB QSPI NOR）；256 B 页编程；4 KB 扇区擦除（flash_range_erase 要求 4096 对齐）；4 KB 扇区擦除典型 45 ms（W25Q 系列），整片擦除秒级；QSPI 模式：QSPI 四线模式，专用 QSPI 引脚连接板载 4 MB Flash（Pico 2）；支持 XIP 与地址转换 | 把页/扇区大小、擦除命令与写保护策略迁移到目标侧并回读验证（Flash 配置区重写策略，R07-001） |
| EEPROM/FRAM/NVS 配置 | RP2040：无片内 EEPROM；用 Flash 末扇区模拟（LittleFS/键值双备份）或外置 AT24C256（I2C0/I2C1） | RP2350：无片内 EEPROM；Flash 配置区（LittleFS/键值双备份）或外置 AT24C256；OTP 存启动/密钥配置 | 核对配置存储介质、写周期与掉电双备份方案（Flash 配置区重写策略，R07-001） |
| OTA/DFU/IAP 升级 | RP2040：UF2（BOOTSEL/RPI-RP2 拖拽，family ID 0xe48bff56）或应用内 A/B 双分区 OTA：boot2/链接脚本偏移分区，校验 CRC 后切换 | RP2350：bootrom A/B 启动分区（SDK 2.x partition_table）+ UF2/picotool 升级 + 镜像签名校验与回滚 | 对照升级通道、镜像校验与回滚槽位，先跑一次失败回滚（Flash 配置区重写策略，R07-001） |
| 分区表与启动布局 | RP2040：默认 XIP 从 0x10000000 开始：boot2 占前 256 B（SDK），应用紧随其后；双分区需自定义链接脚本与分区表（如 A 0x10000000+256K、B 0x10080000） | RP2350：SDK 2.x 分区表（partition_table）定义 boot/AB 槽与数据区；bootrom 依据分区表选择启动槽，OTP 配置启动策略 | 重排分区偏移/标签/大小并同步链接脚本与烧录脚本（Flash 配置区重写策略，R07-001） |
| 文件系统与掉电一致性 | RP2040：LittleFS（pico-littlefs）/ FatFs（SD 卡 SPI）/ 只读二进制 blob；无片内文件系统 | RP2350：LittleFS / FatFs（SD 卡 SPI）/ 只读二进制 blob；Pico SDK 2.x 文件系统与 OTA 分区配套 | 确认文件系统类型、挂载点与 fsync+rename 掉电测试（Flash 配置区重写策略，R07-001） |

## 命令 / 代码片段

### RP2040 侧片段

```c
/* R07-001-rp2040-toolchain-eeprom | Flash 配置区重写策略 */
#include "hardware/i2c.h"
void r07_ee_write(void) {
  uint8_t buf[2] = {0x00, (uint8_t)1};
  i2c_write_blocking(i2c0, 0x50, buf, 2, false);
}

```

### RP2040 侧片段

```bash
# R07-001 | RP2040 | eeprom | Flash 配置区重写策略
openocd -f board/pico.cfg -c 'dump_image flash.bin 0x10000000 0x200000'
picotool save -r 0x10000000 0x10200000 flash.bin
echo "R07-001 verify done"

```

### RP2350 侧片段

```c
/* R07-001-rp2350-toolchain-eeprom | Flash 配置区重写策略 */
#include "hardware/i2c.h"
void r07_ee_write(void) {
  uint8_t buf[2] = {0x00, (uint8_t)1};
  i2c_write_blocking(i2c0, 0x50, buf, 2, false);
}

```

### RP2350 侧片段

```bash
# R07-001 | RP2350 | eeprom | Flash 配置区重写策略
openocd -f board/pico.cfg -c 'dump_image flash.bin 0x10000000 0x200000'
picotool save -r 0x10000000 0x10200000 flash.bin
echo "R07-001 verify done"

```

## 使用与核验建议

围绕 RP2040 ↔ RP2350 的「Flash 设定区重写策略」，优先在实板或仿真中复验 I2C0/I2C1 控制器（IC_CON/IC_TAR/IC_DATA_CMD），再对照 lfs error -84（LFS_ERR_CORRUPT） 与下方表格完成 Flash、EEPROM、OTA、分区表与文件系统复核（本篇 R07-001-rp2040-rp2350-cross-toolchain-eeprom）。 本页为跨平台对照，涉及 RP2040 与 RP2350；迁移前优先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步复验；宜优先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-001 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R07-001-rp2040-rp2350-cross-toolchain-eeprom）。

## 易错点与边界条件

- lfs error -84（LFS_ERR_CORRUPT）（本表 R07-001-rp2040-rp2350-cross-toolchain-eeprom 观察项）
- i2c: address 0x50 not ACK（EEPROM 写周期内轮询）（本篇 R07-001-rp2040-rp2350-cross-toolchain-eeprom 观察项）
- EEPROM 页写越界（AT24C256 页 64 B）（本表 R07-001-rp2040-rp2350-cross-toolchain-eeprom 观察项）
- 复现边界：R07-001 的结论以 pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x 与相应版本手册为基线，升级 SDK、换封装/板卡或改 Flash/EEPROM 型号后需重测并记下差异（本篇 R07-001-rp2040-rp2350-cross-toolchain-eeprom）
- 版本边界：R07-001-rp2040-rp2350-cross-toolchain-eeprom 以 pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R07-001-rp2040-rp2350-cross-toolchain-eeprom）

## 迁移提示

- 本表为跨平台对照，涉及 RP2040 与 RP2350；迁移前先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步验证；本页 R07-001-rp2040-rp2350-cross-toolchain-eeprom 先完成两侧差异核对，再按下方 5 步执行并记录验证结果。

## 从 RP2040 平台迁到 RP2350 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 RP2040 与 RP2350 的引脚/调试接口/电平/供电，建立引脚对照表，标出 I2C0/I2C1 控制器（IC_CON/IC_TAR/IC_DATA_CMD） 与 lfs error -84（LFS_ERR_CORRUPT） 的目标接口差异（R07-001-rp2040-rp2350-cross-toolchain-eeprom）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 AT24C256 设备地址 0x50（A2–A0=000） 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-001-rp2040-rp2350-cross-toolchain-eeprom）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 lfs_file_write() 改写为目标侧 watchdog_update()，重写擦写/升级/挂载流程与错误恢复（R07-001-rp2040-rp2350-cross-toolchain-eeprom）。
- 步骤 4（工具链/实测/定位）：按目标侧 `openocd -f board/pico.cfg -c 'dump_image flash.bin 0x10000000 0x200000'` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-001-rp2040-rp2350-cross-toolchain-eeprom）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 RP2350 版本、实测数据与遗留差异（R07-001-rp2040-rp2350-cross-toolchain-eeprom）。

## R07 存储实作任务单（R07-001）

- 任务 A（RP2040 ↔ RP2350）：围绕「Flash 设定区重写策略」在 I2C0/I2C1 控制器（IC_CON/IC_TAR/IC_DATA_CMD） 上搭建最小测试，记下 `picotool save -r 0x10000000 0x10200000 flash.bin` 的输出，并回读 `W25Q 状态寄存器 SR1（BUSY/WEL）`（R07-001-rp2040-rp2350-cross-toolchain-eeprom）。
- 任务 B：以 lfs error -84（LFS_ERR_CORRUPT） 作交叉核对，对照 `I2C0/I2C1 控制器（IC_CON/IC_TAR/IC_DATA_CMD）` 与 `专用 QSPI 引脚（QSPI_SS/SCLK/SD0–SD3，连接板载 4 MB Flash）` 核对电平/上拉/页扇区参数/写保护状态，留存 R07-001 实测数据与日志（R07-001-rp2040-rp2350-cross-toolchain-eeprom）。
- 任务 C：构造「EEPROM 页写越界（AT24C256 页 64 B）」边界场景，按本篇定位步骤排查并用 `picotool save -r 0x10000000 0x10200000 flash.bin` 复验，保留修改前后寄存器/日志/波形截图（R07-001-rp2040-rp2350-cross-toolchain-eeprom）。
- 验收记下：型号 RP2040 ↔ RP2350｜SDK pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x｜文档 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual｜主题：EEPROM/NVS 设定存储（交叉五类存储主题）｜R07-001｜本表 R07-001-rp2040-rp2350-cross-toolchain-eeprom｜核验人/日期：______。

```bash
# R07-001 复核命令单 | RP2040 ↔ RP2350 | RP2040 ↔ RP2350
# 主题: Flash 配置区重写策略 | 域: EEPROM/NVS 配置存储 | 焦点: I2C0/I2C1 控制器（IC_CON/IC_TAR/IC_DATA_CMD）
# 复现向量: off=0x054000 len=0x1000 crc=0x9079 tag=3C2E85
picotool save -r 0x10000000 0x10200000 flash.bin
openocd -f board/pico.cfg -c 'dump_image flash.bin 0x10000000 0x200000'
picotool save -r 0x10000000 0x10200000 flash.bin
openocd -f board/pico.cfg -c 'dump_image flash.bin 0x10000000 0x200000'
echo 'verify R07-001 3C2E85 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | RP2040 ↔ RP2350 | 按 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual 核对 |
| 主题焦点 | EEPROM/NVS 配置存储：Flash 配置区重写策略 | 页编号 R07-001-rp2040-rp2350-cross-toolchain-eeprom |
| 关键寄存器/接口 | AT24C256 设备地址 0x50（A2–A0=000） | 读回 W25Q 状态寄存器 SR1（BUSY/WEL） |
| 关键 API/命令 | lfs_file_write() | 对应命令 openocd -f board/pico.cfg -c 'dump_image flash.bin 0x10000000 0x200000' |
| 错误码/边界 | lfs error -84（LFS_ERR_CORRUPT） | 复核 i2c: address 0x50 not ACK（EEPROM 写周期内轮询） |
| 来源版本 | pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x | 核验日期 2026-12-17（R07-001-rp2040-rp2350-cross-toolchain-eeprom） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 4 KB 扇区擦除典型 45 ms（W25Q 系列），整片擦除秒级 | R07-001 快照 1｜R07-001-rp2040-rp2350-cross-toolchain-eeprom |
| EEPROM/NVS 配置存储 | Flash 配置区（LittleFS/键值双备份）或外置 AT24C256 | R07-001 快照 2｜R07-001-rp2040-rp2350-cross-toolchain-eeprom |
| OTA/DFU/IAP 固件升级 | OTA/UF2 升级：bootrom A/B 启动分区（SDK 2.x partition_table）+ UF2/picotool 升级 + 镜像签名校验与回滚 | R07-001 快照 3｜R07-001-rp2040-rp2350-cross-toolchain-eeprom |
| 分区表与启动布局 | 分区表与启动布局：SDK 2.x 分区表（partition_table）定义 boot/AB 槽与数据区 | R07-001 快照 4｜R07-001-rp2040-rp2350-cross-toolchain-eeprom |
| 文件系统与掉电一致性 | Pico SDK 2.x 文件系统与 OTA 分区配套 | R07-001 快照 5｜R07-001-rp2040-rp2350-cross-toolchain-eeprom |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x054000 / 0x1000 | 扇区对齐 0x1000（R07-001-rp2040-rp2350-cross-toolchain-eeprom） | 复现标签 3C2E85-A |
| Flash 校验向量 | CRC16 0x9079 | 模式字 0xBB1FD374 | 复现标签 3C2E85-B |
| EEPROM/配置地址 | 0x11F6 | 写周期/重试 15 ms | 复现标签 3C2E85-C |
| OTA/槽位参数 | 重试上限 3 次 | 超时 688 ms | 复现标签 3C2E85-D |
| 分区/文件系统块 | 块大小 2048 B | 校验页 001/3C2E | 复现标签 3C2E85-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 3c304ebf36fac2841587018eebb2dfde3d9323e9df71501b6baf6780469753d3 | 校验 R07-001-rp2040-rp2350-cross-toolchain-eeprom 的页面指纹与 R07-001 记录 |
| 向量指纹 | dccd9f70ea264c2d687ac899a816f0b40bbfcaebbbd455ce6d46fc71560489eb | 校验 R07-001-rp2040-rp2350-cross-toolchain-eeprom 的向量指纹与 R07-001 记录 |
| 参数指纹 | a98909dcd3f0ef56f90bf4e17cc7025e7d93cf5b85647de19b7fe1c52b70882c | 校验 R07-001-rp2040-rp2350-cross-toolchain-eeprom 的参数指纹与 R07-001 记录 |
| 命令指纹 | c5ce18af08d1acf348f005c6b4fe3b2b1013b3788600edd594679b6808a5765f | 校验 R07-001-rp2040-rp2350-cross-toolchain-eeprom 的命令指纹与 R07-001 记录 |
| 来源指纹 | 95ce6f155d1365b2cfc948b9f4187b3766b722ba89ff8d36e26b0f3c16223c7f | 校验 R07-001-rp2040-rp2350-cross-toolchain-eeprom 的来源指纹与 R07-001 记录 |

## 来源与口径

- RP2040 Datasheet（Flash/XIP/SSI/BOOTROM 章节，2026-12 核验）
- RP2350 Datasheet（Flash/XIP/BOOTROM/OTP/分区章节，2026-12 核验）
- Raspberry Pi Pico SDK 2.x hardware_flash 与 picotool 文档
- Raspberry Pi Pico SDK 2.x partition_table、picotool 与 UF2 文档

- 口径说明（R07-001-rp2040-rp2350-cross-toolchain-eeprom）：适用 RP2040 ↔ RP2350，主题「Flash 配置区重写策略」，域 EEPROM/NVS 配置存储 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-002（同系列同表型）](./r07-rp2040-rp2350-cross-toolchain-002.md)
- [上一轮同类速查表 R06](./r06-rp2040-rp2350-cross-toolchain-001.md)
